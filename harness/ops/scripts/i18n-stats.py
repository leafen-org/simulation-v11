#!/usr/bin/env python3
"""화면 언어 관찰 모으기 — v10 본판(56명, 한 사람 한 언어). 블로그 후보 ①.

읽음: <root>/persons/*/events.jsonl 의 what=i18n 줄({"lang","kind","suspect"?}), <root>/ops/cast.tsv(없으면 roster.tsv)
쓰는 곳: <out>/i18n.md, <out>/i18n.json (기본 out = <root>/evidence)
kind: english-left | cut | placeholder | rtl | date | number | other.  suspect:true = 어색한 말투 '의심'(에이전트 판단).
조용함도 보이게: i18n 줄이 0인 언어를, 그 사람이 남긴 사건 수와 함께 적는다(0이면 '사건 자체가 없음').
쓰는 법: python3 -I i18n-stats.py [--root M] [--out DIR]
"""
import argparse, collections, csv, datetime as dt, glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ROOT = os.path.dirname(os.path.dirname(HERE))
KINDS = ['english-left', 'cut', 'placeholder', 'rtl', 'date', 'number', 'other']
# what≠i18n 인데 말 문제로 보이는 줄(놓친 분류 후보)
HINT = re.compile(r'untranslat|not translated|english (?:left|text|string|label|word)s?\b(?! alt)|left in english|in english while|still in english|'
                  r'truncat|cut off|clipped|\{\{|\{[a-z_]+\}|(?:rtl|right-to-left).{0,40}(?:broken|wrong|flipped|reversed|misalign)|'
                  r'date format|number format|decimal comma|wrong locale|i18n|번역 안 된|영어로 남|잘림|날짜 꼴|숫자 꼴', re.I)


def load_cast(root):
    for name in ('cast.tsv', 'roster.tsv'):
        p = os.path.join(root, 'ops', name)
        if os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                return {r['slug']: r for r in csv.DictReader(f, delimiter='\t')}
    return {}


def lang_of(r):
    if r.get('lang'):
        return r['lang']
    loc = r.get('locale') or ''
    return loc.split('-')[0] if loc else '?'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=DEFAULT_ROOT)
    ap.add_argument('--out')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    out = os.path.abspath(a.out or os.path.join(root, 'evidence'))
    os.makedirs(out, exist_ok=True)
    cast = load_cast(root)
    lang_people = collections.defaultdict(list)
    for s, r in cast.items():
        lang_people[lang_of(r)].append(s)
    rows, hints, n_events, bad = [], [], collections.Counter(), 0
    for p in sorted(glob.glob(os.path.join(root, 'persons', '*', 'events.jsonl'))):
        slug = os.path.basename(os.path.dirname(p))
        for i, line in enumerate(open(p, encoding='utf-8', errors='replace'), 1):
            line = line.strip()
            if not line:
                continue
            try:
                e = json.loads(line)
            except Exception:
                bad += 1
                continue
            who = e.get('who') or slug
            n_events[who] += 1
            if e.get('what') == 'i18n':
                kind = (e.get('kind') or 'other').strip().lower()
                rows.append(dict(who=who, co=e.get('co', ''), lang=e.get('lang') or lang_of(cast.get(who, {})),
                                 kind=kind if kind in KINDS else 'other', kind_raw=kind, suspect=bool(e.get('suspect')),
                                 server=e.get('server', ''), via=e.get('via', ''), ts=e.get('ts', ''), sim=e.get('sim', ''),
                                 page=e.get('page', ''), summary=e.get('summary', ''), ok=e.get('ok'), src=f'{os.path.relpath(p, root)}:{i}'))
            elif HINT.search(str(e.get('summary', '')) + ' ' + str(e.get('page', ''))):
                hints.append(dict(who=who, lang=lang_of(cast.get(who, {})), what=e.get('what'), ts=e.get('ts', ''),
                                  summary=e.get('summary', ''), src=f'{os.path.relpath(p, root)}:{i}'))
    by_lang = collections.defaultdict(list)
    for r in rows:
        by_lang[r['lang']].append(r)
    all_langs = sorted(set(lang_people) | set(by_lang))
    by_kind = collections.Counter(r['kind'] for r in rows)
    by_server = collections.Counter(r['server'] for r in rows)
    sus = sum(r['suspect'] for r in rows)
    silent = [l for l in all_langs if not by_lang.get(l)]
    stamp = dt.datetime.now().astimezone().isoformat(timespec='seconds')
    data = dict(generated=stamp, root=root, lines=len(rows), suspect=sus, bad_json=bad,
                languages=len(all_langs), languages_with_lines=len(all_langs) - len(silent),
                by_kind=dict(by_kind), by_server=dict(by_server),
                per_language={l: dict(people=lang_people.get(l, []), events=sum(n_events[s] for s in lang_people.get(l, [])),
                                      lines=len(by_lang.get(l, [])),
                                      kinds=dict(collections.Counter(r['kind'] for r in by_lang.get(l, []))),
                                      suspect=sum(r['suspect'] for r in by_lang.get(l, [])),
                                      rows=by_lang.get(l, [])) for l in all_langs},
                silent=silent, other_what_hints=hints)
    json.dump(data, open(os.path.join(out, 'i18n.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    L = [f'# 화면 언어 관찰 (what=i18n) — {stamp}', '',
         '에이전트가 자기 화면 언어에서 본 것. 말투는 에이전트 판단이라 **의심(suspect)**으로만 센다 — 번역 품질의 판정이 아니다.', '',
         f'- 줄 {len(rows)} · 의심 {sus} · 언어 {len(all_langs)}개 중 줄이 있는 언어 {len(all_langs) - len(silent)}개 · 조용한 언어 {len(silent)}개'
         + (f' · 깨진 JSON 줄 {bad}' if bad else ''), '',
         '## 종류별', '', '| kind | 줄 |', '|---|---|']
    L += [f'| {k} | {by_kind.get(k, 0)} |' for k in KINDS]
    L += ['', '## 서버별', '', '| 서버 | 줄 |', '|---|---|'] + [f'| {s or "?"} | {n} |' for s, n in by_server.most_common()]
    L += ['', '## 언어별', '', '| 언어 | 사람 | 사건 전체 | i18n 줄 | 종류 | 의심 | 보기(최대 2) |', '|---|---|---|---|---|---|---|']
    for l in all_langs:
        rs = by_lang.get(l, [])
        if not rs:
            continue
        ks = ', '.join(f'{k} {n}' for k, n in collections.Counter(r['kind'] for r in rs).most_common())
        ex = ' / '.join(f"{r['page'][:30]}: {r['summary'][:90]}".replace('|', '¦') for r in rs[:2])
        L.append(f"| {l} | {' '.join(lang_people.get(l, []) or sorted({r['who'] for r in rs}))} | {sum(n_events[s] for s in lang_people.get(l, []))} "
                 f"| {len(rs)} | {ks} | {sum(r['suspect'] for r in rs)} | {ex} |")
    L += ['', '## 조용한 언어 (i18n 줄 0)', '',
          '사건 전체가 0이면 그 세션이 기록을 안 남긴 것(관찰 없음과 다름).', '', '| 언어 | 사람 | 사건 전체 |', '|---|---|---|']
    for l in silent:
        ppl = lang_people.get(l, [])
        L.append(f"| {l} | {' '.join(ppl) or '-'} | {sum(n_events[s] for s in ppl)} |")
    L += ['', f'## what≠i18n 인데 말 문제로 보이는 줄 ({len(hints)}) — 분류 빠짐 후보', '']
    L += [f"- {h['lang']} {h['who']} ({h['what']}, {h['ts']}): {h['summary'][:160]} — `{h['src']}`" for h in hints[:60]] or ['없음.']
    if len(hints) > 60:
        L.append(f'- … 그 밖 {len(hints) - 60}줄은 i18n.json')
    L += ['', '## 의심(suspect) 줄 전부', '']
    L += [f"- {r['lang']} · {r['kind']} · {r['page'][:40]}: {r['summary'][:200]} — `{r['src']}`" for r in rows if r['suspect']] or ['없음.']
    open(os.path.join(out, 'i18n.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(f'i18n: 줄 {len(rows)}, 의심 {sus}, 언어 {len(all_langs)}(줄 있음 {len(all_langs) - len(silent)}, 조용 {len(silent)}), 분류 빠짐 후보 {len(hints)}')
    print('→', os.path.join(out, 'i18n.md'))


if __name__ == '__main__':
    main()
