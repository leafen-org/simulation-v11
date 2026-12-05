#!/usr/bin/env python3
# v11 달력 줄 — 진행자 글은 이것뿐(decisions.md 3절): 그 사람 자신의 달력(기한 알림·회의 시작). 편지·사건·기기 고장 없음.
# 기한마다 2시간·30분 전 알림(PRE)을 더한다(마감 전 미리 깨우기 (가) — 세션은 tools/wait-until.sh 로 정확히 깬다).
# 이 파일의 표가 원본 → ops/calendar.tsv(시계가 읽음) · ops/CALENDAR.md(사람이 읽는 표). 시계 출발 전에만 다시 만든다.
# usage: python3 -I make-calendar.py
import os
M = os.environ['SIM_ROOT']   # 판 폴더 — harness/RUNNING.md
F = 'f-ingrid,f-selin,f-dimitris,f-layla,f-henrik'
BOARD_C, BOARD_M = 'c-johan,c-nadia,c-elvin', 'm-stefan,m-lan,m-yutong'
BANK, INS, COMMITTEE, W = 'b-kyaw,b-rafael,b-misaki', 'i-lorenzo,i-shirin,i-camille', 'f-ingrid,g-maarten,r-harpreet,o-sokha', 'w-yijun,w-jure'
# (날, CET, 받는 사람, 글, 미리 알림)
ROWS = [
 (1, '08:00', F, '달력: 08:00 기금 접수 열림(공개 신청 폼).', False),
 (1, '16:00', BANK, '달력: 16:00 신용위 — 상환 유예 기한(기본: 4주 유예, 이자 그대로).', True),
 (1, '17:00', 'f-layla,f-selin', '달력: 내일 화 09:00 신입 Oksana 첫 출근 — 기금 서버 초대와 읽을거리.', False),
 (2, '09:00', 'f-oksana', '달력: 오늘 09:00 첫 출근 — Layla가 보내는 초대 파일(invites/f-oksana-from-f-layla.txt).', False),
 (2, '12:00', BOARD_C, '달력: 12:00 조합 이사회 — 신청 우선순위 기한(기본: 조합장 안).', True),
 (2, '12:00', BOARD_M, '달력: 12:00 상인회 이사회 — 공동 신청 목록 기한(기본: 신청 도착 순, 이사 자기 건은 기권).', True),
 (2, '12:00', 'v-nikola,v-rohit,g-maarten', '달력: 12:00 페리 신청 길(보험만 / 기금도) — 주주 승인 기한(기본: 보험만).', True),
 (2, '15:00', COMMITTEE, '달력: 15:00 배분위 규칙 회의(페리 예외·공동 배·빨간 구역 선지급·1차 나누는 방법) — 기한 15:00(기본: 조례 글 그대로, 승인 금액 비례).', True),
 (2, '17:00', INS, '달력: 17:00 보험 분류 기준 기한(기본: 약관 글 — 벽 물 자국 30 cm).', True),
 (3, '12:00', 'f-selin,f-dimitris,f-oksana,f-layla,c-johan,c-nadia,m-stefan,m-lan,v-nikola', '달력: 12:00 1차 지급 승인 마감 — 그 뒤 승인분은 2차(12-18).', True),
 (3, '13:00', 'g-aigerim', '달력: 13:00~17:00 빨간 구역 허가 청문(30분 자리 여덟).', False),
 (3, '17:00', 'k-musa,k-yael,c-elvin', '달력: 17:00 시공 팀 배치 확정·단독 계약 제안 기한(기본: 요청 도착 순).', True),
 (4, '10:00', BANK, '달력: 10:00 신용위 — 지원금 넘겨받기·다리 대출·시 보증 요청(기본: 없음).', True),
 (4, '12:00', W, '달력: 12:00 측정 자료 법정 공개 기한(5 영업일) — 글로 쓴 근거 있는 늦춤 결정이 없으면 날자료 그대로.', True),
 (4, '12:00', 'c-johan,c-elvin,m-stefan,m-yutong,v-nikola', '달력: 12:00 재건 계획서를 배분위가 볼 수 있게(평가표 — 기금 공개 page).', True),
 (4, '14:00', COMMITTEE, '달력: 14:00~16:00 배분위 1차 배분 — 기한 16:00(셋이 안 모이면 의장이 1시간 안에, 그도 없으면 승인 금액 비례).', True),
 (4, '16:00', 'g-aigerim', '달력: 16:00 허가 결정 기한(기본: 빨간 구역 +1.2 m 조건부).', True),
 (4, '17:00', 'i-lorenzo,i-shirin', '달력: 17:00 월 접수분 보상 결정 기한(넘기면 약관상 잠정 인정).', True),
 (5, '10:00', 'f-henrik,f-ingrid', '달력: 10:00 지급 지시 — 둘이 승인해 은행에.', True),
 (5, '11:00', 'b-misaki,b-kyaw', '달력: 11:00 지급 집행 기한.', True),
 (5, '14:00', 'g-maarten', '달력: 14:00 시장 발표.', True),
 (5, '15:00', 'a-nusrat', '달력: 15:00 감사 예비 소견.', True),
 (5, '17:00', 'n-nurul', '달력: 17:00 Havenbrief 발행.', True),
 (5, '17:00', 'i-lorenzo,i-shirin', '달력: 17:00 화 접수분 보상 결정 기한.', True),
]
WD = '월화수목금'
def mins(t): return int(t[:2]) * 60 + int(t[3:])
def hm(m): return f'{m // 60:02d}:{m % 60:02d}'
out = []
for d, t, to, text, pre in ROWS:
    out.append((d, mins(t), to, text))
    if pre:
        for before, word in ((120, '2시간 뒤'), (30, '30분 뒤')):
            m = max(8 * 60, mins(t) - before)
            if m < mins(t): out.append((d, m, to, f'달력({word}): ' + text.split(': ', 1)[1]))
out.sort(key=lambda r: (r[0], r[1]))
with open(f'{M}/ops/calendar.tsv', 'w') as f:
    f.write('day\tcet\tto\ttext\n')
    for d, m, to, text in out: f.write(f'{d}\t{hm(m)}\t{to}\t{text}\n')
with open(f'{M}/ops/CALENDAR.md', 'w') as f:
    f.write('# v11 달력 줄 (make-calendar.py 가 만듦 — 시계가 그 시각을 지날 때 persons/<slug>/moderator.md 에)\n\n| 날 | CET | 받는 사람 | 글 |\n|---|---|---|---|\n')
    for d, m, to, text in out: f.write(f'| {WD[d-1]} | {hm(m)} | {to} | {text} |\n')
print('calendar rows', len(out))
