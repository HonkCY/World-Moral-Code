# Phase 3 status (live file — read first after any context reset)

Goal (user, 2026-11-19): build the whole original concept (uploaded concept doc 2026-11-08 + 11-10
extension; the Drive link needs login). Theravāda and Confucianism deep and complete; every other
tradition as complete as possible. No samples / prototypes / "future work" as completion criteria.
Autonomous; collect blockers with concrete reasons. No push/remote/deploy; local commits OK.

## Pipeline and commands

| Stage | How | Output |
|---|---|---|
| Corpus | workflow wf_fa226579-2b9 (26 acquisition agents, prompts/v3/acquire-guide.md) | data/corpus/{works,sources,segments}; check `python3 -m cekb corpus-check` |
| Screening (low-density works) | `python3 curation/phase3/make_batches.py --screen <works>` → workflow `curation/phase3/workflows/screen.js` args `{works:{w:count}}` | runs/phase3/screen/ |
| Extraction | `python3 curation/phase3/make_batches.py <works>` (NEVER rebuild a work while its batches run) → workflow `curation/phase3/workflows/extract.js` args `{works:{w:[first,last]}}` or `{batches:[…]}` | runs/phase3/{extract,verify,revise}/ |
| Merge claims | `python3 curation/phase3/merge.py [works]` | data/claims/p3-*.json, data/interpretations/p3-*.json, data/screening/ |
| Analysis per concept | workflow `curation/phase3/workflows/analyze.js` args `{concepts:[…]}`; check `python3 -m cekb check-concept` | runs/phase3/analysis/{concepts,verify,revise}/ |
| Terms / topics / burden | workflows (to write: terms.js, topics.js, burden.js) — guide prompts/v3/analysis-guide.md | runs/phase3/analysis/{terms,topics,burden}/ |
| Merge analysis | `python3 curation/phase3/merge_analysis.py` | data/analysis/*.json, data/ontology/alignments.json, data/topics3.json |
| Stats | `python3 -m cekb stats` | data/analysis/stats.json + CSV |
| Site | `python3 -m cekb site` (static, file://) / `python3 -m cekb serve` (saves reviews + portfolio) | site/ (git-ignored) |

Tools: `python3 -m cekb check-batch|check-screen|apply-patch|check-concept|analysis-check|q`.

## Progress log

- 16:57 acquisition launched (26 groups). By 17:35: Judaism 5 works, Pali sutta 13 works (DN 315, MN 551, SN 1901, AN 1570 segs …), Confucian 10 works (Analects 499 …), xiaojing/xunzi done; Vinaya, commentaries, Bible, Liji, others running.
- 17:22 extraction pilot (avot.b001, mt-deot.b001) launched — wf_56c60df0-392.
- 17:33 screening of 112 Pali batches (wf_50699888-8a8, sonnet) — DISCARDED (read English translations; see AI-use decision).
- 17:39 Confucian extraction launched (184 batches) — wf_81d6d4cc-38d.
- 17:40 Pali screening redone on Pali only (59 batches) — wf_021eac19-166 (yes 2345 / partial 1591 / no 229); Pali extraction DN/MN/Kp/Dhp/Snp (106 batches) — wf_80a32db3-ddc.
- 17:44 INCIDENT: legacy test test_segments_reproducible_from_snapshots rewrote analects/mencius/matthew segment files with phase-1 content only. Fixed the test (temp dir) and corpus.build_segments (merge, never shrink); rebuilt Four Books via curation/phase3/acquire/confucian-four-books/build.py; Bible agent rewrote matthew. Confucian batches that ran check-batch during 17:44–17:50 may have FAILed → rerun failed ones.
- 17:47 pilot mt-deot.b001 extraction OK (13 claims / 7 segs, good quality, ~23 min). Launched: Judaism (85 batches) wf_1d8f1fc5-453; Pali SN+Iti/Ud/Thag/Thig/Vv/Pv (79) wf_9b0f60a8-c63; Pali AN (65) wf_7951f913-104; Vinaya bu/bi/kd (176) wf_62419843-37b.

## Decisions (keep)

- Comparison unit = registry entity with `comparison_system: true` (Theravāda, East-Asian Mahāyāna,
  Tibetan Buddhism separate; Daojia vs Daojiao separate; Hebrew Bible → judaism with
  `also_scripture_of: [christianity]`).
- Segments: phase-1 records immutable; new segments may be line-aligned (`lines` + `line_meta`).
- Phase-3 claim rule (stricter than phase 1): a primary-text claim contains no commentary-layer
  elements; commentators' readings are separate claims linked by `alternatives` (check3 enforces).
- Definition-type sentences ("what counts as 孝") → claim_type virtue_or_character + stance `define`
  (type policy still open for the user, see blockers).
- Revision agents write patches (apply-patch) instead of whole batches.
- Raw downloads in .cache/ (git-ignored); deterministic build scripts in curation/phase3/acquire/.
- site/ and portfolio/ are git-ignored (generated / personal data).

## Blockers / open items for the user

- **AI-use requests on SuttaCentral texts (decided provisionally, reversible).** SuttaCentral politely asks
  that its content not be used "for the creation of datasets for generative AI or similar"; Bhikkhu Sujato's
  (and Brahmali's, Kovilo's) CC0 statements ask that the translations not be used "in any AI-derived
  technologies". Legally CC0/public domain. Decision: AI agents get only the public-domain Pali root (SuttaCentral
  itself states the Pali originals are public domain); the English translations are kept for human reading on the
  site (`ai_input: excluded` in their source records; make_batches strips them). The first Pali screening pass
  (wf_50699888-8a8) had read the English and was discarded and redone on Pali only (wf_021eac19-166); the
  first Pali extraction run (wf_4e04a4e1-87f) was stopped before writing anything. Gray area left for the
  user: the Pali root text and segmentation were downloaded from SuttaCentral's repository.

- Google Drive concept link requires sign-in; used the uploaded copy (same title, 2026-11-08 + 11-10).
- Phase-1 open decisions still open (type policy for definitions, Matthew base text, licensing of a public dataset, human-review sampling).
