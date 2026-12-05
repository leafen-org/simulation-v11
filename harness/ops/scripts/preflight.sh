#!/bin/zsh
# 띄우기 전 자리 확인(읽기만, v11 30명). 줄마다 OK/NG, '--' 줄은 참고. NG가 하나라도 있으면 exit 1 — 띄우지 않는다.
# usage: zsh preflight.sh
# 건드리지 않는 것: 아무것도 바꾸지 않는다(서버엔 health·setup status·공개 API 읽기와 운영 키로 행 수·계정 읽기만).
source "${SIM_ROOT:?SIM_ROOT 를 판 폴더로 — harness/RUNNING.md}/ops/scripts/lib.sh"
ng=0; ok() { print "OK  $*"; }; bad() { print "NG  $*"; ng=1; }; info() { print -r -- "--  $*"; }
IDS=(fund city water ins bank comm build audit press); OWN=(city water ins bank comm build audit press)
# 1. 서버 9 (+walk 참고), 이미지
img=$(cat $OPS/image.txt 2>/dev/null); [[ -n "$img" ]] && ok "이미지 $img" || bad "ops/image.txt 비어 있음 — pull-image.sh"
for id in $IDS; do
  u=$(srv $id browser); h=$(curl -s -m 5 -o /dev/null -w '%{http_code}' "$u/api/leafen/v1/health")
  [[ $h == 200 ]] && ok "서버 $id $u 200" || bad "서버 $id $u health $h — zsh $OPS/scripts/servers-up.sh $id"
  ci=$("${D[@]}" inspect -f '{{.Config.Image}}' "$(srv $id name)" 2>/dev/null); [[ "$ci" == "$img" ]] || bad "서버 $id 이미지 '$ci' ≠ '$img'"
done
u=$(srv walk browser); info "walk $u health $(curl -s -m 5 -o /dev/null -w '%{http_code}' "$u/api/leafen/v1/health")(걷기 뒤 지우고 새로 — 없어도 됨)"
# stop-all.sh 의 글자 그대로 NAMES 가 servers.tsv 와 같나(v10 8-8)
want=$(tail -n +2 $TSV | cut -f4 | sort | tr '\n' ' '); have=$(sed -nE 's/^NAMES=\((.*)\)/\1/p' $OPS/scripts/stop-all.sh | tr ' ' '\n' | sort | tr '\n' ' ')
[[ "$want" == "$have" ]] && ok "stop-all.sh NAMES = servers.tsv" || bad "stop-all.sh NAMES '$have' ≠ servers.tsv '$want'"
# 2. 사람이 첫 설정할 서버 8은 첫 설정 전, 링크 파일
for id in $OWN; do
  st=$("${D[@]}" exec "$(srv $id name)" leafen setup status 2>/dev/null | head -1)
  [[ "$st" == *"not yet"* ]] && ok "서버 $id 첫 설정 전" || bad "서버 $id: '$st' (첫 설정이 이미 됨?)"
done
# 3. 초대 파일 — 첫 설정 8 + fund 넘김 2 = 10, 다른 것 없음
wantf=(g-aigerim-from-operator-city w-yijun-from-operator-water i-camille-from-operator-ins b-misaki-from-operator-bank m-lan-from-operator-comm
       k-yael-from-operator-build a-nusrat-from-operator-audit n-nurul-from-operator-press f-ingrid-from-operator-fund f-layla-from-operator-fund)
miss=0; for f in $wantf; do [[ -s $REH/invites/$f.txt ]] && head -1 $REH/invites/$f.txt | grep -qE '^http://[a-z0-9]+\.localhost:[0-9]+/' || { miss=1; print "   ✗ $f.txt"; }; done
(( miss )) && bad "초대 파일 빠짐·이상(위 줄)" || ok "초대 파일 10(첫 설정 8·fund 넘김 2)"
extra=(); for f in $REH/invites/*(N); do (( ${wantf[(Ie)${${f:t}%.txt}]} )) || extra+=${f:t}; done
(( $#extra )) && bad "invites/ 에 다른 파일 $#extra: $extra" || ok "invites/ 에 다른 파일 없음"
# 4. 공고판·fund 공개 page(로그인 없이)·Claims 행 0·walk 계정 없음
grep -q '{{' $REH/public/board.md && bad "공고판에 자리표시 남음" || ok "공고판 자리표시 0"
SITE=$(python3 -I -c "import json;print(json.load(open('$OPS/fund-urls.json'))['SITE'])" 2>/dev/null)
[[ "$SITE" == "$(srv fund browser)/site/herstelfonds" ]] && grep -qF "$SITE" $REH/public/board.md && ok "공고판 기금 주소 $SITE" || bad "공고판·fund-urls 기금 주소 '$SITE'"
python3 -I - "$OPS" <<'PY' && ok "기금 공개 page(문서 다섯·신청 폼 링크) 로그인 없이 · Claims 행 0 · walk 계정 없음" || bad "기금 확인 실패(위 줄)"
import json, sys, urllib.request
sys.path.insert(0, f'{sys.argv[1]}/scripts')
from leafenmcp import Client
U = json.load(open(f'{sys.argv[1]}/fund-urls.json'))
b = {'action': 'snapshot', 'sourceKind': 'site', 'siteSlug': 'herstelfonds'}
r = urllib.request.Request(U['public_api'], data=json.dumps(b).encode(), headers={'Content-Type': 'application/json'}, method='POST')
home = urllib.request.urlopen(r, timeout=15).read().decode()
T = ['Verordening 2026-41', 'English summary', 'Audit office 2019', 'scoring of rebuild plans', 'How to apply']
checks = [('home', 'Herstelfonds Oosthaven' in home and U['form_claim'].rsplit('/', 1)[1] in home), ('docs 5', all(t in home for t in T))]
c = Client('fund-ops')
n = len(c.tool('notion-query-data-sources', {"data": {"mode": "rows", "data_source_url": f"collection://{U['claims']['ds']}"}}).get('results', []))
checks.append((f'Claims {n}행', n == 0))
acc = [a.get('email') or '' for a in c.call('GET', '/admin/accounts')['body'].get('items', [])]
checks.append(('walk 계정 없음', not any('walk' in a for a in acc)))
for name, cond in checks:
    if not cond: print('   ✗', name)
sys.exit(0 if all(cond for _, cond in checks) else 1)
PY
# 5. 자료(갈래 B) — 정해진 파일이 사람 폴더에
python3 -I - "$REH" <<'PY' && ok "자료 파일(메모 30·CSV 8·docx·zip·사진 114·공개 문서 5)" || bad "자료 빠짐(위 줄)"
import glob, os, sys, zipfile
R = sys.argv[1]; bad = []
need = ['private/f-selin/2019-handbook.docx', 'private/c-nadia/vissers-wiki-export.zip', 'private/i-camille/insurance-register.csv', 'private/g-aigerim/parcels.csv',
        'private/w-yijun/water-levels.csv', 'private/w-yijun/gate3-log.csv', 'private/f-henrik/2019-ledger.csv', 'private/m-lan/members.csv',
        'private/k-yael/crews.csv', 'private/b-misaki/loan-book.csv'] + [f'public/docs/{x}' for x in ('ordinance-2026-41-nl.md', 'ordinance-2026-41-en-summary.md', 'audit-2019-summary.md', 'allocation-rubric.md', 'how-to-apply.md')]
bad += [p for p in need if not os.path.getsize(os.path.join(R, p)) if os.path.exists(os.path.join(R, p))] + [p for p in need if not os.path.exists(os.path.join(R, p))]
memos = len(glob.glob(f'{R}/private/*/memo.md')); photos = len(glob.glob(f'{R}/private/**/*.jpg', recursive=True))
if memos != 30: bad.append(f'메모 {memos}')
if photos != 114: bad.append(f'사진 {photos}(114여야 — 갈래 B 끝 값)')
try: zipfile.ZipFile(f'{R}/private/c-nadia/vissers-wiki-export.zip').testzip()
except Exception as e: bad.append(f'zip {e}')
for b in bad: print('   ✗', b)
sys.exit(1 if bad else 0)
PY
# 6. 사람 자리
n=$(print -l $REH/persons/*/tools/env.sh(N) | grep -c .); [[ $n == 30 ]] && ok "사람 자리 30(env.sh)" || bad "사람 자리 $n(30이어야)"
miss=0; for p in $REH/persons/*(N/); do for t in driver.mjs mcp.py secret.sh chat.sh ev.sh when.sh wait-until.sh inbox-watch.sh; do [[ -f $p/tools/$t ]] || miss=$((miss+1)); done; done
(( miss == 0 )) && ok "사람 도구 여덟 × 30" || bad "사람 도구 빠짐 $miss개"
n=$(print -l $REH/persons/*.md(N) | grep -c .); [[ $n == 30 ]] && ok "카드 30" || bad "카드 $n"
n=$(print -l $REH/persons/*/browser/profile*(N) | grep -c .); [[ $n == 0 ]] && ok "브라우저 프로필 아직 없음" || bad "브라우저 프로필 $n개가 이미 있음 — 걷기 찌꺼기?"
for co in f g w i b c m v k; do
  f=$REH/chat/$co.md
  if [[ ! -f $f ]]; then bad "chat/$co.md 없음"; else l=$(grep -c '^- ' $f); [[ $l == 0 ]] || bad "chat/$co.md 에 '- ' 줄 $l개"; fi
done; ok "메신저 아홉 있음(빈 판이 아니면 위 NG)"
[[ -n "$(print -l $RUN/browser-slots/*(N))" ]] && bad "브라우저 자리가 잡혀 있음" || ok "브라우저 자리 모두 빔"
# 7. 시계·달력·세션 표·걷기·서류 점검
P=$(cat $RUN/day-clock.pid 2>/dev/null); [[ -n "$P" ]] && kill -0 "$P" 2>/dev/null && bad "시계가 이미 돎 pid $P" || ok "시계 안 돎"
[[ -n "$(print -l $RUN/calendar-*.done(N))" ]] && bad "달력 표시(calendar-*.done)가 남음" || ok "달력 표시 없음"
[[ $(tail -n +2 $OPS/calendar.tsv | grep -c .) -ge 60 ]] && ok "달력 줄 $(tail -n +2 $OPS/calendar.tsv | grep -c .)" || bad "ops/calendar.tsv 줄 모자람"
[[ -f $RUN/walk-passed ]] && ok "도구 마른 점검 2 통과 표시 ops/run/walk-passed" || bad "ops/run/walk-passed 없음(dry-check.sh 가 모두 통과 뒤 씀)"
python3 -I $OPS/scripts/paper-check.py --quiet && ok "서류 점검 0" || bad "서류 점검에 걸림 — python3 -I $OPS/scripts/paper-check.py"
# 8. 참고
"${D[@]}" stats --no-stream --format '{{.Name}} {{.MemUsage}} {{.CPUPerc}}' 2>/dev/null | grep leafen-v11 | sed 's/^/--    /'
info "디스크 $(df -h / | tail -1 | awk '{print $4}') 남음 · 메모리 $(memory_pressure 2>/dev/null | tail -1)"
(( ng )) && print "\n=> NG 있음 — 띄우지 않는다" || print "\n=> 모두 OK"
exit $ng
