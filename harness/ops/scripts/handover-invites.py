#!/usr/bin/env python3
# 넘김 초대(본판 56명) — 멤버 메일 초대를 만들고 링크를 초대 파일(첫 줄 링크, 둘째 줄 영어 한 줄)로 적는다.
#   tender 워크스페이스 'Marrenhaven Pass Tender': p-sanne p-daniel p-mojca p-rade p-elif p-bilyana p-aisha x-gunnel → invites/<slug>-from-operator-tender.txt
#   v1 'Tidewell Payments' → x-farah, v2 'Kadegate' → x-tomasz, k 'Aino Kettunen Accessibility' → x-aino → invites/<slug>-from-operator-<id>.txt
# usage: handover-invites.py [tender v1 v2 k]     (이미 초대된 메일은 그 초대의 링크를 다시 적음, 이미 멤버면 파일을 그대로 둠)
# 메일 주소는 ops/cast.tsv 마지막 칸. 받은 사람이 들어온 뒤: handover.py 로 page 공유·주인·서버 관리자 넘기기.
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from leafenmcp import Client
REH = os.environ['SIM_ROOT']   # 판 폴더 — harness/RUNNING.md
OPS = f'{REH}/ops'
rows = [l.rstrip('\n').split('\t') for l in open(f'{OPS}/cast.tsv')]
EMAIL = {r[0]: r[-1] for r in rows[1:]}
SRV = {l.split('\t')[0]: l.split('\t')[6] for l in open(f'{OPS}/servers.tsv')}
FUND = [
    ('f-ingrid', "'Herstelfonds Oosthaven' workspace on the fund server — member now; within a minute of joining you become its owner (the fund's setup account hands it over)."),
    ('f-layla', "'Herstelfonds Oosthaven' workspace on the fund server — member now; within a minute of joining you become the fund server's administrator and get full access to the public page and Intake (you built them last Friday with the fund's setup account)."),
]
PLAN = {'fund': ('fund-ops', lambda: json.load(open(f'{OPS}/fund-state.json'))['workspace'], FUND, 'fund setup account'),
        'walk': ('walk-ops', lambda: json.load(open(f'{OPS}/run/handover-walk.json'))['workspace'],
                 [('walk-owner', 'walk owner'), ('walk-admin', 'walk admin'), ('walk-late', 'walk late')], 'walk')}
EMAIL.update({'walk-owner': 'walk-owner@walk.example', 'walk-admin': 'walk-admin@walk.example', 'walk-late': 'walk-late@walk.example'})

for sid in (sys.argv[1:] or ['fund']):
    secret, wsf, people, who = PLAN[sid]
    c = Client(secret); ws = wsf(); base = SRV[sid]
    m = c.call('GET', f'/workspaces/{ws}/members')['body']
    have = {i['email']: i for i in m.get('invitations', [])}
    members = json.dumps(m.get('members', []))
    for slug, line in people:
        email = EMAIL[slug]
        if email not in have and email not in members:
            r = c.call('POST', f'/workspaces/{ws}/members', {'email': email, 'role': 'member'}, approve=True)
            if r.get('status', 200) >= 300:
                print(slug, '초대 실패', str(r)[:300]); continue
            m = c.call('GET', f'/workspaces/{ws}/members')['body']; have = {i['email']: i for i in m.get('invitations', [])}
        inv = have.get(email)
        if not inv:
            print(slug, '초대 없음(이미 멤버?) — 파일 그대로'); continue
        f = f'{REH}/invites/{slug}-from-operator-{sid}.txt'
        open(f, 'w').write(f"{base}/#invitation={inv['signupToken']}\n{line} {time.strftime('%m-%d %H:%M')} — {who}\n")
        print(slug, email, '→', f.rsplit('/', 1)[1])
