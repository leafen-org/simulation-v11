#!/bin/zsh
# 시뮬 시각 → 실제 시각(깨는 간격 정하기) — 시계가 쓰는 days/schedule.json 으로 셈(멈춤이 없다고 볼 때).
# usage: when.sh <요일> <HH:MM>          — CET(발주처) 시각, 예) when.sh 화 18:00
#        when.sh local <요일> <HH:MM>    — 내 시각(카드의 도시), 예) when.sh local 수 17:00
#        when.sh work                    — 다음 내 근무 시작(카드 '시간' 줄 — env.sh 의 SIM_WORK)
# 출력: "실제 HH:MM:SS (N초 뒤)" — 근무 밖이면 이 초만큼 자고 깨면 된다(한 번에 잘 수 있는 길이에 상한이 있으면 나눠서).
# CET 08:00 전·18:00 뒤는 밤으로 건너뛰니 그다음 08:00 로 셈한다(v11: 근무 08:00~18:00, 느린 구간은 schedule.json 의 구간 빠르기대로).
W=${SIM_PERSON_DIR:-${0:A:h:h}}
[[ -f $W/tools/env.sh && -z "$SIM_SLUG" ]] && source $W/tools/env.sh
REH=${SIM_REH:-${W:h:h}}
exec python3 -I - "$REH" "${SIM_CET_OFF:-0}" "${SIM_WORK:-08:00-18:00}" "$@" <<'PY'
import json, os, sys, time
reh, off, work = sys.argv[1], float(sys.argv[2]), sys.argv[3]
a = sys.argv[4:]
WD = '월화수목금'
try:
    S = json.load(open(os.path.join(reh, 'days', 'schedule.json'), encoding='utf-8'))
except Exception:
    sys.exit('시계 일정(days/schedule.json)이 아직 없다 — 시계 출발 전. 0일엔 간격 기본값으로.')
segs = [s for s in S['segments'] if 'night_real_min' not in s]
hm = lambda t: int(t[:2]) * 60 + int(t[3:5])
nowd, nowm = S['now']['day'], hm(S['now']['cet'])
def real_of(day, m):
    if m < 8 * 60: m = 8 * 60
    if m > 18 * 60 and day < 5: day, m = day + 1, 8 * 60  # 18:00 바로는 그날 근무 끝(마른 점검 2 dry2 12-05 — 다음 날 08:00으로 세던 것)
    if (day, m) < (nowd, nowm): return None
    for s in segs:
        if s['day'] == day and hm(s['from']) <= m <= (hm(s['to']) if s['to'] != '08:00' else 1440):
            return s['real_from'] + (m - hm(s['from'])) / 60 * s['real_min_per_sim_hour'] * 60
    return None
def cet(day, m):  # 내 시각 → CET
    m2 = m - int(off * 60)
    while m2 < 0: day, m2 = day - 1, m2 + 1440
    while m2 >= 1440: day, m2 = day + 1, m2 - 1440
    return day, m2
if not a:
    sys.exit('usage: when.sh <요일> <HH:MM> | local <요일> <HH:MM> | work')
if a[0] == 'work':
    st = hm(work.split('-')[0]); t = None
    for d in range(int(os.environ.get('SIM_FIRST_DAY', '1')), 6):
        r = real_of(*cet(d, st))
        if r and r > time.time() + 30: t, lab = r, f'{WD[d-1]} {work.split("-")[0]}(내 시각)'; break
    if t is None: sys.exit('이번 주 남은 근무 시작이 없다.')
else:
    loc = a[0] == 'local'; a = a[1:] if loc else a
    d, m = WD.index(a[0]) + 1, hm(a[1])
    d, m = cet(d, m) if loc else (d, m)
    t = real_of(d, m); lab = ' '.join(a) + ('(내 시각)' if loc else ' CET')
    if t is None: sys.exit(f'{lab}: 이미 지났거나 이번 주 밖.')
print(f"{lab} = 실제 {time.strftime('%H:%M:%S', time.localtime(t))} ({max(0, int(t - time.time()))}초 뒤)")
PY
