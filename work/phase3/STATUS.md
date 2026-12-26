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

- 17:52 Confucian workflow restarted (resume) with the Four Books only (analects, mencius, daxue, zhongyong) —
  wf_81d6d4cc-38d / task w3xciuhaj. jinsilu, chuanxilu, dizigui, zhuzi-jiaxun, xiaojing, xunzi were still being
  rewritten by their acquisition agents after batching → rebuild their batches after those groups finish, then run.
  RULE: only batch works whose acquisition group has finished (journal "result" line).
- 17:50 Bible screening (201 batches, translation-only display) — wf_20d66e00-e1d.
- 17:51 commit 511ce86 (foundations + finished corpus groups).
- 17:57 Bible screening done (yes 1706 / partial 2251 / no 845). Bible extraction batches: CUV excluded from agent input
  (efficiency + unclear licence of the 1988 revision; still shown to readers); budget 75k, ≤12 'yes' segments per batch
  → 219 batches. Launched OT wf_07117b47-9a7 (w6v75flpm) and NT+deuterocanon wf_44cb6fd4-1ff (w3ea8gpkf).
- 17:58 Pali commentary acquisition done (10 works, 4,722 segs; VRI CSCD: non-commercial, attribution). Screening of
  commentaries + Milindapañha (158 batches) — wf_00ec9020-0ce (wwmkcbmrv). pli-vism (40 segs) not screen-first.

- 18:0x Neo-Confucian extraction (66 batches) wf_070e54d5-ff8 (wx3zuovkp); Xiaojing+Xunzi (54) wf_991316f8-a39 (w93xsi3vw).
- 18:0x Commentary/Mil screening done (yes 1754 / partial 2069 / no 859). Commentary extraction (424 batches; context = commented
  sutta, Pali only): wf_d388b688-bb5 (wbgifjfn2: att-dn, att-kp, att-pm, vism, mil), wf_1dd9b8f6-325 (w0niopwgx: att-mn, att-snp),
  wf_54e9ab3c-e5f (wnr87lnbp: att-an, att-sn, att-dhp).
- 18:1x Liji: 1703 segs; screening (yes 1024 / partial 545 / no 134); extraction 150 batches wf_050908b6-71e (wha7o1oxq).
  Liji open items for the user: 〈緇衣〉 uses Wikisource's excavated-text-collated version (5 marked changes); Zheng Xuan
  commentary absent for 43 chapters (interleaved transcription); Legge (sacred-texts) non-commercial.
- 18:2x East-Asian Mahāyāna (fanwang, sifen-bhiksu, sifen-bhiksuni, youposai; CBETA CC BY-NC-SA 3.0 TW) 42 batches wf_02a32583-340 (wds5ax0k7).
- 18:3x Hinduism (gita, manu, apastamba-ds, gautama-ds, yoga-sutra+Vyasa, upanisads tait/isa/brhad5, vidura-niti) 89 batches
  wf_280d5a8d-c6a (w7y77xo8a). Open: BORI critical-edition e-text licence unclear (Gita, Vidura-nīti); Woods OCR unproofed.
- 18:3x Christian interpretation: aquinas-st, didache, luther-sc, roman-catechism, wesley, westminster-lc/sc → 78 batches
  wf_c66a7b95-bd7 (wc1ogorue); chrysostom-matthew screening wf_de397a6d-42c (w984axhmp) → extract after.
  Open: OCR multi-witness collation (Roman Catechism, Wesley, Chrysostom); CCEL non-commercial; Latin Summa not included
  (Corpus Thomisticum all rights reserved); Luther German lacks preface/household table.
- 18:4x Chrysostom extraction 21 batches wf_2d47714a-e01 (wnrazl7dm). Mozi+Hanfeizi 56 batches wf_8618ddff-299 (wa55r5a7y);
  open: Mei 1929 English PD only in the US (Taiwan protected to 2047).
- 18:4x Daoism: daodejing(+Wang Bi, Heshang Gong, Legge), ganying, gongguoge, liaofan, yinzhiwen → 32 batches wf_85976409-ec0
  (w3wb4vpq6); zhuangzi screening wf_160cb115-1d3 (w7lrf1636) → extract after. Open: Cheng Xuanying sub-commentary not
  included; Legge (sacred-texts) non-commercial; 了凡四訓 syncretic, filed under daojiao.
- Pending tools: proposals.js (after extraction), analyze.js, terms.js, topics.js, overviews.js, audit.js (+ audit_sample.py).
  progress: python3 curation/phase3/progress.py [--check]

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

## 2026-11-26 extraction guide v3.1

- Measured on 384 extracted / 203 verified batches: 65 % ok, 34 % minor, 0.7 % major; top issues = commentary leaking into
  primary-text claims (stances/principle/speaker), false consequences/reasons, over-mapped concepts, too-strong types.
  Extract agent ≈ 75k output + 1.06M cache-read per batch; verify (Sonnet) ≈ 3–4k, revise ≈ 6k → extraction dominates.
- Changes: guide §4.1 (common errors with negative examples); stances 1–3 (was 1–4); commentary-reading claims must use
  speech_act.mode commentary (primary-text claims must not); tradition/system/provenance filled by
  `check3.fill_defaults` (also in apply-patch: edited / curator_added); agents fix check failures by local edits.
- New rules are ERRORS for agents (CLI check-batch) and WARNINGS in merge/progress (`strict=False`), so batches written
  under v3.0 still merge. Old guide: scratchpad backup only; git history has it.
- Trial v3.1 (8 batches re-extracted to runs/phase3/trial-v31, not merged): ok 56 % → 64 %, chars/claim −21 %,
  speaker issues 8 → 0; stance-fit issues unchanged (29 → 33) → added boundary notes (▸) for the 38 most mis-assigned
  concepts (curation/phase3/scope_notes.py → concepts.json scope_note_zh + ontology-list.md) and a `define` note;
  revise agents may mark stance-only minor findings `deferred` (re-examined in per-concept analysis).
- 2026-11-26 run wf_0e7c08e8-7b6 (Pali, 55→59 %): 34 new extractions under v3.1 + notes, 62 verifications of v3.0
  extractions, 0 revisions. LESSON: the workflow scheduler runs earlier stages first (all extract, then verify, then
  revise), so ordering the batch list does not prioritise revise-only batches. Under a tight budget, run revise-only
  batches in their own workflow. The 34 v3.1 extractions are not verified yet (no quality data for the notes).

## 2026-11-27/28 Codex subscription + API run

- Harnesses: extraction = Codex CLI on the ChatGPT subscription (`curation/phase3/codex/run.py` → `extract_one.sh`, coordinator
  note `codex/note.txt`, per-work notes `codex/notes/<work>.txt`); verification = Sonnet 5.5 single call on the Anthropic API
  (`api/pipeline.py`); revision = pi agent in bubblewrap on both APIs (`api/revise_one.sh pi`, router `api/revise_router.py`,
  Opus 5.5 / gpt-5.6-terra) or Codex on the subscription (`revise_one.sh codex-sub`, `codex/revise_sub.py`).
  Claude Code cannot use the API credits ("Credit balance is too low" while the SDK works). pi 0.73.1 lacks Claude 5.5 /
  GPT-5.6 → `~/.pi/agent/models.json` adds them; Claude models run with pi thinking off (pi sends thinking.enabled).
- Every API call is costed in `work/phase3/api_ledger.jsonl`. Ledger at stop: Anthropic $141.76 (Console showed $146.18,
  ledger ≈ 3 % low), OpenAI $139.30 (credit balance left $27.41, expires 2026-12-15).
- Trial (same Sonnet verifier, 3 batches): Claude agent > Codex agent ≈ Opus single call > terra/sol single call. Codex
  over-splits and turns descriptions of custom into "require"; the coordinator note halves claims and majors on liji.
- Result: 1,006 / 1,853 batches extracted + verified + revised; 127 verified not revised; ~700 not extracted (Codex burn 2 running).
- Open: 3 verifications with broken JSON to redo (liji.b141, jinsilu.b008, pli-sn.b027); Codex extractions after the API caps
  are unverified. Codex usage: `curation/phase3/codex/usage.sh` (max over sessions of the last 15 min).

## Public repository (github.com/HonkCY/World-Moral-Code)

Pushed by the user's request (2026-11-28). Not published (see .gitignore): agent/API transcripts, and the segment files of
works whose texts may not be redistributed — rehat-maryada (© SGPC), gita and vidura-niti (BORI e-text via GRETIL,
"reference only"), mozi (Mei 1929 English, not public domain in Taiwan), chuanxilu (Henke 1916, translator's death year
unknown) — plus all run outputs of rehat-maryada, gita and vidura-niti. Still published, for the user to decide:
sefer-hamitzvot (Nataf English, Sefaria lists no licence; already in history), non-commercial texts (CBETA, GRETIL
CC BY-NC-SA, CCEL, VRI), SuttaCentral English translations (CC0, with the translators' request not to use them for AI).

## 2026-12-03/04 Claude subscription burn (weekly quota 29 % → 94 %, reset 12/4 08:00)

- Usage read by `curation/phase3/usage_guard.sh` (idle Haiku CLI session `screen -S wmc-usage` in ~/.claude/usage-probe, statusline
  writes ~/.claude/state/rate_limits.json; log work/phase3/claude_usage.log). Burn ≈ 0.033 % per Sonnet verify, 0.034–0.064 % per
  Opus revise, ≈ 0.25 % per Opus extraction; 30–40 parallel agents burned ~35 %/h.
- Tier 1 (all done, 0 failures): Sonnet verification of the 490 Codex extractions, Opus revision of every verified-unrevised batch
  (incl. the 100 left by the API run), Claude re-extraction of daodejing.b020, gongguoge.b002, aquinas-st.b029,
  luther-small-catechism.b002/b003. **All 1,853 batches are now extracted, verified and revised (or verified clean).**
  Lesson: the workflow scheduler finishes a stage before the next, so split verify and revise-only work into separate
  workflows (each workflow is capped at 10 agents).
- Tier 2 (second review round, `workflows/xrevise.js`): Opus resolved the Codex cross-verification findings on 217 of 241
  Claude-extracted batches (2,426 fixed, 158 rejected, 210 deferred stance notes, 654 missing claims added). The first revision is
  kept as `revise/<w>/<b>.r1.json`; the second-round patch and resolutions are `<b>.x.patch.json` / `<b>.x.resolutions.json`;
  `<b>.json` is now the second revision. Left: 24 batches in work/phase3/xrevise_todo.json.
- Not started: Sonnet second verification + revision of the 271 Claude-extracted batches without a Codex cross-verification
  (work/phase3/verify2_todo.json; xrevise.js with findings "verify2").
- TODO before merging: merge.py reads only verify/<b>.json + <b>.resolutions.json for verification verdicts; teach it the second
  round (xverify|verify2 findings + <b>.x.resolutions.json).

## 2026-12-10 Codex burn 3 (weekly quota 20 % → 98 %, 14:45–15:32, reset 15:36)

- Codex cross-verification (`codex/xverify.py` → `xverify_one.sh`, 90 + 30 parallel) of 1,037 revised batches: all 271
  Claude-extracted batches that had none (replaces the planned Sonnet "verify2" pass; verify2_todo.json removed) and 766
  Codex-extracted, Claude-revised batches (Pali and Chinese first). Findings: 22,135 ok, 6,532 minor, 1,803 major, 3,253 missing.
  xverify/ now means "Codex verification of the revised batch", whatever model extracted it. 0 failed jobs.
- Not yet cross-verified: 570 batches (work/phase3/xverify_todo.json). Second-round revision (`workflows/xrevise.js`,
  findings "xverify") is pending for these 1,037 plus the 24 in xrevise_todo.json.
- Fix: `codex/usage.sh` spawned one python per session log on every call (120 workers → load 42, workers starved);
  now one grep pass plus a 20 s cache (work/phase3/codex_usage_cache.log). At 120 parallel jobs Codex burns ≈ 3 %/min,
  ≈ 0.11 % per verification; stop launching ≈ 6 % before the target, in-flight jobs add that much.

## 2026-12-10/11 Claude burn + reset ticket (29 % → 96 %, ticket reset 23:45 → 0 % → 96 %; week still resets 12/11 08:00)

- The 12 missing works are in: Codex extracted (`codex_extract` via `extract_one.sh`, 80 parallel, ≈ 0.15 % Codex per batch,
  Codex weekly 3 → ≈ 50 %); Sonnet screened quran, riyad-salihin and the rest of zhuangzi first (53 screen batches, 2.5 min).
  Claude verified + revised all 292 batches (0 failures) and merged them: quran 44 batches / 3,013 claims, riyad-salihin 74 /
  2,414, zhuangzi 124 / 1,703, nawawi40 142, rehat-maryada 280, japji 63, sukhmani 356, acaranga 706, sutrakritanga 661,
  uttaradhyayana 715, kalpa-samacari 53, enchiridion 112.
- `make_batches.py`: `ALPHA_SOURCE = {"riyad-salihin"}` — its zh-Hans translation made it count as CJK (one hadith per batch,
  185 batches); with the alphabetic budget it is 74. Zhuangzi's second part was appended (b042–b124) without rebuilding b001–b041
  (scratchpad `mb_append.py` logic: exclude segments already batched, continue the numbering, append to the manifest).
- `cekb/check3.py`: after a merge, every interpretation of an already merged batch was reported as "already exists in the
  knowledge base" (merged p3 records carry no `_batch`); a merged p3 interpretation whose segments lie inside the batch is now
  treated as the batch's own. This had made 12 Confucian second-round revisions report FAIL although they were fine.
- Second review round now covers the corpus: of 2,145 batches, 2,083 have a second revision (`<b>.x.resolutions.json`),
  40 had no findings in the second check, 4 were clean in round 1, 18 remain (work/phase3/xrevise_todo.json: westminster-lc/sc,
  wisdom, yoga-sutra, zechariah, zephaniah — findings in runs/phase3/xverify). Second checks: Codex xverify for 1,062 batches,
  Sonnet verify2 (runs/phase3/verify2) for the 570 never cross-verified + the 292 new ones (xverify_todo.json removed).
  Costs (Claude weekly %): Sonnet verify2 ≈ 0.025, Opus revise2 ≈ 0.05, first verify ≈ 0.033, first revise ≈ 0.05 per batch;
  ≈ 35–50 %/h with 50–80 agents.
- Per-concept analysis pilot (`workflows/analyze.js`) on consumption.alcohol, speech.lying, life.killing_humans,
  life.killing_animals, family.filial_piety: 0 failures, 180 clusters, 5 comparisons, 76 typed conflicts, ≈ 0.4–0.5 % per
  concept (analyze + Sonnet check + revise). Merged with `merge_analysis.py`.
- Finding from the pilot: concept tagging is incomplete across concepts — e.g. Quran 4:43 (no prayer while intoxicated) is tagged
  only worship.prayer, the hadith on the drinking penalty only justice.punishment, so consumption.alcohol has 3 Islamic claims.
  Before the full analysis run, add a concept-tag completion pass (secondary concepts per claim), then rerun the pilot concepts.
- TODO (unchanged): merge.py does not yet record second-round verdicts in provenance.verification.
- The pilot analyses predate tonight's second-round revisions (claims added/renamed/retagged), so `merge_analysis.py` now
  rejects them (unclustered new claims, unknown ids); data/analysis is empty again. Raw pilot outputs stay in
  runs/phase3/analysis/. Rerun the pilot (≈ 2.5 %) after the concept-tag pass.

## 2026-12-11 Codex tickets (×3), Fable round 3, concept-tag pass, GitHub Pages

- Codex cross-verification (`xverify.py`, 120 parallel) of the 862 batches never checked by Codex (570 + the 292 new ones):
  0 failures. Second Codex look at 1,226 already twice-reviewed batches started (`XVDIR=xverify2`, runs/phase3/xverify2,
  ≈ 130 done; list work/phase3/xverify2_list.json). `xverify.py` now takes `XVDIR` / `XVSCRIPT`; `usage.sh` reads the
  newest session (after a reset the old max-over-15-min kept the pre-reset figure).
- Concept-tag completion pass (Codex, `codex/retag_one.sh` → runs/phase3/retag/<w>/<b>.json, checked by `retag_check.py`):
  2,007 of 2,141 batches (134 left: work/phase3/retag_todo.json), ≈ 0.057 % Codex per batch. Applied with
  `curation/phase3/apply_retag.py` (validates each addition against the current batch, backs up `<b>.pretag.json`,
  re-checks, logs `<b>.applied.json`): 42,378 stances added, 59 skipped. `cekb/check3.py` MAX_STANCES 3 → 4.
- Round 3 (`workflows/xrevise.js` now takes `round`, `model`, `verifyModel`; round 3 = base `<b>.r2.json`, writes
  `<b>.y.patch.json` / `<b>.y.resolutions.json`, verify dir runs/phase3/verify3): Fable resolved the Codex findings on 641
  of 862 batches; 221 left in work/phase3/xrevise3_todo.json. Fable counts toward the general weekly limit and may use at
  most half of it ("You've hit your Fable limit" at ≈ 50 %); a Fable reset ticket reset the general weekly figure too.
- `analyze.js` takes `model` / `checkModel`.
- GitHub Pages: `cekb/site3.py` shard mode (`WMC_CLAIM_SHARDS=512`): claim pages are rendered with the same template into
  data/claim-shards/<n>.json.gz (FNV-1a of the id, same function in assets/app3.js `WMC.claimShard`), shown by
  claim.html?id=… (assets/claim-loader.js, DecompressionStream). Site 1.2 GB → ≈ 0.4 GB. `.github/workflows/pages.yml`
  builds from the repository and deploys (fails above 950 MB). The local site keeps one file per claim.

## 2026-12-16 Claude burn on Max 5x (Sonnet), rounds 2–3 and concept tags complete

- The user is on Max 5x now. 01:12: seven workflows of Fable agents (~70 at once) took the 5-hour window from 3 % to 100 % in
  about a minute (weekly 0 → 15 %); nearly every agent died on "You've hit your 5-hour limit". Kept what finished (round 3:
  38 batches; round 2: 6; retag: 26 valid proposal files), restored the interrupted batches from their `.r2.json` / `.pretag.json`.
  From now on burns use Sonnet in measured waves (`usage_guard` reads `five_hour`; scratchpad guard5.sh stops at a 5h limit).
- 10:49–11:05, Sonnet, one 5-hour window (1 → 68 %, weekly 15 → 24 %): round 2 finished (last 12 batches; the second
  review round now covers every batch), round 3 finished (183 batches; xrevise3_todo.json empty), concept-tag pass finished
  (`workflows/retag.js`, the Claude counterpart of `codex/retag_one.sh`; 108 batches; retag_todo.json empty). 0 failures.
  Rough 5h-window cost on 5x: Sonnet retag ≈ 0.1 %, Sonnet round-3 revision ≈ 0.25–0.4 % per batch; 5h 100 % ≈ 13 % weekly.
- Round 2 rebuilds `<b>.json` from `<b>.r1.json`, which dropped tags added by the concept-tag pass; `apply_retag.py` re-adds
  them (re-runs now keep the earlier `<b>.applied.json` record) — rerun it for a work after any revision that starts from an
  older base.
- Merged all 165 works (0 failures). Pilot concepts after the merge: consumption.alcohol 492 claims, speech.lying 881,
  life.killing_humans 1,179, life.killing_animals 647, family.filial_piety 924. The stale 12/10 pilot analyses were moved to
  runs/phase3/analysis/pilot-2026-12-10/.
- Per-concept analysis rerun on the final data (Sonnet analyse + Sonnet check + Sonnet revision, `analyze.js` with
  model/checkModel "sonnet"): the five pilot concepts plus property.theft, speech.deception, self.integrity,
  generosity.poor, relationships.enemies, generosity.helping — 11 concepts, 0 failures, all pass check-concept. ≈ 2 % of the 5-hour
  window per concept on 5x (≈ 15–20 min each).
  `merge_analysis.py`: clusters 329, comparisons 11, conflicts 159, terms 0, term comparisons 0, burden 0, topics 0; problems 0; check errors 0
- Window ended the run at 5h 91 % / weekly 27 % (12:15). Next: the remaining 226 concepts (largest first need care —
  worship.devotion 2,695, self.diligence 2,307 claims may be too large for one analysis agent), then topics/terms/overviews.

## 2026-12-17 Claude 5-hour window (Sonnet): per-concept analysis 11 → 62 concepts

- 21:19–22:40, Sonnet analyse + check + revision (`analyze.js`, model/checkModel "sonnet"), 49 more concepts chosen by
  cross-system coverage (systems with ≥ 5 claims), ≤ 1,200 claims each; 0 failures, all pass check-concept.
  5h window 2 → 91 %, weekly 28 → 40 %; ≈ 1.8 % of the window per concept, 40 concepts in parallel ran ≈ 2 %/min.
- `merge_analysis.py`: 60 concepts, 1,651 clusters, 60 comparisons, 834 typed conflicts, 0 problems; then
  justice.capital_punishment and consumption.fasting (window ended at 5h ≈ 95 %, weekly 41 %).
- Queue for the next runs (scratchpad list, rebuild with the same ranking): 160 ontology concepts left; 17 concepts have
  more than 1,200 claims and need a split plan before analysis.

## 2026-12-23 Claude 5-hour window (Sonnet 5.6): per-concept analysis 62 → 138 concepts

- The user asked for Sonnet 5.6: the workflow alias 'sonnet' still resolves to claude-sonnet-5-5, so `analyze.js` runs with
  model/checkModel "claude-sonnet-5-6" (the first 5.5 launch was stopped before it wrote anything).
- 19:27–20:45, 76 concepts (analyse + check + revision), 0 failures, all pass check-concept. 5h window 24 → 87 %,
  weekly 18 → 26 %; ≈ 0.85 % of the window per concept, ≈ 1 %/min with 30–65 agents.
- Large concepts (> 1,200 claims, 17 of them): `curation/phase3/big_concept.py` (parts by work ≤ 800 claims, part
  coverage check, assembler that builds the concept file from a synthesis plan) + `workflows/analyze_big.js`
  (parts → synthesis → check → revision). 82 ordinary concepts and the 17 large ones remain.
- `merge_analysis.py`: clusters 3471, comparisons 138, conflicts 1618, terms 0, term comparisons 0, burden 0, topics 0; problems 0; check errors 0

## 2026-12-23 evening: all 237 concepts analysed; term alignments (Sonnet 5.6, Full reset ticket)

- 21:52 (new 5-hour window): the 82 remaining ordinary concepts with `analyze.js` (9 workflows, 0 failures, 82/82 revisions
  pass check-concept) and the 17 large concepts with `analyze_big.js` (44 parts → synthesis plan → assembler → check →
  revision; 17/17 done, 0 failures). Two-part concepts cost about as much as 1.7 ordinary concepts (≈ 0.6 M subagent tokens).
- 23:02 the user pressed the "Full reset" ticket (5h window and weekly both back to 0 %; weekly still resets 12/25 08:00);
  the running workflows were not stopped and finished normally.
- `terms.js` (now takes `model`): 14 traditions, 504 core terms with SKOS mappings; 14 term families, 40 cross-tradition
  term comparisons; all checks OK.
- `merge_analysis.py`: clusters 6051, comparisons 235, conflicts 2496, terms 504, term comparisons 40; problems 0; check errors 0.
- Running: `overviews.js` (14 traditions) and `topics.js` (11 question groups, 8 burden families), both with Sonnet 5.6.
- 23:36 `overviews.js` 14/14 OK; `topics.js` 43 question topics (11 groups) + 28 burden scenarios (8 families), all OK.
  Re-merge: clusters 6051, comparisons 235, conflicts 2496, terms 504, term comparisons 40, burden 28, topics 43, overviews 14;
  problems 0, check errors 0. `python3 -m cekb stats` re-run (stats.json was from 12-11; now has conflict and burden sections).
- Independent sample audit (`audit_sample.py` seed 20261119: 24 per system, 60 for Theravāda and Confucianism = 408 claims;
  `audit.js` now takes `model`, run with claude-sonnet-5-6, which neither extracted nor verified any claim): correct 292,
  minor 109, major 7 (1.7 %, 95 % CI 0.8–3.5 %; weighted by system size ≈ 0.4 % major, 26 % minor). Summary:
  `curation/phase3/audit_summary.py` → data/analysis/audit3.json, shown on the site's audit page (which also no longer
  claims that only Claude models were involved). Most common problem: concept/stance tags (63 of the 116 flawed claims).
  6 of the 7 majors are inverted stance directions where the text condemns the ABSENCE of a virtue ("良朋勝友不交，設為一過"
  tagged friendship + condemn) — concentrated in the Daoist ledgers (gongguoge, ganying). Next: a targeted stance-direction pass.
- Stray agent scratch files in the repo root (manu.02.225-236.c, social.ritual_propriety,…) deleted, never committed.

## 2026-12-24 Stance-direction pass (the audit's main finding)

- `curation/phase3/stancefix.py` + `workflows/stancefix.js` (Sonnet 5.6). Round 1 candidates: every phase-3 stance whose
  direction is opposite to its concept's usual direction (≥ 85 % of the concept's stances on one side) + every stance of
  the Daoist ledgers = 3,434 stances in 143 groups. Decisions: 1,407 changed, 2,022 kept (all 6 audit majors among the
  changes), 4 skipped (batch stance differed from the KB). Typical inversions: hypocrisy condemned → tagged
  self.integrity: condemn; Sabbath-breaking condemned → worship.holy_days: prohibit; "不交良友為過" → friendship: condemn.
  Applied to runs/phase3/revise (backups <batch>.prefix.json; pli-att-pm.b024 had no revision and was copied from extract,
  its verification had no issues). merge.py + merge_analysis: concept analyses still pass (only stances changed, never
  concepts): problems 0, check errors 0.
- Cluster `polarity` is the polarity of the norm sentence ("不得分裂僧團" = negative), not the stance toward the concept, so
  736 cluster memberships whose new stance is positive inside a "negative" cluster are not by themselves errors.
- Round 2 (concepts ≥ 75 % one-sided, stances not yet reviewed): 3,096 stances in 129 groups, running; agents may add
  "concept_doubt_zh" where the concept itself is wrong (stance kept).
- Round 2 (concepts ≥ 75 % one-sided; 3,096 stances): 1,589 changed, 1,507 kept. Round 3 (semantic valence: Sonnet 5.6
  classified the 237 concepts as naming a good (100) / a bad (26) / a neutral domain (111), work/phase3/concept-valence.json;
  candidates = a good with a negative stance or a bad with a positive one, not yet reviewed; 1,931 stances, mostly
  social.etiquette and monastic.deportment): 1,862 changed, 69 kept. Rule written into the reviewer prompt: a rule that
  forbids a BREACH of a standard (etiquette, deportment, Sabbath, purity, divine name, livelihood…) requires the standard.
- Total: 4,851 stances changed (all in the KB after merge.py), concept analyses still pass (problems 0, check errors 0).
  186 stances where the reviewer doubted the CONCEPT itself: work/phase3/stancefix-concept-doubts.json (not changed —
  changing a concept also needs the analyses updated).
- Re-audit of the same 408-claim sample after the stance pass (runs/phase3/audit2, data/analysis/audit3-rerun.json, shown on
  the audit page): correct 292 → 307, minor 109 → 99, major 7 → 2; direction errors 6 → 3; concept/stance-tag issues 63 → 60
  (what remains there is mostly the choice of concept, not direction). Both remaining majors were inverted CONSEQUENCE
  directions (if_followed vs if_violated).
- Consequence-direction pass (`consfix.py` + `workflows/consfix.js`, Sonnet 5.6): candidates = punishment/harm/sanction
  marked if_followed or reward/benefit/liberation marked if_violated (560); 71 changed, 489 kept (most "violating it bars
  liberation" are right). The Han Feizi re-audit major (outcome social_political, outside the filter) fixed by hand as
  group cfm01. 72 consequence directions changed in all; backups <batch>.precons.json. Concept analyses still pass.
- Fresh independent sample after all fixes (`audit_sample.py --seed 20261224`, 408 claims, 4 overlap with the first;
  runs/phase3/audit3, data/analysis/audit3-fresh.json, on the audit page): correct 289, minor 119, major 0 (95 % CI 0–0.9 %).
  Minor issues remain ≈ 29 %, led by concept/stance tags (74, mostly the CHOICE of concept), Chinese wording (22) and
  scope/addressee (19). Next quality step (not started): a concept-choice pass, which also needs the affected concept
  analyses re-run (see stancefix-concept-doubts.json for 186 known cases).
- Usage: this Full-reset window went 0 → ≈ 80 % (5h) and 0 → 11 % (weekly) by 02:00; natural reset 04:00 — stopped here.

## 2026-12-24 (morning) Concept-choice pass

- Why: the fresh post-fix audit's largest minor class was the CHOICE of concept (74/119): a stance on a concept the claim
  does not itself talk about (only in a reason, consequence, example or the setting), or a stance type that does not fit.
  Stances added by the 2026-12-11 tag-completion pass (apply_retag.py; 42,683 still in the KB) were named in such findings
  5.6× as often as original ones (63/232 vs 24/494); the issue rate rose with the number of stances (1: 7 %, 4: 71 %).
- `curation/phase3/conceptfix.py` (+ `workflows/conceptfix.js`, `conceptfix2.js`, `conceptplace.js`, `concepttouch.js`;
  all agents Sonnet 5.6, `claude-sonnet-5-6`):
  - Round 1 (cc0001–cc0390, ~80 claims per agent): every added stance → keep / remove / restance. 42,683 decided:
    6,995 removed, 720 restanced, 34,968 kept. Judged on the claim text (principle, scope, reasons, consequences); the
    source segment only when unsure. 0 failed groups.
  - Round 2 (cd0001–cd0088): original stances picked by heuristics — stance id odd for the claim type (`MISMATCH`, e.g.
    virtue_or_character + require/define, voluntary_commitment + require), a concept doubted by an earlier reviewer
    (stancefix-concept-doubts.json + 21 round-1 orig_doubts), a concept tagged twice. 7,235 decided: 614 restanced,
    94 removed, 31 replaced (moved to another listed concept), 6,496 kept.
  - apply edits runs/phase3/revise (backup `<b>.preconcept.json`), records `<group>.applied.json`; re-runs skip what is
    recorded (a re-run used to be able to remove the second copy of a doubled concept). KB: 129,741 → 122,652 stances,
    every claim keeps ≥ 1; claims with 4 stances 5,387 → 3,846.
  - Analyses: `prune` takes the removed (claim, concept) pairs out of that concept's clusters / comparison positions /
    agreements / differences / conflicts (only those pairs: analyses cite neighbouring-concept claims on purpose) and drops
    what becomes empty; an emptied position whose system still has claims is refilled. Writes
    runs/phase3/analysis/update/<concept>.json, which merge_analysis.py now prefers over revise/ and concepts/.
    `place-*`: the 31 replaced claims placed into 16 concepts' clusters (agents; place-apply checks). `touch-*`: 104
    comparisons that lost ≥ 10 % of members, a position or an agreement re-checked against the remaining claims
    (95 edited, 9 unchanged). Report: work/phase3/conceptfix-prune.json; summary data/analysis/conceptfix.json (audit page).
  - merge_analysis: clusters 6,051 → 5,950, conflicts 2,496 → 2,389 (lost a side), comparisons 235; problems 0, check errors 0.
- Fresh independent audit after the pass (`audit_sample.py --seed 20261225`, 408 claims, 22 overlap with the two
  earlier samples; runs/phase3/audit4, data/analysis/audit3-concepts.json, on the audit page): correct 319, minor 86,
  major 3 (95 % CI 0.3–2.1 %; weighted major 0.5 %, minor 23 %). Previous fresh sample: 289 / 119 / 0. Concept/stance-tag
  findings 74 → 60; still the largest minor class, followed by meaning (16) and Chinese wording (15).
  The 3 majors were errors in the claims themselves, not introduced by the pass (Youposai: a consequence note reversed —
  the five fruits are the donor's; Vidura: proposed:統治者抗爭 condemn where the text blames the king who does NOT resist —
  proposed concepts were outside round 2; Han Feizi 35.04: 「不可不論」 read as 論處 instead of 論說). Fixed by hand
  (texts in the revise batches, backups `<b>.preaudit.json`; stance changes as manual group cdm01), merged, pruned.
- Usage: 5h window 07:40–12:40 went 0 → 76 % by 09:16, weekly 11 → 21 % (Sonnet agents ≈ 0.13 % of the 5h window per
  80-claim review group).
- Next quality step (not started): the remaining tag findings are mostly single original stances judged "debatable";
  meaning (16) and Chinese wording (15) would need a claim-text revision pass, not a tag pass.

## 2026-12-24/25 Claim-text revision pass (textfix)

- Why: after the concept-choice pass the fresh audit's remaining non-tag findings were in the claim texts (meaning 16,
  Chinese wording 15, scope 10, strength 6, invented 5 of 408). A text pass needs every claim re-read against its source.
- `curation/phase3/textfix.py` (+ `workflows/textfix.js`, agents Sonnet 5.6): `groups` = one group per revised batch
  (split between segments at ~45 claims): 2,459 groups, 71,839 claims, ordered theravada, confucianism, judaism, …
  `items` prints the source segments (AI view) and each claim with editable field paths; agents write field-level edits
  (set / remove / add / add_evidence on title, principle, justifications, consequences, exceptions, assumptions, scope,
  population, strength, known_issues, support status; NOT stances, claim type, split/merge) with a category and basis,
  plus `flags` for what needs a structural change. `check` simulates the edits and runs check-batch (new errors only);
  `apply` writes runs/phase3/revise (backup `<b>.pretext.json`), provenance.curation gets a 文字修正 note,
  record `<group>.applied.json`; `summary` → data/analysis/textfix.json, work/phase3/textfix-flags.json.
- AI-input fix found while building it: `segment_display` printed SuttaCentral English (Sujato / Brahmali / Kovilo) to
  agents in the audit, stancefix, consfix and conceptfix prompts (batches for extraction / verification were filtered).
  `cekb.corpus3.segment_display` now strips the excluded sources by default (`strip_ai_excluded`; make_batches uses the same
  list). Scan: no claim evidence quotes those translations; one 7-word overlap in one audit3 note.
- Pilot (4 groups containing audited claims: sn11.15.a, an5.235.f, mencius.6B.08.a, xunzi.09.01.b): all four audit
  findings fixed; ≈ 80k subagent tokens and ≈ 0.14 % of the 5h window per group.
- 12:20–13:05: groups tf0001–tf0750 + tf1272, tf1302 done (752 groups, ~22,000 claims): 6,571 edits on 4,947 claims,
  0 failed; merged (23 works, 0 failed).
- 20:45–21:10 (window 19:40–00:40; the 17:41 relaunch was lost): tf0751–tf1540 (787 groups; tf1049 agent failed, to rerun).
  Total so far 1,539 groups applied; 76 works merged, 0 failed.
- 00:41–01:06 (window 00:40–05:40): tf1049 + tf1541–tf2319 (780 groups), 0 failed.
- 05:42–05:50 (window 05:40–10:40): tf2320–tf2459. DONE: all 2459 groups, 71,839 claims re-read; 14,977 claims edited (19,208 edits: chinese_wording 10,761, meaning 5,383, scope_addressee 1,218, strength_type 679, other 475, invented_element 413, direction 268, layer 8, narrative_as_rule 3); 263 flags (structural issues: stance, claim type, split / delete) in work/phase3/textfix-flags.json, not yet handled.
  All 164 works merged, 0 failed. Usage: four 5h windows (12:20, 20:45, 00:41, 05:42 starts), weekly 21 % → ≈ 64 %.
- Fresh independent audit after the pass (`audit_sample.py --seed 20261226`, 408 claims, 15 overlap with earlier samples;
  Sonnet 5.6; runs/phase3/audit5 → data/analysis/audit3-textfix.json, on the audit page): correct 326, minor 81, major 1
  (95 % CI 0.0–1.4 %; weighted major 0.4 %, minor 18 %). Previous fresh sample (after the concept pass): 319 / 86 / 3.
  Categories now: tags 41 (was 60), other 15 (4), scope 14 (10), wording 10 (15), meaning 6 (16), strength 5 (6),
  invented 3 (5). The major is a stance (Luke 6:35 lending tagged property.usury require); removed by hand (manual group
  cdm02 in conceptfix-groups2.json), merged, pruned (property.usury: 1 member, 1 conflict dropped).
- Next quality step (not started): the 263 textfix flags (work/phase3/textfix-flags.json: stance / claim type /
  split-delete suggestions); tag findings are again the largest minor class.

## 2026-12-25 Structural flags of the text pass (flagfix)

- `curation/phase3/flagfix.py` + hand decisions runs/phase3/flagfix/ff01.json, ff02.json (one session, no workflow): all 263
  flags of work/phase3/textfix-flags.json decided: 196 fixed, 67 kept with a reason; 83 related claims fixed on the way.
  Most kept flags were false alarms: the reviewer could not see the concept definitions (life.suicide = 自殺與自我傷害,
  wellbeing.suffering = 苦的理解與回應, consumption.waste = 不浪費…) or sibling claims in another group.
- Population tags may be [] (the text names a group the list has no id for: 聖人, 至人, 法老…); textfix.py refused that.
- 4 claims without normative content deleted (two in a second step so prune could clear their concept first).
- Merged (0 failed), pruned (71 members removed, 5 conflicts dropped), merge_analysis: clusters 5,947, comparisons 235,
  conflicts 2,383, problems 0. Backups `<b>.preflag.json`. No independent audit of this pass.
- Tests: 2 failures in tests/test_phase3.py (stance cap fixture; query limit) predate this pass, not fixed.
- User decisions 2026-12-25: human review sampling on hold (not academic research for now; the user has a design in mind if
  it becomes research); respect the SuttaCentral translators' requests on AI use; licence: leaning to "each source's own".

## 2026-12-25 Translations withdrawn, licences set, Pali text compared with VRI (user decisions)

- `curation/phase3/withdraw.py`: English of Sujato, Brahmali, Kovilo (AI-use requests) and Nataf (no licence) removed from
  data/corpus/segments and the site; pages link to SuttaCentral / Sefaria. Run it again after any re-acquisition. 9 evidence
  quotes from Nataf removed or replaced by the Hebrew. Later the same day, with the user's approval, the whole public git
  history was rewritten (60 commits) so that no version contains these texts; the quotations in report.md and notes/ were
  replaced too. Commit ids quoted in older entries of this file no longer resolve. The old history exists only in a local
  backup outside the repository.
- Licences: LICENSE (MIT, software), LICENSE-CONTENT.md (CC BY-NC-SA 4.0, project content); sources keep their own.
- Pali root text stays SuttaCentral's Mahāsaṅgīti (public domain). `curation/phase3/compare_vri.py` against VRI CSCD
  (tipitaka-xml eb567047): 1.37 M words, about 1 % differ (spelling, abbreviation, vagga endings; word division apart);
  47,776 distinct claim quotes: 46,649 identical, 669 spelling, 125 identical in parts, 333 differ (362 claims). Every
  difference that touches a negation read (34): one bears on claims (Kd 2:21, variant noted, ff03). SN 35.19-20 `aparimutto` in
  the second half is an error of our text (VRI parimutto); no claim depends on it. MN 10: VRI has the long truths section (as DN 22).

## 2026-12-26 Life-question pages; MN 87 added

- The user used the KB for a question of their own ("can love be kept without the pain of separation?"). Two gaps found:
  MN 87 (Piyajātika) had been screened out as "no guidance" → batch pli-mn.b062, 4 claims (hand-written from the Pali, no
  second reader); clm.zhuangzi.18.02.a told only that Zhuangzi stopped wailing → now also his first grief and the drumming.
- Topics may have `kind: "life"` and `paths` (kinds of answer: title, text, cost / limit, claims). First one:
  topic.q.love-and-loss (runs/phase3/analysis/topics/from-life.json), shown first on topics.html. Nothing about the user's
  own situation goes into the public site.
- New claims with a listed concept must be placed in that concept's clusters (runs/phase3/analysis/update/<concept>.json), or
  merge_analysis drops the whole concept.
- Idea, not started: re-check other segments screened "no" for passages about grief, love, meaning and the like.
- Same day: read the notes of the 158 segments screened "no" that mention grief / love / loss, and the text of the relevant ones.
  The screening was right for almost all (narrative, lament, no norm). They are not claims, so life pages got `voices`
  (people in the texts who went through it; quotes checked against the segment): 8 on topic.q.love-and-loss.
  Ānanda's verses in thag17.3 (loss of friends and teacher) sit in a segment that has claims, but were left out of them.

## 2026-12-26 Feedback from a first outside user (an Opus session); downloads rebuilt

- Fixed: domains of `proposed:` concepts were dropped everywhere (12,371 claims without a domain → 61): `SiteData.claim_domains`
  is now the one way to count domains (stats, system page, search filter, CSV). System page chart and list count the same way.
- Downloads: `cekb/export.py` writes site/data/claims-<system>.csv (statement, quote, source, concept=stance, link…), works.csv,
  coverage.csv at build time; documented on downloads.html. CSV files are no longer in git; the old data/claims.csv is gone.
- guide.html said everything was done by Claude; corrected (most first extractions were GPT).
- Agreed direction for v0.1 (user to confirm): core set of at most 50 claims per tradition, never padded; support / oppose /
  conditional / not seen per concept; ids frozen after release with a list of withdrawn ids; slim version ≤ 200 KB; quiz key
  not public before testing. Try Stoicism and Confucianism first.

## Outside reader's second check of the downloads (2026-12-26)

- `population` now means "who the norm applies to", not "who was being spoken to" (that goes in `scope.addressees_zh`).
- The Handbook was tagged in two batches with two rules (b001 all_people, b002 students). All 114 claims read and re-tagged by
  one reader (flagfix ff05); 21 missing conditions filled from what the claim itself says. No second reader.
- 97 work + tag pairs in other traditions show the same pattern (tag on >= 80 % of claims in some batches, <= 10 % in others).
  Part of it is real difference in content; not read yet. The download page tells people not to filter on this column.
  Plan: check it only for the claims chosen for the core set.
- CSV: all quotations of the principle (`quote`, `n_quotes`, `quote_role`), `codes.csv` with every code, corrected notes on
  empty cells, `rank` (2,374 claims, direction not recorded) and `strength` (87 % unspecified).

## Core set pilot (2026-12-26)

- `data/core/{stoicism,confucianism}.json`: 50 hand-picked claims each (limit 50, never padded), short sentences, primary text only,
  verbatim quotations, `applies_to` / condition / stance re-read, `rank_zh` says which is ranked higher. One AI curator, no second reader.
- `cekb/core.py` checks and writes core.csv, core.json, core-concepts.csv (stance counts per tradition in the full data) and core.html.
  Ids are not frozen while it is a pilot. With all 14 traditions core.json would pass 200 KB: then one file per tradition.
- Stoicism has only the Handbook; every set says which important books are missing.
- 21 phase-1 Confucian claims (以直報怨, 孺子入井, 舍生取義 ...) and 12 others carry no concepts, so concept, domain and topic pages miss them.
  The records are immutable. Done the same day: `curation/phase3/phase1_tags.py` writes `data/claims/annotations/phase1.json`
  (merged at load time) and places all 33 in clusters: 72 tags in 35 concepts. One AI reader, no second reader.
- Next: let the outside session try it, then decide on the other 12.

### Core set, second round (2026-12-26, after an outside AI session read all 100 items)

- Stance codes alone mislead: `define` hides the content (性善 and 性惡 are both `define`), conditional stances look general.
  New fields `define_zh` (required with a define stance) and `limited` (yes when the stance holds only under condition_zh).
  The full data has the same weakness; its column notes now say so. Not re-tagged.
- Misleading sentences fixed; Handbook 40 applies to nobody in particular (women are the subject), also in the full data (ff06).
- Swapped: Confucian 12, 18, 39, 43 out; courage, two Xunzi, one Zhuzi jiaxun in. Stoic 11 out, "two handles" in. Ids of removed
  items are retired, never reused.
