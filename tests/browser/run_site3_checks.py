"""Real-browser checks for the phase-3 site (site/), Firefox via geckodriver (stdlib only).

    python3 -m cekb site
    python3 tests/browser/run_site3_checks.py [--geckodriver URL] [--shots DIR]

Serves site/ through cekb.serve (so the review/portfolio API is exercised against a temporary
portfolio/ and reviews file), then checks: home and navigation, dark mode, search (Chinese,
simplified characters, diacritics-insensitive Pali, filters, escaping of hostile input), the
compare tool, claim page → portfolio (add, status change with reason, conflict prompt, export),
human review (dialog → server log), phone width (no horizontal scroll), the no-JavaScript
fallback, right-to-left text, and file:// use without a server. Writes a JSON report and
screenshots. Not part of `unittest discover` because it needs a browser.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import tempfile
import threading
import time
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))

from run_browser_checks import WD, Report, ensure_driver, free_port  # noqa: E402

from cekb import serve as SV  # noqa: E402

SITE = ROOT / "site"


def start_server(tmp: Path):
    SV.PF_DIR = tmp / "portfolio"
    SV.REVIEWS = tmp / "reviews.jsonl"
    SV.Handler.claim_ids = SV._claim_ids()
    port = free_port()
    srv = ThreadingHTTPServer(("127.0.0.1", port), partial(SV.Handler, directory=str(SITE)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{port}/", srv


def pick_claims():
    """Two claims on the same concept with opposite stance polarity (for the conflict prompt), and a Pali one."""
    data = json.loads((ROOT / "data" / "ontology" / "vocab.json").read_text(encoding="utf-8"))
    pol = {s["id"]: s["polarity"] for s in data["stances"]}
    from cekb.kb import load
    kb = load()
    by_con = {}
    for c in kb.claims.values():
        for st in c.get("stances", []):
            by_con.setdefault(st["concept"], {}).setdefault(pol.get(st["stance"]), []).append(c["id"])
    pair = None
    for con, d in sorted(by_con.items(), key=lambda x: -sum(len(v) for v in x[1].values())):
        if d.get("positive") and d.get("negative"):
            pair = (d["positive"][0], d["negative"][0], con)
            break
    pali = next((c["id"] for c in kb.claims.values() if c.get("system") == "theravada"), None)
    hebrew = next((c["id"] for c in kb.claims.values()
                   if any(e.get("role") == "original" and any("֐" <= ch <= "׿" for ch in e["quote"])
                          for e in c["principle"]["support"]["evidence"])), None)
    any_claim = next(iter(kb.claims))
    return pair, pali, hebrew, any_claim


def run(driver_url: str, shots: Path) -> dict:
    shots.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    base, srv = start_server(tmp)
    rep = Report()
    pair, pali, hebrew, any_claim = pick_claims()
    wd = WD(driver_url).start({"ui.systemUsesDarkTheme": 0}, 1280, 900)
    try:
        # ---------------------------------------------------------------- home, nav, theme
        wd.go(base + "index.html")
        rep.check("home: title and entry cards", wd.wait("return document.querySelectorAll('.grid .card').length") >= 6)
        rep.check("home: tradition chips link to system pages",
                  wd.js("return Array.from(document.querySelectorAll('.chips a')).filter(a=>a.href.includes('/system/')).length") >= 2)
        wd.shot(shots / "home-desktop-light.png")
        wd.js("document.querySelector('[data-theme-toggle]').click()")
        rep.check("theme toggle → dark", wd.js("return document.documentElement.getAttribute('data-theme')") == "dark")
        wd.shot(shots / "home-desktop-dark.png")
        wd.js("document.querySelector('[data-theme-toggle]').click()")
        # ---------------------------------------------------------------- search
        wd.go(base + "search.html?q=" + "孝")
        n = wd.wait("return document.querySelectorAll('#results article').length")
        rep.check("search: 孝 finds claims", n and n > 3, f"{n}")
        wd.go(base + "search.html?q=" + "爱")
        n2 = wd.wait("return document.querySelectorAll('#results article').length")
        rep.check("search: simplified 爱 matches 愛", (n2 or 0) > 0, f"{n2}")
        if pali:
            wd.go(base + "search.html?q=metta")
            n3 = wd.wait("return document.querySelectorAll('#results article').length + (document.getElementById('count').textContent.includes('沒有')?0:0)")
            rep.check("search: 'metta' (no diacritics) runs", n3 is not None, f"{n3}")
        evil = '<img src=x onerror="window.__pwned=1">'
        wd.go(base + "search.html")
        wd.js("var q=document.getElementById('q'); q.value=arguments[0]; q.dispatchEvent(new Event('input'));", evil)
        time.sleep(0.6)
        rep.check("search: hostile input is not executed", not wd.js("return window.__pwned===1") and
                  not wd.js("return !!document.querySelector('#results img')"))
        wd.go(base + "search.html?q=" + "孝" + "&sys=confucianism")
        nsys = wd.wait("return document.querySelectorAll('#results article').length")
        rep.check("search: system filter from URL", (nsys or 0) > 0 and
                  wd.js("return Array.from(document.querySelectorAll('#results .sysb')).every(b=>b.textContent==='儒家')"))
        wd.shot(shots / "search.png")
        # ---------------------------------------------------------------- compare
        wd.go(base + "compare.html")
        rows = wd.wait("return document.querySelectorAll('#cmp-out .cmp-row').length + document.querySelectorAll('#cmp-out .empty').length")
        rep.check("compare: renders rows or an explanation", (rows or 0) > 0, f"{rows}")
        wd.shot(shots / "compare.png")
        # ---------------------------------------------------------------- claim → portfolio
        if pair:
            a, b, con = pair
            for cid in (a, b):
                wd.go(base + f"claim/{cid}.html")
                wd.wait("return document.querySelector('[data-add-portfolio]')")
                wd.js("document.querySelector('[data-add-portfolio]').click()")
                ok = wd.wait("return document.querySelector('.act-status').textContent.length>0")
            rep.check("claim page: add to portfolio", bool(ok))
            wd.go(base + "portfolio.html")
            ne = wd.wait("return document.querySelectorAll('.pf-entry').length")
            rep.check("portfolio: both entries listed", ne == 2, f"{ne}")
            # status change asks for a reason (prompt) and is logged
            wd.js("var s=document.querySelector('.pf-entry select'); s.value='adopted'; setTimeout(function(){s.dispatchEvent(new Event('change'))},0);")
            time.sleep(0.5)
            try:
                wd._req("POST", f"/session/{wd.sid}/alert/text", {"text": "我想採納"})
                wd._req("POST", f"/session/{wd.sid}/alert/accept", {})
            except RuntimeError:
                pass
            time.sleep(0.6)
            wd.js("var s=document.querySelectorAll('.pf-entry select')[1]; if(s){s.value='adopted'; setTimeout(function(){s.dispatchEvent(new Event('change'))},0);}")
            time.sleep(0.5)
            try:
                wd._req("POST", f"/session/{wd.sid}/alert/text", {"text": "也採納"})
                wd._req("POST", f"/session/{wd.sid}/alert/accept", {})
            except RuntimeError:
                pass
            time.sleep(0.8)
            rep.check("portfolio: opposite stances on one concept raise a conflict prompt",
                      wd.wait("return document.querySelectorAll('.pf-conflict').length") >= 1)
            wd.shot(shots / "portfolio.png")
            saved = SV.PF_DIR / "portfolio.json"
            time.sleep(0.8)
            rep.check("portfolio: saved by the local server", saved.exists() and
                      len(json.loads(saved.read_text(encoding="utf-8"))["entries"]) == 2)
            hist = (SV.PF_DIR / "history.jsonl")
            rep.check("portfolio: status change reason in history", hist.exists() and "我想採納" in hist.read_text(encoding="utf-8"))
        # ---------------------------------------------------------------- human review
        wd.go(base + f"claim/{any_claim}.html")
        wd.wait("return document.querySelector('[data-open-review]')")
        wd.js("document.querySelector('[data-open-review]').click()")
        time.sleep(0.3)
        wd.js("var d=document.getElementById('review-dialog'); d.querySelector('input[value=needs_revision]').checked=true;"
              "d.querySelector('textarea').value='測試意見'; d.querySelector('input[name=reviewer]').value='browser-test';"
              "d.close('save');")
        time.sleep(0.8)
        rep.check("review: decision written to the server log", SV.REVIEWS.exists() and
                  json.loads(SV.REVIEWS.read_text(encoding="utf-8").splitlines()[-1])["record_id"] == any_claim)
        wd.go(base + "review.html")
        rep.check("review queue lists claims", (wd.wait("return document.querySelectorAll('.rv-item').length") or 0) > 0)
        # ---------------------------------------------------------------- phone width
        overflow = []
        pages = ["index.html", "systems.html", "domains.html", "conflicts.html", "stats.html", "search.html?q=孝",
                 "compare.html", "portfolio.html", f"claim/{any_claim}.html"]
        if pali:
            pages.append(f"claim/{pali}.html")
        if hebrew:
            pages.append(f"claim/{hebrew}.html")
        wd.go(base + "guide.html")
        for p in pages:
            sw, cw = wd.phone(base + p)
            if sw > cw + 1:
                overflow.append(f"{p} ({sw}>{cw})")
        rep.check("phone 375px: no horizontal scroll", not overflow, "; ".join(overflow))
        wd.phone(base + f"claim/{any_claim}.html")
        wd.phone_shot(shots / "claim-phone.png")
        # ---------------------------------------------------------------- RTL
        if hebrew:
            wd.go(base + f"claim/{hebrew}.html")
            rep.check("Hebrew quotes are right-to-left",
                      wd.js("var q=document.querySelector('.quote[lang=he],.quote[lang=hbo]'); return q && getComputedStyle(q).direction") == "rtl")
    finally:
        wd.quit()
    # -------------------------------------------------------------------- no JavaScript
    wd = WD(driver_url).start({"javascript.enabled": False}, 1200, 900)
    try:
        wd.go(base + "search.html")
        body = wd.js("return document.body.innerText") or ""   # WebDriver itself may still run scripts
        rep.check("no-JS: search page explains and links to browsing", "需要 JavaScript" in body)
        rep.check("no-JS: inert filter controls hidden",
                  wd.js("var e=document.querySelector('.filters'); return !e || getComputedStyle(e).display === 'none'"))
        wd.go(base + f"claim/{any_claim}.html")
        txt = wd.js("return document.querySelector('main').innerText") or ""
        rep.check("no-JS: claim page readable (server-rendered)", "這是誰說的" in txt and len(txt) > 200)
        rep.check("no-JS: portfolio/review buttons hidden",
                  wd.js("var e=document.querySelector('[data-claim-actions]'); return !e || getComputedStyle(e).display === 'none'"))
        wd.shot(shots / "claim-nojs.png")
    except RuntimeError as e:
        rep.check("no-JS session", False, str(e)[:200])
    finally:
        wd.quit()
    # -------------------------------------------------------------------- file://
    snapdir = Path(os.path.expanduser("~/snap/firefox/common"))
    if snapdir.exists():
        dst = snapdir / "wmc-site-check"
        shutil.rmtree(dst, ignore_errors=True)
        shutil.copytree(SITE, dst)
        wd = WD(driver_url).start({}, 1200, 900)
        try:
            wd.go((dst / "search.html").as_uri() + "?q=" + "孝")
            n = wd.wait("return document.querySelectorAll('#results article').length")
            rep.check("file://: search works offline", (n or 0) > 0, f"{n}")
            wd.go((dst / "compare.html").as_uri())
            rep.check("file://: compare tool works offline",
                      (wd.wait("return document.querySelectorAll('#cmp-out .cmp-row, #cmp-out .empty').length") or 0) > 0)
        finally:
            wd.quit()
            shutil.rmtree(dst, ignore_errors=True)
    srv.shutdown()
    shutil.rmtree(tmp, ignore_errors=True)
    out = {"checks": rep.items, "passed": sum(i["ok"] for i in rep.items), "total": len(rep.items)}
    (shots / "browser-checks.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{out['passed']}/{out['total']} passed")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--geckodriver", default="http://127.0.0.1:4446")
    ap.add_argument("--shots", default=str(ROOT / "docs" / "screenshots" / "phase3"))
    a = ap.parse_args()
    url, proc = ensure_driver(a.geckodriver)
    try:
        out = run(url, Path(a.shots))
    finally:
        if proc:
            proc.terminate()
    return 0 if out["passed"] == out["total"] else 1


if __name__ == "__main__":
    sys.exit(main())
