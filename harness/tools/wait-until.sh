#!/bin/zsh
# 정한 시각 직전에 깨우기(v11 decisions 1절 7 (가)) — 백그라운드로 걸면 그 CET 시각의 실제 약 40초 전(LEAD 초)에 끝나며 세션을 깨운다.
# usage: wait-until.sh <요일> <HH:MM> [LEAD=40]      예) wait-until.sh 수 12:00       (when.sh 로 셈 — 시계 멈춤이 없다고 볼 때)
#        wait-until.sh local <요일> <HH:MM> [LEAD]   — 카드의 내 시각(v11은 모두 CET라 같음)
# 끝날 때 한 줄: "wait-until: <무엇> — 실제 HH:MM:SS(그 시각 N초 전)". 이미 지났으면 바로 끝난다. 시계가 멈추면 늦게 깰 수 있다(그때는 다시 걸기).
# 건드리지 않는 것: 아무것도(읽기만 — days/schedule.json).
W=${SIM_PERSON_DIR:-${0:A:h:h}}
[[ -f $W/tools/env.sh && -z "$SIM_SLUG" ]] && source $W/tools/env.sh
T=${0:A:h}
if [[ "$1" == local ]]; then args=(local "$2" "$3"); lead=${4:-40}; else args=("$1" "$2"); lead=${3:-40}; fi
out=$(zsh $T/when.sh "${args[@]}" 2>&1) || { print -r -- "wait-until: $out — 바로 끝"; exit 0; }
secs=$(print -r -- "$out" | sed -nE 's/.*\(([0-9]+)초 뒤\).*/\1/p')
[[ -n "$secs" ]] || { print -r -- "wait-until: 셈 못 함($out) — 바로 끝"; exit 0; }
s=$(( secs > lead ? secs - lead : 0 ))
sleep $s
print -r -- "wait-until: ${args[*]} — 실제 $(date +%H:%M:%S)(그 시각 약 ${lead}초 전). 깨어 그 일을 한다."
