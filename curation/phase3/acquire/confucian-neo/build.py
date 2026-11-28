#!/usr/bin/env python3
"""Deterministic build for acquisition group `confucian-neo` (World Moral Code, phase 3).

Reads only the cached downloads under .cache/sources/confucian-neo/ (see fetch.py) and writes
  data/corpus/sources/{ws-jinsilu, ws-jinsilu-skqs, ws-chuanxilu, ws-zhuzi-jiaxun, ws-dizigui,
                       henke-1916}.json
  data/corpus/works/{jinsilu, chuanxilu, zhuzi-jiaxun, dizigui}.json
  data/corpus/segments/{jinsilu, chuanxilu, zhuzi-jiaxun, dizigui}.json

Run:  python3 -I curation/phase3/acquire/confucian-neo/build.py
No network access, no randomness, no timestamps other than the fetch dates in the source records.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path("/run/media/honk/Data/SideProjects/world-moral-code")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cekb.corpus3 import write_source, write_work  # noqa: E402

import chuanxilu as C  # noqa: E402
import jinsilu as J  # noqa: E402
import small as S  # noqa: E402
from fetch import CHUANXILU, JINSILU, JINSILU_SKQS, name_of  # noqa: E402
from wtext import plain, pull_refs, tokenize  # noqa: E402

CACHE = ROOT / ".cache" / "sources" / "confucian-neo"
RAW = CACHE / "ws" / "raw"
HTML = CACHE / "ws" / "html"
SCRIPT = "curation/phase3/acquire/confucian-neo/build.py"
AGENT = "agent:claude-opus-5-5"
ACQUIRED_AT = "2026-11-19"
TRAD = {"tradition": "confucianism", "system": "confucianism"}
WS_LICENSE = ("Underlying text public domain (pre-1900 work; Wikisource marks it PD-old). "
              "Wikisource transcription, punctuation and annotations: CC BY-SA 4.0.")
WS_LICENSE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"
WS_LICENSE_NOTE = ("Licence stated in the footer of every zh.wikisource page: 「本站的全部文字在知识共享 "
                   "署名-相同方式共享 4.0协议之条款下提供」 (Terms of Use: https://foundation.wikimedia.org/wiki/Terms_of_Use).")
FETCH_NOTE = ("Fetched as wikitext from the article path https://zh.wikisource.org/wiki/<title>?action=raw "
              "(robots.txt disallows /w/ and /api/ for bots but allows article pages) plus the rendered article "
              "page, from which the revision id was read; 1.6 s between requests. sha256 values are of the raw "
              "wikitext files.")

FETCH_LOG = {e["file"]: e for e in json.loads((CACHE / "fetch_log.json").read_text(encoding="utf-8"))}


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def revision(title: str) -> str:
    h = (HTML / f"{name_of(title)}.html").read_text(encoding="utf-8")
    return re.search(r'"wgRevisionId":(\d+)', h).group(1)


def ws_url(title: str) -> str:
    return "https://zh.wikisource.org/wiki/" + title.replace(" ", "_")


def ws_source(sid: str, title: str, pages: list[str], edition: str, notes: list[str],
              language: str = "lzh") -> dict:
    files = [f"ws/raw/{name_of(p)}.wiki" for p in pages]
    dates = sorted({FETCH_LOG[f]["retrieved_at"][:10] for f in files})
    return {
        "id": sid, "title": title, "urls": [ws_url(p) for p in pages],
        "retrieved_at": dates[-1],
        "version": "zh.wikisource revision ids: " + "; ".join(f"{p} = {revision(p)}" for p in pages),
        "sha256": {f: sha256(CACHE / f) for f in files},
        "edition": edition, "translator": None, "language": language,
        "license": WS_LICENSE, "license_url": WS_LICENSE_URL, "redistributable": "yes",
        "attribution": "中文維基文庫 (zh.wikisource.org) contributors",
        "notes": [WS_LICENSE_NOTE, FETCH_NOTE] + notes,
    }


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def fresh(work_id: str) -> None:
    """write_work() carries over existing records with the same id (committed segments are immutable).
    For this group's own, not-yet-committed segment files, start from scratch so that a rebuild
    reproduces exactly what the cache and this script give; committed files are left alone."""
    path = ROOT / "data" / "corpus" / "segments" / f"{work_id}.json"
    rel = path.relative_to(ROOT).as_posix()
    tracked = subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", f"HEAD:{rel}"],
                             capture_output=True).returncode == 0
    if path.exists() and not tracked:
        path.unlink()


# ============================================================================ 近思錄
def build_jinsilu() -> tuple[dict, list[dict], dict]:
    segs: list[dict] = []
    stats = {"siku_missing": [], "speaker_explicit": 0, "speaker_siku": 0, "speaker_seq": 0,
             "seq_conflict": [], "diff_segments": 0, "ye_cai_blocks": 0}
    work_notes: list[str] = []

    # --- 朱熹〈前引〉 (compilers' preface) --------------------------------------------
    qy = read(RAW / "近思錄__前引.wiki")
    qy_body = qy[qy.index("}}", qy.index("{{header")) + 2:].strip()
    paras, edition_notes = [], []
    for para in [p for p in qy_body.split("\n") if p.strip()]:
        parts = []
        for tok in tokenize(para):
            if tok[0] == "text":
                parts.append(tok[1])
            elif tok[1] == "*":
                tail = plain(pull_refs("".join(parts))[0])[-6:]
                edition_notes.append(f"Edition note printed in small type after 「{tail}」: {plain(tok[2][0]).strip()}")
            else:
                raise ValueError(tok)
        t, refs = pull_refs("".join(parts))
        for tail, r in refs:
            edition_notes.append(f"Wikisource footnote after 「{plain(tail)[-6:]}」: {plain(r)}")
        paras.append(plain(t).strip())
    segs.append({
        "id": "jinsilu.00.preface", "work": "jinsilu", "label": "近思錄・前引（朱熹）",
        "label_zh": "《近思錄》朱熹〈前引〉", **TRAD,
        "locators": {"conventional": "前引", "speaker": "朱熹", "speaker_phrase": "新安朱熹謹識",
                     "speaker_source": "ws-jinsilu"},
        "group": "jinsilu.00", "context": ["近思錄", "前引"],
        "texts": [{"role": "original", "lang": "lzh", "source_id": "ws-jinsilu", "text": "\n".join(paras)}],
        "notes": edition_notes + ["The compilers' preface (1175): states the purpose of the anthology and the "
                                  "622 條 / 14 卷 structure. Not one of the 622 條."],
    })

    for j in range(1, 15):
        mj = J.parse_main_juan(read(RAW / f"近思錄__卷{j:02d}.wiki"))
        head_toks = tokenize(mj["pre"][0])
        title = "".join(t[1] for t in head_toks if t[0] == "text").strip()
        count_note = next(plain(t[2][0]) for t in head_toks if t[0] == "tpl" and t[1] == "*")
        summary = plain(mj["pre"][1]).strip()
        items, fix_notes = J.fix_items(j, mj["items"])
        work_notes += fix_notes
        if len(items) != J.JUAN_COUNT[j - 1] or J.zh_number(count_note) != len(items):
            raise ValueError(f"卷{j}: {len(items)} 條, expected {J.JUAN_COUNT[j - 1]} ({count_note})")
        cleaned = [J.clean_item(it["raw"]) for it in items]
        sk = J.parse_siku_juan(read(RAW / f"近思錄_(四庫全書本)__卷{j:02d}.wiki"))
        mains = [J.norm_main(c["text"]) for c in cleaned]
        spans = J.align_juan(mains, sk)
        last_main, last_siku = None, None
        for k, c in enumerate(cleaned):
            n = k + 1
            key = f"{j:02d}.{n:03d}"
            sid = f"jinsilu.{key}"
            b1, b2 = spans[k]
            siku_text = sk["text"][b1:b2]
            notes: list[str] = []
            # ---- speakers (explicit attributions; see work notes)
            final = key in J.SPEAKER_OVERRIDE
            sp, ph = J.SPEAKER_OVERRIDE[key] if final else J.detect_speaker(c["text"])
            src = "ws-jinsilu" if ph else None
            siku_sp, siku_ph = J.detect_speaker_siku(siku_text) if siku_text else (None, None)
            main_master = sp if (src and sp in J.SPEAKER_NAMES) else None
            if not ph and not final and siku_sp:
                sp, ph, src = siku_sp, siku_ph, "ws-jinsilu-skqs"
                stats["speaker_siku"] += 1
                notes.append(f"Speaker attribution 「{siku_ph}」 is given only by the Siku witness.")
            elif sp:
                stats["speaker_explicit"] += 1
            if siku_sp and main_master and siku_sp != main_master and not final:
                notes.append(f"Witnesses differ on the speaker: punctuated text 「{ph}」, Siku 「{siku_ph}」.")
            siku_master = siku_sp
            if not siku_master and main_master and (not siku_text or J.name_in(main_master, siku_text[:60])):
                siku_master = main_master      # Siku lacks the 條, or names the same master in it
            loc = {"conventional": f"{j}.{n}", "juan": j, "tiao": n}
            if ph:
                loc.update({"speaker": sp, "speaker_phrase": ph, "speaker_source": src})
            elif not J.looks_narrative(c["text"]):
                if last_main and last_main == last_siku:
                    loc["speaker_by_sequence"] = last_main
                    stats["speaker_seq"] += 1
                else:
                    stats["seq_conflict"].append(key)
            last_main = main_master or last_main
            last_siku = siku_master or last_siku
            # ---- texts
            texts = [{"role": "original", "lang": "lzh", "source_id": "ws-jinsilu", "text": c["text"],
                      "witness": "punctuated Wikisource text (張伯行集解本系統)"}]
            if siku_text:
                t = {"role": "original", "lang": "lzh", "source_id": "ws-jinsilu-skqs", "text": siku_text,
                     "witness": "四庫全書本（葉采集解）正文，無標點"}
                codes = [code for pos, code in sk["skchar"] if b1 <= pos < b2]
                if codes:
                    t["note"] = ("〓 marks a character the transcription shows as an image "
                                 "({{SKchar|" + "}}, {{SKchar|".join(codes) + "}}).")
                texts.append(t)
                diffs = J.diff_notes(J.norm_main(c["text"]), siku_text)
                if diffs:
                    stats["diff_segments"] += 1
                    notes += diffs
            else:
                stats["siku_missing"].append(key)
                notes.append("This 條 is absent from the Siku witness (四庫全書本 as transcribed on Wikisource).")
            for tail, r in c["refs"]:
                notes.append(f"Wikisource footnote after 「{tail[-8:]}」: {r}")
            if key == "01.014":
                notes.append("Split from the following 條 15 (see work notes); trailing '、' dropped.")
            if key == "01.015":
                notes.append("Split from 條 14 of the transcription (numbering defect; see work notes).")
            # ---- commentaries
            comms = []
            if k == 0:
                comms.append({"interpreter_ref": "ye-cai", "source_id": "ws-jinsilu", "lang": "lzh",
                              "blocks": [summary], "layer": "tradition_commentary", "scope": "juan",
                              "note": f"葉采's introductory note to the whole of 卷{J.JUAN_ZH[j - 1]} (not specific to "
                                      "this 條), as printed (punctuated) in the Wikisource text; the same note opens "
                                      "the 卷 in the Siku 葉采集解 witness."})
            if c["small_notes"]:
                comms.append({"interpreter_ref": "zhang-boxing", "source_id": "ws-jinsilu", "lang": "lzh",
                              "blocks": c["small_notes"], "after": c["small_after"],
                              "layer": "tradition_commentary",
                              "note": "Small-type notes interleaved with the text in the Wikisource edition (present "
                                      "only for 卷一 條1–6). Attributed to 張伯行《近思錄集解》 by inference: the edition's "
                                      "prefaces are 張伯行's 原序 and 尹會一's reprint preface, and these notes differ "
                                      "from 葉采's. `after` gives the last characters of the passage each note follows."})
            ye = [(pos, t) for pos, t in sk["notes"] if (b1 < pos <= b2) or (k == 0 and pos <= b2)]
            if ye:
                stats["ye_cai_blocks"] += len(ye)
                comms.append({"interpreter_ref": "ye-cai", "source_id": "ws-jinsilu-skqs", "lang": "lzh",
                              "blocks": [t for _, t in ye],
                              "after": [sk["text"][max(b1, pos - 10):pos] for pos, _ in ye],
                              "layer": "tradition_commentary",
                              "note": "葉采《近思錄集解》 (1248) as printed in the 四庫全書 edition, in printed order; "
                                      "`after` gives the last (unpunctuated) characters of the passage each note "
                                      "follows. Notes beginning 本注云/本註云 reproduce the original texts' own notes; "
                                      "朱子曰、張南軒曰 etc. are authorities 葉采 quotes; source tags such as "
                                      "「易傳下同」「遺書」 identify where the 條 comes from."})
            seg = {"id": sid, "work": "jinsilu",
                   "label": f"近思錄・{title} {j}.{n}",
                   "label_zh": f"《近思錄》卷{J.JUAN_ZH[j - 1]}〈{title}〉第 {n} 條", **TRAD,
                   "locators": loc, "group": f"jinsilu.{j:02d}",
                   "context": ["近思錄", f"卷{J.JUAN_ZH[j - 1]} {title}"],
                   "texts": texts}
            if comms:
                seg["commentaries"] = comms
            if notes:
                seg["notes"] = notes
            segs.append(seg)

    # --- 呂祖謙〈後引〉 -------------------------------------------------------------------
    hy = read(RAW / "近思錄__後序·提要.wiki")
    m = re.search(r"==呂祖謙後引==\n(.*?)\n==", hy, re.S)
    hy_text = plain(m.group(1)).strip()
    segs.append({
        "id": "jinsilu.99.postface", "work": "jinsilu", "label": "近思錄・後引（呂祖謙）",
        "label_zh": "《近思錄》呂祖謙〈後引〉", **TRAD,
        "locators": {"conventional": "後引", "speaker": "呂祖謙", "speaker_phrase": "東萊呂祖謙謹書",
                     "speaker_source": "ws-jinsilu"},
        "group": "jinsilu.99", "context": ["近思錄", "後引"],
        "texts": [{"role": "original", "lang": "lzh", "source_id": "ws-jinsilu", "text": hy_text}],
        "notes": ["Co-compiler 呂祖謙's afterword (1176) explaining why 卷一 (道體) comes first. Not one of the 622 條. "
                  "Printed on the Wikisource page 近思錄/後序·提要 together with later prefaces and 四庫提要, which are "
                  "not included."],
    })

    main_count = sum(1 for s in segs if re.match(r"jinsilu\.\d\d\.\d{3}$", s["id"]))
    assert main_count == 622, main_count
    work = {
        "id": "jinsilu", "title_zh": "近思錄", "title_orig": "近思錄", "title_en": "Reflections on Things at Hand",
        "collection": "neo-confucian-classics", **TRAD, "school": "cheng-zhu",
        "layer": "primary_text", "genre": "classic",
        "authority_zh": "朱熹與呂祖謙合編的北宋理學（周敦頤、程顥、程頤、張載）語錄與文章選集，分 14 卷 622 條；"
                        "為程朱理學的基本入門讀本，後世有葉采、張伯行、江永等多種注本。",
        "date_zh": "淳熙二年（1175）編成（朱熹〈前引〉）；所收語錄與文章出自 11 世紀。",
        "languages": ["lzh"], "sources": ["ws-jinsilu", "ws-jinsilu-skqs"],
        "unitization_zh": "一條一段：依維基文庫標點本各卷的條目編號（卷一第 14、15 條因轉錄缺號而依四庫本拆開），"
                          "編號為「卷.條」；另收朱熹〈前引〉與呂祖謙〈後引〉各一段。",
        "coverage": {"complete": True,
                     "scope_zh": "全 14 卷 622 條（各卷條數與「凡…條」注記相符：51、111、78、70、41、22、39、25、27、64、21、33、14、26），"
                                 "加朱熹〈前引〉、呂祖謙〈後引〉。四庫全書本（葉采集解）正文逐條對齊為第二見證本，葉采注逐條附為注釋層。",
                     "excluded_zh": "後人序跋（張伯行原序、尹會一序、葉采序、賈世祥序）與《四庫提要》未收為段落。"},
        "translation_note_zh": "無公有領域英譯可用（陳榮捷 1967 英譯仍受著作權保護）；只收原文。中文轉述由整理者依原文撰寫。",
        "notes": [
            "Base text: the punctuated zh.wikisource transcription (pages 近思錄/卷01–卷14). Its prefaces (張伯行原序 1710, "
            "尹會一序 1736) show it descends from 張伯行《近思錄集解》 as reprinted by 尹會一, who restored the 條 張伯行 had "
            "omitted using 葉采's text; the page does not name its exact base edition.",
            "Second witness: zh.wikisource 近思錄 (四庫全書本) = 四庫全書 text with 葉采《近思錄集解》. Each 條 of the base text "
            "was aligned to it by character matching (difflib on punctuation-free text with common graphic variants "
            "normalised); its unpunctuated text is stored as a second `original` text and its notes as 葉采 commentary.",
            "Cleaning: wiki links, language-conversion markup -{…}-, small-type notes {{*|…}} (moved to commentaries), "
            "<ref> footnotes (moved to segment notes) and the item numbers 'N、' removed; paragraph breaks kept as newlines. "
            "Siku: {{SK notes|…}} moved to commentaries, {{SK anchor|…}} unwrapped, {{SKchar|N}} rendered as 〓, "
            "full-width indentation and line breaks removed, header/trailer lines (欽定四庫全書, 近思録卷…, 葉采集解) dropped.",
            "Known differences between the witnesses are listed in each segment's notes (only differences after "
            "normalising common graphic variants such as 爲/為, 德/徳). Notably the punctuated text lacks several appended "
            "passages present in the Siku text (e.g. 2.89 程顥/程頤 remarks on the 西銘, 3.9, 3.12, 3.43, 3.44, 3.72, 9.12, "
            "12.6, 13.3) and the Siku text lacks 1.18 and 2.58; 2.89 of the punctuated text = Siku 西銘 + 東銘 (two 條 there).",
            "Speakers: locators.speaker records the speaker only where the 條 itself names him (speaker_phrase, verbatim; "
            "speaker_source = which witness). speaker_by_sequence is an inference, not text: the anthology normally names "
            "a master only at the first of several consecutive 條 by him, so an unattributed 條 is given the master named "
            "most recently in the same 卷 — recorded only when both witnesses agree and the 條 does not look like a "
            "narrative about a master. Verify before relying on it.",
            "Numbering: 條 numbers follow the punctuated Wikisource text; other editions (e.g. the Siku text, 陳榮捷's "
            "numbering) can differ locally (e.g. 卷二 58–89).",
        ] + work_notes,
        "acquired_by": AGENT, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return work, segs, stats


# ============================================================================ 傳習錄
SECTION_SLUG = {"以下門人徐愛錄": "xuai", "以下門人陸澄錄": "lucheng", "以下門人薛侃錄": "xuekan",
                "答顧東橋書": "da-gu-dongqiao", "答周道通書": "da-zhou-daotong", "答陸原靜書": "da-lu-yuanjing-1",
                "又": "da-lu-yuanjing-2", "答歐陽崇一": "da-ouyang-chongyi", "答羅整菴少宰書": "da-luo-zhengan",
                "答聶文蔚": "da-nie-wenwei-1", "二": "da-nie-wenwei-2", "訓蒙大意示教讀劉伯頌等": "xunmeng-dayi",
                "教約": "jiaoyue", "門人陳九川錄": "chen-jiuchuan", "以下門人黃修易錄": "huang-xiuyi",
                "以下門人黃省曾錄": "huang-shengzeng", "此後黃以方錄": "huang-yifang"}
LONG_NOTE = 400


def _ref_note(tail: str, note: str) -> str:
    if len(note) > LONG_NOTE:
        note = note[:160] + f"……（以下從略；此條維基文庫注共 {len(note)} 字）"
    return f"Wikisource footnote after 「{tail[-10:]}」: {note}"


def build_chuanxilu(henke: dict | None) -> tuple[dict, list[dict], dict]:
    segs: list[dict] = []
    stats = {"split": [], "henke": 0}
    for zh, jn in C.JUAN:
        units = C.parse_juan(read(RAW / f"傳習錄__卷{zh}.wiki"), zh)
        for u in units:
            if u["kind"] == "front":
                sid = f"chuanxilu.{jn}.{u['key']}"
                title = u["title"]
                ctx = ["傳習錄", f"卷{zh}", title]
                loc = {"conventional": title, "juan": zh}
                label, label_zh = f"傳習錄・卷{zh}・{title}", f"《傳習錄》卷{zh}〈{title}〉"
                group = f"chuanxilu.{jn}"
                parts = [u["paras"]]
            else:
                n = u["n"]
                sid = f"chuanxilu.{jn}.{n:03d}"
                sec = u["section"]
                shown = f"{u['parent']}・{sec}" if u["parent"] else sec
                ctx = ["傳習錄", f"卷{zh}"] + ([u["parent"], sec] if u["parent"] else [sec])
                loc = {"conventional": str(n), "number": n, "juan": zh}
                if sec in C.RECORDER:
                    loc["recorder"] = C.RECORDER[sec]
                else:
                    loc["letter"] = shown
                label = f"傳習錄・卷{zh}・{shown} {n}"
                label_zh = f"《傳習錄》卷{zh}〈{shown}〉第 {n} 條"
                group = f"chuanxilu.{jn}.{SECTION_SLUG[sec]}"
                parts = C.split_parts(u["paras"])
            head_notes = [f"Wikisource footnote on the heading 〈{u['section']}〉: {h}" for h in u["head_notes"]]
            notes = head_notes + [_ref_note(t, r) for t, r in u["refs"]]
            notes += [f"Editorial remark printed in parentheses after the text on the Wikisource page (not part of "
                      f"the 傳習錄; moved here): {e}" for e in u.get("editorial", [])]
            for pi, paras in enumerate(parts, 1):
                psid = sid if len(parts) == 1 else f"{sid}.p{pi:02d}"
                seg = {"id": psid, "work": "chuanxilu",
                       "label": label if len(parts) == 1 else f"{label} ({pi}/{len(parts)})",
                       "label_zh": label_zh if len(parts) == 1 else f"{label_zh}（第 {pi}/{len(parts)} 部分）",
                       **TRAD, "locators": dict(loc, **({"part": f"{pi}/{len(parts)}"} if len(parts) > 1 else {})),
                       "group": group if len(parts) == 1 else sid, "context": ctx,
                       "texts": [{"role": "original", "lang": "lzh", "source_id": "ws-chuanxilu",
                                  "text": "\n".join(paras)}]}
                if henke and psid in henke:
                    seg["texts"].append(henke[psid])
                    stats["henke"] += 1
                if len(parts) == 1:
                    pn = notes
                else:
                    pn = [x for x in head_notes if pi == 1] + [_ref_note(t, r) for t, r in u["refs"]
                                                               if any(t[-6:] in p for p in paras)]
                if pn:
                    seg["notes"] = pn
                segs.append(seg)
            if len(parts) > 1:
                stats["split"].append(sid)
    n_tiao = len({re.match(r"chuanxilu\.\d\.(\d{3})", s["id"]).group(1) for s in segs
                  if re.match(r"chuanxilu\.\d\.\d{3}", s["id"])})
    assert n_tiao == 342, n_tiao
    work = {
        "id": "chuanxilu", "title_zh": "傳習錄", "title_orig": "傳習錄",
        "title_en": "Instructions for Practical Living (Chuanxi lu)", "collection": "neo-confucian-classics",
        **TRAD, "school": "yangming", "layer": "primary_text", "genre": "philosophy",
        "authority_zh": "王守仁（陽明）的語錄與論學書信，由門人徐愛、陸澄、薛侃、陳九川、黃省曾、錢德洪等記錄編次；陽明心學最主要的文本。",
        "date_zh": "語錄與書信約 1512–1528 年；卷上 1518 年由薛侃初刻，書信部分 1524 年南大吉續刻，全書三卷 1556 年前後由錢德洪編定。",
        "languages": ["lzh", "en"] if henke else ["lzh"],
        "sources": ["ws-chuanxilu"] + (["henke-1916"] if henke else []),
        "unitization_zh": "一條一段，沿用維基文庫頁面的連續條號 1–342（卷上 1–129、卷中 130–200、卷下 201–342；與陳榮捷《傳習錄詳註集評》的通行編號同一體系）；"
                          "超過約 1,600 字的條目在段落處分為 .p01、.p02；徐愛引言、徐愛跋、錢德洪序、錢德洪跋各為一段。",
        "coverage": {"complete": True,
                     "scope_zh": "卷上、卷中、卷下全部 342 條，另含徐愛引言、徐愛跋、錢德洪序（卷中）、錢德洪跋（卷下）。",
                     "excluded_zh": "維基文庫編者注不入正文，改列各段 notes（兩則極長的注——第 190 條注所附〈示弟立志說〉、第 201 條注所附錢德洪〈續刻傳習錄序〉——只錄開頭）；"
                                    "《傳習錄拾遺》不在所據版本內，未收。"},
        "translation_note_zh": ("英譯取自 Frederick G. Henke《The Philosophy of Wang Yang-ming》（1916；美國公有領域），"
                                "依 archive.org 掃描本 OCR 文字，只用於有對應譯文的條目；Henke 譯文多意譯、偶有刪節，"
                                "OCR 亦有錯字（未改正）。" if henke else
                                "暫無英譯（Henke 1916 譯本未對齊）。") + "中文轉述由整理者依原文撰寫。",
        "notes": [
            "Text: zh.wikisource 傳習錄/卷上、卷中、卷下 (punctuated; the page does not name its base edition; its footnotes "
            "compare 《王文成公全書》本、閭東本、南本（德安府重刊南大吉本）、施本、張本、《陽明先生文錄》 etc.).",
            "Cleaning: <u> proper-name marks, wiki links and -{…}- conversion markup removed; <ref> footnotes moved to the "
            "segments' notes (verbatim, very long ones abridged as stated); the stray '<' in '；<<u>有苗</u>' (卷中, 條 "
            "on 格 = 至/正) removed as a markup typo; a modern editor's remark in parentheses after 條 143 "
            "（此條自第八段…代表他之倫理思想。） moved to that segment's notes; paragraph breaks kept as newlines.",
            "Numbering is the page's own continuous numbering (1–342).",
        ] + ([f"English: Henke (1916) is attached to {len(henke)} segments — his Book I (Instructions for Practical "
              "Life, Parts I–III) translates 卷上 and his Book II (Record of Discourses) 卷下, selectively and "
              "freely; he omits many 條, fuses a few (split here at the obvious sentence and noted in "
              "texts[].alignment_note), arranges the 卷下 material in a different order, and adds passages not in "
              "this edition (e.g. items now in 《傳習錄拾遺》), which are not attached. 卷中 (letters) has no English: "
              "Henke's Books III–IV do translate these letters (as whole letters among some fifty others), but on "
              "those pages the OCR prints long numbered footnotes into the running text on most pages, so a "
              "section-level alignment would need dozens of hand deletions per letter; not done (see the report). "
              f"Segments with English: {', '.join(sorted(henke))}."] if henke else []),
        "acquired_by": AGENT, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return work, segs, stats


# ============================================================================ 朱子家訓
def build_jiaxun() -> tuple[dict, list[dict]]:
    p = S.parse_jiaxun(read(RAW / "朱子家訓.wiki"))
    segs = []
    for i, grp in enumerate(S.JIAXUN_GROUPS, 1):
        lines = [ln for g in grp for ln in p["groups"][g - 1]]
        incipit = re.split("[，。；？]", lines[0])[0]
        seg = {"id": f"zhuzi-jiaxun.{i:02d}", "work": "zhuzi-jiaxun", "label": f"朱子家訓 {i}",
               "label_zh": f"《朱子家訓》第 {i} 段（{incipit}……）", **TRAD,
               "locators": {"conventional": str(i),
                            "page_groups": "–".join(str(x) for x in (grp[0], grp[-1])) if len(grp) > 1 else str(grp[0])},
               "group": "zhuzi-jiaxun", "context": ["朱子家訓"],
               "texts": [{"role": "original", "lang": "lzh", "source_id": "ws-zhuzi-jiaxun", "text": "\n".join(lines)}]}
        if i == len(S.JIAXUN_GROUPS):
            seg["notes"] = [f"The page ends with the signature line 「{p['signature']}」 (not part of the maxims; omitted)."]
        segs.append(seg)
    work = {
        "id": "zhuzi-jiaxun", "title_zh": "朱子家訓（朱柏廬治家格言）", "title_orig": "朱子家訓",
        "title_en": "Zhu Bolu's Family Maxims (Zhuzi zhijia geyan)", **TRAD,
        "layer": "primary_text", "genre": "wisdom",
        "authority_zh": "明末清初朱用純（字致一，號柏廬）所作居家格言，清代以來廣為家塾與民間傳誦；"
                        "題中「朱子」指朱柏廬，並非朱熹。",
        "date_zh": "17 世紀（明末清初；維基文庫頁面記作者生於明萬曆四十五年，即 1617 年）。",
        "languages": ["lzh"], "sources": ["ws-zhuzi-jiaxun"],
        "unitization_zh": "依維基文庫頁面以空行分隔的對句組（共 29 組）切分；語意相連的相鄰組合併，共 25 段，每段一至四句。",
        "coverage": {"complete": True, "scope_zh": "全文（約 520 字）。", "excluded_zh": "篇末署名「朱柏盧書」不列入正文。"},
        "translation_note_zh": "無公有領域英譯可用；只收原文。中文轉述由整理者依原文撰寫。",
        "notes": [
            "Text: zh.wikisource page 朱子家訓 (the page 朱子治家格言 redirects to it). The redirect page still carries an "
            "older, hidden copy of the text with some variants (e.g. 宜未雨綢繆 / 居身務期儉樸 / 毋貪口腹而恣殺牲禽); "
            "it was not used.",
            "Cleaning: <poem> markup removed; line breaks within a segment kept as newlines.",
        ],
        "acquired_by": AGENT, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return work, segs


# ============================================================================ 弟子規
def build_dizigui() -> tuple[dict, list[dict]]:
    secs = S.parse_dizigui(read(RAW / "弟子規.wiki"))
    segs = []
    for si, sec in enumerate(S.DZG_SECTIONS):
        for gi, grp in enumerate(S.DZG_GROUPS[sec], 1):
            lines = [secs[sec][n - 1] for n in grp]
            text = "\n".join(t for t, _ in lines)
            notes = [x for _, ns in lines for x in ns]
            rng = f"{grp[0]}–{grp[-1]}" if len(grp) > 1 else str(grp[0])
            incipit = lines[0][0].split("、")[0]
            seg = {"id": f"dizigui.{si}.{gi:02d}", "work": "dizigui", "label": f"弟子規・{sec} {gi}",
                   "label_zh": f"《弟子規・{sec}》第 {gi} 段（{incipit}……）", **TRAD,
                   "locators": {"conventional": f"{sec} {rng}", "section": sec, "lines": rng},
                   "group": f"dizigui.{si}", "context": ["弟子規", sec],
                   "texts": [{"role": "original", "lang": "lzh", "source_id": "ws-dizigui", "text": text}]}
            if notes:
                seg["notes"] = notes
            segs.append(seg)
    work = {
        "id": "dizigui", "title_zh": "弟子規", "title_orig": "弟子規",
        "title_en": "Standards for Being a Good Pupil and Child (Dizi gui)", **TRAD,
        "layer": "primary_text", "genre": "wisdom",
        "authority_zh": "清代童蒙讀物，以三字韻文敷衍《論語・學而》「弟子入則孝，出則弟，謹而信，汎愛眾，而親仁，行有餘力，則以學文」；"
                        "李毓秀作（原名《訓蒙文》），後經賈存仁修訂改今名，清末以來廣泛用於家庭與蒙學教育。",
        "date_zh": "清康熙年間（17 世紀末至 18 世紀初）。",
        "languages": ["lzh"], "sources": ["ws-dizigui"],
        "unitization_zh": "依頁面八個小標題（總序、入則孝、出則弟、謹、信、汎愛眾、親仁、餘力學文）分節；節內每行十二字（四個三字句），"
                          "按語意將一至三行合為一段。",
        "coverage": {"complete": True, "scope_zh": "全文八節 90 行（360 句）。", "excluded_zh": None},
        "translation_note_zh": "無公有領域英譯可用；只收原文。中文轉述由整理者依原文撰寫。",
        "notes": [
            "Text: zh.wikisource page 弟子規. Variant readings marked on the page with {{另|A|B}} (rendered as A with a "
            "tooltip 一作「B」) are kept as A in the text and recorded in the segment notes.",
            "Cleaning: section headings and <poem> markup removed; one line of the page = one line (newline-separated) "
            "in the segment text.",
        ],
        "acquired_by": AGENT, "acquired_at": ACQUIRED_AT, "script": SCRIPT,
    }
    return work, segs


# ============================================================================ sources
def sources(with_henke: bool) -> list[dict]:
    out = [
        ws_source("ws-jinsilu", "近思錄（中文維基文庫標點本，14 卷；張伯行集解本系統）",
                  JINSILU, "Punctuated transcription on zh.wikisource (index page 近思錄, subpages 原序, 尹序, 前引, "
                  "卷01–卷14, 後序·提要). Prefaces of 張伯行《近思錄集解》 (1710) and 尹會一's reprint (1736); the page "
                  "names no base edition.",
                  ["Only the 前引, 卷01–卷14 and the 呂祖謙後引 section of 後序·提要 are used as text; the other pages "
                   "were read to identify the edition."]),
        ws_source("ws-jinsilu-skqs", "近思錄（四庫全書本，葉采集解；中文維基文庫轉錄）", JINSILU_SKQS,
                  "欽定四庫全書 子部 儒家類《近思錄》十四卷，宋朱子、呂祖謙同編，葉采集解 (提要 dated 乾隆四十六年); "
                  "unpunctuated transcription on zh.wikisource (pages marked {{PD-old}}).",
                  ["Used as a second witness of the 622 條 and for 葉采's commentary (1248).",
                   "The transcription lacks 卷一 條18 and 卷二 條58 of the punctuated text."]),
        ws_source("ws-chuanxilu", "傳習錄（中文維基文庫標點本，卷上、卷中、卷下）", CHUANXILU,
                  "Punctuated transcription on zh.wikisource with editorial footnotes; numbered 1–342 across the "
                  "three 卷; base edition not named (footnotes collate 《王文成公全書》本, 閭東本, 南本 and others).",
                  ["The footnotes (<ref>) are Wikisource editors' annotations (CC BY-SA 4.0); they are kept only in "
                   "segment notes."]),
        ws_source("ws-zhuzi-jiaxun", "朱子家訓（朱柏廬治家格言；中文維基文庫）", ["朱子家訓"],
                  "Wikisource page 朱子家訓 (author 朱用純 柏廬); base edition not named.", []),
        ws_source("ws-dizigui", "弟子規（李毓秀；中文維基文庫）", ["弟子規"],
                  "Wikisource page 弟子規 (author 李毓秀), with variant readings marked by {{另}}; base edition not named.",
                  []),
    ]
    return out


def main() -> None:
    import henke as H  # English layer for 傳習錄 (Henke 1916)
    henke, henke_src = H.build(CACHE)
    for s in sources(True):
        write_source(s)
    write_source(henke_src)
    for wid in ("jinsilu", "chuanxilu", "zhuzi-jiaxun", "dizigui"):
        fresh(wid)
    w, segs, st = build_jinsilu()
    write_work(w, segs)
    print("jinsilu", len(segs), {k: (v if not isinstance(v, list) else len(v)) for k, v in st.items()})
    print("  siku missing:", st["siku_missing"], " seq conflicts:", st["seq_conflict"][:40])
    w, segs, st = build_chuanxilu(henke)
    write_work(w, segs)
    print("chuanxilu", len(segs), st)
    w, segs = build_jiaxun()
    write_work(w, segs)
    print("zhuzi-jiaxun", len(segs))
    w, segs = build_dizigui()
    write_work(w, segs)
    print("dizigui", len(segs))


if __name__ == "__main__":
    main()
