"""Bundle the generated site (review/) into ONE offline HTML file.

    python -m cekb render
    python -m cekb export-standalone [dist/review-standalone.html]

Every page becomes <section class="page" id="<filename>">, with its own header
and footer, so explore/audit navigation and the mode switch are preserved.
Links "X.html" -> "#X.html", "X.html#frag" -> "#frag" (element ids are unique
across pages; the two per-page ids are made unique). CSS, app.js and the
search index are inlined once. A small router shows one section at a time and
routes the header search form to the search section. With JavaScript off, all
pages are shown one after another and every link still works. The raw
knowledge-base JSON is embedded for independent (e.g. other-AI) review.
"""

from __future__ import annotations

import html
import json
import re
import subprocess
from pathlib import Path

from .util import DATA, REVIEW_OUT, ROOT

ORDER_FIRST = ["index.html", "topics.html", "compare.html", "texts.html", "search.html", "guide.html",
               "audit-index.html", "comparisons.html", "failures.html", "audit.html", "taxonomy.html",
               "data-model.html", "report.html", "phase2-report.html"]

DOC_PAGES = {"report.html", "phase2-report.html", "data-model.html", "taxonomy.html"}   # Markdown-heading ids repeat

ROUTER = r"""
(function () {
  var root = document.documentElement, pages = Array.prototype.slice.call(document.querySelectorAll('section.page'));
  root.classList.add('sa');
  function target() { var raw = location.hash.slice(1), id; try { id = decodeURIComponent(raw); } catch (e) { id = raw; }
    var el = id ? document.getElementById(id) : null; var pg = el ? (el.matches('section.page') ? el : el.closest('section.page')) : null;
    return [el, pg || document.getElementById('index.html')]; }
  function show() { var t = target(), el = t[0], pg = t[1];
    pages.forEach(function (p) { p.hidden = p !== pg; });
    document.title = (pg.getAttribute('data-title') || '') + '（單檔版）';
    if (!el || el === pg) window.scrollTo(0, 0); }
  window.addEventListener('hashchange', show); show();
  // header / home search forms -> search section (no server needed)
  document.addEventListener('submit', function (ev) {
    var f = ev.target; if (!f.matches('form[data-search-form]')) return;
    ev.preventDefault(); var q = (f.querySelector('input[name=q]') || {}).value || '';
    if (location.hash !== '#search.html') history.pushState(null, '', '#search.html');
    show(); var box = document.getElementById('q');
    if (box) { box.value = q; box.dispatchEvent(new Event('input')); box.focus(); }
  });
})();
"""


def _pages(site: Path) -> list[str]:
    names = {p.name for p in site.glob("*.html")}
    return [n for n in ORDER_FIRST if n in names] + sorted(names - set(ORDER_FIRST))


def build(site: Path = REVIEW_OUT) -> str:
    names = _pages(site)
    page_set = set(names)
    css = (site / "assets" / "site.css").read_text(encoding="utf-8")
    app = (site / "assets" / "app.js").read_text(encoding="utf-8")
    index = (site / "assets" / "search-index.js").read_text(encoding="utf-8")

    def relink(fragment: str, page: str) -> str:
        def sub(m):
            attr, raw = m.group(1), m.group(2)
            target = html.unescape(raw)
            if re.match(r"^[a-z]+:", target) or target.startswith("//"):
                return m.group(0)
            name, _, frag = target.partition("#")
            name = name.split("?", 1)[0]
            if attr == "action":
                return f'{attr}="#{name}" data-search-form' if name == "search.html" else m.group(0)
            if not name:
                if frag == "main" or frag.startswith("main--"):
                    dest = f"main--{page}"
                else:
                    dest = f"{page}--{frag}" if page in DOC_PAGES and frag else frag
            elif name in page_set:
                dest = (f"{name}--{frag}" if name in DOC_PAGES else frag) if frag else name
            else:
                raise SystemExit(f"{page}: link to unknown page {target}")
            return f'{attr}="#{html.escape(dest, quote=True)}"'
        return re.sub(r'\b(href|action)="([^"]*)"', sub, fragment)

    seen: dict[str, str] = {}
    sections = []
    for name in names:
        src = (site / name).read_text(encoding="utf-8")
        title = html.unescape(re.search(r"<title>(.*?)</title>", src, re.S).group(1)).strip()
        body = re.search(r"<body[^>]*>(.*?)<script", src, re.S).group(1)
        body_class = re.search(r"<body class=\"([^\"]*)\"", src).group(1)
        body = body.replace('<a class="skip" href="#main">', f'<a class="skip" href="#main--{name}">')
        body = body.replace('<main id="main">', f'<main id="main--{name}">').replace(' id="theme-btn"', "")
        if name in DOC_PAGES:   # heading ids are only unique within one document: namespace them per page
            body = re.sub(r'(<h[1-4] id=")([^"]*)"', lambda m: f'{m.group(1)}{name}--{m.group(2)}"', body)
        for i in re.findall(r'\bid="([^"]*)"', body):
            if i in seen or i in page_set:
                raise SystemExit(f"duplicate id {i!r} in {name} and {seen.get(i)}")
            seen[i] = name
        sections.append(f'<section class="page {body_class}" id="{name}" data-title="{html.escape(title, quote=True)}">'
                        f"{relink(body, name)}</section>")

    commit = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    dirty = bool(subprocess.check_output(["git", "-C", str(ROOT), "status", "--porcelain"], text=True).strip())

    def J(p: Path):
        return json.loads(p.read_text(encoding="utf-8"))
    data = {
        "meta": {"source_commit": commit, "working_tree_clean": not dirty, "pages": names},
        "claims": [c for f in sorted((DATA / "claims").glob("*.json")) for c in J(f)["claims"]],
        "relations": J(DATA / "relations.json")["relations"],
        "topics": J(DATA / "topics.json")["topics"],
        "interpretations": [i for f in sorted((DATA / "interpretations").glob("*.json")) for i in J(f)["interpretations"]],
        "segments": {f.stem: J(f) for f in sorted((DATA / "corpus" / "segments").glob("*.json"))},
        "failures": J(DATA / "failures.json")["failures"],
        "registry": J(DATA / "registry.json")["entities"],
        "corpus_manifest": J(DATA / "corpus" / "manifest.json"),
        "verification_results": J(ROOT / "curation" / "verification" / "results.json"),
    }
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    extra_css = ("\nhtml.sa section.page[hidden]{display:none}\nhtml:not(.sa) section.page{border-top:4px solid var(--line-strong)}"
                 "\n.sa-note{max-width:1120px;margin:0 auto;padding:.4rem 16px;font-size:.8rem;color:var(--muted)}\n")
    note = (f'<div class="sa-note">單檔離線版・由 review/ 的 {len(names)} 頁合併・來源 commit {commit[:12]}'
            f'{"（工作目錄有未提交變更）" if dirty else ""}・內嵌原始資料：'
            "<code>JSON.parse(document.getElementById('cekb-data').textContent)</code></div>")
    head_script = ('<script>(function(d){d.className=d.className.replace("no-js","js");try{var t=localStorage.getItem("cekb-theme");'
                   'if(t==="dark"||t==="light")d.setAttribute("data-theme",t);}catch(e){}})(document.documentElement);</script>')
    return (f'<!doctype html>\n<html lang="zh-Hant" class="no-js">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="color-scheme" content="light dark">\n'
            f'<meta name="cekb-source-commit" content="{commit}">\n<title>World Moral Code（單檔版）</title>\n{head_script}\n'
            f"<style>{css}{extra_css}</style>\n</head>\n<body>\n{note}\n" + "\n".join(sections) +
            f'\n<script type="application/json" id="cekb-data">{blob}</script>\n'
            f"<script>{index}</script>\n<script>{ROUTER}</script>\n<script>{app}</script>\n</body>\n</html>\n")


def main(out: str) -> int:
    p = Path(out)
    if not p.is_absolute():
        p = ROOT / p
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(build(), encoding="utf-8")
    print(f"wrote {p} ({p.stat().st_size / 1024:.0f} KiB)")
    return 0
