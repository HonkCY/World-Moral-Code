#!/usr/bin/env bash
# Codex weekly used_percent: the maximum reported in session logs touched in the last 15 minutes
# (parallel sessions report slightly different snapshots; usage only rises within a week).
# Falls back to the newest log of the last 12 hours.
best=""
for f in $(find ~/.codex/sessions -name '*.jsonl' -mmin -15 2>/dev/null); do
  v=$(grep -o '"primary":{"used_percent":[0-9.]*' "$f" | tail -1 | grep -o '[0-9.]*$')
  [ -n "$v" ] && best=$(python3 -c "print(max(float('$v'), float('${best:-0}')))")
done
[ -n "$best" ] && { echo "$best"; exit 0; }
for f in $(find ~/.codex/sessions -name '*.jsonl' -mmin -720 -printf '%T@ %p\n' 2>/dev/null | sort -rn | cut -d' ' -f2); do
  v=$(grep -o '"primary":{"used_percent":[0-9.]*' "$f" | tail -1 | grep -o '[0-9.]*$')
  [ -n "$v" ] && { echo "$v"; exit 0; }
done
echo "?"
