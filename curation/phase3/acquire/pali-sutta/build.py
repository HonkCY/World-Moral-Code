"""Phase 3 acquisition, group pali-sutta: build the corpus files from the cached downloads.

    bash curation/phase3/acquire/pali-sutta/fetch.sh      # once (idempotent)
    python3 -I curation/phase3/acquire/pali-sutta/build.py [--fresh]

--fresh deletes this group's (uncommitted) segment files first; without it, write_work() carries
existing records with the same id over unchanged, as the corpus contract requires.

Reads only .cache/sources/pali-sutta/ (bilara-data, sc-data and CBETA xml-p5 clones, licensing
pages) and writes
  data/corpus/sources/{sc-pli-ms-sutta,sc-en-sujato-sutta,sc-en-kovilo-pv,cbeta-n-yuanheng-toc}.json
  data/corpus/works/pli-<book>.json and data/corpus/segments/pli-<book>.json (via write_work)
  curation/phase3/acquire/pali-sutta/build_summary.json (counts for the report)
Deterministic: same cache -> byte-identical output.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cekb.corpus3 import SOURCES_DIR, write_source, write_work  # noqa: E402

import bilara  # noqa: E402
import cbeta  # noqa: E402
from names_zh import BOOK_ZH  # noqa: E402

GROUP = "pali-sutta"
CACHE = ROOT / ".cache" / "sources" / GROUP
BILARA = CACHE / "bilara-data"
SCDATA = CACHE / "sc-data"
CBETA = CACHE / "cbeta-xml-p5"
WEB = CACHE / "web"
RETRIEVED_AT = "2026-11-19"
ACQUIRED_BY = "agent:claude-opus-5-5"
SCRIPT = "curation/phase3/acquire/pali-sutta/build.py"
WRITTEN_BY = f"Written by the {GROUP} acquisition group (World Moral Code phase 3)."

SRC_PLI = "sc-pli-ms-sutta"
SRC_SUJATO = "sc-en-sujato-sutta"
SRC_KOVILO = "sc-en-kovilo-pv"
SRC_CBETA = "cbeta-n-yuanheng-toc"      # Chinese titles for label_zh only (no segment text)
CBETA_BOOKS = {"dn", "mn", "sn", "kp", "dhp", "snp", "vv", "pv"}

# book uid (work id = pli-<uid>), bilara sub-path, abbreviation, title_orig, title_en,
# English translator in bilara-data (None = no published English translation)
BOOKS = [
    ("dn", "dn", "DN", "Dīgha Nikāya", "Long Discourses", "sujato"),
    ("mn", "mn", "MN", "Majjhima Nikāya", "Middle-Length Discourses", "sujato"),
    ("sn", "sn", "SN", "Saṁyutta Nikāya", "Linked Discourses", "sujato"),
    ("an", "an", "AN", "Aṅguttara Nikāya", "Numbered Discourses", "sujato"),
    ("kp", "kn/kp", "Kp", "Khuddakapāṭha", "Minor Readings", "sujato"),
    ("dhp", "kn/dhp", "Dhp", "Dhammapada", "Sayings of the Dhamma", "sujato"),
    ("ud", "kn/ud", "Ud", "Udāna", "Inspired Utterances", "sujato"),
    ("iti", "kn/iti", "Iti", "Itivuttaka", "So It Was Said", "sujato"),
    ("snp", "kn/snp", "Snp", "Suttanipāta", "The Sutta Collection", "sujato"),
    ("thag", "kn/thag", "Thag", "Theragāthā", "Verses of the Senior Monks", "sujato"),
    ("thig", "kn/thig", "Thig", "Therīgāthā", "Verses of the Senior Nuns", "sujato"),
    ("vv", "kn/vv", "Vv", "Vimānavatthu", "Stories of the Mansions", None),
    ("pv", "kn/pv", "Pv", "Petavatthu", "Stories of the Departed", "kovilo"),
]
NIKAYAS = {"dn", "mn", "sn", "an"}   # the other books sit under "kn" (Khuddakanikāya)

FOUR_NIKAYA_DATE = "內容形成約前 5–前 3 世紀，口傳；前 1 世紀於斯里蘭卡寫定。"
AUTHORITY = {
    "dn": "上座部視為佛語（三藏・經藏・長部）。",
    "mn": "上座部視為佛語（三藏・經藏・中部）。",
    "sn": "上座部視為佛語（三藏・經藏・相應部）。",
    "an": "上座部視為佛語（三藏・經藏・增支部）。",
    "kp": "上座部列為經藏小部第一書，視為佛語；所收短文多為日常誦念與教學用。",
    "dhp": "上座部列為經藏小部之一，視為佛語（佛陀所說偈）。",
    "ud": "上座部列為經藏小部之一，視為佛語（佛陀有感而說的偈及其因緣）。",
    "iti": "上座部列為經藏小部之一，視為佛語（傳為侍女久壽多羅所記佛陀語）。",
    "snp": "上座部列為經藏小部之一，視為佛語。",
    "thag": "上座部列為經藏小部之一；偈頌傳為佛陀的長老比丘弟子所說。",
    "thig": "上座部列為經藏小部之一；偈頌傳為佛陀的長老比丘尼弟子所說。",
    "vv": "上座部列為經藏小部之一；內容為天人自述前世善業與天宮果報的故事。",
    "pv": "上座部列為經藏小部之一；內容為餓鬼自述前世惡業與其苦報的故事。",
}
DATE = {
    "dn": FOUR_NIKAYA_DATE, "mn": FOUR_NIKAYA_DATE, "sn": FOUR_NIKAYA_DATE, "an": FOUR_NIKAYA_DATE,
    "kp": "所收經文多見於其他經典；編成一書一般認為較晚。前 1 世紀於斯里蘭卡寫定。",
    "dhp": "偈頌多屬早期層次（約前 5–前 3 世紀），口傳；前 1 世紀於斯里蘭卡寫定。",
    "ud": "一般認為與四部同期或稍晚（約前 5–前 3 世紀），口傳；前 1 世紀於斯里蘭卡寫定。",
    "iti": "一般認為與四部同期或稍晚（約前 5–前 3 世紀），口傳；前 1 世紀於斯里蘭卡寫定。",
    "snp": "部分偈頌（如義品、彼岸道品）一般認為屬最古層；口傳，前 1 世紀於斯里蘭卡寫定。",
    "thag": "偈頌時代跨度大（約前 5–前 3 世紀），口傳；前 1 世紀於斯里蘭卡寫定。",
    "thig": "偈頌時代跨度大（約前 5–前 3 世紀），口傳；前 1 世紀於斯里蘭卡寫定。",
    "vv": "一般認為屬經藏中較晚的層次（約前 3–前 1 世紀）；前 1 世紀於斯里蘭卡寫定。",
    "pv": "一般認為屬經藏中較晚的層次（約前 3–前 1 世紀）；前 1 世紀於斯里蘭卡寫定。",
}


_FALLBACK = "'<書名> <編號>（<Pali title without -sutta>）'"
_CB = (f"titles from 元亨寺《漢譯南傳大藏經》 as digitised by CBETA (table-of-contents entries only; source "
       f"{SRC_CBETA}), copied unchanged")
LABEL_NOTE = {
    "dn": f"label_zh: '長部 <n> <title>', {_CB} from 長部經典 (N0004).",
    "mn": f"label_zh: '中部 <n> <title>', {_CB} from 中部經典 (N0005).",
    "sn": f"label_zh: '相應部・<saṁyutta> <n>（<Pali title without -sutta>）'; saṁyutta names are {_CB} "
          "from 相應部經典 (N0006, 56 saṁyuttas in order). Sutta titles are not mapped because the two "
          "numberings differ within many saṁyuttas.",
    "an": f"label_zh: {_FALLBACK}; untitled uids show the number only (增支部 numbering differs from 元亨寺).",
    "kp": f"label_zh: '小誦 <n> <title>', {_CB} from 小誦經 (N0008).",
    "dhp": f"label_zh: '法句經 <verses> <chapter>', chapter names are {_CB} from 法句經 (N0009).",
    "snp": f"label_zh: '經集 <n> <title>', {_CB} from 經集 (N0012), mapped vagga by vagga after checking the "
           "counts; snp5.18 and snp5.19 use the fallback because 元亨寺 has one entry "
           "（〔十六學童所問之結語〕） for both.",
    "vv": f"label_zh: '天宮事 <n> <title>', {_CB} from 天宮事經 (N0013), mapped vagga by vagga after checking "
          "the counts.",
    "pv": f"label_zh: '餓鬼事 <n> <title>', {_CB} from 餓鬼事經 (N0014), mapped vagga by vagga after checking "
          "the counts.",
}
for _b in ("ud", "iti", "thag", "thig"):
    LABEL_NOTE[_b] = (f"label_zh: {_FALLBACK} (元亨寺《漢譯南傳大藏經》 gives no per-text titles for this book).")


# ------------------------------------------------------------------ helpers
def git_head(repo: Path) -> tuple[str, str]:
    out = subprocess.run(["git", "-C", str(repo), "log", "-1", "--format=%H %cI"],
                         capture_output=True, text=True, check=True).stdout.split()
    return out[0], out[1]


def load_json(p: Path):
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def index_files(base: Path, suffix: str) -> dict[str, Path]:
    out = {}
    if not base.exists():
        return out
    for p in sorted(base.rglob(f"*_{suffix}.json")):
        uid = p.name[: -len(f"_{suffix}.json")]
        if uid in out:
            raise SystemExit(f"duplicate file for {uid}: {p}")
        out[uid] = p
    return out


def tree_leaves(node, path, out):
    """Pre-order leaves of a SuttaCentral tree: (uid, [ancestor node uids])."""
    if isinstance(node, str):
        out.append((node, path))
    elif isinstance(node, dict):
        for k, children in node.items():
            for c in children:
                tree_leaves(c, path + [k], out)
    else:
        raise SystemExit(f"unexpected tree node {node!r}")


def load_names(path: Path, prefix: str) -> dict[str, str]:
    """{node uid: Pali name} from a bilara name file ('<prefix>:<n>.<uid>': name)."""
    out = {}
    for k, v in load_json(path).items():
        m = re.match(rf"^{re.escape(prefix)}:\d+\.(.+)$", k)
        if not m:
            raise SystemExit(f"{path}: unexpected key {k}")
        out[m.group(1)] = v.strip()
    return out


def disp(num: str) -> str:
    return num.replace("-", "–")


def short_name(name: str) -> str:
    return name[: -len("sutta")] if name.endswith("sutta") and len(name) > len("sutta") else name


def para_label(line: bilara.Line) -> str:
    parts = line.loc.split(".")
    return ".".join(parts[:-1]) if len(parts) > 1 else line.loc


# ----------------------------------------------------------------- per book
def label_zh_for(book: str, uid: str, num: str, name: str, zh: dict) -> str:
    bz = BOOK_ZH[book]
    d = disp(num)
    title = zh["titles"].get(uid)
    if title:
        return f"{bz} {d} {title}"
    if book == "sn":
        bz = f"{bz}・{zh['samyutta'][int(num.split('.')[0])]}"
    return f"{bz} {d}（{short_name(name)}）" if name else f"{bz} {d}"


def vagga_groups(book: str) -> list[list[str]]:
    """SuttaCentral leaf uids grouped by their immediate parent node, in tree order."""
    tree = load_json(SCDATA / "structure" / "tree" / "sutta" / f"{book}-tree.json")
    leaves: list[tuple[str, list[str]]] = []
    tree_leaves(tree, [], leaves)
    groups: dict[str, list[str]] = {}
    for uid, anc in leaves:
        groups.setdefault(anc[-1], []).append(uid)
    return list(groups.values())


def chinese_titles() -> dict:
    titles, samyutta, notes = cbeta.titles(CBETA, {b: vagga_groups(b) for b in ("snp", "vv", "pv", "kp", "dhp")})
    return {"titles": titles, "samyutta": samyutta, "notes": notes}


def build_book(spec, super_names: dict[str, str], summary: dict, zh: dict) -> tuple[dict, list[dict], dict]:
    book, sub, abbr, title_orig, title_en, translator = spec
    work_id = f"pli-{book}"
    tree = load_json(SCDATA / "structure" / "tree" / "sutta" / f"{book}-tree.json")
    leaves: list[tuple[str, list[str]]] = []
    tree_leaves(tree, [], leaves)
    names = load_names(BILARA / "root/misc/site/name/sutta" / f"{book}-name_root-misc-site.json", f"{book}-name")
    roots = index_files(BILARA / "root/pli/ms/sutta" / sub, "root-pli-ms")
    trans = index_files(BILARA / f"translation/en/{translator}/sutta" / sub, f"translation-en-{translator}") if translator else {}
    htmls = index_files(BILARA / "html/pli/ms/sutta" / sub, "html")
    leaf_uids = [u for u, _ in leaves]
    if len(set(leaf_uids)) != len(leaf_uids):
        raise SystemExit(f"{book}: duplicate leaves in tree")
    if set(leaf_uids) != set(roots):
        raise SystemExit(f"{book}: tree leaves != root files: {sorted(set(leaf_uids) ^ set(roots))[:10]}")
    if set(trans) - set(roots) or set(htmls) != set(roots):
        raise SystemExit(f"{book}: translation/html files do not match root files")

    if book in NIKAYAS:
        base_ctx = [super_names[book]]
    else:
        base_ctx = [super_names["kn"], super_names[book]]
    src_en = {"sujato": SRC_SUJATO, "kovilo": SRC_KOVILO}.get(translator or "")
    stats = bilara.CleanStats()
    counts = {"uids": 0, "segments": 0, "split_uids": 0, "parts": 0, "bilara_ids": 0, "root_empty": 0,
              "en_empty_or_missing": 0, "dropped_both_empty": 0, "uids_with_en": 0, "uids_pli_only": 0,
              "max_part_en": 0, "max_part_pli": 0, "parts_over_5000": [], "parts_under_2000": [],
              "label_zh_titled": 0, "untitled_uids": [], "cuts": {}}
    segments: list[dict] = []
    for uid, ancestors in leaves:
        files = bilara.TextFiles(uid=uid, root=roots[uid], translation=trans.get(uid), html=htmls[uid])
        lines, c = bilara.load_text(files, stats)
        for k in ("bilara_ids", "root_empty", "en_empty_or_missing", "dropped_both_empty"):
            counts[k] += c[k]
        counts["uids"] += 1
        has_en = any(ln.en for ln in lines)
        counts["uids_with_en" if has_en else "uids_pli_only"] += 1
        name = names.get(uid, "")
        if not name:
            counts["untitled_uids"].append(uid)
        num = uid[len(book):]
        label = f"{abbr} {disp(num)}" + (f" {name}" if name else "")
        lzh = label_zh_for(book, uid, num, name, zh)
        if uid in zh["titles"]:
            counts["label_zh_titled"] += 1
        ctx = base_ctx + [names[a] for a in ancestors[1:] if names.get(a)]
        if translator and uid in trans:
            url = f"https://suttacentral.net/{uid}/en/{translator}"
        else:
            url = f"https://suttacentral.net/{uid}/pli/ms"
        plan = bilara.plan_parts(lines)
        if (plan[0][0] != 0 or plan[-1][1] != len(lines)
                or any(plan[i][1] != plan[i + 1][0] for i in range(len(plan) - 1))):
            raise SystemExit(f"{uid}: parts do not cover the text exactly once")
        if len(plan) > 1:
            counts["split_uids"] += 1
            for kind in bilara.cut_kinds(lines, plan):
                counts["cuts"][kind] = counts["cuts"].get(kind, 0) + 1
        for k, (a, b) in enumerate(plan, 1):
            part = lines[a:b]
            seg_lines = []
            for ln in part:
                d = {"ref": ln.ref}
                if ln.o:
                    d["o"] = ln.o
                if ln.en:
                    d["en"] = ln.en
                seg_lines.append(d)
            meta = {}
            if any(ln.o for ln in part):
                meta["o"] = {"role": "original", "lang": "pli", "source_id": SRC_PLI}
            if any(ln.en for ln in part):
                meta["en"] = {"role": "translation", "lang": "en", "source_id": src_en}
            en_len, pli_len = bilara.text_len(part, "en"), bilara.text_len(part, "o")
            counts["max_part_en"] = max(counts["max_part_en"], en_len)
            counts["max_part_pli"] = max(counts["max_part_pli"], pli_len)
            if len(plan) == 1:
                seg = {"id": f"pli.{uid}", "work": work_id, "label": label, "label_zh": lzh,
                       "tradition": "buddhism", "system": "theravada",
                       "locators": {"conventional": f"{abbr} {disp(num)}", "suttacentral": uid, "url": url},
                       "context": ctx}
            else:
                counts["parts"] += 1
                if max(en_len, pli_len) > bilara.MAX_CHARS:
                    counts["parts_over_5000"].append([f"pli.{uid}.p{k:02d}", en_len, pli_len])
                if max(en_len, pli_len) < bilara.MIN_CHARS:
                    counts["parts_under_2000"].append([f"pli.{uid}.p{k:02d}", en_len, pli_len])
                first, last = part[0], part[-1]
                body = [ln for ln in part if not ln.is_title] or part
                f0 = body[0]
                pn = lambda pre: disp(pre[len(book):])  # noqa: E731
                if first.prefix == last.prefix:
                    sc_loc = f"{first.ref}–{last.loc}"
                else:
                    sc_loc = f"{first.ref}–{last.ref}"
                if f0.prefix == last.prefix:
                    a_l, b_l = para_label(f0), para_label(last)
                    conv = f"{abbr} {pn(f0.prefix)}:{a_l}" + (f"–{b_l}" if b_l != a_l else "")
                elif "." not in f0.loc and "." not in last.loc:
                    conv = f"{abbr} {pn(f0.prefix)}–{pn(last.prefix)}"
                else:
                    conv = f"{abbr} {pn(f0.prefix)}:{para_label(f0)}–{pn(last.prefix)}:{para_label(last)}"
                # heading path at the start of the part: text name + the latest heading of each
                # level (h2–h6) seen up to and including the part's first line
                heads: dict[int, str] = {}
                for ln in lines[:a + 1]:
                    lvl = ln.heading_level
                    if ln.is_title or lvl < 2:
                        continue
                    heads = {k2: v for k2, v in heads.items() if k2 < lvl}
                    heads[lvl] = ln.o or ln.en
                part_ctx = list(ctx)
                if name and (not part_ctx or part_ctx[-1] != name):
                    part_ctx.append(name)
                part_ctx += [heads[k2] for k2 in sorted(heads) if heads[k2]]
                sep = "" if lzh.endswith("）") else " "
                seg = {"id": f"pli.{uid}.p{k:02d}", "work": work_id, "label": f"{label} §{k}",
                       "label_zh": f"{lzh}{sep}第 {k} 節", "tradition": "buddhism", "system": "theravada",
                       "locators": {"conventional": conv, "suttacentral": sc_loc, "url": url},
                       "group": f"pli.{uid}", "context": part_ctx}
            seg["line_meta"] = meta
            seg["lines"] = seg_lines
            segments.append(seg)
    counts["segments"] = len(segments)
    counts["clean"] = stats.as_dict()
    summary[work_id] = counts
    return {"book": book, "work_id": work_id, "title_orig": title_orig, "title_en": title_en,
            "translator": translator, "n_uids": len(leaves), "first": leaf_uids[0], "last": leaf_uids[-1]}, segments, counts


# ------------------------------------------------------------------ sources
def publication_records() -> dict[tuple[str, str], dict]:
    out = {}
    for rec in load_json(BILARA / "_publication-v2.json"):
        if rec.get("translation_lang_iso") == "en" and rec.get("root_lang_iso") == "pli":
            out[(rec.get("creator_uid"), rec.get("text_uid"))] = rec
    return out


def check_owner(sid: str) -> None:
    p = SOURCES_DIR / f"{sid}.json"
    if p.exists() and WRITTEN_BY not in load_json(p).get("notes", []):
        raise SystemExit(f"{p} exists and was not written by this group; refusing to overwrite")


def build_sources(bil_sha: str, bil_date: str, sc_sha: str, sc_date: str, pubs) -> None:
    lic = load_json(WEB / "licensing_en.json")
    lic_pd = lic["licensing:24"]
    lic_ai = lic["licensing:27"]
    lic_cc0 = lic["licensing:6"]
    edition_name = load_json(BILARA / "_author.json")["ms"]["name"]
    version = f"bilara-data published@{bil_sha} ({bil_date[:10]})"
    hashes = {}
    for book, sub, *_ in BOOKS:
        files = sorted((BILARA / "root/pli/ms/sutta" / sub).rglob("*_root-pli-ms.json"))
        hashes[f"root/pli/ms/sutta/{sub} ({len(files)} files)"] = bilara.hash_files(files, BILARA)
    name_files = sorted((BILARA / "root/misc/site/name/sutta").glob("*-name_root-misc-site.json"))
    name_files = [p for p in name_files if p.name.split("-name_")[0] in {b[0] for b in BOOKS}]
    name_files.append(BILARA / "root/misc/site/name/super-name_root-misc-site.json")
    hashes[f"root/misc/site/name: {len(name_files)} name files (division and title names)"] = \
        bilara.hash_files(name_files, BILARA)
    tree_files = [SCDATA / "structure/tree/sutta" / f"{b[0]}-tree.json" for b in BOOKS]
    hashes[f"sc-data@{sc_sha[:12]}: structure/tree/sutta ({len(tree_files)} tree files)"] = \
        bilara.hash_files(tree_files, SCDATA)
    check_owner(SRC_PLI)
    write_source({
        "id": SRC_PLI,
        "title": "Pali root text of the Sutta Piṭaka (DN, MN, SN, AN; Kp, Dhp, Ud, Iti, Snp, Thag, Thig, Vv, Pv), "
                 "Mahāsaṅgīti edition as segmented and published by SuttaCentral (bilara-data)",
        "urls": ["https://github.com/suttacentral/bilara-data/tree/published/root/pli/ms/sutta",
                 "https://github.com/suttacentral/sc-data/tree/main/structure/tree/sutta",
                 "https://suttacentral.net/licensing"],
        "retrieved_at": RETRIEVED_AT,
        "version": version,
        "sha256": hashes,
        "edition": f"{edition_name} (bilara-data edition code 'ms'), SuttaCentral Bilara segmentation",
        "translator": None,
        "language": "pli",
        "license": "Public domain (original Pali text; SuttaCentral licensing page §3 'Public domain material'). "
                   "SuttaCentral's own material (segmentation, markup, names, tree) is dedicated CC0 1.0 (§1).",
        "license_url": "https://suttacentral.net/licensing",
        "redistributable": "yes",
        "attribution": "SuttaCentral (bilara-data, sc-data); Mahāsaṅgīti Tipiṭaka edition",
        "notes": [
            WRITTEN_BY,
            f"Licence statement (suttacentral.net/licensing, §3, retrieved {RETRIEVED_AT}): {re.sub('<[^>]+>', '', lic_pd)}",
            f"Licence statement (§1): {re.sub('<[^>]+>', '', lic_cc0)}",
            "SuttaCentral licensing page, section 'AI' (a request, not a licence condition; the coordinator "
            f"must decide how this project honours it): {lic_ai}",
            f"Text uids and order: SuttaCentral navigation tree, sc-data main@{sc_sha} ({sc_date[:10]}), "
            "structure/tree/sutta/<book>-tree.json; context headings use the Pali names in bilara-data "
            "root/misc/site/name (navigation names; in a few places, e.g. AN 1 vaggas, they differ from the "
            "edition's own :0.x heading lines, which are kept verbatim in the segments).",
            "sha256 values: for each listed directory/file set, sha256 over the files sorted by path, each "
            "contributing '<relative path>\\0<bytes>\\0'.",
            "Downloaded with a shallow, blob-filtered, sparse git clone (fetch.sh in the build-script folder).",
        ],
    })
    # ---- Sujato
    files = []
    pub_notes = []
    for book, sub, abbr, _t, _e, tr in BOOKS:
        if tr != "sujato":
            continue
        fs = sorted((BILARA / "translation/en/sujato/sutta" / sub).rglob("*_translation-en-sujato.json"))
        files.append((sub, fs))
        rec = pubs[("sujato", book)]
        pub_notes.append(f"{abbr}: {rec['publication_number']} “{rec['translation_title']}” "
                         f"(first published {rec['first_published']}; status: {rec.get('publication_status') or 'n/a'}; "
                         f"licence {rec['license_abbreviation']})")
    statements = {pubs[("sujato", b[0])]["license_statement"].strip() for b in BOOKS if b[5] == "sujato"}
    if len(statements) != 1:
        raise SystemExit("Sujato licence statements differ between books")
    check_owner(SRC_SUJATO)
    write_source({
        "id": SRC_SUJATO,
        "title": "Bhikkhu Sujato, English translations of the Sutta Piṭaka (DN, MN, SN, AN; Kp, Dhp, Ud, Iti, Snp, "
                 "Thag, Thig) — SuttaCentral bilara-data",
        "urls": ["https://github.com/suttacentral/bilara-data/tree/published/translation/en/sujato/sutta",
                 "https://github.com/suttacentral/bilara-data/blob/published/_publication-v2.json",
                 "https://github.com/suttacentral/bilara-data/blob/published/LICENSE.md"],
        "retrieved_at": RETRIEVED_AT,
        "version": version,
        "sha256": {f"translation/en/sujato/sutta/{sub} ({len(fs)} files)": bilara.hash_files(fs, BILARA)
                   for sub, fs in files},
        "edition": "SuttaCentral Bilara edition (segment-aligned with the Mahāsaṅgīti Pali root)",
        "translator": "Bhikkhu Sujato",
        "language": "en",
        "license": "CC0 1.0 (public domain dedication)",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "redistributable": "yes",
        "attribution": "Bhikkhu Sujato / SuttaCentral",
        "notes": [
            WRITTEN_BY,
            "Licence recorded in bilara-data _publication-v2.json (license_type 'Creative Commons Zero') and "
            "LICENSE.md ('All translations created in Bilara and supported by SuttaCentral are dedicated to the "
            "Public Domain by means of the Creative Commons Public Domain (CC0) license').",
            "Translator's licence statement, verbatim (the AI sentence is a request, not a licence condition; "
            f"the coordinator must decide how this project honours it): {statements.pop()}",
            *pub_notes,
            "sha256 values: per book directory, sha256 over the files sorted by path, each contributing "
            "'<relative path>\\0<bytes>\\0'.",
        ],
    })
    # ---- Kovilo (Petavatthu, only pv1 published so far)
    rec = pubs[("kovilo", "pv")]
    fs = sorted((BILARA / "translation/en/kovilo/sutta/kn/pv").rglob("*_translation-en-kovilo.json"))
    check_owner(SRC_KOVILO)
    write_source({
        "id": SRC_KOVILO,
        "title": f"Kovilo Bhikkhu, “{rec['translation_title']}: {rec['translation_subtitle']}” "
                 "(English translation of the Petavatthu, in progress) — SuttaCentral bilara-data",
        "urls": ["https://github.com/suttacentral/bilara-data/tree/published/translation/en/kovilo/sutta/kn/pv",
                 "https://github.com/suttacentral/bilara-data/blob/published/_publication-v2.json"],
        "retrieved_at": RETRIEVED_AT,
        "version": version,
        "sha256": {f"translation/en/kovilo/sutta/kn/pv ({len(fs)} files: "
                   + ", ".join(p.name.split('_')[0] for p in fs) + ")": bilara.hash_files(fs, BILARA)},
        "edition": "SuttaCentral Bilara edition (segment-aligned with the Mahāsaṅgīti Pali root)",
        "translator": "Kovilo Bhikkhu",
        "language": "en",
        "license": "CC0 1.0 (public domain dedication)",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "redistributable": "yes",
        "attribution": "Kovilo Bhikkhu / SuttaCentral",
        "notes": [
            WRITTEN_BY,
            f"{rec['publication_number']}: first published {rec['first_published']}; publication status "
            f"'{rec.get('publication_status')}'. Only {len(fs)} poem(s) published at this commit.",
            "Translator's licence statement, verbatim (the AI sentence is a request, not a licence condition): "
            + rec["license_statement"].strip(),
        ],
    })


def cbeta_statement() -> str:
    """CBETA's usage statement, verbatim from the cached copyright page (tags and spacing removed)."""
    s = (WEB / "cbeta-copyright.html").read_text(encoding="utf-8")
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style).*?</\1>", " ", s, flags=re.S)))
    a = t.index("CBETA 電子佛典資料庫使用說明")
    b = t.index("本會一概不負任何責任。", a) + len("本會一概不負任何責任。")
    c = t.index("本資料庫未特別說明處")
    d = t.index("授權，受相關著作權法保護。", c) + len("授權，受相關著作權法保護。")
    return t[a:b].strip() + " " + t[c:d].replace("「 ", "「").replace(" 」", "」").strip()


def build_cbeta_source(zh: dict) -> None:
    sha, date = git_head(CBETA)
    used = cbeta.all_files(CBETA)
    check_owner(SRC_CBETA)
    write_source({
        "id": SRC_CBETA,
        "title": "CBETA 電子佛典集成：元亨寺《漢譯南傳大藏經》目次標題（只用於中文標籤 label_zh，不用於段落文字）",
        "urls": ["https://github.com/cbeta-org/xml-p5/tree/master/N", "https://www.cbeta.org/copyright.php"],
        "retrieved_at": RETRIEVED_AT,
        "version": f"cbeta-org/xml-p5 master@{sha} ({date[:10]})",
        "sha256": {f"N: {len(used)} files of works N0004, N0005, N0006, N0008, N0009, N0012, N0013, N0014":
                   bilara.hash_files(used, CBETA)},
        "edition": "元亨寺《漢譯南傳大藏經》, CBETA XML P5 edition",
        "translator": None,
        "language": "zh-Hant",
        "license": "CBETA database: Creative Commons BY-NC-SA 3.0 TW, use limited to non-commercial purposes; "
                   "《漢譯南傳大藏經》 © 元亨寺, digitised by CBETA with the copyright holder's permission.",
        "license_url": "https://www.cbeta.org/copyright.php",
        "redistributable": "non_commercial",
        "attribution": "CBETA 電子佛典集成；元亨寺《漢譯南傳大藏經》",
        "notes": [
            WRITTEN_BY,
            "Only <cb:mulu> table-of-contents titles were read (no translation text): DN and MN sutta titles, SN "
            "saṁyutta names, Kp titles, Dhp chapter names, Snp/Vv/Pv titles. They are copied unchanged into "
            "label_zh (gaiji elements replaced by the character they contain). Mapping onto SuttaCentral uids "
            "is checked by counts per book and per vagga (cbeta.py).",
            f"Titles mapped: {len(zh['titles'])} texts and {len(zh['samyutta'])} saṁyutta names. "
            + " ".join(zh["notes"]),
            f"CBETA usage statement (retrieved {RETRIEVED_AT}), verbatim: {cbeta_statement()}",
            "sha256: over the listed XML files sorted by path, each contributing '<relative path>\\0<bytes>\\0'.",
        ],
    })


# --------------------------------------------------------------------- works
def work_meta(info: dict, counts: dict, bil_sha: str, sc_sha: str) -> dict:
    book = info["book"]
    tr = info["translator"]
    n = info["n_uids"]
    first, last = info["first"], info["last"]
    scope = (f"SuttaCentral 導覽樹（sc-data）所列全部 {n} 個文本 uid（{first} … {last}），"
             f"巴利原文全收")
    if tr == "sujato":
        scope += "；Bhikkhu Sujato 英譯逐行對齊、全收。"
        excluded = None
        langs = ["pli", "en"]
        sources = [SRC_PLI, SRC_SUJATO]
        tnote = ("英譯為 Bhikkhu Sujato（SuttaCentral，CC0），與巴利原文逐段對齊；中文由整理者依巴利文與英譯轉述。"
                 "譯者附帶請求勿將譯文用於 AI 訓練或 AI 衍生技術（非授權條件），見來源紀錄。")
    elif tr == "kovilo":
        scope += f"；英譯僅 {counts['uids_with_en']} 篇（Kovilo Bhikkhu，進行中）。"
        excluded = (f"巴利原文完整；英譯只有 {counts['uids_with_en']} 篇（pv1），其餘 "
                    f"{counts['uids_pli_only']} 篇在 bilara-data 已發布分支中尚無英譯，只收巴利原文。")
        langs = ["pli", "en"]
        sources = [SRC_PLI, SRC_KOVILO]
        tnote = ("英譯僅 Pv 1（Kovilo Bhikkhu，CC0，翻譯進行中）；其餘只有巴利原文。中文由整理者依巴利文轉述。")
    else:
        scope += "；SuttaCentral 尚無已發布英譯，只收巴利原文。"
        excluded = "bilara-data 已發布分支沒有任何《天宮事》英譯（其他網站的英譯有版權限制，未使用），因此只有巴利原文。"
        langs = ["pli"]
        sources = [SRC_PLI]
        tnote = "無英譯；中文由整理者依巴利文轉述。"
    if book in CBETA_BOOKS:
        sources = sources + [SRC_CBETA]
    measure = "英譯或巴利原文" if tr else "巴利原文"
    unit = ("以 SuttaCentral 的文本 uid 為單位（一經，或 SuttaCentral 合為一文的一組經／一品，如 an1.1-10、dhp1-20），"
            "每個 bilara 分段編號一行，巴利原文與英譯逐行對齊並保留標題行。"
            f"{measure}超過約 5,000 字元者，在段落之間（bilara 編號的段落層級）切成數節（.p01、.p02…，"
            "每節約 2,000–5,000 字元），優先在原書標題或經內小標題之前切分。")
    c = counts["clean"]
    notes = [
        f"Pali text: Mahāsaṅgīti Tipiṭaka Buddhavasse 2500 edition as published by SuttaCentral "
        f"(bilara-data, branch published, commit {bil_sha}).",
        f"Text uids, their order and the context headings follow SuttaCentral's navigation tree "
        f"(sc-data commit {sc_sha}, structure/tree/sutta/{book}-tree.json) and the Pali names in bilara-data "
        "root/misc/site/name; completeness = every leaf uid of that tree.",
        "One line per bilara segment id, in root-file order; keys o (Pali) and en (English). A line has only "
        "the keys whose cleaned value is non-empty.",
        "Cleaning (no letter or punctuation changed): leading/trailing whitespace trimmed and internal "
        f"whitespace runs collapsed to one space ({c['ws_changed']} values changed); in the English, inline "
        f"markup removed: {c['verse_joins']} <j> verse-line join markers replaced by a space, "
        f"{c['tags_removed']} <b>/<em>/<i>/<a> tags dropped with their text kept. "
        f"Values not in Unicode NFC: {c['not_nfc']} (left unchanged).",
        f"Bilara ids: {counts['bilara_ids']}; empty Pali values: {counts['root_empty']} (English kept); "
        f"ids with no English: {counts['en_empty_or_missing']}; ids dropped because both are empty: "
        f"{counts['dropped_both_empty']}.",
    ]
    if tr:
        notes.append(
            "Alignment is as published: the translator leaves some Pali segments without English — closing "
            "colophons and section markers (…niṭṭhitaṁ, Paṭhamaṁ.), uddāna summary verses, Dhammapada story "
            "titles, '…pe…' abbreviations — and sometimes renders several Pali segments in one English segment "
            "or abridges a narrative repetition (e.g. DN 1:1.4.4–1.4.8 are summarised in the English of "
            "1.4.3). Claims should therefore check the Pali of neighbouring lines, not only the English.")
    notes += [
        f"Split: {counts['split_uids']} of {counts['uids']} uids exceeded ~5,000 characters "
        f"({'English or Pali' if tr else 'Pali'}) and were cut into {counts['parts']} parts "
        f"({counts['cuts'].get('heading', 0)} cuts right before a heading or inner sutta, "
        f"{counts['cuts'].get('para', 0)} between bilara paragraphs, {counts['cuts'].get('html', 0)} between "
        "html paragraphs inside a bilara paragraph that was itself too long); dynamic programme in "
        "bilara.plan_parts.",
        LABEL_NOTE[book],
    ]
    if counts["untitled_uids"]:
        notes.append(f"{len(counts['untitled_uids'])} uids have no title in SuttaCentral's name file "
                     f"(labels show the number only): {', '.join(counts['untitled_uids'])}.")
    if tr == "sujato":
        notes.append("English: Bhikkhu Sujato (bilara-data translation/en/sujato), CC0. His licence statement "
                     "asks that the translation not be used in AI training datasets or AI-derived technologies, "
                     "and SuttaCentral's licensing page asks that its content not be used to create datasets for "
                     "generative AI; both are requests, not licence conditions (see the source records).")
    return {
        "id": info["work_id"], "title_zh": BOOK_ZH[book], "title_orig": info["title_orig"],
        "title_en": info["title_en"], "collection": "pali-tipitaka", "tradition": "buddhism",
        "system": "theravada", "layer": "primary_text", "genre": "scripture",
        "authority_zh": AUTHORITY[book], "date_zh": DATE[book], "languages": langs, "sources": sources,
        "unitization_zh": unit,
        "coverage": {"complete": True, "scope_zh": scope, "excluded_zh": excluded},
        "translation_note_zh": tnote, "notes": notes,
        "acquired_by": ACQUIRED_BY, "acquired_at": RETRIEVED_AT, "script": SCRIPT,
    }


def remove_uncommitted_segments() -> None:
    """--fresh: delete this group's segment files so write_work() does not carry over records
    from an earlier run.  Refuses for files git already tracks (committed segments are immutable)."""
    from cekb.corpus3 import SEGMENTS
    for spec in BOOKS:
        p = SEGMENTS / f"pli-{spec[0]}.json"
        if not p.exists():
            continue
        tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--error-unmatch", str(p)],
                                 capture_output=True).returncode == 0
        if tracked:
            raise SystemExit(f"{p} is tracked by git; refusing to delete committed segments")
        p.unlink()


def main(argv: list[str]) -> int:
    for p in (BILARA, SCDATA, CBETA, WEB / "licensing_en.json", WEB / "cbeta-copyright.html"):
        if not p.exists():
            raise SystemExit(f"missing cache {p}; run fetch.sh first")
    if "--fresh" in argv:
        remove_uncommitted_segments()
    bil_sha, bil_date = git_head(BILARA)
    sc_sha, sc_date = git_head(SCDATA)
    super_names = load_names(BILARA / "root/misc/site/name/super-name_root-misc-site.json", "super-name")
    pubs = publication_records()
    zh = chinese_titles()
    summary: dict = {"bilara_data_commit": bil_sha, "sc_data_commit": sc_sha,
                     "cbeta_xml_p5_commit": git_head(CBETA)[0]}
    built = []
    for spec in BOOKS:
        info, segs, counts = build_book(spec, super_names, summary, zh)
        built.append((info, segs, counts))
    build_sources(bil_sha, bil_date, sc_sha, sc_date, pubs)
    build_cbeta_source(zh)
    for info, segs, counts in built:
        write_work(work_meta(info, counts, bil_sha, sc_sha), segs)
        print(f"{info['work_id']:<9} uids={counts['uids']:5} segments={counts['segments']:5} "
              f"split={counts['split_uids']:4} parts={counts['parts']:5} max_en={counts['max_part_en']:5} "
              f"max_pli={counts['max_part_pli']:5} >5000={len(counts['parts_over_5000'])} "
              f"<2000={len(counts['parts_under_2000'])}")
    with open(HERE / "build_summary.json", "w", encoding="utf-8") as fh:
        json.dump(summary, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
