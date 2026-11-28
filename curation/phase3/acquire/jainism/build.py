#!/usr/bin/env python3
"""Build the `jainism` group corpus (World Moral Code, phase 3) from cached downloads.

Deterministic: reads only .cache/sources/jainism/ (run fetch.py first) and writes
  data/corpus/sources/<id>.json, data/corpus/works/<work>.json, data/corpus/segments/<work>.json
for the works acaranga, sutrakritanga, uttaradhyayana, kalpa-samacari, tattvartha, ratnakaranda.

Run from the repository root:
    python3 -I curation/phase3/acquire/jainism/fetch.py
    python3 -I curation/phase3/acquire/jainism/build.py [--fresh]
`--fresh` deletes this group's segment files first, but only those not tracked by git
(write_work() carries existing records with the same id over unchanged).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import common  # noqa: E402  (puts the repository root on sys.path)
from common import ACQUIRED, CACHE, RETRIEVED, ROOT, SYSTEM, TRADITION  # noqa: E402

from cekb.corpus3 import write_source, write_work  # noqa: E402

import build_jacobi  # noqa: E402
import jacobi  # noqa: E402

WORKS = ["acaranga", "sutrakritanga", "uttaradhyayana", "kalpa-samacari", "tattvartha", "ratnakaranda"]
SUMMARY: dict = {}


# ============================================================================ sources
def sacred_files(vol: str) -> list[Path]:
    base = CACHE / "sacred-texts" / "jai" / f"sbe{vol}"
    names = ["index.htm", f"sbe{vol}00.htm", f"sbe{vol}01.htm"]
    if vol == "22":
        names += [f"sbe22{i:02d}.htm" for i in range(3, 81)] + ["sbe2291.htm"]
    else:
        names += [f"sbe45{i:02d}.htm" for i in range(3, 72)]
    return [base / n for n in names]


def jacobi_sources() -> None:
    common_notes = [
        "Static pages of the archived Internet Sacred Text Archive (archive.sacred-texts.com) were used; "
        "robots.txt (checked 2026-11-19) allows /jai/.",
        "sha256 = hash of each downloaded HTML file (the pages carry a per-request Cloudflare script id, so a "
        "new download hashes differently although the text is the same).",
        "Licence evidence: the HTML title page says 'This text is in the public domain in the United States "
        "because it was published prior to 1923'; https://archive.sacred-texts.com/cnote.htm says 'Public domain "
        "files from this site can be used for any purposes'; the plain-text edition of the same volume "
        "(sbe22.txt.gz / sbe45.txt.gz) adds 'These files may be used for any non-commercial purpose, provided "
        "this notice of attribution is left intact in all copies.' Hermann Jacobi died in 1937, so the "
        "translation is in the public domain worldwide; the transcription notice is honoured by treating the use "
        "as non-commercial and keeping the attribution.",
    ]
    for vol, title, edition, used in (
        ("22", "Hermann Jacobi (tr.), Gaina Sûtras, Part I: The Âkârâṅga Sûtra; The Kalpa Sûtra "
               "(Sacred Books of the East 22) — sacred-texts.com transcription",
         "The Sacred Books of the East, ed. F. Max Müller, vol. 22 (Oxford: Clarendon Press, 1884)",
         "Pages used: sbe2203–sbe2280 (Âkârâṅga Sûtra, Books I–II) and sbe2291 (Kalpa Sûtra, Rules for Yatis); "
         "index/title/contents pages for the record. Not used: Jacobi's introduction, the Lives of the Jinas, "
         "the List of the Sthaviras and the index."),
        ("45", "Hermann Jacobi (tr.), Gaina Sûtras, Part II: The Uttarâdhyayana Sûtra; The Sûtrakritâṅga Sûtra "
               "(Sacred Books of the East 45) — sacred-texts.com transcription",
         "The Sacred Books of the East, ed. F. Max Müller, vol. 45 (Oxford: Clarendon Press, 1895)",
         "Pages used: sbe4503–sbe4538 (Uttarâdhyayana, Lectures 1–36) and sbe4539–sbe4571 (Sûtrakritâṅga, "
         "Books I–II); index/title/contents pages for the record. Not used: Jacobi's introduction and indexes."),
    ):
        files = sacred_files(vol)
        rec = {
            "id": build_jacobi.SRC[vol], "title": title,
            "urls": [f"https://archive.sacred-texts.com/jai/sbe{vol}/index.htm",
                     f"https://sacred-texts.com/jai/sbe{vol}/index.htm"],
            "retrieved_at": RETRIEVED,
            "version": f"{edition}; sacred-texts.com etext 'Scanned, proofed and formatted at sacred-texts.com, "
                       f"June-July 2006, by John Bruno Hare' (title page)",
            "sha256": {f"sbe{vol}/{p.name}": common.sha256(p) for p in files},
            "edition": edition, "translator": "Hermann Jacobi (1850–1937)", "language": "en",
            "license": "Public domain (translation published 1884/1895; translator died 1937). sacred-texts.com "
                       "title page: 'This text is in the public domain in the United States because it was "
                       "published prior to 1923.' Plain-text edition notice: 'These files may be used for any "
                       "non-commercial purpose, provided this notice of attribution is left intact in all copies.'",
            "license_url": f"https://archive.sacred-texts.com/jai/sbe{vol}/sbe{vol}00.htm",
            "redistributable": "non_commercial",
            "attribution": f"Hermann Jacobi (tr.), Gaina Sûtras (SBE {vol}); etext: Internet Sacred Text Archive "
                           f"(sacred-texts.com), John Bruno Hare",
            "notes": [used] + common_notes,
        }
        write_source(rec)


# ============================================================================ works
JACOBI_META = {
    "acaranga": {
        "title_zh": "《行持經》（阿迦朗伽經，Ācārāṅga Sūtra）",
        "title_orig": "Āyāraṃga (Ācārāṅga Sūtra)",
        "title_en": "The Ācārāṅga Sūtra (Book of Conduct), tr. Hermann Jacobi",
        "branch": "svetambara",
        "affiliation_zh": "白衣派（Śvetāmbara）：正典十一支（Aṅga）之第一支。天衣派（Digambara）認為原始諸支已經失傳，不承認這個傳本的權威。",
        "authority_zh": "白衣派視為大雄（Mahāvīra）的教說，經其弟子須達摩（Sudharman）傳述，是正典第一支；天衣派不承認。",
        "date_zh": "第一書一般被認為是現存最古老的耆那教文獻之一；第二書（附篇 Cūlā）較晚附入。現行正典於 5 世紀在伐臘毘（Valabhī）結集寫定。英譯 1884 年。",
        "unitization_zh": "依 Jacobi 英譯的「書・講・課（Lesson, uddesaka）」切分，一課一個單位；第二書第 8–16 講沒有課，一講一個單位。行（line）是 Jacobi 以括號印出的段號「(n)」，行號為「書.講.課.段」（如 1.1.1.7）。超過約 5,000 字元的單位在段界平均切成 .p01、.p02…。第二書第 15 講〈條款〉切成敘事部分（§§1–29，再分段）、五大誓各一個單位（誓文、五條款、結語）與全講結語。",
        "scope_zh": "Jacobi 英譯全文：第一書 8 講 44 課（Jacobi 的講次編號不計已失傳的〈大智〉Mahāparijñā），第二書第一部 1–7 講 25 課、第二部 8–14 講、第三部第 15 講、第四部第 16 講。",
        "excluded_zh": "未收原典（Ardhamāgadhī 俗語）：GRETIL 有 Ousaka 與 Yamazaki 的輸入本（僅第一書），但檔頭聲明「僅供參考，版權依來源檔」，原網站已失效，授權不明，依指派不收（見報告）。Jacobi 的導論與索引不在範圍內。",
        "notes_extra": ["Book I: Jacobi numbers the lectures 1–8 (the lost seventh lecture of the traditional order, "
                        "Mahāparijñā, is not counted), but the closing line of his Lecture 8 reads 'End of the Ninth "
                        "Lecture, called the Pillow of Righteousness'; kept as printed.",
                        "Book II §-numbers: the parenthesised numbers are the ones Jacobi cites as '§' (e.g. 'see II, 1, 1, § 13'); "
                        "plain numbers like '8.' inside some Book II lessons are kept in the text."],
    },
    "kalpa-samacari": {
        "title_zh": "《劫波經・雨季行規》（Kalpa Sūtra, Sāmācārī）",
        "title_orig": "Kappasutta: Sāmāyārī (Kalpa Sūtra: Sāmācārī)",
        "title_en": "The Kalpa Sūtra: Rules for Yatis (Sāmācārī), tr. Hermann Jacobi",
        "branch": "svetambara",
        "affiliation_zh": "白衣派（Śvetāmbara）：《劫波經》為《十誡分》（Daśāśrutaskandha）第八章，屬白衣派正典的斷章（Cheda）部；每年雨季安居節（Paryuṣaṇa）中誦讀。天衣派不承認。",
        "authority_zh": "白衣派傳統歸於跋陀羅巴忽（Bhadrabāhu）；〈行規〉是出家眾雨季安居期間的生活規則。",
        "date_zh": "傳統歸於跋陀羅巴忽（約前 4 世紀）；現存文本於 5 世紀伐臘毘結集時寫定。英譯 1884 年。",
        "unitization_zh": "只收《劫波經》第三部分〈行規〉（Rules for Yatis，Sāmācārī）。Jacobi 以段首數字「1.」–「27.」分條，每條一個單位；行是 Jacobi 括號段號 (1)–(64)（他在注中以 § 引用）。條 27 之後的 §§63–64 與卷末題記另成「結語」單位。",
        "scope_zh": "〈行規〉全部 27 條、§§1–64 與卷末題記。",
        "excluded_zh": "依指派只收〈行規〉；《劫波經》的〈諸勝者傳〉（Lives of the Jinas）與〈長老名錄〉（List of the Sthaviras）不收。原典俗語未收（無授權清楚的電子本）。",
        "notes_extra": [],
    },
    "uttaradhyayana": {
        "title_zh": "《後章經》（Uttarādhyayana Sūtra）",
        "title_orig": "Uttarajjhayaṇa (Uttarādhyayana Sūtra)",
        "title_en": "The Uttarādhyayana Sūtra, tr. Hermann Jacobi",
        "branch": "svetambara",
        "affiliation_zh": "白衣派（Śvetāmbara）正典，列於根本經（Mūlasūtra）；天衣派不承認。",
        "authority_zh": "白衣派傳統視為大雄臨涅槃前的最後說法，共 36 講。",
        "date_zh": "屬早期正典層，各講成書年代不一；現行文本於 5 世紀伐臘毘結集寫定。英譯 1895 年。",
        "unitization_zh": "一講一個單位；超過約 5,000 字元的講在頌界平均切成 .p01、.p02…（標籤註明頌號範圍）。行是 Jacobi 括號印出的頌號，行號為「講.頌」（如 9.22）；第 29 講是散文，括號號碼為節號。",
        "scope_zh": "Jacobi 英譯全部 36 講。",
        "excluded_zh": "未收原典（俗語）：GRETIL 有 Ousaka 與 Yamazaki 輸入本，但授權不明，依指派不收（見報告）。",
        "notes_extra": ["Jacobi does not repeat some verses that are verbatim repetitions (e.g. Lecture 32, 35–99; "
                        "Lecture 36 'Verses 169, 170 = 83, 84'); his summary stands in the text and the line ref is a "
                        "range."],
    },
    "sutrakritanga": {
        "title_zh": "《論說經》（Sūtrakṛtāṅga Sūtra）",
        "title_orig": "Sūyagaḍa (Sūtrakṛtāṅga Sūtra)",
        "title_en": "The Sūtrakṛtāṅga Sūtra, tr. Hermann Jacobi",
        "branch": "svetambara",
        "affiliation_zh": "白衣派（Śvetāmbara）正典十一支之第二支；天衣派不承認這個傳本。",
        "authority_zh": "白衣派視為大雄的教說，正典第二支；內容多為批駁他派學說並陳述出家者的正行。",
        "date_zh": "第一書（多為偈頌）被認為屬較古層，第二書（散文）較晚；現行文本於 5 世紀伐臘毘結集寫定。英譯 1895 年。",
        "unitization_zh": "依 Jacobi 英譯：第一書 16 講，第 1–5 講再分章，一章（或無章之講）一個單位；第二書 7 講。超過約 5,000 字元的單位在頌／節界平均切成 .p01、.p02…。行是 Jacobi 括號號碼，行號為「書.講.章.號」或「書.講.號」。",
        "scope_zh": "Jacobi 英譯全文：第一書 16 講（含各章）與第二書 7 講。",
        "excluded_zh": "未收原典（俗語）：GRETIL 有第一書的 Ousaka 與 Yamazaki 輸入本，但授權不明，依指派不收（見報告）。",
        "notes_extra": [],
    },
}

CHINESE_TITLE_NOTE = ("Chinese titles of the work and its lectures are the curator's renderings of the Prakrit/"
                      "Sanskrit titles and of Jacobi's English lecture titles; these works have no established "
                      "Chinese titles.")


def jacobi_work(wid: str) -> None:
    segs, stats = build_jacobi.segments_for(wid)
    m = JACOBI_META[wid]
    vol = build_jacobi.VOL_OF[wid]
    src = build_jacobi.SRC[vol]
    meta = {
        "id": wid, "title_zh": m["title_zh"], "title_orig": m["title_orig"], "title_en": m["title_en"],
        "collection": "svetambara-agama", "tradition": TRADITION, "system": SYSTEM,
        "branch": m["branch"], "affiliation_zh": m["affiliation_zh"],
        "layer": "primary_text", "genre": "scripture" if wid != "kalpa-samacari" else "monastic_code",
        "authority_zh": m["authority_zh"], "date_zh": m["date_zh"],
        "languages": ["en"], "sources": [src],
        "unitization_zh": m["unitization_zh"],
        "coverage": {"complete": True, "scope_zh": m["scope_zh"], "excluded_zh": m["excluded_zh"]},
        "translation_note_zh": "只有英譯（Hermann Jacobi，《東方聖書》第 %s 卷，公有領域），沒有原典層；主張只能依英譯層，需在介面上標明。中文由整理者依英譯轉述。" % (
            "22" if vol == "22" else "45"),
        "notes": build_jacobi.CLEANING + m["notes_extra"] + [CHINESE_TITLE_NOTE,
                 f"Lines: {stats['lines']}; Jacobi footnotes attached as commentaries: {stats['footnotes']}."],
        **ACQUIRED,
    }
    write_work(meta, segs)
    SUMMARY[wid] = {"segments": len(segs), **stats}


# ============================================================================ main
def fresh(work_ids: list[str]) -> None:
    for wid in work_ids:
        p = ROOT / "data" / "corpus" / "segments" / f"{wid}.json"
        if not p.exists():
            continue
        tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--error-unmatch", str(p)],
                                 capture_output=True).returncode == 0
        if tracked:
            raise SystemExit(f"{p} is tracked by git; refusing to delete it")
        p.unlink()


def main(argv: list[str]) -> int:
    only = [a for a in argv if not a.startswith("--")] or WORKS
    if "--fresh" in argv:
        fresh(only)
    jacobi_sources()
    for wid in ("acaranga", "sutrakritanga", "uttaradhyayana", "kalpa-samacari"):
        if wid in only:
            jacobi_work(wid)
    if "tattvartha" in only:
        import build_tattvartha
        SUMMARY["tattvartha"] = build_tattvartha.build()
    if "ratnakaranda" in only:
        import build_ratnakaranda
        SUMMARY["ratnakaranda"] = build_ratnakaranda.build()
    out = HERE / "build_summary.json"
    old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    old.update(SUMMARY)
    out.write_text(json.dumps(old, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(SUMMARY, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
