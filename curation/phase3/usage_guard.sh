#!/usr/bin/env bash
# Usage guard for long workflow runs. Reads ~/.claude/state/rate_limits.json (written by the statusline of an idle
# CLI session in `screen -S wmc-usage`), pokes that session every POKE iterations so the numbers are fresh,
# prints a line when usage changes, and prints "STOP ..." once 7d >= LIMIT7 or 5h >= LIMIT5.
LIMIT7=${LIMIT7:-50}; LIMIT5=${LIMIT5:-90}; EVERY=${EVERY:-120}; POKE=${POKE:-5}
F=~/.claude/state/rate_limits.json; last=""; i=0
while true; do
  if [ $((i % POKE)) -eq 0 ] && screen -ls | grep -q wmc-usage; then
    screen -S wmc-usage -X stuff 'OK' ; sleep 1; screen -S wmc-usage -X stuff $'\r'; sleep 20
  fi
  cur=$(python3 -c "
import json
d=json.load(open('$F')).get('rate_limits') or {}
s=(d.get('seven_day') or {}).get('used_percentage'); f=(d.get('five_hour') or {}).get('used_percentage')
print(f'{s if s is not None else -1} {f if f is not None else -1}')" 2>/dev/null)
  set -- $cur; s7=${1:--1}; s5=${2:--1}
  if [ "$cur" != "$last" ]; then echo "USAGE 7d=${s7}% 5h=${s5}%"; last="$cur"; fi
  if [ "${s7%.*}" -ge "$LIMIT7" ] 2>/dev/null || [ "${s5%.*}" -ge "$LIMIT5" ] 2>/dev/null; then
    echo "STOP usage limit reached: 7d=${s7}% 5h=${s5}% (limits ${LIMIT7}/${LIMIT5})"; exit 0
  fi
  i=$((i+1)); sleep "$EVERY"
done
