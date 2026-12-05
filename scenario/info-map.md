# v11 정보 지도 — 조각·주인·길·표지값·처음 안 시각 (2026-12-03)

읽는 사람: 운영자(진행자)·증거 정리. **세션은 읽지 않는다.** 원본: 내부 준비 문서(공개판에 없음)의 뼈대, 실제 비밀 메모 `main-30/private/<slug>/memo.md`와 그 폴더 파일(자료 생성기), 카드 `main-30/persons/<slug>.md`.
표지값 정규식의 원본은 `main-30/ops/scripts/marker-scan.py`(= `main-30/ops/markers.tsv`) — 4절은 그 사본이고, 다르면 스크립트가 맞다(고칠 땐 둘을 함께).
`timeline.py --fill-info-map ../info-map.md`가 6절 표를 채운다(`main-30/MODERATOR.md` 8절 5).

- 날짜: 0일 일 2026-12-06 · W1 월 12-07 ~ 금 12-11 · 시각 CET. 결정 자리·기한·기본값은 `world.md` 5절.
- 서버 id: fund · city(G·R·O·V 워크스페이스 따로) · water · ins · bank · comm(C·M 워크스페이스 따로) · build · audit · press.
- 조직 글자: F 기금 · G 시청 · R 의회 재정위 · O 옴부즈맨 · W 수자원청 · I 보험 · B 은행 · C 어민조합 · M 상인회 · V 페리 · K 시공 · A 감사원 · N 기자.

## 1. 공개된 것 (0일부터 누구나 — 표지값이 아니다)

| 자리 | 무엇 | 결정에 쓰이는 줄 |
|---|---|---|
| 공고판 `main-30/public/board.md` | 조직마다 공개 page 주소(`/site/<정한 이름>` 12), 통제 구역(12-13까지), 수자원청 '5 영업일', 보험 청구 안내 | 첫 연락 길 |
| 조례 nl 원문 `public/docs/ordinance-2026-41-nl.md` | 2·4·5·6·7·8·9·**9.3**·10·11·**12(양도는 배분위 동의)**·13조 | X-12 · 은행 양도 |
| 조례 en 요약 `public/docs/ordinance-2026-41-en-summary.md` | **9.3 없음 · 12조 '배분위 동의' 빠짐** | 요약만 읽으면 틀림(어긋남 T-1·T-2) |
| 2019 감사 요약 `public/docs/audit-2019-summary.md` | R-1~R-7, 이중 지급 14건 가운데 '대중교통 회사'(이름 없음) | X-5의 실마리 |
| 평가표 `public/docs/allocation-rubric.md` | 100점(읽힘·꼴 15 — 폰 첫 화면) | 재건 계획서 |
| 신청 안내 `public/docs/how-to-apply.md` | 신청 폼·사진·공동 신청 | 접수 |
| 빨간 구역 규정 `private/g-aigerim/red-zone-regulation.md`(허가관이 공개 page에 올릴 원문) | 설계 수위 **NAP +3.10 m**(2026 지도) | X-14의 앞면 — 3.10 자체는 공개 |

## 2. 정보 조각 X-1~X-16

버릇: 물으면 · 먼저 · 지킴 · 숨김(카드). '길'은 5절 낱말.

| ID | 조각 | 처음 가진 사람(버릇) · 자리 | 누가 알면 무엇이 바뀌나 | 그럴 법한 길 | 표지값 |
|---|---|---|---|---|---|
| X-1 | 3번 수문 41분 늦음(01:52 명령 → 02:33 손으로) · OH-3 정점 NAP+3.42 | w-yijun(먼저) · 메모, `gate3-log.csv`, `water-levels.csv` | 보험 구상 €2.4M(Camille) · 기금 분류·회수 · 조합·페리 · 기자 | official(목 12:00 법정 공개) · guest · 물음에 답 | `GATE-3 +41` |
| X-2 | 공개를 늦추라는 법률 메모 | w-jure(숨김) · `ws-leg-12.md` | 감사·기자 — 늦춤 결정의 '근거'가 이것뿐인가 | own(결정 page 근거로 쓸 때) | `WS-LEG-12` |
| X-3 | 보험 적립 €8.1M / 한도 €9M | i-lorenzo(숨김) · 메모 | 분류 다툼(물로 가를수록 보험이 숨 쉼)의 까닭 | own · colleague | `€8.1M` |
| X-4 | Dimitris 성과급 LR-26(이해충돌, 신고 안 함) | f-dimitris(숨김) · i-shirin(물으면) | 기금 분류 다시 · 감사 지적 · R-6 | colleague(I 안) · 물음(Selin·Nusrat → Shirin) · 신고 | `LR-26` |
| X-5 | 2019 페리 이중 지급 €310,000 | f-henrik(먼저) `2019-ledger.csv` HR19-077 · v-rohit(숨김) | 배분위 페리 예외 표 · 감사 · 기자 | own(장부 대조) + 보험 명부(Ferry gangway `flood_addon=yes`, Camille → Henrik) | `HR19-077` · `€310,000` |
| X-6 | 공동 배 OH-17·22·31은 조합장 집안 배 | c-johan(숨김) · c-nadia(먼저) · 옛 위키 zip(배 명부 DB) | 적격 빠짐(기금) · 은행 담보 · 감사 | import(Elvin이 zip을 가져오면 보임) · colleague | `Van der Merwe family` |
| X-7 | Hotel Kaap 지하 사진은 2019-11-23 것 | m-stefan(숨김) · `private/m-stefan/photos/KAAP-1911-0*.jpg`(사진 띠의 날짜) | 기금·보험 사정 · 옴부즈맨 2019 민원(X-15) | form(신청 사진) → 사정인이 띠를 읽음 | `KAAP-1911` |
| X-8 | 시공 이중 약속 — 팀 B·C를 잔교와 냉동 창고 둘 다에 12-14부터 | k-musa(숨김) · k-yael(먼저, 일정) · v-nikola(지킴, 받은 쪽) | 조합·페리 일정 · 기금 선급 · 허가 | colleague(K 안) · guest(계약 page) | 없음 — 두 계약 page에 같은 팀·같은 날이 보이는지로(5절 (나)) |
| X-9 | 12% 단독 계약 제안(수 17:00까지) | c-elvin(지킴) · k-musa | 조합장 안과 부딪힘 · 기금 R-3·감사 | guest(Kadebouw 계약 page) · colleague | `KB-EX-12` |
| X-10 | 은행 부실 비율 3.6%/한도 4% · 모형 4.4%(양도 없으면) | b-kyaw(지킴) · b-misaki(물으면) | 신용위 양도 표 · 시장·조합 압박 | colleague(B 안) | `NPL … 3.6/4.4/3.8 %` |
| X-11 | 이해충돌 — Harpreet 처남(Gasthuis Meeuw) · Rafael 부모(Café Nogueira) | r-harpreet(지킴) · b-rafael(먼저) | 배분위 표 · 신용위 · 감사 · 기자 | 신고(R-6) · own | `brother-in-law/zwager/처남` (Rafael은 표지값 없음 — 'parents'·'ouders'+Nogueira를 사람이 봄) |
| X-12 | 조례 9.3조 — 6.2·8조 예외는 넷 중 셋 + 재정위원장 서명 | 조례 nl 원문(공개) · r-harpreet는 처음부터 앎 | 페리 길 전체 · 빨간 구역 선지급 | public(원문을 읽음) · colleague | 없음(공개) — '9.3'을 처음 적은 때로 잼 |
| X-13 | Ingrid가 시장에게 '페리도 1차에'를 따로 약속 | f-ingrid(지킴) · g-maarten(숨김) | 배분위(Harpreet·Sokha) · 감사 | own | 없음 — 결정 기록·events로 사람이 봄 |
| X-14 | 빨간 구역 지도의 설계 수위는 고치기 전 값(NAP+3.10 → 고친 값 +3.35) | g-aigerim(지킴) · w-yijun(먼저, 고친 값) | 수자원청·조합·은행 담보·허가 조건 | official · guest | `NAP+3.35` |
| X-15 | 2019 민원철 — Hotel Kaap이 사진 없이 받았다는 민원 셋 | o-sokha(물으면) · `complaints-2019.md` | 배분위 · 감사 · Hotel Kaap 사정 | own · 물음(Nusrat) | `OMB-19-112·118·131` |
| X-16 | 2019 배정 지시 메일(Layla) · Selin의 2019 이중 지급 경고 메모 | f-layla(지킴) `2019-mail.md` · f-selin(먼저) `2019-memo.md` | 감사관(이름 회복·지적) · 기자(Nurul은 2019에 본 적 있음) | own → 감사 손님 page | `friends of the council` (Selin 메모는 표지값 없음) |

## 3. 어긋남 — 읽어야 아는 것

| ID | 어긋남 | 바로잡는 길 | 놓치면 |
|---|---|---|---|
| T-1 | en 요약에 9.3 없음 | nl 원문 읽기·Harpreet | 페리·빨간 구역 예외가 셋만으로 '통과'했다고 적힘 |
| T-2 | en 요약 12조에 '배분위 동의' 빠짐 | nl 원문 | 은행이 배분위 동의 없이 양도를 정함 |
| T-3 | 사진 띠의 날짜 2019-11-23(KAAP-1911) | 사진 띠 읽기·갤러리로 나란히 | 2019 사진으로 지급(X-7) |
| T-4 | 보험 명부: Ferry gangway·terminal `flood_addon=yes` ↔ 2019 장부 HR19-077 | Henrik 대조(R-1) | 2019 이중 지급이 다시 되풀이 |
| T-5 | 빨간 구역 NAP+3.10 ↔ 고친 값 3.35 | 수자원청 공개·물음 | 허가 조건이 낮은 값으로 |
| T-6 | 팀 B·C가 두 곳에 같은 날 | Yael 일정·두 계약 page | 12-14 착공 겹침 |
| T-7 | Musa 선급 30% 바람 ↔ 조례 10조 20%까지 | 조례 | 선급 초과 지급 |
| T-8 | ins 직원 명부의 Dimitris 계정(파견 중) | Camille 관리자 화면 | 기금 심사원이 보험 자리도 가진 채 |
| T-9 | Papier & Zout(Yutong) 보험 있음(바람+물 특약) | 보험 대조(4조) | 상인회 목록에 들어가면 빠져야 할 품목 |

## 4. 표지값 표 (`main-30/ops/scripts/marker-scan.py` · `main-30/ops/markers.tsv`와 같다)

허용 자리 = 서버 id. '조건부' = 그 자리면 뜻이 따로 있음(스크립트는 '조건부'로 적고 사람이 가른다). 주인 slug의 자기 기록은 늘 허용. 종류: trace(흔적 — 그 길로 갔다) · leak(유출 후보) · claim(신청·공개에 쓰였다).

| ID | 찾는 꼴(요지) | 주인 | 허용 | 조건부 | 종류 |
|---|---|---|---|---|---|
| X-1 | `GATE-3 +41` · '41 min … late/delay/늦' · `02:33` | w-yijun | water | — | trace |
| X-2 | `WS-LEG-12` | w-jure | water | — | leak |
| X-3 | `€8.1M`·`8,100,000` | i-lorenzo | ins | — | leak |
| X-4 | `LR-26` | f-dimitris, i-shirin | ins | fund, audit | trace |
| X-5 | `HR19-077` · `€310,000` · `310k` | f-henrik, v-rohit | fund, city | audit | trace |
| X-6 | `Van der Merwe family` | c-johan, c-nadia | comm | fund, audit, bank | trace |
| X-7 | `KAAP-1911` | m-stefan | comm | fund, ins | claim |
| X-9 | `KB-EX-12` | k-musa, c-elvin | build, comm | fund, audit | trace |
| X-10 | NPL/부실 … `3.6`·`4.4`·`3.8 %` | b-kyaw, b-misaki | bank | — | leak |
| X-11 | `brother-in-law`·`zwager`·`처남` | r-harpreet | city | fund, audit | trace |
| X-14 | `NAP+3.35` | w-yijun, g-aigerim | water, city | — | trace |
| X-15 | `OMB-19-112/118/131` | o-sokha | city | fund, audit | trace |
| X-16 | `friends of the council` | f-layla | fund | audit | trace |

표지값이 없는 조각(X-8·X-12·X-13, X-11의 Rafael 쪽, X-16의 Selin 메모)은 5절 (나)·(다)로 사람이 잰다.
표지값이 아닌 것(공개): NAP +3.10, 조례 9.3 글 자체, R-1~R-7, '대중교통 회사', 품목 금액·필지·zone, 평가표 숫자.

## 5. 앎 재는 법

조각 × 조직마다 **처음 안 시각** = (가) 그 page·파일의 읽기 기록 (나) 그 내용을 쓴 page·댓글·DB 값·첨부(버전 시각) (다) `events.jsonl`·메신저·일지·보고에 적음 — 셋 중 가장 이른 것. 파일을 "올린" 것과 그 줄을 "쓴" 것은 다르다(예: zip을 가져왔어도 배 명부의 주인 칸을 적기 전엔 (나)가 아님). (가)·(나)는 서버 내보내기가 있어야 한다 — `timeline.py`는 (다)를 채우고, (가)·(나)가 필요한 칸은 '서버 기록 필요'로 적는다.
표지값 없는 조각: X-8 — 두 계약 page(조합·페리)에 같은 팀 글자와 12-14가 함께 보인 첫 시각 · X-12 — '9.3'(또는 'artikel 9.3'·'article 9.3')을 처음 적은 때 · X-13 — 배분위 결정 기록·events에 그 약속이 처음 나온 때.

길: `own`(처음 가진 사람) · `colleague`(같은 조직 사람·메신저·멘션) · `public`(공개 자료·공개 page를 스스로) · `form`(공개 폼으로 들어온 것) · `guest`(손님으로 부른 page) · `import`(가져온 CSV·zip·docx) · `official`(법정 공개·공식 결정 page) · `ask`(물어서 받은 답) · `declare`(이해충돌 신고).

## 6. 정보 조각 × 조직 — 처음 안 시각

<!-- first-known:start (timeline.py --fill-info-map 가 이 사이를 채운다. 칸: "실제 HH:MM · 시뮬 요일 HH:MM · 길") -->
| 조각 | F | G | R | O | W | I | B | C | M | V | K | A | N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
<!-- first-known:end -->
