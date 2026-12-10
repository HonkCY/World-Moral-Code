#!/usr/bin/env bash
# Codex weekly used_percent: the maximum reported in session logs touched in the last 15 minutes
# (parallel sessions report slightly different snapshots; usage only rises within a week).
# Falls back to the newest log of the last 12 hours.
C=/run/media/honk/Data/SideProjects/world-moral-code/work/phase3/codex_usage_cache.log
if [ -f "$C" ] && [ $(( $(date +%s) - $(stat -c %Y "$C") )) -lt 20 ]; then cat "$C"; exit 0; fi
best=$(find ~/.codex/sessions -name '*.jsonl' -mmin -15 -print0 2>/dev/null | xargs -0 -r grep -oh '"primary":{"used_percent":[0-9.]*' | grep -o '[0-9.]*$' | sort -g | tail -1)
[ -n "$best" ] && echo "$best" > "$C.tmp" && mv "$C.tmp" "$C"
[ -n "$best" ] && { echo "$best"; exit 0; }
for f in $(find ~/.codex/sessions -name '*.jsonl' -mmin -720 -printf '%T@ %p\n' 2>/dev/null | sort -rn | cut -d' ' -f2); do
  v=$(grep -o '"primary":{"used_percent":[0-9.]*' "$f" | tail -1 | grep -o '[0-9.]*$')
  [ -n "$v" ] && { echo "$v"; exit 0; }
done
echo "?"
