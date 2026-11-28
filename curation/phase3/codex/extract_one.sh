#!/usr/bin/env bash
# Codex (subscription) extraction of one batch. usage: extract_one.sh <batch_id> [out_root] [date]
set -euo pipefail
REPO=/run/media/honk/Data/SideProjects/world-moral-code
B=$1; OUT=${2:-runs/phase3}; DATE=${3:-$(date +%F)}
W=${B%.b*}
BMD=work/phase3/batches/$W/$B.md; BJSON=work/phase3/batches/$W/$B.json; XOUT=$OUT/extract/$W/$B.json
mkdir -p "$REPO/$OUT/extract/$W" "$REPO/$OUT/codex-logs"
PROMPT="You are an extraction agent for World Moral Code (phase 3). Date: $DATE. Repository: $REPO (your working directory).
1. Read prompts/v3/extract-guide.md completely (your contract), prompts/v3/ontology-list.md and prompts/v3/example-claims.json. Do not browse or search any other repository file (in particular never open data/corpus or any English translation).
2. Read the batch $BMD (use $BJSON for exact ids/text when needed). Write your output ONLY to the path given below, even if the batch file names another output_path.
3. Screen every segment and extract every normative claim as the guide specifies. Write the output JSON to $XOUT. Top-level \"model\" = your model id and \"date\" = \"$DATE\"; do NOT write tradition/system/provenance on claims (filled automatically).
4. Run: python3 -m cekb check-batch $XOUT --batch $BJSON  — fix every ERROR (and reasonable WARNs) until the last line is OK.
${NOTE:+Coordinator note: $NOTE
}Faithfulness first: never add meaning the quotes do not carry; never invent reasons, consequences, premises or exceptions.
Finish with one line: batch_id, claim count, and OK/FAIL from the last check-batch run."
WN="$REPO/curation/phase3/codex/notes/$W.txt"; [ -f "$WN" ] && PROMPT="$PROMPT
Work-specific note: $(cat "$WN")"  # WORKNOTE
cd "$REPO"
codex exec --json -s workspace-write -C "$REPO" "$PROMPT" < /dev/null > "$OUT/codex-logs/$B.jsonl" 2>&1
python3 -m cekb check-batch "$XOUT" --batch "$BJSON" | tail -1
