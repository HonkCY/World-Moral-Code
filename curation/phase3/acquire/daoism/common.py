"""Shared helpers for the daoism build: cache paths, hashes, Wikisource page metadata."""
from __future__ import annotations

import hashlib
import json
import re
import urllib.parse
from pathlib import Path

ROOT = Path("/run/media/honk/Data/SideProjects/world-moral-code")
CACHE = ROOT / ".cache" / "sources" / "daoism"
HERE = Path(__file__).resolve().parent
DATE = "2026-11-19"
AGENT = "agent:claude-opus-5-5"
SCRIPT = "curation/phase3/acquire/daoism/build.py"

WS_LICENSE_ZH = ("Classical text: public domain. zh.wikisource site text: CC BY-SA 4.0 (site footer: "
                 "「本站的全部文字在知识共享 署名-相同方式共享 4.0协议之条款下提供」).")
WS_LICENSE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"


def ws_name(title: str) -> str:
    return title.replace("/", "__").replace(" ", "_").replace(":", "_")


def raw_path(title: str, lang: str = "zh") -> Path:
    return CACHE / f"{lang}ws" / "raw" / f"{ws_name(title)}.wiki"


def html_path(title: str, lang: str = "zh") -> Path:
    return CACHE / f"{lang}ws" / "html" / f"{ws_name(title)}.html"


def read_raw(title: str, lang: str = "zh") -> str:
    return raw_path(title, lang).read_text(encoding="utf-8")


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def concat_hash(paths: list[Path]) -> str:
    """sha256 over the concatenation of the per-file sha256 hex digests, in the given order."""
    h = hashlib.sha256()
    for p in paths:
        h.update(sha256_file(p).encode("ascii"))
    return h.hexdigest()


def ws_url(title: str, lang: str = "zh") -> str:
    return f"https://{lang}.wikisource.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"), safe="/:()'!,")


def page_info(title: str, lang: str = "zh") -> dict:
    """Revision id, last-edit line and licence footer facts from the cached rendered page."""
    h = html_path(title, lang).read_text(encoding="utf-8")
    rev = re.search(r'"wgRevisionId":(\d+)', h)
    lastmod = re.search(r'id="footer-info-lastmod">\s*([^<]+)<', h)
    pd = bool(re.search(r"PD-old|公有领域|公有領域|public domain", h, re.I))
    ccbysa = "署名-相同方式共享 4.0" in h or "Attribution-ShareAlike" in h
    return {"title": title, "revision": int(rev.group(1)) if rev else None,
            "lastmod": lastmod.group(1).strip() if lastmod else None,
            "pd_tag": pd, "cc_by_sa_footer": ccbysa,
            "sha256_raw": sha256_file(raw_path(title, lang))}


def ws_source(sid: str, title: str, pages: list[str], edition: str, notes: list[str],
              language: str = "lzh", translator: str | None = None) -> dict:
    infos = [page_info(t) for t in pages]
    missing = [i["title"] for i in infos if not i["cc_by_sa_footer"]]
    if missing:
        raise ValueError(f"{sid}: no CC BY-SA footer in {missing}")
    return {
        "id": sid, "title": title,
        "urls": [ws_url(t) for t in pages],
        "retrieved_at": DATE,
        "version": "zh.wikisource revisions " + ", ".join(f"{i['title']}:{i['revision']}" for i in infos),
        "sha256": {"concat(sha256 of the cached ?action=raw wikitext files, in the order of urls)":
                   concat_hash([raw_path(t) for t in pages])},
        "edition": edition, "translator": translator, "language": language,
        "license": WS_LICENSE_ZH, "license_url": WS_LICENSE_URL, "redistributable": "yes",
        "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": notes + [
            "Pages read through https://zh.wikisource.org/wiki/<title>?action=raw (robots.txt disallows /w/ and "
            "/api/ for generic bots); the rendered page was fetched once for the revision id and licence footer.",
            "Last edits of the pages used: " + "; ".join(f"{i['title']}: {i['lastmod']}" for i in infos),
            "Pages carrying a PD tag: " + (", ".join(i["title"] for i in infos if i["pd_tag"]) or "none"),
        ],
        "pages": [{"title": i["title"], "revision": i["revision"], "sha256": i["sha256_raw"]} for i in infos],
    }


def fetch_log() -> dict:
    p = CACHE / "fetch-log.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


CN_DIGITS = {"〇": 0, "零": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def cn_to_int(s: str) -> int:
    """一 .. 九十九 (no 百)."""
    if s == "十":
        return 10
    if "十" in s:
        a, b = s.split("十")
        return (CN_DIGITS[a] if a else 1) * 10 + (CN_DIGITS[b] if b else 0)
    return CN_DIGITS[s]


def int_to_cn(n: int) -> str:
    d = "零一二三四五六七八九"
    if n < 10:
        return d[n]
    t, u = divmod(n, 10)
    return ("" if t == 1 else d[t]) + "十" + (d[u] if u else "")
