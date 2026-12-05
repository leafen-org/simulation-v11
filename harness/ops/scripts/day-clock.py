#!/usr/bin/env python3
# v11 날 시계 — 0일 뒤 월~금 근무 시간만(CET 08:00~18:00) 돌리고 밤(18:00~08:00)은 실제 NIGHT_MIN 분에 건너뛴다.
#   기본: 시뮬 1시간 = 실제 HOUR_MIN 분(3.3) · 느린 구간(SLOW 표, decisions.md 1절 3): 1시간 = SLOW_MIN 분(7).
#   금 18:00 뒤 시뮬 AFTER_MIN 분(30, 기본 빠르기) → 마무리 RETRO_MIN 분(5) → '끝'. 낙찰 기다림 같은 멈춤은 없다(v11엔 '1차 지급'이 기본값으로 반드시 남).
# 달력 줄: ops/calendar.tsv(날 1-5 · CET HH:MM · 받는 slug,… · 글) — 시계가 그 시각을 지날 때 한 번 persons/<slug>/moderator.md 에 덧붙이고
#   director-events.jsonl 에 kind 달력(scripted). 진행자 글은 이것뿐(편지·사건 없음 — decisions.md 3절).
# 쓰는 것: days/current.txt·clock.json·schedule.json·log.txt, ops/director-events.jsonl, ops/run/calendar-<n>.done, ops/run/day-clock.pid
# 조절: days/pause(글 = 사유) · days/hour-min.txt(기본 빠르기만 바꿈 — 느린 구간은 그대로) · days/stop(끝으로).
# usage: day-clock.py [DAY0_MIN=28] [HOUR_MIN=3.3]   환경: SLOW_MIN=7 NIGHT_MIN=1.5 AFTER_MIN=30 RETRO_MIN=5 CLOCK_TICK=5 SIM_MONDAY=2026-12-07
# 걷기: CLOCK_REH=<걷기 폴더>(그 아래 days/·ops/·persons/) — 진짜 시계 파일을 건드리지 않는다.
# 건드리지 않는 것: 위 파일 말고는 아무것도. 아무것도 띄우거나 끄지 않는다.
import datetime as dt, json, os, sys, time
M = os.environ['SIM_ROOT']   # 판 폴더 — harness/RUNNING.md
REH = os.environ.get('CLOCK_REH', M)
OPS, DAYS, RUN = f'{REH}/ops', f'{REH}/days', f'{REH}/ops/run'
E = lambda k, d: float(os.environ.get(k, d))
DAY0_MIN = float(sys.argv[1]) if len(sys.argv) > 1 else 28
HOUR_MIN = float(sys.argv[2]) if len(sys.argv) > 2 else 3.3
SLOW_MIN, NIGHT_MIN, AFTER_MIN, RETRO_MIN, TICK = E('SLOW_MIN', 7), E('NIGHT_MIN', 1.5), E('AFTER_MIN', 30), E('RETRO_MIN', 5), E('CLOCK_TICK', 5)
MONDAY = dt.date.fromisoformat(os.environ.get('SIM_MONDAY', '2026-12-07'))
START, END = 8 * 60, 18 * 60
WD = '월화수목금토일'
SLOW = {2: [(16.5, 17.5)], 3: [(10.5, 12.5), (16.0, 17.5)], 4: [(9.0, 10.5), (11.0, 12.5), (13.5, 16.5)], 5: [(8.5, 11.5), (13.5, 14.5), (16.5, 17.5)]}
os.makedirs(DAYS, exist_ok=True); os.makedirs(RUN, exist_ok=True); os.makedirs(OPS, exist_ok=True)

now = lambda: time.strftime('%Y-%m-%dT%H:%M:%S%z')
def cur():
    try: return open(f'{DAYS}/current.txt').readline().strip()
    except Exception: return ''
def event(kind, what, to=(), rid=None, why='시계 스크립트'):
    with open(f'{OPS}/director-events.jsonl', 'a') as f:
        f.write(json.dumps({'t': now(), 'kind': kind, 'what': what, 'id': rid, 'sim': cur(), 'to': list(to), 'scripted': True, 'why': why}, ensure_ascii=False) + '\n')
def log(text):
    with open(f'{DAYS}/log.txt', 'a') as f: f.write(f"{time.strftime('%H:%M:%S')} {text}\n")
def atomic(path, text):
    open(path + '.tmp', 'w').write(text); os.replace(path + '.tmp', path)
def pause_note():
    try: return open(f'{DAYS}/pause').read().strip() or '멈춤(진행자)'
    except Exception: return ''
def base_min():
    try: return float(open(f'{DAYS}/hour-min.txt').read().strip())
    except Exception: return HOUR_MIN
def is_slow(day, m): return any(a * 60 <= m < b * 60 for a, b in SLOW.get(day, []))
def rate(day, m): return SLOW_MIN if is_slow(day, m) else base_min()
def next_edge(day, m):
    edges = [END] + [x * 60 for a, b in SLOW.get(day, []) for x in (a, b)]
    return min([e for e in edges if e > m] or [END])
hm = lambda m: f'{int(m) // 60:02d}:{int(m) % 60:02d}'
date_of = lambda day: MONDAY + dt.timedelta(days=day - 1)
label = lambda day: f'W1 {WD[day - 1]}'

def schedule(day, m, t0):
    segs, t, d, x = [], t0, day, m
    while d <= 5:
        e = next_edge(d, x); r = rate(d, x)
        segs.append({'day': d, 'label': label(d), 'from': hm(x), 'to': hm(e), 'real_from': t, 'real_min_per_sim_hour': r, 'slow': is_slow(d, x)})
        t += (e - x) / 60 * r * 60
        if e >= END:
            if d < 5:
                segs.append({'day': d, 'label': label(d), 'from': '18:00', 'to': '08:00', 'real_from': t, 'night_real_min': NIGHT_MIN, 'note': '밤 — 건너뜀'})
                t += NIGHT_MIN * 60; d, x = d + 1, START
            else:
                segs.append({'day': 5, 'label': label(5), 'from': '18:00', 'to': hm(END + AFTER_MIN), 'real_from': t, 'real_min_per_sim_hour': base_min(), 'note': '금 18:00 뒤 — 그다음 마무리'}); break
        else: x = e
    for s in segs: s['real_from_hm'] = time.strftime('%H:%M:%S', time.localtime(s['real_from']))
    return segs
def write(line, j, day=None, m=None, t0=None):
    j['updated'] = now(); atomic(f'{DAYS}/current.txt', line + '\n'); atomic(f'{DAYS}/clock.json', json.dumps(j, ensure_ascii=False))
    if day is not None:
        atomic(f'{DAYS}/schedule.json', json.dumps({'updated': now(), 'now': {'day': day, 'cet': hm(m)}, 'segments': schedule(day, m, t0 or time.time())}, ensure_ascii=False, indent=1))
def running_line(day, m, note=''):
    r = rate(day, m); t = dt.datetime.combine(date_of(day), dt.time(0)) + dt.timedelta(minutes=int(m // 5) * 5)
    slow = f' · 느린 구간(시뮬 1시간 = 실제 {r:g}분, {hm(next_edge(day, m))}까지)' if is_slow(day, m) else f' · 시뮬 1시간 = 실제 {r:g}분'
    left = sum(((min(next_edge(day, x), END) - x) / 60 * rate(day, x)) for x in [m])  # 다음 경계까지만(대략)
    tail = ' · 오늘 18:00 CET 뒤 → 밤 건너뜀(18:00→다음 날 08:00)' if day < 5 else ' · 금 18:00 뒤 30분 → 마무리'
    line = f"{label(day)} · {day}/5 · {t.date().isoformat()}({WD[day - 1]}) · CET {t.strftime('%H:%M')} (UTC+1){slow}{tail}" + (f' · {note}' if note else '')
    j = {'state': 'paused' if note else 'running', 'note': note, 'day': day, 'label': label(day), 'date': t.date().isoformat(), 'cet': t.strftime('%H:%M'),
         'slow': is_slow(day, m), 'real_minutes_per_sim_hour': r, 'night_real_min': NIGHT_MIN}
    return line, j

def calendar():
    out, p = [], f'{OPS}/calendar.tsv'
    if os.path.exists(p):
        for i, l in enumerate(open(p)):
            if l.startswith('#') or l.startswith('day\t') or not l.strip(): continue
            d, t, to, text = l.rstrip('\n').split('\t', 3); h, mm = map(int, t.split(':'))
            out.append((int(d), h * 60 + mm, to, text, f'{RUN}/calendar-{i}.done'))
    return out
def fire(day, m):
    for d, off, to, text, mark in calendar():
        if (d < day or (d == day and m >= off)) and not os.path.exists(mark):
            open(mark, 'w').write(now()); slugs = [x for x in to.split(',') if x]
            for s in slugs:
                os.makedirs(f'{REH}/persons/{s}', exist_ok=True)
                with open(f'{REH}/persons/{s}/moderator.md', 'a') as f: f.write(f'\n## {cur()}\n{text}\n')
            event('달력', text, slugs, why='달력 줄(ops/calendar.tsv)')

stop = lambda: os.path.exists(f'{DAYS}/stop')
open(f'{RUN}/day-clock.pid', 'w').write(str(os.getpid()))

log('0일'); event('시계', f'0일 시작({DAY0_MIN:g}분)')
left = DAY0_MIN * 60
while left > 0 and not stop():
    at = time.strftime('%H:%M', time.localtime(time.time() + left)); note = pause_note()
    write(f'0일 · 2026-12-06(일) — 공고판 읽기·첫 설정·연결·메모 옮기기 (실제 {DAY0_MIN:g}분, {at}에 W1 월 08:00 CET 시작)' + (f' · {note}' if note else ''),
          {'state': 'day0', 'day': 0, 'label': '0일', 'w1_starts': at, 'note': note}, 1, START, time.time() + left)
    time.sleep(min(TICK, max(0.2, left)))
    if not note: left -= TICK

day, m, last, last_hour = 1, float(START), time.time(), -1
if not stop():
    log(f'{label(1)} 08:00'); event('시계', f'{label(1)} 08:00 시작(기본 1시간 = {HOUR_MIN:g}분, 느린 구간 {SLOW_MIN:g}분, 밤 {NIGHT_MIN:g}분)')
was_slow = False
while not stop():
    t = time.time(); note = pause_note()
    if not note: m += (t - last) / (rate(day, m) * 60) * 60
    last = t
    if day < 5 and m >= END:
        fire(day, END)
        log(f'{label(day)} 18:00 → 밤'); event('시계', f'{label(day)} 18:00 — 밤(실제 {NIGHT_MIN:g}분) → {label(day + 1)} 08:00')
        until = time.time() + NIGHT_MIN * 60
        while time.time() < until and not stop():
            n = pause_note(); at = time.strftime('%H:%M:%S', time.localtime(until))
            write(f'밤 · {label(day)} 18:00 CET → {label(day + 1)} 08:00 CET 건너뜀 (실제 {at}에 {label(day + 1)} 08:00) · 근무 밖 — 밤 에이전트 일만' + (f' · {n}' if n else ''),
                  {'state': 'night', 'day': day, 'label': f'{label(day)} 밤', 'next_day': day + 1, 'next_starts': at, 'note': n}, day + 1, START, until)
            time.sleep(min(TICK, max(0.2, until - time.time())))
            if n: until += TICK
        day, m, last, last_hour = day + 1, float(START), time.time(), -1
        log(f'{label(day)} 08:00'); event('시계', f'{label(day)} 08:00 시작'); continue
    if day == 5 and m >= END + AFTER_MIN: break
    fire(day, m)
    s = is_slow(day, m)
    if s != was_slow:
        was_slow = s; event('시계', f"{label(day)} {hm(m)} {'느린 구간 시작' if s else '느린 구간 끝'}")
    line, j = running_line(day, min(m, END + AFTER_MIN), note)
    write(line, j, day, min(m, END if day < 5 else END + AFTER_MIN))
    if int(m // 60) != last_hour:
        last_hour = int(m // 60); log(f"{label(day)} {j['cet'][:2]}:00{' (느림)' if s else ''}")
    time.sleep(TICK)

if not stop():
    until = time.strftime('%H:%M', time.localtime(time.time() + RETRO_MIN * 60))
    log('금 마무리'); event('시계', f'시계 멈춤 → 마무리 {RETRO_MIN:g}분')
    end = time.time() + RETRO_MIN * 60
    while time.time() < end and not stop():
        write(f'마무리 · W1 금 18:30 CET 뒤 — 시계 멈춤(실제 {until}까지): 일지·보고를 쓴다', {'state': 'retro', 'day': 5, 'label': '마무리', 'retro_until': until})
        time.sleep(min(TICK, max(0.2, end - time.time())))
write('끝 — 보고를 마무리해 저장하고 멈춘다', {'state': 'end', 'day': 5, 'label': '끝'})
log('끝'); event('시계', '끝')
