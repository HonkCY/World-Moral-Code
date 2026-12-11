#!/usr/bin/env bash
# Cross-family verification of one REVISED batch by Codex (ChatGPT subscription). Writes runs/phase3/xverify/<work>/<b>.json.
# Read-only for existing outputs. usage: xverify_one.sh <batch_id> [date]
set -uo pipefail
REPO=/run/media/honk/Data/SideProjects/world-moral-code
B=$1; DATE=${2:-$(date +%F)}; W=${B%.b*}; OUT=runs/phase3
BMD=work/phase3/batches/$W/$B.md; BJSON=work/phase3/batches/$W/$B.json
ROUT=$OUT/revise/$W/$B.json; XVD=${XVDIR:-xverify}; XV=$OUT/$XVD/$W/$B.json
mkdir -p "$REPO/$OUT/$XVD/$W" "$REPO/$OUT/codex-logs"
PROMPT="You are an INDEPENDENT VERIFIER for World Moral Code (phase 3). Date: $DATE. Repository: $REPO (your working directory).
You did not write this extraction (other agents extracted, verified and revised it); do not assume it is right.
1. Read prompts/v3/verify-guide.md (your contract), then prompts/v3/extract-guide.md (what \"correct\" means) and skim prompts/v3/ontology-list.md. Do not browse or search any other repository file (never open data/corpus or any English translation).
2. Read the source batch $BMD and the revised extraction $ROUT (DO NOT modify it).
3. Check every claim against the source texts and every segment for missed normative content. Write your findings JSON to $XV with \"verifier_model\" = your model id, \"date\": \"$DATE\", \"target\": \"$ROUT\". Every claim id must appear in \"claims\". Validate it with python3 -m json.tool $XV.
Finish with one line: batch_id, ok, minor, major, missing."
cd "$REPO"
env -u OPENAI_API_KEY -u ANTHROPIC_API_KEY codex exec --json -s workspace-write -C "$REPO" "$PROMPT" < /dev/null > "$OUT/codex-logs/$B.$XVD.jsonl" 2>&1
python3 -m json.tool "$XV" > /dev/null 2>&1 && echo OK || echo FAIL
