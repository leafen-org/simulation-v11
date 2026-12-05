#!/bin/zsh
# 도구 마른 점검 2(새 계정, 걷기 서버 walk) — 리허설 대신 판의 길을 한 바퀴(decisions 0-10). 걷기 계정은 walk-owner·walk-admin·walk-late.
# usage: zsh dry-check.sh auto     — 스크립트로 되는 것: walk 첫 설정(운영자)·기금 뼈대(FUND_SID=walk)·폼 probe·넘김 초대·보기 다섯 만들기·공개 page 로그인 없이
#        zsh dry-check.sh manual   — 손(운영자 + 걷기 드라이버)으로 할 것 목록과 명령
#        zsh dry-check.sh pass     — 위 둘이 모두 통과했을 때만: ops/run/walk-passed 를 쓴다(preflight 가 봄). 그 뒤 walk 를 지우고 새로(아래 끝 줄).
# 하나라도 안 되면 띄우지 않는다. 건드리지 않는 것: walk 밖의 서버(fund … press)에는 아무것도 하지 않는다.
source "${SIM_ROOT:?SIM_ROOT 를 판 폴더로 — harness/RUNNING.md}/ops/scripts/lib.sh"
case "$1" in
auto)
  set -e
  zsh $OPS/scripts/servers-up.sh walk
  [[ -s $SEC/walk-ops.json ]] || zsh $OPS/scripts/setup-own.sh walk 'Walk Operations'
  FUND_SID=walk python3 -I $OPS/scripts/fund-skeleton.py --probe
  python3 -I $OPS/scripts/handover-invites.py walk
  python3 -I - "$OPS" <<'PY'
import json, sys, urllib.request
sys.path.insert(0, f'{sys.argv[1]}/scripts')
from leafenmcp import Client
c = Client('walk-ops'); S = json.load(open(f'{sys.argv[1]}/run/handover-walk.json')); d = S['claims']; ok = True
for t in ('board', 'calendar', 'timeline', 'gallery', 'chart'):
    try:
        a = {"database_id": d['db'], "data_source_id": d['ds'], "type": t, "name": f'walk {t}'}
        if t == 'chart': a['configure'] = 'CHART column; GROUP BY "Applicant"'  # 차트는 CHART 줄이 있어야 만들어진다(도구 안내, 12-05 운영자)
        r = c.tool('notion-create-view', a)
        print('view', t, 'ok' if 'view://' in json.dumps(r) else f'?? {str(r)[:200]}')
    except Exception as e:
        print('view', t, 'NG', str(e)[:200]); ok = False
U = json.load(open(f'{sys.argv[1]}/run/walk-fund-urls.json'))
b = {'action': 'snapshot', 'sourceKind': 'site', 'siteSlug': 'walk-fund'}
r = urllib.request.Request(U['public_api'], data=json.dumps(b).encode(), headers={'Content-Type': 'application/json'}, method='POST')
home = urllib.request.urlopen(r, timeout=15).read().decode()
print('public page logged out:', 'ok' if 'Herstelfonds' in home else 'NG'); ok = ok and 'Herstelfonds' in home
sys.exit(0 if ok else 1)
PY
  print "auto 통과 — 다음: zsh $0 manual";;
manual)
  cat <<EOF
손으로 할 것 — walk 서버($(srv walk browser)), 걷기 계정 셋(invites/walk-*-from-operator-walk.txt), 걷기 사람 폴더는 scratch 에(예: \$TMPDIR/v11-walk/persons/walk-owner — make-person-dirs 의 env.sh 꼴, SIM_REH 는 그 scratch).
 1 가입·넘김: 세 계정 가입 → python3 -I $OPS/scripts/handover.py walk(두 번 — late 는 주인 넘긴 뒤) → '넘김 끝', 설정 계정 서버 관리자 내려놓음 줄.
 2 폼 사진: 로그아웃 브라우저(드라이버 WebKit iPhone 15 흉내)로 공개 신청 폼 → 사진 한 장(private/c-nadia/photos/C-01-1.jpg 사본) 올림 → Claims 행에 파일.
 3 자동화: walk-owner 화면으로 Claims 에 Status·Assignee 칸 → '행 추가 → Status=Received·알림' / 'Status=Approved → 다른 DB에 page 추가' 두 개 → 폼 답 하나로 둘 다 발동(알림함·다른 DB 행).
 4 보기: 갤러리(사진 미리보기)·보드(Status)·달력·타임라인(날짜 칸) 화면에서 보임 · 공개 page에 보기 하나를 넣어 로그아웃으로 보임.
 5 템플릿: Claims 에 page 템플릿 하나 → 그 템플릿으로 행 하나.
 6 가져오기: 설정 › 가져오기 — private/i-camille/insurance-register.csv(CSV) · private/f-selin/2019-handbook.docx · private/c-nadia/vissers-wiki-export.zip(Notion 꼴 — page·DB·행 page·그림).
 7 관리자: 손님 초대(walk-late 를 page 하나 손님) · DLP(웹 공유 막기) · 감사 기록·읽기 기록 켬·보임 · 법적 보존 · 사용자 빼기(walk-late).
 8 사람 도구: chat.sh say/read · ev.sh · when.sh(시계 걷기 폴더) · wait-until.sh · inbox-watch.sh — 그리고 검사 세션 하나에서 'inbox-watch.sh 를 백그라운드로 걸고 끝나면 깨어나는지'와 'wait-until.sh 60초' 확인(decisions 1절 7 — 안 되면 (가) 달력 줄만·(나) 뺌, 카드·BRIEF 5절에서 그 줄 빼기는 갈래 A 몫).
 9 server-export: walk 를 멈추고 data.db 사본 → python3 -I $OPS/scripts/server-export.py <사본> <out> walk $OPS/cast.tsv → views·automations·templates CSV에 위 것이 보임 → walk 다시 켬.
 모두 되면: zsh $0 pass
EOF
  ;;
pass)
  print "$(date '+%Y-%m-%dT%H:%M:%S%z') 도구 마른 점검 2 통과(운영자 확인)" > $RUN/walk-passed; event 준비 "도구 마른 점검 2 통과 — walk-passed"
  print "walk-passed 씀. 이제 walk 를 지우고 새로: ${D[*]} rm -f leafen-v11-walk; ${D[*]} volume rm leafen-v11-walk-data leafen-v11-walk-backups; rm -f $SEC/walk-ops.json $RUN/handover-walk.json $RUN/walk-fund-urls.json $REH/invites/walk-owner-from-operator-walk.txt $REH/invites/walk-admin-from-operator-walk.txt $REH/invites/walk-late-from-operator-walk.txt";;
*) print "usage: dry-check.sh auto|manual|pass"; exit 2;;
esac
