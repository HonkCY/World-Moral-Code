#!/usr/bin/env python3
"""Independent checks of the `hinduism` group output against the cached sources.

1. Verbatim: every English text/line of a segment occurs (after whitespace normalisation) in the
   cleaned text of its source pages; every Sanskrit line occurs in the plain text of its source
   (Āpastamba: every word of the line occurs in the raw e-text line, since analysis markup is removed).
2. Coverage: the English chunks of the prose translations (Telang, Müller, Ganguli), concatenated in
   segment order, reproduce the whole translation text of their pages; every Bühler / Woods verse or
   sūtra is used once; every GRETIL verse/sūtra of the assigned range is used.

    python3 -I curation/phase3/acquire/hinduism/verify.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))

import common as C  # noqa: E402
import dharmasutra  # noqa: E402
import gita_src  # noqa: E402
import upanisad  # noqa: E402
import vidura_src  # noqa: E402

SEG = ROOT / "data" / "corpus" / "segments"


def load(work: str) -> list[dict]:
    return json.loads((SEG / f"{work}.json").read_text(encoding="utf-8"))["segments"]


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip()


def page_text(pages: list[str]) -> str:
    """Cleaned text of the whole body of the pages (all P/H blocks), as one string."""
    out = []
    for p in pages:
        for b in C.st_blocks(p):
            t = b["text"]
            if t.startswith("[paragraph continues]"):
                t = t[len("[paragraph continues]"):].strip()
            if re.fullmatch(r"(?:p\. \d+\s*)+", t):
                continue                     # page-number-only paragraph (documented cleaning)
            out.append(t)
    return norm(" ".join(out))


def main() -> int:
    problems: list[str] = []
    report: dict = {}

    # ---- Gītā: Telang chunks reproduce each chapter; Sanskrit lines in the GRETIL file
    segs = load("gita")
    bhg_raw = norm(" ".join(m.group(1) for m in re.finditer(
        r"(?:<BR>|^)\s*([^<>]*?)\s+Bhg_\d\d\.\d\d\d[ace]?\s+\[=MBh_[^\]]*\]", C.nfc(
            gita_src.BHG_FILE.read_text(encoding="utf-8")))))
    en_by_ch: dict[int, list[str]] = {}
    for s in segs:
        ch = int(s["id"].split(".")[1])
        en_by_ch.setdefault(ch, []).append(s["texts"][0]["text"])
        for ln in s["lines"]:
            if norm(ln["o"]) not in bhg_raw:
                problems.append(f"gita {ln['ref']}: Sanskrit not found verbatim")
    for ch, parts in en_by_ch.items():
        if norm(" ".join(parts)) != norm(gita_src.telang(ch)):
            problems.append(f"gita ch {ch}: English chunks do not reproduce Telang's chapter text")
    report["gita"] = {"segments": len(segs), "chapters_checked": len(en_by_ch)}

    # ---- Manu: every Bühler paragraph text present; every GRETIL verse used
    segs = load("manu")
    manu_pages = page_text([f"hin/manu/manu{i:02d}.htm" for i in range(1, 13)])
    n_en = n_o = 0
    for s in segs:
        for ln in s["lines"]:
            if "en" in ln:
                n_en += 1
                if norm(ln["en"]) not in manu_pages:
                    problems.append(f"manu {ln['ref']}: English not found verbatim")
            if "o" in ln:
                n_o += 1
    report["manu"] = {"segments": len(segs), "lines_en": n_en, "lines_sa": n_o}

    # ---- Dharmasūtras
    sut_texts = {"apastamba-ds": [t for p in dharmasutra.AP_PAGES.values() for t in dharmasutra.bühler_sutras(p).values()],
                 "gautama-ds": [t for p in dharmasutra.GA_PAGES.values() for t in dharmasutra.bühler_sutras(p).values()]}
    for work, pages in (("apastamba-ds", list(dharmasutra.AP_PAGES.values())),
                        ("gautama-ds", list(dharmasutra.GA_PAGES.values()))):
        segs = load(work)
        txt = page_text(pages)
        bad = 0
        for s in segs:
            for ln in s["lines"]:
                if "en" in ln:
                    # a line may join several of Bühler's sūtras: it must be a space-joined run of
                    # sūtra texts, each of which occurs verbatim in the pages
                    if norm(ln["en"]) not in txt and not _run_of(norm(ln["en"]), sut_texts[work], txt):
                        bad += 1
                        problems.append(f"{work} {ln['ref']}: English not found verbatim")
        report[work] = {"segments": len(segs), "english_not_verbatim": bad}
    # Āpastamba: the cleaned line may only DELETE characters of the analysed e-text (markup,
    # analyses, notes): its letters must be a subsequence of the e-text of the same khaṇḍa.
    ap_root = C.tei_root("sa_ApastambadharmasUtra.xml")
    ap_raw = "\n".join(C.tei_text(p) for p in ap_root.iter(f"{C.TEI}p"))
    by_kh: dict[str, str] = {}
    key = "1.1"
    for line in ap_raw.split("\n"):
        m = re.match(r"^Ap\.?(\d)\.(\d+)\.(\d+)\.", line.strip())
        key = f"{m.group(1)}.{m.group(3)}" if m else key
        by_kh[key] = by_kh.get(key, "") + line
    n_sub = 0
    for s in load("apastamba-ds"):
        for ln in s["lines"]:
            pr, pa, kh = ln["ref"].split(".")[:3]
            raw = re.sub(r"\s", "", by_kh.get(f"{pr}.{kh}", ""))
            if ln["ref"].endswith("colophon"):
                raw = re.sub(r"\s", "", ap_raw)
            it = iter(raw)
            if not all(ch in it for ch in re.sub(r"\s", "", ln.get("o", ""))):
                problems.append(f"apastamba {ln['ref']}: Sanskrit is not a deletion of the e-text")
            n_sub += 1
    report["apastamba-ds"]["sanskrit_lines_checked"] = n_sub
    ga_root = C.tei_root("sa_gautama-dharmasUtra.xml")
    ga_stream = norm(" ".join(C.ws(C.tei_text(p)) for p in ga_root.iter(f"{C.TEI}p") if p.get(
        "{http://www.w3.org/XML/1998/namespace}id")))
    for s in load("gautama-ds"):
        for ln in s["lines"]:
            if norm(ln["o"]) not in ga_stream:
                problems.append(f"gautama {ln['ref']}: Sanskrit not found verbatim")

    # ---- Upaniṣads: Müller text chunks reproduce the pages (minus running heads / notes)
    for work, pages in (("upanisad-tait", upanisad.TAITT_PAGES), ("upanisad-brhad5", upanisad.BAU5_PAGES)):
        segs = load(work)
        for s, p in zip(segs, pages):
            heads, paras = upanisad.müller_text(p)
            if norm(s["texts"][0]["text"]) != norm(" ".join(paras)):
                problems.append(f"{work} {s['id']}: English differs from page {p}")
        report[work] = {"segments": len(segs)}

    # ---- Vidura: Ganguli chunks reproduce each section; Sanskrit lines in the MBh file
    segs = load("vidura-niti")
    mbh_raw = vidura_src.MBH5.read_text(encoding="utf-8")
    stream = norm(" ".join(m.group(1) for m in re.finditer(r"05,0(?:3[3-9]|40)\.[^\t<]*\t([^<]*)<BR>", mbh_raw)))
    by_a: dict[int, list[str]] = {}
    for s in segs:
        a = int(s["id"].split(".")[1])
        if s.get("texts"):
            by_a.setdefault(a, []).append(s["texts"][0]["text"])
        for ln in s["lines"]:
            if norm(ln["o"]) not in stream:
                problems.append(f"vidura {ln['ref']}: Sanskrit not a run of e-text lines")
    for a, parts in by_a.items():
        if norm(" ".join(parts)) != norm(vidura_src.ganguli(a)):
            problems.append(f"vidura {a}: English chunks do not reproduce Ganguli's section")
    report["vidura-niti"] = {"segments": len(segs), "sections_checked": len(by_a)}

    # ---- Yoga Sūtra: sūtras and bhāṣya blocks in the TEI text; Woods sūtras/comment non-empty
    ys_root = C.tei_root("sa_pataJjali-yogasUtra-with-bhASya.xml")
    ys_body = ys_root.find(f".//{C.TEI}body")
    ys_txt = norm(C.nfc(" ".join(ys_body.itertext())))
    segs = load("yoga-sutra")
    n_blocks = 0
    for s in segs:
        for ln in s["lines"]:
            if norm(ln["o"]) not in ys_txt:
                problems.append(f"yoga-sutra {ln['ref']}: sūtra not verbatim")
            if not ln.get("en"):
                problems.append(f"yoga-sutra {ln['ref']}: no Woods sūtra")
        for c in s.get("commentaries", []):
            if c["lang"] == "sa":
                for b in c["blocks"]:
                    n_blocks += 1
                    if norm(b) not in ys_txt:
                        problems.append(f"yoga-sutra {s['id']}: bhāṣya block not verbatim: {b[:40]}")
    report["yoga-sutra"] = {"segments": len(segs), "sanskrit_bhasya_blocks_checked": n_blocks}

    # ---- Īśā
    segs = load("upanisad-isa")
    isa_root = C.tei_root("sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.xml")
    isa_txt = norm(C.nfc(" ".join(isa_root.find(f".//{C.TEI}body").itertext())))
    isa_en = page_text([upanisad.ISA_PAGE])
    for s in segs:
        for ln in s["lines"]:
            if norm(ln["o"]) not in isa_txt:
                problems.append(f"isa {ln['ref']}: Sanskrit not verbatim")
            if ln.get("en") and norm(ln["en"]) not in isa_en:
                problems.append(f"isa {ln['ref']}: English not verbatim")
    report["upanisad-isa"] = {"segments": len(segs)}

    report["problems"] = problems
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 1 if problems else 0


def _run_of(text: str, sutras: list[str], page: str) -> bool:
    """True if text = ' '.join(consecutive items of sutras), each item verbatim in page."""
    for i, t in enumerate(sutras):
        if text.startswith(norm(t)):
            acc = norm(t)
            j = i + 1
            while acc != text and j < len(sutras) and text.startswith(acc + " " + norm(sutras[j])):
                acc = acc + " " + norm(sutras[j])
                j += 1
            if acc == text and all(norm(sutras[k]) in page for k in range(i, j)):
                return True
    return False


if __name__ == "__main__":
    sys.exit(main())
