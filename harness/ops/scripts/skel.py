# v11 뼈대 도우미 — page·DB·웹 폼·웹 게시를 상태 파일과 함께(다시 돌려도 겹치지 않음). portal-skeleton.py·vendor-skeleton.py 가 쓴다.
import json, os, re, uuid
from leafenmcp import Client


def rid():
    return 'v11-' + uuid.uuid4().hex[:16]


class Skel:
    def __init__(self, secret, state_file, base, key=None):
        """key 가 있으면 상태 파일 안의 그 칸만 이 뼈대의 상태(vendor-state.json = {"v1": …, "v2": …, "k": …})."""
        self.c, self.state_file, self.base, self.key = Client(secret), state_file, base, key
        whole = json.load(open(state_file)) if os.path.exists(state_file) else {}
        self.S = whole.get(key, {}) if key else whole

    def save(self):
        if self.key:
            whole = json.load(open(self.state_file)) if os.path.exists(self.state_file) else {}
            whole[self.key] = self.S
        else:
            whole = self.S
        tmp = self.state_file + '.tmp'
        json.dump(whole, open(tmp, 'w'), ensure_ascii=False, indent=1)
        os.replace(tmp, self.state_file)

    def workspace(self, name):
        S = self.S
        if 'workspace' not in S:
            S['workspace'] = self.c.tool('leafen_list_workspaces', {})['workspaces'][0]['id']; self.save()
        if S.get('ws_name') != name:
            self.c.call('PATCH', f"/workspaces/{S['workspace']}", {"requestId": rid(), "patch": {"name": name}})
            S['ws_name'] = name; self.save()
        return S['workspace']

    def page(self, key, title, content, parent=None):
        if key in self.S:
            return self.S[key]
        args = {"pages": [{"properties": {"title": title}, "content": content}]}
        if parent:
            args["parent"] = {"page_id": parent}
        res = self.c.tool('notion-create-pages', args)
        self.S[key] = res['pages'][0]['id']; self.save()
        return self.S[key]

    def db(self, key, title, schema, parent):
        if key in self.S:
            return self.S[key]
        text = json.dumps(self.c.tool('notion-create-database', {"parent": {"page_id": parent}, "title": title, "schema": schema}))
        db = re.search(r'/p/([0-9a-f]{32})', text); ds = re.search(r'collection://([0-9a-f-]{36})', text)
        self.S[key] = {"db": db.group(1), "ds": ds.group(1)}; self.save()
        return self.S[key]

    def attach(self, text, filename):
        att = self.c.tool('notion-create-attachment', {'content': text, 'filename': filename, 'content_type': 'text/markdown'})
        return att.get('suggested_markdown') or att.get('markdown_source') or ''

    def form(self, key, db, name, questions, title, description, ctitle, cbody):
        """웹(누구나) 폼: 보기 만들기 → content-graph 의 leafenForm → POST /forms configure audience web."""
        S, c = self.S, self.c
        if S.get(key, {}).get('token'):
            return S[key]
        if key not in S:
            v = c.tool('notion-create-view', {"database_id": db['db'], "data_source_id": db['ds'], "type": "form", "name": name,
                                              "configure": f'FORM QUESTIONS {questions}; FORM OPEN; FORM PERMISSIONS none'})
            S[key] = {"view": re.search(r'view://([0-9a-f-]{32,36})', json.dumps(v)).group(1)}; self.save()
        g = c.call('GET', f'/pages/{db["db"]}/content-graph')
        found = {}

        def walk(o):
            if isinstance(o, dict):
                if o.get('kind') == 'view' and o.get('value', {}).get('id') == S[key]['view']:
                    found['view'] = o['value']
                if o.get('kind') == 'databaseContainer':
                    found.setdefault('containers', []).append(o['value'])
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(g)
        view = found['view']
        cont = next(x for x in found['containers'] if view['dataSourceId'] in x.get('dataSourceIds', []))
        form = view['config']['leafenForm']
        form.update({'title': title, 'description': description})
        form['submit'].update({'confirmationTitle': ctitle, 'confirmationBody': cbody, 'buttonLabel': 'Send'})
        r = c.call('POST', '/forms', {'action': 'configure', 'mutationId': rid(), 'pageId': cont['pageId'], 'dataSourceId': view['dataSourceId'],
                                      'viewId': view['id'], 'audience': 'web', 'submitterAccess': 'none', 'form': form})
        link = r.get('body', r).get('formLink') or {}
        S[key].update({'token': link.get('token'), 'url': f"{self.base}/form/{link.get('token')}"}); self.save()
        return S[key]

    def publish(self, key, page, slug, title, description):
        """웹 게시(사이트) — 검색 노출 끔. 운영자가 맡긴 합성 서버의 일이라 승인 물음은 approve 로 답한다."""
        if self.S.get(key) == slug:
            return
        st = self.c.call('GET', f'/pages/{page}/public-mutations')['body']['state']
        r = self.c.call('POST', f'/pages/{page}/public-mutations', {
            'requestId': rid(), 'expectedRevision': st['revision'], 'action': 'publish_site', 'slug': slug, 'title': title,
            'description': description, 'allowIndexing': False, 'allowDuplicate': False, 'showSearch': True, 'showBreadcrumbs': True,
            'theme': 'system', 'showBranding': True, 'showShare': False}, approve=True)
        if r.get('status', 200) >= 300:
            raise RuntimeError(f'publish {slug}: {str(r)[:800]}')
        self.S[key] = slug; self.save()


def probe_form(base, token, marker):
    """로그인 없는 진짜 POST 로 웹 폼에 한 번 답한다(쿠키·키 없음). 글 칸은 marker 를 넣은 값, 메일 칸은 probe@walk.example, 주소 칸은 http://probe.walk.example.
    돌려줌: (rowId, 질문 수). 행은 부르는 쪽이 운영 키로 휴지통에 넣는다."""
    import urllib.request

    def post(body):
        r = urllib.request.Request(f'{base}/api/leafen/v1/forms', data=json.dumps(body).encode(),
                                   headers={'Content-Type': 'application/json'}, method='POST')
        with urllib.request.urlopen(r, timeout=30) as res:
            return json.loads(res.read().decode())
    d = post({'action': 'definition', 'token': token})
    props = {p['id']: p for p in d.get('properties', [])}
    answers = {}
    for q in d['form']['questions']:
        p = props.get(q['propertyId'], {}); t = p.get('type')
        if t == 'email':
            answers[q['propertyId']] = 'probe@walk.example'
        elif t == 'url':
            answers[q['propertyId']] = 'http://probe.walk.example'
        elif t == 'checkbox':
            answers[q['propertyId']] = False
        elif t in ('title', 'text', 'rich_text', None):
            answers[q['propertyId']] = f'{marker} probe'
    s = post({'action': 'submit', 'token': token, 'revision': d['revision'], 'requestId': rid(), 'answers': answers})
    return s.get('rowId'), len(d['form']['questions'])
