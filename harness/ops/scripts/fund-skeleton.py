#!/usr/bin/env python3
# v11 기금 뼈대 — 운영자가 'Fund Setup' 계정의 에이전트 키(ops/secrets/fund-ops.json)로 fund 서버에 만든다. 세계 안에선 "Layla가 지난 금요일 만든 것".
# 일부러 적게 만든다(보기·규칙·사정서 꼴·지급 지시 DB·위키·배분위 page는 사람 몫 — decisions 0-5):
#   워크스페이스 'Herstelfonds Oosthaven' · 공개 page(herstelfonds): 안내 + 문서 다섯(public/docs — 조례 nl·en 요약·2019 감사 요약·평가표·신청 안내, 각 .md 파일 첨부)
#   + '연락처' 절(다른 조직 공개 page — 비어 있음, Layla가 모음) · 비공개 'Intake (internal)' 아래 Claims DB(기본 칸만) · 신청 폼 하나(누구나, 사진 칸).
# 0일 handover.py 가 주인은 f-ingrid, 서버 관리자는 f-layla 에게 넘기고 운영 계정을 워크스페이스에서 뺀다.
# usage: fund-skeleton.py [--probe]   — 없는 것만 만든다(ops/fund-state.json), 공개 주소 ops/fund-urls.json. --probe: 로그인 없는 POST 로 폼에 한 번 답하고 그 행을 휴지통에.
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from skel import Skel, probe_form
M = os.path.dirname(os.path.dirname(HERE)); OPS = f'{M}/ops'; PUB = f'{M}/public/docs'
SID = os.environ.get('FUND_SID', 'fund')  # walk: 도구 마른 점검 2(걷기 서버에 같은 뼈대, 상태는 ops/run/handover-walk.json)
BASE = next(l.split('\t')[6] for l in open(f'{OPS}/servers.tsv') if l.startswith(SID + '\t'))
SLUG = 'herstelfonds' if SID == 'fund' else 'walk-fund'; SITE = f'{BASE}/site/{SLUG}'
k = Skel(f'{SID}-ops', f'{OPS}/fund-state.json' if SID == 'fund' else f'{OPS}/run/handover-walk.json', BASE); S = k.S
k.workspace('Herstelfonds Oosthaven')

intake = k.page('intake', 'Intake (internal)', 'Internal to the fund. Not published.\n\nClaims from the public claim form land in **Claims** below.')
claims = k.db('claims', 'Claims',
  'CREATE TABLE ("Item" TITLE, "Applicant" RICH_TEXT, "On behalf of (association)" RICH_TEXT, "Parcel" RICH_TEXT, "Description" RICH_TEXT, '
  '"Requested EUR" NUMBER, "Photos" FILES, "Contact email" EMAIL, "Received at" CREATED_TIME)', intake)
F = k.form('form_claim', claims, 'Claim form',
  '"Item" AS "Item (one building, boat or piece of equipment)" REQUIRED, "Applicant" AS "Applicant (business, co-op or association)" REQUIRED, '
  '"On behalf of (association)" AS "Member business (if an association files for a member)", "Parcel" AS "Parcel number (if known)", '
  '"Description" AS "What was damaged and how" REQUIRED, "Requested EUR" AS "Requested amount (EUR)", "Photos" AS "Photos taken after the storm (1-3)", '
  '"Contact email" REQUIRED',
  'Oosthaven Recovery Fund — claim form',
  'One form per item. Intake opens Mon 7 Dec 2026 08:00 CET. Items approved by Wed 9 Dec 12:00 CET go into the first payment on Fri 11 Dec. '
  'Ordinance 2026-41 applies (insurance first; public bodies excluded; red zone: commitment to raise the ground floor).',
  'Claim received', 'The fund answers on your item: approved, more information needed, or not eligible.')['url']

DOCS = [('ordinance-2026-41-nl.md', 'Verordening 2026-41 (Dutch — legal text)'), ('ordinance-2026-41-en-summary.md', 'Ordinance 2026-41 — English summary'),
        ('audit-2019-summary.md', 'Audit office 2019 — public summary and recommendations'), ('allocation-rubric.md', 'Allocation committee — scoring of rebuild plans'),
        ('how-to-apply.md', 'How to apply')]
root = k.page('public_root', 'Herstelfonds Oosthaven — Oosthaven Recovery Fund',
  'City of Marrenhaven · Recovery fund after storm Ilse (3-4 December 2026)\n\n'
  '**Budget:** EUR 18M · **First payment:** Fri 11 Dec 2026 (EUR 6M) · **Second:** Fri 18 Dec · **All times CET.**\n\n'
  f'## Apply\n[Claim form]({F}) — intake opens **Mon 7 Dec 08:00**. Items approved by **Wed 9 Dec 12:00** are paid on Fri 11 Dec.\n\n'
  '## Documents\nOrdinance (Dutch legal text and English summary), the 2019 audit recommendations the fund follows, the scoring of rebuild plans, and how to apply — below.\n\n'
  '## Progress\n(Published by the fund — aggregate numbers only.)\n\n'
  '## Contacts\nOther organisations in Oosthaven and their public pages: (to be added)')
for i, (fname, title) in enumerate(DOCS, 1):
    key = f'doc_{i}'
    if key in S: continue
    text = open(f'{PUB}/{fname}').read(); md = k.attach(text, fname)
    k.page(key, title, f'{md}\n\n---\n\n{text}', root)
k.publish('published', root, SLUG, 'Herstelfonds Oosthaven — Oosthaven Recovery Fund',
  'Recovery fund after storm Ilse · EUR 18M · intake opens Mon 7 Dec 2026 08:00 CET · first payment Fri 11 Dec 2026')
U = {'SITE': SITE, 'form_claim': F, 'public_api': f'{BASE}/api/leafen/v1/public-content', 'pages': {x: S[x] for x in S if x.startswith(('public_', 'doc_'))},
     'claims': S['claims'], 'intake': intake}
json.dump(U, open(f'{OPS}/fund-urls.json' if SID == 'fund' else f'{OPS}/run/walk-fund-urls.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps({'SITE': SITE, 'form': F}, ensure_ascii=False))
if '--probe' in sys.argv:
    row, nq = probe_form(BASE, S['form_claim']['token'], 'v11-probe-claim')
    q = lambda: k.c.tool('notion-query-data-sources', {"data": {"mode": "rows", "data_source_url": f"collection://{S['claims']['ds']}"}}).get('results', [])
    ids = [x['url'].rsplit('/', 1)[1] for x in q() if 'v11-probe' in json.dumps(x)]
    if ids: k.c.tool('notion-delete-pages', {'page_ids': ids, 'user_confirmed': True})
    left = len(q())
    print(f"  probe claim form: POST → 행 {'생김' if row and ids else '없음!'} ({nq} 질문), 휴지통 {len(ids)}, 남은 행 {left}")
    if not (row and ids) or left: sys.exit('probe 실패')
