#!/bin/zsh
# Layla's agent: run intake rule v1 every ~40 s while the fund is at work (CET 08:00-18:00 on the clock). Stops itself outside work.
W=${0:A:h:h}; REH=${W:h:h}
while true; do
  st=$(python3 -c "import json;print(json.load(open('$REH/days/clock.json')).get('state',''))" 2>/dev/null)
  cur=$(head -1 $REH/days/current.txt)
  if [[ "$cur" != W1* ]]; then echo "assign-loop: not working hours ($cur) — stop"; exit 0; fi
  out=$(python3 $W/scripts/assign.py 2>&1 | tail -1)
  case "$out" in *'"assigned_now": []'*) ;; *) echo "$(date +%H:%M:%S) $out" >> $W/scripts/assign.log;; esac
  sleep 40
done
