#!/usr/bin/env bash
# Codex concept-tag completion for one REVISED batch: proposes missing secondary concept stances (additions only).
# Writes runs/phase3/retag/<work>/<b>.json; never modifies the batch. usage: retag_one.sh <batch_id> [date]
set -uo pipefail
REPO=/run/media/honk/Data/SideProjects/world-moral-code
B=$1; DATE=${2:-$(date +%F)}; W=${B%.b*}; OUT=runs/phase3
BMD=work/phase3/batches/$W/$B.md; ROUT=$OUT/revise/$W/$B.json; RT=$OUT/retag/$W/$B.json
mkdir -p "$REPO/$OUT/retag/$W" "$REPO/$OUT/codex-logs"
PROMPT="You are a CONCEPT-TAG REVIEWER for World Moral Code (phase 3). Date: $DATE. Repository: $REPO (your working directory).
Each claim carries stances[] = {concept, stance}. Extractors usually tagged only the main concept, so claims are missing from the
per-concept comparisons (e.g. a verse forbidding prayer while intoxicated was tagged worship.prayer but not consumption.alcohol).
1. Read prompts/v3/ontology-list.md completely (concept ids and scope notes, especially the ▸ boundary notes) and the stance
   section of prompts/v3/extract-guide.md. The stance ids are: require, recommend, permit, praise, discourage, prohibit, condemn,
   exempt, rank, define. Do not browse or search other repository files (never open data/corpus or any English translation).
2. Read the revised batch $ROUT (DO NOT modify it) and, where a claim's wording is unclear, the source batch $BMD.
3. For every claim, ask: does the claim itself (its principle, conditions, exceptions, stated reasons or quoted evidence)
   directly regulate, praise, condemn, define or rank something that a listed concept covers but its stances[] do not include?
   Propose ONLY such additions, with the stance the text takes toward THAT concept. Do not add a concept for a mere mention, a
   metaphor, a narrative detail or a remote implication; respect the scope notes; keep a claim at no more than 4 stances in total.
   Do not change or remove existing stances; if an existing stance looks wrong, list it under doubts instead.
4. Write ONLY this JSON to $RT:
   {\"batch_id\": \"$B\", \"model\": \"<your model id>\", \"date\": \"$DATE\", \"target\": \"$ROUT\",
    \"additions\": [{\"claim_id\": ..., \"concept\": ..., \"stance\": ..., \"basis_zh\": \"<短說明：原文哪一句、為何屬此概念>\"}],
    \"doubts\": [{\"claim_id\": ..., \"concept\": ..., \"note_zh\": ...}]}
   (empty lists are fine). Then run: python3 curation/phase3/codex/retag_check.py $RT  and fix until it prints OK.
Finish with one line: batch_id, number of additions, OK/FAIL."
cd "$REPO"
env -u OPENAI_API_KEY -u ANTHROPIC_API_KEY codex exec --json -s workspace-write -C "$REPO" "$PROMPT" < /dev/null > "$OUT/codex-logs/$B.retag.jsonl" 2>&1
python3 curation/phase3/codex/retag_check.py "$RT" 2>&1 | tail -1 | sed 's/^OK.*/OK/'
