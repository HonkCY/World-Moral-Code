# Phase 3 — corpus acquisition guide (for acquisition agents)

You are one of several agents building the corpus of **World Moral Code**, a knowledge base that
collects the ethical teachings of many traditions, keeps every statement traceable to its source
text, and lets a person compare them. Your group's assignment (which works, which sources) is in
your task prompt. This guide is the contract every acquisition agent follows.

Repository: `/run/media/honk/Data/SideProjects/world-moral-code` (run commands from there).
Python: `python3` (no pip installs; stdlib + `jsonschema`, `jinja2`, `requests`, `yaml` are available;
`pdftotext` is installed; `git`, `curl`, `wget`, `jq` are available).

## 1. What you produce

For every work in your assignment:

| File | What |
|---|---|
| `data/corpus/sources/<source_id>.json` | one record per source edition you used (text, translation, commentary) |
| `data/corpus/works/<work_id>.json` | work metadata |
| `data/corpus/segments/<work_id>.json` | the segments (written by `cekb.corpus3.write_work`) |
| `curation/phase3/acquire/<group>/build.py` (+ helpers) | the deterministic script that turns cached downloads into the files above |
| `work/phase3/acquire/<group>.md` | your acquisition report (see §8) |

Raw downloads go to `.cache/sources/<group>/` (git-ignored). **Do not edit any other file** —
not `data/registry.json`, not `cekb/*.py`, not other groups' works. If you need a registry
entity that does not exist (an interpreter, an interpretive community, a translator community),
use the id you would like and list it under "Registry additions requested" in your report
(the coordinator adds them). Check `data/registry.json` first; many already exist.

## 2. Hard rules

1. **Verbatim text only.** Every character in a segment must come from a downloaded source.
   Never type, complete, "correct" or translate text from memory, and never let a model generate
   text. Allowed cleaning: stripping markup, footnote/apparatus markers, page numbers, line-break
   hyphenation, and whitespace normalisation. Record every cleaning step in the work's `notes`.
2. **Licence first.** Before using a source, find its licence statement on the source's own site and
   record it (`license`, `license_url`, `redistributable`). Preference order: public domain / CC0 /
   US-government / CC BY / CC BY-SA / UK OGL > CC BY-NC (allowed: this is a personal,
   non-commercial project — set `redistributable: "non_commercial"`) > unclear. **Do not use
   in-copyright translations** whose terms forbid reuse; use the original-language text alone, or a
   public-domain translation. Classical originals (Pali, Classical Chinese, Sanskrit, Biblical
   Hebrew/Greek, Classical Arabic, Latin, Greek …) are public domain, but a *digital edition* may
   carry terms — record them. If a licence is unclear, say so (`"unclear"`) and explain in the report.
3. **Be polite to servers.** User-Agent `cekb-corpus-fetcher/0.3 (personal non-commercial research)`.
   At least 1 s between requests to the same host; prefer bulk downloads (git sparse clone, zip,
   API dumps) over page-by-page scraping; cache everything and never re-download what is cached;
   respect robots.txt. Never send any personal information anywhere.
4. **Committed segments are immutable.** `data/corpus/segments/analects.json`, `mencius.json` and
   `matthew.json` already contain 15 phase-1 segments that claims depend on. `write_work()` carries
   existing records over unchanged — you must use it, and you must not change those records' ids
   or text. New segments must not overlap them: split your passages around them if necessary.
5. **Deterministic.** `build.py` must regenerate identical output from the cache. No randomness,
   no timestamps inside segments (put dates in source records).
6. **Completeness is measured, not assumed.** Your assignment says what "complete" means for each
   work. If you cannot get all of it, set `coverage.complete: false` and state exactly what is
   missing and why (`coverage.excluded_zh`). Never silently drop parts.

## 3. Unitization (how to cut a work into segments)

A segment is the smallest unit a reader would cite and that a claim can rest on: a chapter/章 of
the Analects, a short sutta, a section of a long sutta, one Vinaya rule (with its parts), a Bible
pericope, a group of Qur'an verses on one theme (rukūʿ), a group of Gītā verses, one chapter of an
Enchiridion, one recommendation of a guideline.

* Follow the source's own structure (章, sutta, verse numbering, paragraph numbers, headings).
* Size targets: Classical Chinese ≤ ~1,500 characters of original text per segment; alphabetic
  scripts ≤ ~5,000 characters of original. Split longer units at paragraph/section boundaries
  into numbered parts (`.p01`, `.p02`, …) and keep the parent in `group`. Very short units
  (a single maxim) are fine.
* Do not merge unrelated passages to reach a size.
* The rule must be written down in the work's `unitization_zh` (Traditional Chinese, 1–4 sentences)
  so a reader knows how the work was cut.
* `context`: the heading path above the segment (e.g. `["Majjhima Nikāya", "Mūlapaṇṇāsa",
  "Gahapativagga"]`), in the source's language or English.

## 4. Ids

* Work ids: lowercase ASCII with hyphens, prefixed by language/tradition when helpful:
  `pli-mn`, `pli-vin-bu`, `lzh-xunzi`, `liji`, `gita`, `quran`, `enchiridion`, `who-pa-2020` …
  Keep existing ids `analects`, `mencius`, `matthew`.
* Segment ids: `<prefix>.<locator>` using only `A-Z a-z 0-9 . _ -`, stable, human-readable,
  zero-padded so they sort: `analects.04.15`, `mencius.4A.27`, `pli.mn41.p02`, `pli.an4.61`,
  `quran.002.r23`, `gita.02.47-50`, `liji.01.012`, `matthew.05.13-16`.
  Existing phase-1 patterns must be continued for those works.
* Globally unique across all works (`corpus-check` verifies this).

## 5. Segment format

Use **line-aligned** segments when the source has fine-grained numbering (Pali segments, Bible
verses, Qur'an verses, numbered maxims):

```json
{"id": "pli.mn41.p02", "work": "pli-mn", "label": "MN 41 Sāleyyaka Sutta §2",
 "label_zh": "中部 41《薩羅村婆羅門經》第 2 節", "tradition": "buddhism", "system": "theravada",
 "locators": {"conventional": "MN 41:7–14", "suttacentral": "mn41:7.1–14.3"},
 "group": "pli.mn41", "context": ["Majjhima Nikāya", "Mūlapaṇṇāsa", "Cūḷayamakavagga"],
 "line_meta": {"o":  {"role": "original",    "lang": "pli", "source_id": "sc-pli-ms"},
               "en": {"role": "translation", "lang": "en",  "source_id": "sc-en-sujato"}},
 "lines": [{"ref": "mn41:7.1", "o": "Tividhaṁ kho, gahapatayo, kāyena …", "en": "Bodily misconduct …"}]}
```

Otherwise store whole texts (phase-1 style):

```json
{"id": "xunzi.01.03", "work": "xunzi", "label": "荀子・勸學 第3段", "tradition": "confucianism",
 "system": "confucianism", "locators": {"conventional": "勸學 3"}, "group": "xunzi.01",
 "texts": [{"role": "original", "lang": "lzh", "source_id": "ws-xunzi", "text": "……"},
           {"role": "translation", "lang": "en", "source_id": "dubs-1928", "text": "……"}]}
```

* Language codes: `lzh` Classical Chinese, `zh-Hant` modern Chinese (traditional), `pli` Pali,
  `sa` Sanskrit, `pra` Prakrit, `hbo` Biblical Hebrew, `he` (post-biblical) Hebrew, `grc` Ancient Greek,
  `la` Latin, `ar` Arabic, `pa` Punjabi/Gurmukhi, `ta` Tamil, `ae` Avestan, `pal` Pahlavi,
  `bo` Tibetan, `en`, `de`, `fr`.
* Commentary printed with the text (e.g. Zhu Xi's 集注 interleaved with the Analects) goes in
  `commentaries`, never into the original:
  `"commentaries": [{"interpreter_ref": "zhu-xi", "source_id": "ws-lunyu-jizhu", "lang": "lzh",
  "blocks": ["…", "…"], "layer": "tradition_commentary"}]`.
* If a translation is not aligned at line level, give it as a separate `texts` entry.
* `label` in the source language or English; `label_zh` in Traditional Chinese (book/chapter
  names in their usual Chinese form; if no usual Chinese form exists, transliterate and keep the
  original in `label`).

## 6. Work metadata (`data/corpus/works/<id>.json`)

```json
{"id": "pli-mn", "title_zh": "中部", "title_orig": "Majjhima Nikāya", "title_en": "Middle-Length Discourses",
 "collection": "pali-tipitaka", "tradition": "buddhism", "system": "theravada",
 "layer": "primary_text", "genre": "scripture",
 "authority_zh": "上座部視為佛語（三藏・經藏）。",
 "date_zh": "內容形成約前 5–前 3 世紀，口傳；前 1 世紀於斯里蘭卡寫定。",
 "languages": ["pli", "en"], "sources": ["sc-pli-ms", "sc-en-sujato"],
 "unitization_zh": "短經一經一單位；長經依 SuttaCentral 段落編號在主題轉換處切成數節（每節約 2,000–5,000 字元）。",
 "coverage": {"complete": true, "scope_zh": "全部 152 經", "excluded_zh": null},
 "translation_note_zh": "英譯為 Bhikkhu Sujato（2018，CC0）；中文由整理者依巴利文與英譯轉述。",
 "notes": ["Pali text: Mahāsaṅgīti edition as published by SuttaCentral (bilara-data, commit …)."],
 "acquired_by": "agent:<your model id>", "acquired_at": "2026-11-19",
 "script": "curation/phase3/acquire/pali-sutta/build.py"}
```

* `layer`: `primary_text` for root texts (scripture, classics, philosophical works, law codes,
  declarations); `tradition_commentary` for commentaries, catechisms and other works whose role is
  to interpret another work inside a tradition (set `commentary_on` and `interpreter`);
  `guideline` for public-health guidelines.
* `genre`: one of scripture, classic, commentary, catechism, law_code, monastic_code, philosophy,
  wisdom, liturgy, morality_book, declaration, professional_code, guideline, other.
* `system` must be a registry entity with `comparison_system: true` (see `data/registry.json`);
  `tradition` must be an entity of kind `tradition`. Your task prompt gives both.

## 7. Source records (`data/corpus/sources/<id>.json`)

```json
{"id": "sc-en-sujato", "title": "Bhikkhu Sujato, translations of the Sutta Piṭaka (SuttaCentral)",
 "urls": ["https://github.com/suttacentral/bilara-data/tree/published/translation/en/sujato/sutta"],
 "retrieved_at": "2026-11-19", "version": "bilara-data published@<commit sha>",
 "sha256": {"<file or archive>": "<hash>"}, "edition": "SuttaCentral Bilara edition",
 "translator": "Bhikkhu Sujato", "language": "en",
 "license": "CC0 1.0 (public domain dedication)",
 "license_url": "https://github.com/suttacentral/bilara-data/blob/published/LICENSE.md",
 "redistributable": "yes", "attribution": "Bhikkhu Sujato / SuttaCentral",
 "notes": []}
```

Use one record per edition (not per file). Hashes: hash the archive or a deterministic
concatenation of the files you used; say which in `notes`.

## 8. Helpers (`cekb/corpus3.py`)

```python
import sys; sys.path.insert(0, "/run/media/honk/Data/SideProjects/world-moral-code")
from cekb.corpus3 import write_source, write_work, safe_id, segment_display
write_source(src_dict)                 # validates + writes data/corpus/sources/<id>.json
write_work(work_meta, segments)        # validates meta, carries over existing records, writes both files
```

Then run `python3 -m cekb corpus-check <work ids…>` until it reports **0 errors**. Warnings about
long segments mean you should split further unless the unit is genuinely indivisible (say why in
the report). Also spot-check your output by printing a few segments with `segment_display()` and
comparing them against the source page.

## 9. Report (`work/phase3/acquire/<group>.md`, Traditional Chinese or English)

1. Works and segment counts; what "complete" meant and whether it was reached.
2. Sources: URL, edition/version, licence and where the licence was stated.
3. Unitization rules and any judgement calls.
4. Cleaning steps; known text problems (OCR errors, missing passages, misalignments).
5. Registry additions requested (JSON list of entities: id, kind, name_zh, name_en, community/part_of).
6. Anything the coordinator must decide.

Your final answer must be short (the coordinator reads files, not prose): the JSON object your task
prompt asks for.
