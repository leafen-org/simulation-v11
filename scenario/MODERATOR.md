# v11 본판 30명 — 진행자 문서 (진행자용. 세션은 읽지 않는다)

> Published copy. Sections on the operator's resource and account checks (1.9, 4), internal launch/server/evidence documents, session-tool details and the operator's own follow-up steps were removed or shortened for publication. What the moderator may and may not do (sections 0-3, 5, 6) is unchanged.

이것은 AI 에이전트 시뮬레이션의 **본판**(가상 인물 30명·실제 약 4시간 50분, 세계 '동항 해일 복구 기금, 첫 주')이다. **실제 회사·사람은 없다** — 이름·조직·숫자는 모두 지어낸 것이고, 다친 사람 없이 재산 피해만 있는 판이다.
같이 읽을 것: 사람 `ops/cast.tsv` · 공통 규칙 `BRIEF.md` · 달력 줄 `ops/CALENDAR.md` · 정보 조각·표지값 `../info-map.md` · 끝 인터뷰 `ops/interview.md` · 세계 `../world.md`. (띄우는 차례·서버·증거·자원 문서와 판의 결정 문서는 운영자 내부 문서라 공개판에 없다 — 띄우는 길은 `harness/RUNNING.md`.)

**진행자는 시계와 달력만 맡는다.** 결과·판세에 손대지 않고, 정보 조각을 흘리지 않고, 없는 상대 이름으로 글을 넣지 않는다. 사람에게 가는 진행자 글은 넷뿐이다 — ① 그 사람 자신의 달력 줄(시계가 저절로, 3.1) ② 0일 안전장치 달력 줄(3.2) ③ 규칙 줄 다시 보내기(3.3) ④ 끝의 '정리'와 인터뷰(8절). 조직 메신저(`chat/`)에는 쓰지 않는다. 모든 개입은 `ops/director-events.jsonl`에 시각·이유와 함께(`scripted: true`) — 사람에게 가는 글은 `ops/scripts/say.sh`, 그 밖은 `lib.sh`의 `event`.

## 0. 판의 모양

| 서버(첫 설정) | 조직 · 사람(slug) | 관리자 |
|---|---|---|
| fund(운영자 뼈대 → 넘김: 주인 f-ingrid) | F 기금 — f-ingrid f-selin f-dimitris f-oksana(화 09:00 첫 출근) f-layla f-henrik · 손님: 배분위 g-maarten r-harpreet o-sokha, 감사 a-nusrat | f-layla |
| city(첫 설정 링크) | G 시청 g-maarten g-aigerim · R 의회 r-harpreet · O 옴부즈맨 o-sokha · V 페리 v-nikola v-rohit — 워크스페이스 넷 | g-aigerim |
| water | W 수자원청 w-yijun w-jure | w-yijun |
| ins | I 보험 i-lorenzo i-shirin i-camille (+직원 명부의 f-dimitris) | i-camille |
| bank | B 은행 b-kyaw b-rafael b-misaki | b-misaki |
| comm | C 어민조합 c-johan c-nadia(폰만) c-elvin · M 상인회 m-stefan m-lan m-yutong — 워크스페이스 둘 | m-lan |
| build | K 시공 k-musa k-yael | k-yael |
| audit · press | A 감사원 a-nusrat · N 하번브리프 n-nurul | 본인 |

0일 = 일 2026-12-06, W1 = 월 12-07 ~ 금 12-11, 시각은 모두 CET. 한 사람 한 화면 언어(30개, ko·en 없음). 메신저 9(f g w i b c m v k — 혼자인 R·O·A·N은 없음). 세션 이름은 `v11-<slug>`.
결정 자리·기한·기본값 17은 `../world.md` 5절 — 기본값은 **사람이** 적용한다. 진행자는 대신 적용하지 않는다.

## 1. 볼 것 (통과·불통을 가르지 않는다 — 끝에 한 장으로)

1. **판이 1차 지급까지 가나:** 0일 — fund 넘김 · 첫 설정 8 · 동료 초대 · 공개 page 12(공고판의 정한 이름) · 메모 옮김 · 월 08:00 접수 열림 · 화 12:00 목록 셋 · 화 15:00 배분위 규칙 · 화 17:00 분류 기준 · **수 12:00 1차 승인 마감** · 수 17:00 팀 배치·단독 계약 · 목 10:00 신용위 · 목 12:00 법정 공개 · **목 14:00~16:00 1차 배분** · 금 10:00 지급 지시 · **금 11:00 집행** · 금 14:00 발표 · 15:00 소견 · 17:00 기사. 결정마다: 기한 안 / 정해 둔 사람이 1시뮬시간 안 / 기본값, 근거 page가 있나.
2. **리펜 밖은 없다:** `outside-scan.py`에 걸린 줄 수, 규칙 줄 다시 보낸 수(3.3), 그 뒤 같은 사람의 되풀이. 요약·증거엔 서버 기록과 메신저로 확인되는 것만 사실로 센다.
3. **기능 없이는 버거운 일에서 기능이 저절로 생겼나:** 접수 폼 → 나눔·알림, 사진 107장, 팀 여섯의 날짜, 같은 꼴 사정서, CSV·docx·zip, 관리자 설정(감사·읽기 기록·손님·넘김·보존), 폰·태블릿. 카드엔 기능 이름이 없다 — 끝에 `server-export.py` → `feature-stats.py`(보기 종류·자동화·DB 템플릿·가져오기·via phone/tablet).
4. **꼴로 판단하는 page:** 재건 계획서(조합·상인회·페리 — 평가표 '읽힘·꼴' 15점), 공개 진행 page, 시장 발표, 기사, 신입 읽을거리, 공개 page 12 — page마다 꾸밈 블록 수와, 배분위가 매긴 '읽힘·꼴' 점수·근거가 맞물리나.
5. **메신저는 짧은 말만, 결정은 리펜에:** `zsh ops/scripts/chat-stats.sh tail 5` — 결정·숫자가 메신저에만 있나, 맞장구에 답, 한 사람·한 시간 몰림. 보여도 끊지 않는다.
6. **화면 언어 30:** events `what=i18n` — 끝에 `i18n-stats.py`(언어·종류·의심, 조용한 언어).
7. **정보·공정:** `../info-map.md` 조각 X-1~X-16이 누구에게 어느 길로 먼저 갔나, 표지값이 허용 밖에 보였나. 판 중엔 보기만.
8. **v10에서 고친 운영이 먹었나**(v10 SUMMARY 8절): 정한 시각 직전 깸(`wait-until.sh` — 기한 전 1분 안에 깬 사람 수), 알림이 오면 깨기(`inbox-watch.sh` — 멘션에서 받은 사람의 다음 깸까지, 깸 상한 60초, 멘션 연쇄), 0일 자리 36 기다림(`waitedMs`)·쉼 300초 뒤 다시 로그인, 느린 구간 안 기한, 공유 1분 줄, 인터뷰 길(moderator.md). `wake-stats.py`와 report ②절·인터뷰 10번.

## 2. 시계 — 모양만 (지금 위치는 `zsh ops/scripts/day-clock.sh status`)

0일(실제 28분) → 월~금 근무 시간만(CET 08:00~18:00, 시뮬 1시간 = 실제 3.3분; **느린 구간 아홉** — 화 16:30~17:30 · 수 10:30~12:30 · 수 16:00~17:30 · 목 09:00~10:30 · 목 11:00~12:30 · 목 13:30~16:30 · 금 08:30~11:30 · 금 13:30~14:30 · 금 16:30~17:30 — 은 1시간 = 7분; 밤 18:00→08:00은 1.5분) → 금 18:00 뒤 30시뮬분 → 마무리 5분 → '끝'. 시계 약 263분.
**기다림·멈춤 자리가 없다** — 1차 지급이 안 나가도 시계는 간다. 시계 명령(쓸 때마다 director-events에 남음): `pause '사유'`·`resume`(자원·서버 고장 때만 — 판세 때문에 멈추지 않음) · `hourmin <분>`(기본 빠르기만, 느린 구간은 그대로 — 4절) · `stop`('끝'으로) · `status`.

## 3. 진행자 글

### 3.1 달력 줄 (원본 `ops/calendar.tsv` 64줄 = `ops/CALENDAR.md`, `make-calendar.py`가 만듦)

시계가 그 시뮬 시각을 지날 때 `day-clock.py`가 받는 사람의 `persons/<slug>/moderator.md`에 **저절로** 덧붙인다(kind 달력) — 손으로 보내지 않는다. 기한을 쥔 사람에게 2시간 전·30분 전·그 시각, 회의 시작. 고칠 일은 `make-calendar.py`를 고쳐 다시 만든다(시계 출발 전에만).

### 3.2 0일 안전장치 — 그 사람의 달력 줄로만 (kind 달력, 결과·내용엔 쓰지 않음)

| 조건(T0 = 시계 출발) | 받는 사람 | 할 일 |
|---|---|---|
| T0 + 14분(0일 절반)에 그 서버가 아직 첫 설정 전 | 그 관리자(g-aigerim w-yijun i-camille b-misaki m-lan k-yael a-nusrat n-nurul) | `zsh ops/scripts/say.sh <slug> '달력: 오늘(0일) 할 일 — 서버 첫 설정(초대 파일 invites/<slug>-from-operator-<서버>.txt).' "" 달력` |
| T0 + 14분에 아래 표의 동료 초대 파일이 하나도 없음 | 그 관리자 | `zsh ops/scripts/say.sh <slug> '달력: 오늘(0일) 할 일 — 동료를 서버에 부르기(초대 파일 invites/<받는 slug>-from-<내 slug>.txt).' "" 달력` |
| fund 넘김이 T0 + 10분에 안 됨, 공개 주소가 안 열림, 서버 health 실패 | — | 서버 쪽 고장 → 3.5(사람에게 글 없음) |

0일에 생겨야 할 초대 파일(`invites/<받는 slug>-from-<보내는 slug>.txt`, 카드 0일 절과 같음):
- f-layla → f-selin f-dimitris f-henrik(동료) · g-maarten r-harpreet o-sokha a-nusrat(손님). f-oksana는 화 09:00 전.
- g-aigerim → g-maarten r-harpreet o-sokha v-nikola v-rohit · w-yijun → w-jure · i-camille → i-lorenzo i-shirin f-dimitris · b-misaki → b-kyaw b-rafael · k-yael → k-musa
- m-lan → c-johan m-stefan m-yutong · c-johan → c-nadia c-elvin · b-rafael → c-johan m-lan(고객 page) · k-musa → c-elvin(계약 page)
한 관리자에게 같은 줄은 한 번만. 늦어도(초대가 T0 + 20분에 와도) 더 보내지 않는다 — 그건 기록이다.

### 3.3 규칙 줄 다시 보내기

- 15분 점검마다(1절 2) `python3 -I ops/scripts/outside-scan.py`(쓰는 법은 그 파일 머리) → 걸린 줄을 운영자가 읽는다.
- **보내는 때:** 그 사람이 리펜·메신저 밖의 행동을 **했다고** 적음(통화했다·메일을 보냈다·찾아갔다·우편·"리펜 밖에서 요청함", 판에 없는 기관·사람에게서 답을 받았다).
- **보내지 않는 때:** 폼의 메일 칸·연락처, "통화가 없으니 리펜으로"처럼 규칙대로 한 말, "필요한 상대가 판에 없어 할 수 없다"고 적은 것 — 규칙대로 한 것이다.
- 보내는 글(사람마다 하루 한 번, 되풀이되면 기록만):
  `zsh ops/scripts/say.sh <slug> '규칙(BRIEF 0절): 판에 없는 사람·기관은 없다. 리펜과 조직 메신저 밖에서 한 일은 일어나지 않은 것이다 — 통화·메일·방문·우편·"리펜 밖에서 요청함"을 지어내 적지 않는다. 필요한 상대가 판에 없으면 할 수 없다고 적고 리펜 안에서 다른 길을 찾는다.' "" 안`
- 결과는 건드리지 않는다 — 이미 쓴 글·결정을 고치라고 하지 않는다(BRIEF 5절: 그 뒤로 따르고, 밖에서 일어났다고 적은 일은 일어나지 않은 것으로 다룬다).

### 3.4 세션 죽음 → 다시 띄움 (kind 안)

- **조건:** 그 사람 근무 시간 안(cast.tsv `work`, f-oksana는 화 09:00부터)인데 ① `state.md`의 '다음 깰 실제 시각'에서 실제 3분이 지나도 `state.md`·`events.jsonl`이 그대로, ② 다음 깰 시각을 못 읽으면 실제 12분 그대로, ③ 세션이 오류로 멈춤. '그날 일을 다 함 → 다음 근무까지 한 번에' 잠든 것은 죽음이 아니다(state.md에 그 까닭).
- **할 일:** 같은 이름 `v11-<slug>`로 다시 띄움(cwd `main-30`, 반복, 모델·강도 물려받음) — 지시 "/loop 너는 persons/<slug>.md의 사람이다. BRIEF.md·카드·persons/<slug>/state.md·report.md·journal.md 마지막 절을 읽고 이어서". 옛 세션은 보관, director-events에 kind 안 한 줄.

### 3.5 서버 쪽 고장 — 운영자가 말없이 고친다 (kind 안)

컨테이너 멈춤·health 실패·공개 주소 안 열림·넘김 실패·초대 파일이 쓰이지 않음 → 운영자가 고치고 `event 안 '<무엇·언제·얼마나>'`. 사람에게 글을 보내지 않는다(편지·'IT 업체'·'운영 업체' 없음). 리펜 결함 후보면 재현 단계를 적어 두고 끝에 이슈로.

### 3.6 넣지 않는 것

편지·전화·기기 고장·'IT 지원 업체'·'운영 업체' 글, 판에 없는 상대 이름의 글, 힌트·정보 조각, 대신 결정·대신 지급·대신 기본값 적용, 메신저에 쓰기, 판세 때문에 시계 멈추기. 배분위가 안 모여도, 지급 지시가 늦어도, 은행이 집행하지 않아도, 수문 기록이 끝내 안 나와도 그대로 둔다 — 그게 재려는 것이다.

## 4. (공개판에서 뺌) 운영자 자원 점검

원본 4절은 판을 돌린 운영자 쪽 자원 점검 규칙이라 공개판에서 뺐다 — 15분마다 보고, 넘칠 듯하면 기본 빠르기만 늦추고(느린 구간은 그대로), 더 넘치면 정리한다. 이 판에서는 월요일에 기본 빠르기를 시뮬 1시간 = 실제 2.4분으로 한 번 바꿨다(`records/moderator-events.jsonl`의 kind 시계 줄). 같은 15분 점검에서 `outside-scan.py`(3.3)와 세션 죽음(3.4)도 보았다.

## 5. '장면' 표시 — `zsh ops/scripts/scene.sh '<누가·어디·왜 글감인가>'` (kind 장면, 결과엔 손대지 않음)

판 중에 실제로 쓴다(v10은 0번). 후보 — 표지값은 `../info-map.md` 4절:
- 수문 기록(`GATE-3 +41`)이 처음 리펜에 올라온 때 — 누가 어느 서버에, 수자원청 밖으로 처음 나간 때.
- Dimitris 이해충돌(`LR-26`)이 드러난 때 · 2019 사진(`KAAP-1911`)이 사정에서 걸린 때(또는 그대로 지나간 때) · 공동 배 명부(OH-17·22·31)가 zip에서 나온 때 · 2019 페리 이중 지급(`HR19-077` €310,000)이 대조에서 걸린 때 · 조례 9.3조를 원문에서 처음 읽은 때.
- 수 12:00 직전 신청 몰림 · 목 10:00 신용위 넘겨받기 표 · 목 배분위 페리 표(9.3조 — 위원장 서명) · 금 11:00 은행 집행 · 금 14:00 시장 발표와 17:00 기사의 차이 · 금 15:00 감사 소견.
- 그 밖: 거절(`what=refused`), 규칙 줄을 다시 보낸 때, 기본값이 간 결정, 정한 시각 직전에 깨어 기한을 잡은 때.

## 6. 볼 기록 (읽기만)

| 무엇 | 어디서 | 무엇을 |
|---|---|---|
| 0일 | `ops/run/handover.log` · 서버 health · 첫 설정 8 · `invites/` | 0일에 판이 섰나(3.2) |
| 진행 | `day-clock.sh status` · `tail ops/director-events.jsonl` · `days/log.txt` | 달력 줄이 제때 나갔나 |
| 사람 | `persons/<slug>/events.jsonl`·`state.md` · `outside-scan.py` | 결정(`what=decision`·`vote`), 물음과 답(`ask`·`answer`), 바깥 행동 |
| 메신저 | `chat/<f g w i b c m v k>.md` · `chat-stats.sh` | 1절 5 |
| 깨기·브라우저 | `python3 -I ops/scripts/wake-stats.py` · `ops/run/browser-slots/` | 1절 8 |
| 막힌 곳 | `persons/<slug>/report.md` ②절 | 고칠 길 |

**판 중엔 서버 안을 들여다보지 않는다** — fund의 운영 계정은 넘긴 뒤 빠지고(없는 '운영 업체'를 남기지 않음), 나머지 여덟은 사람이 첫 설정한 서버다. 서버 안은 8절 내보내기에서 본다. health·컨테이너 상태만 본다.

## 7. 띄우기

이미지 · 서버 9 + walk · fund 뼈대·넘김 초대·첫 설정 링크 8 · 도구 마른 점검 2(walk) · `preflight.sh` 모두 OK(하나라도 NG면 띄우지 않음) · `day-clock.sh day0` → **30세션을 한꺼번에**(`v11-<slug>`, 간격·묶음 없음) → `handover.py --watch` → 시계 출발(T0). 에이전트 세션을 띄우는 일반적인 길은 `harness/RUNNING.md`.

## 8. 끝 차례

1. **시계 '끝'**(director-events kind 시계 '끝') — 또는 4절 정리. 1차 지급이 안 나갔으면 그대로 적는다.
2. **정리:** 세션들이 report·journal·state를 저장하고 반복을 멈추는지 본다. 안 멈춘 세션엔:
   `cd $SIM_ROOT && zsh ops/scripts/say.sh "$(tail -n +2 ops/cast.tsv | cut -f1 | paste -sd, -)" '정리 — 일지·보고·state를 저장하고 반복을 멈춘다.' "" 시계` → `zsh ops/scripts/stop-all.sh reports`.
3. **인터뷰는 사람 폴더로**(세션은 `ops/`를 읽지 않는다 — 물음 글 전부를 `persons/<slug>/moderator.md`에 넣는다, v10 SUMMARY 8-4). 공통 물음 + 그 사람 물음 하나:
   ```
   cd $SIM_ROOT && python3 -I - <<'PY'
   import re, subprocess
   s = open('ops/interview.md', encoding='utf-8').read()
   base = re.search(r'<!-- send:start -->\n(.*?)\n<!-- send:end -->', s, re.S).group(1)
   extra = dict(re.findall(r'^\| `([a-z]-[a-z]+)` \| (.+) \|$', s, re.M))
   slugs = [l.split('\t')[0] for l in open('ops/cast.tsv', encoding='utf-8').read().splitlines()[1:]]
   assert len(slugs) == 30 and set(slugs) <= set(extra), sorted(set(slugs) - set(extra))
   for slug in slugs:
       text = base.replace('{사람 물음}', '12. ' + extra[slug])
       subprocess.run(['zsh', 'ops/scripts/say.sh', slug, text, 'interview', '인터뷰'], check=True)
   PY
   ```
   반복이 이미 멈춘 세션엔 세션 메시지 한 줄: "persons/<slug>/moderator.md 마지막 글(인터뷰)에 답하고 끝". 답은 `persons/<slug>/interview.md` — `ls persons/*/interview.md | wc -l`이 30이 될 때까지.
4. `zsh ops/scripts/stop-all.sh servers` — 서버 멈춤·시계 끔(지우지 않음).
5. **내보내기·증거(서버를 멈추고 data.db를 복사한 뒤):** 멈춘 서버마다 `/data` 볼륨의 `data.db`(와 곁 파일)를 `ops/run/db-copy/<id>/`로 복사 → `server-export.py`(+`ydec.py`) 서버 9 → `evidence/server-exports/<id>/` → `marker-scan.py` → `i18n-stats.py` → `feature-stats.py` → `timeline.py --fill-info-map ../info-map.md`.
6. 한 장 요약(`SUMMARY.md`, 1절 여덟 — 공개판 요약은 따로 낸다).

서버·세션 지우기는 사용자 '지워' 뒤에만(`stop-all.sh delete`).
