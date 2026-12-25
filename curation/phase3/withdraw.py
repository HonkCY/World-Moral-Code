"""Withdraw translations whose text this project no longer carries (user decision 2026-12-25), and link to them instead.

    python3 curation/phase3/withdraw.py            idempotent; run again after any re-acquisition of these works

* SuttaCentral English (Sujato, Brahmali, Kovilo): CC0, but the translators ask that it not be used in AI-derived work.
* Sefer HaMitzvot English (Nataf, Sefaria): licence not stated.
Takes the text out of data/corpus/segments, adds locators.url (the translation at its publisher), updates the work and source
records. The source records stay (with "withdrawn") so that the history of the corpus remains documented.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "data/corpus"
SRC = {"sc-en-sujato-sutta": "Bhikkhu Sujato", "sc-en-kovilo-pv": "Kovilo Bhikkhu", "sc-en-brahmali": "Bhikkhu Brahmali",
       "sef-en-shm-nataf": "Francis Nataf"}
WHY = {False: "譯者請求不要把譯文用於 AI 相關用途，本庫自 2026-12-25 起不再收錄譯文，只連到 SuttaCentral 原頁。",
       True: "Sefaria 未標示這份英譯的授權，本庫自 2026-12-25 起不再收錄，只連到 Sefaria 原頁。"}


def link(seg):
    loc = seg["locators"]
    if seg["work"] == "sefer-hamitzvot":
        kind, n = re.fullmatch(r"sefer-hamitzvot\.(pos|neg)(\d+)", seg["id"]).groups()
        return f"https://www.sefaria.org/Sefer_HaMitzvot,_{'Positive' if kind == 'pos' else 'Negative'}_Commandments.{int(n)}"
    if seg["work"].startswith("pli-vin"):
        return f"https://suttacentral.net/{loc['suttacentral'].split(':')[0]}/en/brahmali"
    return loc["url"]


PALI_CTX = re.compile(r"\d|Theravāda Vinaya|.*(vagga|vibhaṅga|kaṇḍa|samatha)$")


def clean_vinaya(s):
    """Section titles in English are the translator's too: keep the Pali ones only."""
    s["label"] = re.sub(r"\s*\(“.*”\)", "", s["label"])
    s["context"] = [x for x in s["context"] if PALI_CTX.match(x)]


def main():
    for f in sorted((C / "segments").glob("*.json")):
        raw = f.read_text(encoding="utf-8")
        if not any(s in raw for s in SRC):
            continue
        d = json.loads(raw)
        n = drop = 0
        for s in d["segments"]:
            keys = [k for k, m in (s.get("line_meta") or {}).items() if m["source_id"] in SRC]
            if not keys:
                continue
            n += 1
            for k in keys:
                s["line_meta"].pop(k)
                for ln in s["lines"]:
                    ln.pop(k, None)
            kept = [ln for ln in s["lines"] if any(ln.get(k) for k in s["line_meta"])]
            drop += len(s["lines"]) - len(kept)
            s["lines"] = kept
            s["locators"]["url"] = link(s)
            if s["work"].startswith("pli-vin"):
                clean_vinaya(s)
        head = {k: v for k, v in d.items() if k != "segments"}
        body = ",\n".join(json.dumps(s, ensure_ascii=False) for s in d["segments"])
        f.write_text(json.dumps(head, ensure_ascii=False)[:-1] + ', "segments": [\n' + body + "\n]}\n", encoding="utf-8")
        wf = C / "works" / f.name
        w = json.loads(wf.read_text(encoding="utf-8"))
        sef = f.stem == "sefer-hamitzvot"
        w["sources"] = [x for x in w["sources"] if x not in SRC]
        langs = {m["lang"] for s in d["segments"] for m in s.get("line_meta", {}).values()}
        w["languages"] = [x for x in w["languages"] if x != "en" or "en" in langs]
        for a, b in (("；Bhikkhu Sujato 英譯逐行對齊、全收", ""), ("巴利原文與英譯逐行對齊並保留標題行", "保留標題行"),
                     ("英譯或巴利原文超過", "巴利原文（或當時並列的英譯）超過")):
            w["unitization_zh"] = w["unitization_zh"].replace(a, b)
            w["coverage"]["scope_zh"] = w["coverage"]["scope_zh"].replace(a, b)
        w["translation_note_zh"] = ("書原以猶太－阿拉伯文寫成；所收希伯來文是中世紀譯本（華沙 1883 年印本，公有領域）。" if sef else "") + \
            "中文由整理者依原文轉述。" + WHY[sef]
        w["withdrawn_translations"] = sorted({x for x in SRC if x in raw})
        wf.write_text(json.dumps(w, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{f.name}: {n} segments, {drop} translation-only lines dropped")
    for sid in SRC:
        p = C / "sources" / f"{sid}.json"
        s = json.loads(p.read_text(encoding="utf-8"))
        s["withdrawn"] = "2026-12-25"
        s["ai_input"] = "excluded"
        note = "WITHDRAWN 2026-12-25: the text is no longer part of the corpus; pages link to the publisher instead."
        if note not in s["notes"]:
            s["notes"].insert(0, note)
        p.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
