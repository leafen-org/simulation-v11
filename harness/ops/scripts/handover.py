#!/usr/bin/env python3
# 0일 넘김(v11) — 초대받은 사람이 들어온 뒤 운영자가 돌린다(들어오지 않은 사람은 '기다림', 다시 돌리면 이어서 — 같은 일을 두 번 하지 않음).
#   fund: 공개 page(public_root)·Intake 를 f-ingrid·f-layla 에 full_access → 워크스페이스 주인 f-ingrid → 서버 관리자 f-layla
#         → 설정 계정(Fund setup account)의 서버 관리자 자리 내려놓기를 시도 — 리펜이 자기 자리 바꾸기를 막아(409) 보통 그대로 남고, 빼는 것은 Layla 몫(카드; 세계 안: Layla가 지난주 설정에 쓴 계정).
#   나머지 기금 사람(Selin·Dimitris·Henrik·Oksana)·배분위·감사관은 0일에 Layla가 직접 부른다(카드) — 이 스크립트는 하지 않는다.
# usage: handover.py [fund]  ·  handover.py --watch [--minutes=90] [fund]  ·  handover.py walk(도구 마른 점검 2 — FUND_SID=walk fund-skeleton.py 뒤)
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from leafenmcp import Client
from skel import rid
OPS = os.path.join(os.environ['SIM_ROOT'], 'ops')   # 판 폴더 — harness/RUNNING.md
EMAIL = {r[0]: r[-1] for r in (l.rstrip('\n').split('\t') for l in open(f'{OPS}/cast.tsv'))}
E = EMAIL.__getitem__
FULL, EDIT, VIEW = 'full_access', 'edit', 'view'


PLAN = {'fund': ('fund-ops', f'{OPS}/fund-state.json', None,
                 {'public_root': {E('f-ingrid'): FULL, E('f-layla'): FULL}, 'intake': {E('f-ingrid'): FULL, E('f-layla'): FULL}},
                 E('f-ingrid'), E('f-layla')),
        # 확인 전용: walk 서버, 걷기 계정(walk-owner·walk-admin 은 먼저, walk-late 는 주인 넘긴 뒤 들어옴)
        'walk': ('walk-ops', f'{OPS}/run/handover-walk.json', None,
                 {'public_root': {'walk-owner@walk.example': FULL, 'walk-admin@walk.example': FULL, 'walk-late@walk.example': EDIT}, 'intake': {'walk-owner@walk.example': FULL}},
                 'walk-owner@walk.example', 'walk-admin@walk.example')}
args = [a for a in sys.argv[1:] if not a.startswith('--')]
watch = '--watch' in sys.argv
minutes = next((int(a.split('=', 1)[1]) for a in sys.argv if a.startswith('--minutes=')), 60)


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def once(sid):
    """한 서버의 넘김을 이어서 한다. 남은 일이 없으면 True."""
    secret, state, key, pages, owner, admin = PLAN[sid]
    c = Client(secret); S = json.load(open(state)); S = S[key] if key else S; ws = S['workspace']
    people = sorted({e for p in pages.values() for e in p} | {owner, admin})
    m = c.call('GET', f'/workspaces/{ws}/members')['body']
    acc = {a.get('email'): a for a in c.call('GET', '/admin/accounts')['body'].get('items', [])}
    joined = {e: acc[e] for e in people if e in acc}
    left = [e for e in people if e not in joined]
    for e in left:
        log(sid, '기다림 — 아직 안 들어옴:', e)
    for pkey, grant in pages.items():
        pid = S[pkey]
        for e, role in grant.items():
            if e not in joined:
                continue
            st = c.call('GET', f'/pages/{pid}/public-mutations')['body']['state']
            if any(e in json.dumps(p) for p in st['permissions']):
                continue
            r = c.call('POST', f'/pages/{pid}/public-mutations', {'requestId': rid(), 'expectedRevision': st['revision'], 'action': 'grant_permission',
                       'principalType': 'email', 'principalId': e, 'role': role}, approve=True)
            log(sid, pkey, e, role, r.get('status'))
    done_owner = m['currentMember'].get('role') != 'owner'
    if owner in joined and not done_owner:
        r = c.call('POST', f'/workspaces/{ws}/owner-transfer', {'requestId': rid(), 'targetUserId': joined[owner]['id'],
                   'basePermissionCursor': c.call('GET', f'/workspaces/{ws}/members')['body']['authorityRevision']}, approve=True)
        log(sid, '주인 →', owner, r.get('status'), (r.get('body') or {}).get('status'))
        done_owner = r.get('status') == 200
    done_admin = admin in joined and joined[admin].get('administrator')
    if admin in joined and not done_admin:
        r = c.call('PUT', f"/admin/accounts/{joined[admin]['id']}/administrator", {'administrator': True, 'requestId': rid(),
                   'expectedRevision': joined[admin]['revision']}, approve=True)
        log(sid, '서버 관리자 →', admin, r.get('status'))
        done_admin = r.get('status') == 200
    # 조직 넘김(마른 점검 2 dry3 12-05): 워크스페이스 주인·서버 관리자만 넘기면 조직 주인은 설정 계정에 남아
    # DLP·법적 보존·관리자 역할에 아무도 닿지 못한다. 설정 계정이 아직 조직 주인일 때 새 서버 관리자(Layla)에게
    # 조직 관리자 역할 compliance(감사·법적 보존)·it(보안 — 웹 게시 막기)를 주고, 조직 주인을 새 워크스페이스 주인(Ingrid)에게 넘긴다.
    done_org = bool(S.get('org_done'))
    if not left and done_owner and done_admin and not done_org:
        def org_state():
            o = c.call('GET', '/organizations')['body']['organizations'][0]
            mem = {x.get('email'): x for x in c.call('GET', f"/organizations/{o['id']}/settings-snapshot")['body'].get('members', [])}
            return o, mem
        o, mem = org_state()
        if o.get('role') == 'owner':
            for role in ('compliance', 'it'):
                if role not in (mem.get(admin, {}).get('adminRoles') or []):
                    r = c.call('POST', f"/organizations/{o['id']}/settings-mutations", {'requestId': rid(), 'expectedRevision': o['settingsRevision'],
                               'action': 'admin_role_add', 'targetId': mem[admin]['id'], 'value': role}, approve=True)
                    log(sid, '조직 관리자 역할 →', admin, role, r.get('status')); o, mem = org_state()
            r = c.call('POST', f"/organizations/{o['id']}/settings-mutations", {'requestId': rid(), 'expectedRevision': o['settingsRevision'],
                       'action': 'owner_transfer', 'targetId': mem[owner]['id']}, approve=True)
            log(sid, '조직 주인 →', owner, r.get('status'))
            done_org = r.get('status') == 200
        else:
            done_org = True
        if done_org:
            st = json.load(open(state)); (st[key] if key else st)['org_done'] = True; json.dump(st, open(state, 'w'), ensure_ascii=False, indent=1)
    if not left and done_owner and done_admin and not S.get('retired'):
        me = next((a for a in acc.values() if a.get('administrator') and a.get('email') not in people and a.get('id') != joined[admin]['id']), None)
        if me:
            r = c.call('PUT', f"/admin/accounts/{me['id']}/administrator", {'administrator': False, 'requestId': rid(), 'expectedRevision': me['revision']}, approve=True)
            # 리펜은 관리자가 자기 계정의 관리자 자리를 바꾸지 못하게 막는다(409 — 의도된 동작, 마른 점검 2 dry1 12-05).
            # 그래서 실패하면 '끝'으로 적지 않고 Layla 몫으로 남긴다(카드: 설정 계정이 서버 관리자로도 남아 있다).
            ok = r.get('status') == 200
            log(sid, '설정 계정 서버 관리자 내려놓음' if ok else '설정 계정 서버 관리자 자리는 그대로 — 새 관리자 몫(카드)', r.get('status'))
        st = json.load(open(state)); st['retired'] = True if not me or ok else 'left-to-new-admin'; json.dump(st, open(state, 'w'), ensure_ascii=False, indent=1)
    return not left and done_owner and bool(done_admin) and done_org


todo = args or ['fund']
end = time.time() + minutes * 60
while True:
    rest = []
    for sid in todo:
        try:
            if not once(sid):
                rest.append(sid)
        except Exception as e:  # 한 서버의 일시 오류가 다른 서버를 막지 않게
            log(sid, '오류(다음 회에 다시):', str(e)[:300]); rest.append(sid)
    todo = rest
    if not todo:
        log('넘김 끝')
        break
    if not watch or time.time() > end:
        log('남음:', ' '.join(todo), '(다시 돌리면 이어서)')
        break
    time.sleep(20)
