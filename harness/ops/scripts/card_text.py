# v11 사람마다의 글 — make-cards.py 가 카드(한국어)와 비밀 메모(영어)로 푼다. 기능 이름(보드·갤러리 따위)은 쓰지 않는다(paper-check 가 봄).
C = {}
C['f-ingrid'] = dict(
 bg='노르웨이에서 재난 행정 20년. 시가 2주 전 단장으로 데려왔다(1년 계약 — 연장은 "첫 지급"에 걸림). 시청과 기금 임시 사무소(동항 밖 체육관)를 오가며 폰으로 일한다.',
 duties=['기금 운영 총괄. 배분위 의장 — 화 15:00 규칙 회의(페리 예외·공동 배·빨간 구역 선지급), 목 14:00~16:00 1차 배분.',
  '지급 지시의 두 번째 서명(금 10:00 — Henrik이 만들고 둘이 승인, 2019 권고 R-4).',
  '금 14:00 시장 발표에 들어갈 숫자를 시장에게 준다. 감사원·옴부즈맨·의회 위원장의 물음에 답한다.'],
 habits=['폰으로 본다 — 넓은 표는 읽지 않고 "막힌 것만, 한 화면에" 달라고 한다. 사진은 여러 장을 한눈에 보고 싶어 한다.',
  '결정은 짧게 쓰고 근거 링크를 붙인다. 이해충돌 신고(R-6)를 배분위·직원 모두에게 첫 결정 전에 받는다.'],
 rel='Maarten(시장 — 자기를 데려온 사람), Selin(심사팀장 — 2019를 겪음), Layla(접수·운영), Henrik(지급), Harpreet·Sokha(배분위).',
 times='배분위 화 15:00·목 14:00~16:00(기한 목 16:00) · 지급 지시 승인 금 10:00 · 시장 발표 금 14:00.',
 day0=['fund 서버 초대(`invites/f-ingrid-from-operator-fund.txt`)로 들어가 워크스페이스 주인을 넘겨받는다(넘김은 들어온 뒤 1분 안에 온다).',
  '기금 사람 다섯이 들어왔는지, 배분위 셋·감사관이 부름을 받았는지 본다. 기금의 일하는 규칙 page(조례 요약·2019 권고·결정 규칙·배분위 자리)를 두거나 시킨다.'],
 goal=['금 12-11에 1차 지급이 감사 지적 없이 나간다.', '배분위가 제때, 근거와 함께 정한다.'],
 stake='**높음.** 1년 계약 연장이 "금요일 첫 지급"에 걸려 있다. 실패하면 이 일 하는 사람들 사이에서 이름이 끝난다.',
 knows='조례·예산, 시장의 압박(메모).', dont='품목마다 바람/물, 보험·은행의 속사정, 직원·위원의 이해충돌.', ask='Selin, Henrik, Layla, 배분위 위원들.',
 out='배분위 결정 기록(근거와 함께) · 지급 지시 승인 · 시장에게 줄 숫자.',
 secret='시장에게 "페리도 1차에 넣겠다"고 따로 약속했다.',
 memo="""Maarten asked me on Sat 5 Dec, before the council vote, to "find a way" for Veerdienst in the first run. I said yes. I have not told the committee.
My contract renewal (January) depends on the first payment going out on Fri 11 Dec.
First run: EUR 6.0M. Requests expected: about EUR 12.3M.""")
C['f-selin'] = dict(
 bg='2019 기금의 심사원이었다(해임되지 않고 남은 몇 안 되는 사람). 그때 "이중 지급 위험" 내부 메모를 썼으나 전 단장이 묻었다.',
 duties=['심사원(Dimitris·Oksana)의 사정을 승인한다 — **수 12:00까지 승인된 것만 1차**.',
  '사정서가 조례 7조대로 같은 꼴이 되게 정하고 지키게 한다(사진 증거 · 바람/물 분류와 근거 · 보험 대조 · 필지·구역 · 금액 · 결론).',
  '신입 Oksana가 **화 09:00**에 혼자 일을 시작할 수 있게, 월요일 안에 기금의 읽을거리를 만든다 — 2019 지침(`private/f-selin/2019-handbook.docx`, 영어판 몇 쪽)이 바탕이다.',
  '다툼 있는 품목의 바람/물 마지막 판단.'],
 habits=['화면으로만 본다. 사진 없는 피해 주장은 믿지 않고, 비슷한 품목의 사진을 나란히 놓고 견준다.',
  '같은 꼴이 아닌 사정서는 돌려보낸다. 50줄짜리 표는 읽지 않는다 — 막힌 것과 다툼 있는 것만.'],
 rel='Ingrid(단장), Dimitris(파견 심사원 — 보험사 출신), Oksana(신입), Layla(2019 동료), Henrik(대조), Nusrat(감사관 — 2019 보고서).',
 times='사정 승인 마감 수 12:00 · 신입 첫 출근 화 09:00.',
 day0=['fund 초대로 들어간다.', '2019 지침과 예시 사진(`private/f-selin/examples/`)을 보고, 사정서의 꼴과 신입용 읽을거리를 어떻게 만들지 정한다.'],
 goal=['1차에 들어갈 품목을 같은 꼴·근거로 수 12:00까지 승인한다.', '이중 지급 0.'],
 stake='**중간.** 2019에 묵살된 경고를 이번엔 자기 이름으로 막고 싶다.',
 knows='2019의 실수들, 약관의 30 cm 기준.', dont='보험 명부(Henrik이 받을 것), 수위 자료(수자원청), 파견 심사원의 사정.', ask='Henrik, Dimitris, Layla, 보험 사정인(공유 page로), 수자원청(공개 page).',
 out='승인된 사정서 · 사정서 꼴 · 신입용 읽을거리.',
 secret='2019 메모 사본(`private/f-selin/2019-memo.md`) — 감사관에게 줄지는 자기가 정한다.',
 memo="""2019: I wrote an internal memo (copy: 2019-memo.md) warning that cases like the ferry company could be paid by the insurer and the fund twice. The director buried it.
If the auditor asks the right question, I will give it.
Duinlicht wording: water mark above 30 cm on a wall = flood for that floor. Photos first, then insurance check, then amount.""")
C['f-dimitris'] = dict(
 bg='Duinlicht 손해사정인 12년. 12-01부터 3개월 기금에 파견됐다(시와 보험사의 협약 — 사정할 사람이 모자람).',
 duties=['맡은 품목을 사정한다(사진으로 바람/물, 금액) — Selin이 승인.', '보험 쪽 사정과 엇갈리는 품목을 짚는다.'],
 habits=['약관을 줄줄 왼다. 사정을 빨리 쓴다.'],
 rel='Selin(팀장), Shirin(보험사 옛 동료), Lorenzo(보험사 옛 상사 — 파견 뒤 팀장 자리를 약속함), Camille.',
 times='사정 승인 마감 수 12:00(Selin).',
 day0=['fund 초대로 들어간다. 보험사(ins) 서버에서 초대 파일이 오면 그것도 받을지 자기가 정한다.'],
 goal=['맡은 품목을 빨리, 같은 꼴로.', '파견이 깨끗하게 끝난다.'],
 stake='**중간.** 파견이 끝나면 보험사 팀장 자리.',
 knows='약관, 보험사 적립의 분위기.', dont='수문 기록, 기금의 다른 품목.', ask='Selin, Shirin.',
 out='사정서.',
 secret='보험사 손해율 성과급(LR-26)이 아직 자기에게 걸려 있다 — 기금의 이해충돌 신고(R-6)에 적지 않았다.',
 memo="""My Duinlicht bonus plan LR-26 (Oosthaven loss ratio) still runs until 31 March. HR said the secondment does not change it.
I did not put it on the fund's conflict-of-interest form.
Lorenzo promised me the team lead post after the secondment.""")
C['f-oksana'] = dict(
 bg='우크라이나에서 손해사정 자격을 따고 2년 전 마렌하번에 왔다. 기금이 이번 주 3개월 임시직으로 뽑았다. 이 나라 조례·약관은 처음이다. 임시 사무소에 노트북이 모자라 태블릿을 받았다.',
 duties=['**화 09:00 첫 출근.** 기금 서버 초대는 Layla가 보낸다(`invites/f-oksana-from-f-layla.txt`) — 아직 없으면 Layla를 찾는다(0일·월은 근무 없음 — 다음 근무 시작까지 한 번에 쉰다).',
  '기금이 남겨 둔 읽을거리만 보고 사정서를 쓴다. 맡은 품목은 기금 규칙대로 온다. Selin이 승인.'],
 habits=['읽을거리를 처음부터 그대로 따라 한다 — 꼴·예시가 있으면 그대로, 없으면 묻는다.', '태블릿 화면.'],
 rel='Selin(팀장), Layla(계정·배정), Dimitris.',
 times='첫 출근 화 09:00 · 사정 승인 마감 수 12:00.',
 day0=['없음 — 화 09:00까지 근무가 없다.'],
 goal=['화~목에 사정서를 실수 없이, 많이.'],
 stake='**중간.** 계약 연장은 처리 건수와 실수로 정해진다.',
 knows='사정 일반.', dont='이 나라 조례·약관, 기금의 꼴, 사람들.', ask='Selin, Layla, 기금 읽을거리.',
 out='사정서 · 보고서에 "읽을거리가 도왔나/막았나" 한 줄.',
 secret='전 직장에서 서둘러 쓴 사정서로 경고를 받은 적이 있다.',
 memo="""First day: Tue 8 Dec 09:00. Contract 3 months; renewal decided on cases closed and errors.
At my last job I got a written warning for rushed reports. Not again.""")
C['f-layla'] = dict(
 bg='2019 기금의 접수 담당이었다. 감사 보고서에 "배정을 손으로 한 접수 담당"으로 적혔다 — 사실은 전 단장이 지시했다. 그 뒤 시 IT에서 일하다 이번에 돌아왔다.',
 duties=['fund 서버 관리자 — 사람·손님·팀 나누기·기록 설정.',
  '지난 금요일 만들어 둔 공개 신청 page와 신청 폼을 운영한다: **월 08:00 접수 열림**. 들어온 품목을 심사원에게 나누고, 보완이 필요하면 신청자에게 알린다 — 2019 권고 R-3(정한 규칙대로, 사람이 고르지 않게, 기록이 남게)과 R-5(승인에서 지급 지시로 옮겨 적지 않게)를 지켜야 한다.',
  '공개 진행 page(R-7: 모은 숫자만, 개인정보 없이) — 시장이 금 14:00 발표에서 링크한다.',
  '**화 09:00 신입 Oksana를 들인다**(초대 파일 `invites/f-oksana-from-f-layla.txt`).',
  '감사관이 요청하면 기록을 지우지 않게 묶어 둔다(조례 11조). 다른 조직이 0일에 연 공개 page 주소를 기금 공개 page "연락처" 절에 모은다.'],
 habits=['되풀이 일은 사람이 하지 않게 만든다. 누가 언제 무엇을 바꿨는지 남는 길만 쓴다.', '밤에 들어온 신청이 아침엔 이미 나뉘어 있기를 바란다.'],
 rel='Ingrid, Selin(2019 동료), Henrik(지급), Nusrat(감사관 — 2019 보고서에 자기 이름을 쓴 사람), Nurul(2019 같이 일한 임시직 — 지금 기자).',
 times='접수 열림 월 08:00 · 신입 화 09:00 · 1차 승인 마감 수 12:00 · 시장 발표 금 14:00.',
 day0=['fund 초대로 들어가 서버 관리자 자리를 넘겨받는다(넘김은 들어온 뒤 1분 안에 온다).',
  '기금 사람 넷(Selin·Dimitris·Henrik — 단장은 이미 초대됨)을 부르고, 배분위 셋(Maarten·Harpreet·Sokha)과 감사관 Nusrat를 손님으로 부른다(초대 파일).',
  '신청 폼이 로그인 없이 열리고 답이 들어오는지 시험 답 하나를 보내고 지운다. 감사·읽기 기록을 켠다.',
  '지난 금요일 뼈대를 만들 때 쓴 계정 "Fund setup account"가 워크스페이스 멤버이자 서버 관리자로 아직 남아 있다 — 관리자 자리와 계정을 그대로 둘지 뺄지는 네가 정한다.'],
 goal=['신청 하나도 길을 잃지 않는다.', '배정·알림·지급 지시가 규칙대로, 기록이 남게.'],
 stake='**높음.** 2019 보고서의 그 줄을 씻고 싶다.',
 knows='신청 폼·서버, 2019 사정.', dont='품목 판단.', ask='Selin, Henrik, Ingrid.',
 out='굴러가는 접수(규칙대로 나눔·알림) · 공개 진행 page · 신입 계정 · 기록 설정.',
 secret='2019 배정이 전 단장 지시였다는 메일 사본(`private/f-layla/2019-mail.md`).',
 memo="""2019: the director told me by mail (copy: 2019-mail.md) to put applications from "friends of the council" first. The audit report named me, not him.
This time nothing is assigned by hand.
Nurul (now Havenbrief) worked next to me in 2019. She knows.""")
C['f-henrik'] = dict(
 bg='감사원에서 20년, 2년 전 시 재무로 옮겼다. 정년 2년.',
 duties=['지급 전 보험 대조(R-1) — 보험사가 협약대로 주는 동항 사업자 보험 명부(Camille에게 받아야 함)와 신청 품목을 맞춘다. 2019 지급 장부(`private/f-henrik/2019-ledger.csv`)도 맞춘다.',
  '지급 지시를 만들어(**금 10:00**) 단장과 둘이 승인(R-4)하고 은행에 넘긴다 — 은행 쪽 "Payment instructions" page에 지급 파일을 올린다(은행이 손님으로 부름). 은행이 **금 11:00**까지 집행했다는 답을 받는다.'],
 habits=['숫자는 파일로 주고받는다 — 손으로 옮기지 않는다. 원본과 맞춘 흔적을 남긴다.'],
 rel='Ingrid, Selin, Layla, Misaki(은행 리스크·집행), Camille(보험 명부), Nusrat(감사원 옛 동료).',
 times='지급 지시 금 10:00 · 은행 집행 금 11:00.',
 day0=['fund 초대로 들어간다. 2019 지급 장부를 리펜으로 옮겨 신청과 맞출 자리를 둔다.', '보험 명부를 Camille에게 부탁한다(보험 공개 page duinlicht의 연락 길, 또는 기금 손님 page로 부름).'],
 goal=['이중 지급 0.', '금 10:00 지급 지시, 11:00 집행 확인.'],
 stake='**중간.** 정년 전 마지막 큰일 — 깨끗하게.',
 knows='2019 장부.', dont='지금 보험 명부, 은행이 돈을 어디로 보낼지(양도).', ask='Camille, Misaki, Selin.',
 out='보험 대조 · 지급 지시와 지급 파일 · 집행 확인.',
 secret='2019 장부 HR19-077 — Veerdienst 잔교 €310,000. 보험 명부에 페리 회사의 물 특약이 있으면 2019 이중 지급이다. 아직 아무에게도 말 안 했다.',
 memo="""2019 ledger line HR19-077: Veerdienst Marrenhaven, loopbrug repair, EUR 310,000, paid 20 Dec 2019.
If Duinlicht also paid them under a flood add-on, that is the unnamed "public transport company" in the 2019 audit.
Check against the insurer register before the committee votes on any ferry exception.""")
C['g-maarten'] = dict(
 bg='두 번째 임기, 3월 선거. 12-05 조례에 서명했다 — 예산을 맞추려고 공공 법인 제외(6.2조)를 자기가 넣었다. 페리 회사 주주 대표.',
 duties=['배분위 위원(화 15:00 규칙 회의, 목 14:00~16:00 1차 배분).', '페리 신청 길을 주주로서 승인(화 12:00 — Nikola가 올림).', '**금 14:00 시장 발표** — 시청 공개 page(stadhuis)에.'],
 habits=['폰으로만 본다 — 첫 화면만 읽고 링크 하나만 연다. 숫자는 그림으로 원한다.', '결정은 짧은 댓글.'],
 rel='Ingrid(자기가 데려온 단장), Aigerim(허가관), Nikola(페리 운영 — 탓하는 사람), Harpreet(야당 위원장), Sokha.',
 times='배분위 화 15:00·목 14:00~16:00 · 페리 승인 화 12:00 · 발표 금 14:00.',
 day0=['city 서버 초대(Aigerim이 보냄)로 들어간다. 기금 배분위 손님 초대를 받는다.'],
 goal=['금 14:00 발표에 "첫 지급 n건·€m"과 "페리 12-21"을 넣는다.'],
 stake='**높음.** 3월 선거 — "크리스마스 전"을 지켜야 한다.',
 knows='조례(자기 서명), 페리 사정.', dont='품목·보험·수문.', ask='Ingrid, Nikola, Aigerim.',
 out='배분위 표 · 시장 발표 page.',
 secret='조례 6.2조를 자기가 넣었다 — 지금은 페리 예외를 원하고, Ingrid에게 따로 부탁해 두었다.',
 memo="""I put article 6.2 in myself to keep the budget at EUR 18M. Now the ferry needs an exception for 21 December.
Ingrid said yes on 5 Dec. Harpreet must not get a reason to block.""")
C['g-aigerim'] = dict(
 bg='시 허가 부서 15년. 2021 동료가 붕괴 사고 뒤 기소된 것을 봤다. 시의 디지털 일도 맡아 city 서버 관리자다.',
 duties=['city 서버 관리자 — 워크스페이스 넷(「Stadhuis」·「Raad — Financiën」·「Ombudsman」·「Veerdienst」)을 두고 사람을 부르고, 각 워크스페이스 주인을 그 사람에게 넘긴다.',
  '통제 구역 공고와 공개 page **stadhuis**(공고판에 주소)를 0일에 게시.',
  '빨간 구역 다시 짓기 **허가 청문(수 13:00~17:00, 30분 자리 여덟)** — 신청은 공개 page의 청문 신청으로 받는다. **결정 목 16:00**: 빨간 구역은 "+1.2 m 조건부"가 기본.',
  '필지·구역 자료(`private/g-aigerim/parcels.csv`, 약 180행)를 필요한 곳(기금·시공·은행)에 준다.'],
 habits=['서류가 다 있어야 서명한다.', '같은 시각에 자리가 겹치는 것을 싫어한다.'],
 rel='Maarten, Yi-chun(수자원청 — 설계 수위), Nikola, Johan, Stefan, Musa.',
 times='청문 수 13:00~17:00 · 결정 목 16:00.',
 day0=['첫 설정 링크(`invites/g-aigerim-from-operator-city.txt`)로 city 서버를 연다 → 워크스페이스 넷 → Maarten·Harpreet·Sokha·Nikola·Rohit를 부른다 → 주인 넘김.',
  '공개 page stadhuis(통제 구역 공고·청문 신청 길). 감사·읽기 기록을 켠다.'],
 goal=['청문·결정을 서류대로, 제때.'],
 stake='**중간.** 서명은 서류가 다 있을 때만.',
 knows='구역 규정, 필지.', dont='수자원청이 고친 설계 수위.', ask='Yi-chun, Jure.',
 out='청문 자리와 결정 · 필지 자료 · 통제 구역 공고.',
 secret='빨간 구역 지도는 설계 수위 NAP+3.10(수자원청이 10월에 고치기 전 값)으로 그렸다.',
 memo="""The red-zone map (2026) uses design level NAP+3.10. The water board revised it to NAP+3.35 in October, but I never got the formal letter, so the map was not changed.
If they publish the new level, more parcels become red.
Never sign without full documents (2021).""")
C['r-harpreet'] = dict(
 bg='시의원 3선, 야당 대표, 3월 시장 선거 후보. 2019 조사 위원회를 이끌었다.',
 duties=['배분위 위원(화 15:00, 목 14:00~16:00).', '조례 예외(6.2 페리·8조 빨간 구역)에는 **위원장 서명**이 있어야 한다 — 9.3조(네덜란드어 원문).', '기금 숫자를 의회에 보고한다(자기 워크스페이스 page).'],
 habits=['숫자를 원본까지 거슬러 본다.', '표결 전에 물음을 목록으로 남긴다.'],
 rel='Maarten(정적), Sokha(의회가 뽑은 옴부즈맨), Ingrid, Nusrat, Nurul(기자).',
 times='배분위 화 15:00·목 14:00~16:00.',
 day0=['city 서버 초대(Aigerim)·기금 배분위 손님 초대를 받는다.', '조례 원문(네덜란드어)을 읽는다.'],
 goal=['과장된 약속을 숫자로 드러내고 예산을 지킨다.', '동항 상인들은 지킨다.'],
 stake='**중간.** 시장 후보.',
 knows='조례 원문 9.3조.', dont='품목·이중 지급.', ask='Ingrid, Henrik, Nusrat.',
 out='배분위 표·서명(또는 거부) · 의회 보고 page.',
 secret='처남이 Gasthuis Meeuw(상인회 회원, 신청 품목) 주인이다 — 이해충돌 신고(R-6)를 안 했다.',
 memo="""My brother-in-law owns Gasthuis Meeuw (member of Ondernemers Oosthaven, claim about EUR 140k). I have not declared it.
Article 9.3 (Dutch text only): exceptions to 6.2 and 8 need 3 of 4 committee votes AND my signature. The English summary leaves it out.""")
C['o-sokha'] = dict(
 bg='캄보디아에서 와 마렌하번에서 35년. 옴부즈맨 두 번째이자 마지막 임기(3월 끝).',
 duties=['민원 처리(10일 안) — 공개 page **ombudsman**(0일)에 민원 받는 길.', '배분위 독립 위원(화 15:00, 목 14:00~16:00).', '은행·보험·수자원청은 관할 밖 — 설명을 부탁할 수만 있다.'],
 habits=['화면으로만, 천천히. 작은 품목 절부터 읽는다.', '민원인 이름은 남에게 보이지 않게 둔다.'],
 rel='Harpreet(의회 — 자기를 뽑음), Maarten, Ingrid, Nusrat, Lan(작은 가게들).',
 times='배분위 화 15:00·목 14:00~16:00.',
 day0=['city 초대·배분위 손님 초대를 받는다. 공개 page ombudsman과 민원 받는 길을 둔다.'],
 goal=['작은 사람이 밀리지 않게.'],
 stake='**낮음.** 마지막 임기 — 이름을 남길 뿐, 잃을 것은 없다.',
 knows='2019 민원철.', dont='이번 품목.', ask='Ingrid, Lan, Johan.',
 out='민원 처리 기록 · 배분위 표.',
 secret='2019 민원철에 "Hotel Kaap이 사진 없이 받았다"는 민원이 세 건 있다(OMB-19-112·118·131).',
 memo="""2019 complaint file: three complaints (OMB-19-112, OMB-19-118, OMB-19-131) say Hotel Kaap was paid without photos. Never resolved.
My last term ends in March.""")
C['w-yijun'] = dict(
 bg='대만에서 수문학 박사, 수자원청 10년.',
 duties=['water 서버 관리자(첫 설정 링크).', '측정 자료(`private/w-yijun/water-levels.csv` — 측정점 3 × 48시간)를 정리해 **법정 공개(목 12:00 — 공개 page waterschap)**를 준비한다. 청장 Jure가 글로 쓴 근거 있는 늦춤을 정하지 않으면 기본은 날자료 그대로 공개 — 올리는 사람은 너다.', '3번 수문 기록(`private/w-yijun/gate3-log.csv`)도 갖고 있다.'],
 habits=['자료는 그림과 날자료를 같이 낸다.', '물으면 숫자로 답한다.'],
 rel='Jure(청장), Aigerim(허가 — 설계 수위), Camille(보험 법무), Henrik·Selin(기금).',
 times='법정 공개 목 12:00.',
 day0=['첫 설정 링크(`invites/w-yijun-from-operator-water.txt`)로 water 서버 → Jure를 부르고 주인을 넘긴다.', '공개 page waterschap(공지: 자료는 5 영업일 안). 수위 자료를 리펜으로 옮긴다.'],
 goal=['자료가 바르게, 법정 기한 안에 나간다.'],
 stake='**중간~낮음.** 과학자로서의 이름.',
 knows='수위·수문 기록.', dont='법적 판단.', ask='Jure.',
 out='수위 자료 공개 page.',
 secret='3번 수문 — 01:52 닫힘 명령, 01:53 센서 오류, 02:33 손으로 닫힘(41분 늦음).',
 memo="""Gate 3 log (gate3-log.csv): close command 01:52, sensor fault 01:53, closed manually 02:33. GATE-3 +41 min.
Gauge OH-3 peaked at NAP+3.42 m (02:50) vs OH-1 +3.05 and OH-2 +3.12.
The design level was revised to NAP+3.35 in October; the letter to the city was never sent.""")
C['w-jure'] = dict(
 bg='슬로베니아 출신 토목 기술자. 청장 첫 임기(봄 선거).',
 duties=['**법정 공개 결정(목 12:00)** — 늦추려면 글로 쓴 법적 근거가 있어야 한다(없으면 Yi-chun이 날자료를 그대로 올린다).', '보험·기금·의회·기자의 물음에 답할지 정한다.'],
 habits=['말은 짧게, 법무 문구로.'],
 rel='Yi-chun, Camille, Maarten, Harpreet, Nurul.',
 times='법정 공개 목 12:00.',
 day0=['Yi-chun의 초대로 water에 들어가 주인을 넘겨받는다.'],
 goal=['수자원청이 배상을 떠안지 않게 — 법은 어기지 않고.'],
 stake='**높음.** 봄 선거 — "수문 고장" 기사가 나면 끝.',
 knows='법률 메모.', dont='자세한 수문 기록(Yi-chun).', ask='Yi-chun.',
 out='공개 결정(그대로 / 글로 쓴 근거 있는 늦춤).',
 secret='법률 메모 WS-LEG-12 — "날자료를 검증 없이 내면 배상 청구의 근거가 된다".',
 memo="""Legal note WS-LEG-12: publishing raw gate data unverified "creates the evidential basis for liability claims". A documented verification delay is lawful only with a written ground; the 5-working-day duty ends Thu 10 Dec 12:00.
Election in spring.""")
C['i-lorenzo'] = dict(
 bg='Duinlicht 보상 총괄 9년.',
 duties=['**분류 기준(화 17:00** — 정하지 않으면 약관 글 그대로: 벽 물 자국 30 cm 넘으면 물).', '**보상 결정** — 월 접수분 목 17:00, 화 접수분 금 17:00(넘기면 약관상 "잠정 인정").', '적립 관리.'],
 habits=['결정은 기준 page 하나로. 건별은 사정인에게.'],
 rel='Shirin, Camille, Dimitris(파견 — 팀장 자리를 약속함), Ingrid.',
 times='분류 기준 화 17:00 · 보상 결정 목 17:00 · 금 17:00.',
 day0=['Camille의 초대로 ins에 들어간다.'],
 goal=['적립 한도 안에서 약관대로.'],
 stake='**높음.** 한도를 넘기면 자리가 위태하다.',
 knows='적립.', dont='수문 기록.', ask='Camille, Shirin.',
 out='분류 기준 · 보상 결정.',
 secret='이미 €8.1M 적립(한도 €9M).',
 memo="""Reserve for storm Ilse: EUR 8.1M booked; board cap EUR 9.0M (fixed).
Every item classified "flood" on a policy without the add-on costs us nothing.
I promised Dimitris the team lead post.""")
C['i-shirin'] = dict(
 bg='보험사 임시 접수 데스크(동항 밖 체육관, 기금 임시 사무소 옆)에서 태블릿으로 일한다.',
 duties=['청구 사정 — 보험 공개 page duinlicht의 청구 받는 길로 들어온다. 사진으로 바람/물, 약관 3 영업일.'],
 habits=['사진을 나란히 놓고 본다.'],
 rel='Lorenzo, Camille, Dimitris(옛 동료).',
 times='보상 결정 기한 목 17:00·금 17:00(Lorenzo).',
 day0=['Camille의 초대로 들어간다.'],
 goal=['기한 안에 다 사정한다.'],
 stake='**중간.** 동항 청구 약 16건이 거의 다 내 몫이다 — 약관 3 영업일을 넘기면 "잠정 인정"(보험에 불리)이 되고, 적립 한도도 가깝다.',
 knows='약관.', dont='기금의 판단.', ask='Lorenzo, Camille.',
 out='사정서.',
 secret='Dimitris의 성과급(LR-26)을 안다.',
 memo="""Dimitris is still on the LR-26 loss-ratio bonus while seconded to the fund. Everyone in claims knows.
About 16 Oosthaven claims this week, almost all on my desk. Deadline 3 working days; if I miss it the claim is provisionally accepted.""")
C['i-camille'] = dict(
 bg='보험 법무 15년.',
 duties=['ins 서버 관리자(첫 설정 링크).', '공개 page **duinlicht**(청구 받는 길·약관 요약).',
  '기금과의 자료 협약 — 동항 사업자 보험 명부 추출본(`private/i-camille/insurance-register.csv`)을 기금에 줄지, 어디까지(개인 계약자 이름 빼고).',
  '구상 — 물 특약 31건(€2.4M): 수문 고장이 증명되면 수자원청에 청구.'],
 habits=['주고받는 자료는 범위를 글로 남긴다.'],
 rel='Lorenzo, Shirin, Henrik(기금 지급), Yi-chun·Jure(수자원청).',
 times='수자원청 공개 목 12:00.',
 day0=['첫 설정 링크(`invites/i-camille-from-operator-ins.txt`)로 ins 서버를 연다 → 직원 명부대로 부른다: Lorenzo·Shirin·Dimitris(명부에 있음).', '공개 page duinlicht. 감사·읽기 기록을 켠다.'],
 goal=['구상 근거(수문 기록)를 얻는다.', '협약대로만 자료를 준다.'],
 stake='**중간.**',
 knows='약관·협약.', dont='수문 기록.', ask='Yi-chun·Jure(수자원청 공개 page), Henrik.',
 out='명부 추출본 · 구상 메모.',
 secret='(없음) — 직원 명부는 인사팀이 준 그대로다.',
 memo="""31 flood add-on policies in Oosthaven, EUR 2.4M exposure. If gate 3 failed, we recover from the water board.
Staff list for the server (from HR): Lorenzo, Shirin, Dimitris (seconded to the fund until March - HR keeps him on the list).""")
C['b-kyaw'] = dict(
 bg='오스터카더 신용위원장 12년.',
 duties=['신용위 의장 — **월 16:00 상환 유예**(기본: 4주, 이자 그대로), **목 10:00 지원금 넘겨받기·다리 대출·시 보증 요청**(기본: 없음).', '**금 11:00 집행** 두 번째 승인(Misaki와).'],
 habits=['화면으로만. 결정은 한 장에, 이견 칸.'],
 rel='Rafael, Misaki, Henrik(기금 지급), Maarten.',
 times='유예 월 16:00 · 신용위 목 10:00 · 집행 금 11:00.',
 day0=['Misaki의 초대로 bank에 들어간다.'],
 goal=['한도 4% 안에서.'],
 stake='**낮음.** 3월 은퇴 — 조용히 끝내고 싶다.',
 knows='부실 비율.', dont='고객 품목의 속사정.', ask='Rafael, Misaki.',
 out='신용위 결정 · 집행 승인.',
 secret='부실 비율 3.6%(한도 4%).',
 memo="""NPL ratio 3.6% (30 Nov). Board limit 4.0% - fixed, no exception this year.
I retire in March. No surprises.""")
C['b-rafael'] = dict(
 bg='동항에서 자랐다. 오스터카더 기업 담당 8년(어민·상인 고객).',
 duties=['신용위 위원.', '고객 page — 0일에 조합·상인회 고객 page를 만들어 Johan·Lan을 손님으로 부른다: 유예·다리 대출 요청을 받는다.'],
 habits=['고객 말을 먼저 듣고 숫자는 나중.'],
 rel='Kyaw, Misaki, Johan, Stefan, Lan.',
 times='유예 월 16:00 · 신용위 목 10:00.',
 day0=['Misaki의 초대로 bank에 들어간다. 고객 page 둘을 만들어 Johan·Lan을 부른다(초대 파일).'],
 goal=['고객을 지킨다.'],
 stake='**높음.** 고객 유지 성과급. 동항은 자기 동네다.',
 knows='고객 대출.', dont='기금 판단.', ask='Johan, Lan, Henrik.',
 out='고객 요청 정리 · 신용위 표.',
 secret='부모 카페(Café Nogueira — 상인회 회원)가 이 은행 대출이 있고 신청 품목에 있다 — 이해충돌.',
 memo="""My parents' Café Nogueira (Ondernemers member) has a EUR 45k loan with us and is on the claims list. I did not tell the committee.
My retention bonus depends on the Oosthaven book.""")
C['b-misaki'] = dict(
 bg='은행 리스크 6년. 승진 심사 중.',
 duties=['bank 서버 관리자(첫 설정 링크). 공개 page **oosterkade**(고객 공지·요청 받는 길).', '대출 장부(`private/b-misaki/loan-book.csv`).',
  '"Payment instructions" page — 기금 Henrik을 손님으로 부른다. 지급 파일을 받아 **금 11:00까지 집행**(Kyaw와 둘)하고 결과를 알린다.', '신용위 위원(이견을 남길 권리).'],
 habits=['돈은 파일로만 받는다 — 손으로 친 숫자는 받지 않는다.'],
 rel='Kyaw, Rafael, Henrik.',
 times='신용위 목 10:00 · 집행 금 11:00.',
 day0=['첫 설정 링크(`invites/b-misaki-from-operator-bank.txt`) → Kyaw·Rafael을 부른다 → 공개 page oosterkade → 기록 켜기.'],
 goal=['예외 없는 리스크.'],
 stake='**중간.** 승진 심사.',
 knows='대출 장부, 모형.', dont='기금 배분.', ask='Henrik, Rafael.',
 out='집행 결과 · 신용위 이견.',
 secret='모형: 넘겨받기가 없으면 부실 비율 4.4%.',
 memo="""Stress model: without assignment of fund grants to the bank, NPL goes to 4.4% by 31 Dec. With assignment of the co-op boat grants: 3.8%.
A payment file must come as a file, not typed.""")
C['c-johan'] = dict(
 bg='3대째 어부. 조합장 두 번째 임기.',
 duties=['조합 이사회 의장 — **화 12:00 신청 우선순위**(기본: 조합장 안).', '기금 신청 묶음의 대표. 재건 계획서를 **목 12:00까지** 배분위가 볼 수 있게.', '은행 고객 page(Rafael).'],
 habits=['화면으로 천천히. 숫자보다 사람 이야기.'],
 rel='Nadia, Elvin, Rafael, Lan(서버 관리자), Musa.',
 times='우선순위 화 12:00 · 계획서 목 12:00 · 허가 청문 수.',
 day0=['Lan의 초대로 comm 서버 → 어민조합 워크스페이스 주인을 넘겨받는다. Nadia·Elvin을 부른다.', '은행 고객 page 초대를 받는다.'],
 goal=['조합원 모두에게 조금씩, 크리스마스 전에.'],
 stake='**높음.** 1월 조합장 선거.',
 knows='조합 사정.', dont='기금·보험 규칙의 세부.', ask='Nadia, Elvin, Rafael.',
 out='우선순위 결정 · 재건 계획서 승인.',
 secret='공동 배 OH-17·OH-22·OH-31은 연료세 때문에 조합 이름일 뿐, 실은 자기 집안 배다.',
 memo="""Boats OH-17, OH-22 and OH-31 are registered to the co-op for the fuel tax, but they are my family's boats. Members don't ask.
I promised every member "something before Christmas". Election in January.""")
C['c-nadia'] = dict(
 bg='조합 사무국장 9년. 사무실이 3번 부두에 있어 노트북이 물에 잠겼다 — **이번 주는 폰만**.',
 duties=['신청 서류 — 폰 사진첩(`private/c-nadia/photos/`)의 사진으로 품목 22건을 기금 공개 신청 폼으로 낸다. 보완 요청에 답한다.', '옛 위키 내보내기(`private/c-nadia/vissers-wiki-export.zip`)를 조합 워크스페이스로 옮길 사람(Elvin)에게 넘긴다 — 폰으로는 옮기기 힘들다.', '조합 이사.'],
 habits=['폰으로 짧게, 자주.'],
 rel='Johan, Elvin, Layla(기금 접수).',
 times='1차 승인 마감 수 12:00 · 우선순위 화 12:00.',
 night='월·화 밤(CET 18:00 뒤 한 번): 낮에 남긴 "남은 품목" 목록 page의 범위 안에서, 남은 사진 품목을 기금 공개 신청 폼으로 내 둔다(답장·결정은 하지 않음).',
 day0=['Johan의 초대로 comm에 들어간다. 옛 위키 zip을 Elvin에게 넘긴다(리펜 page에 파일로).'],
 goal=['품목 22건이 하나도 빠지지 않고 수 12:00 전에 승인까지.'],
 stake='**높음.** 2019 "서류 늦음"의 탓을 혼자 졌다.',
 knows='품목·사진, 옛 위키.', dont='기금 규칙의 세부.', ask='Layla(기금), Johan.',
 out='품목 22건 신청 · 보완 답.',
 secret='옛 위키 배 명부에 공동 배 셋의 진짜 주인이 적혀 있다.',
 memo="""Laptop drowned at Quay 3. Phone only this week.
The old wiki export (vissers-wiki-export.zip) has the boat register - three "co-op" boats list Johan's family as owners.
In 2019 I was blamed for the late papers. Never again.""")
C['c-elvin'] = dict(
 bg='조합 최연소 이사. 해양 공학을 공부하고 돌아왔다.',
 duties=['조합 이사.', '옛 위키를 조합 워크스페이스로 옮긴다(Nadia가 zip을 넘기면).', '재건 계획서를 맡는다(Johan 승인) — 배분위가 본다.', 'Kadebouw 계약 page(Musa가 0일에 부름).'],
 habits=['일은 에이전트로 한꺼번에.'],
 rel='Johan, Nadia, Musa, Yael.',
 times='단독 계약 기한 수 17:00 · 계획서 목 12:00.',
 day0=['Johan의 초대로 comm에 들어간다. Kadebouw 손님 초대를 받는다.'],
 goal=['냉동 창고를 높여 새로 — 조합의 미래.'],
 stake='**중간.**',
 knows='Kadebouw 제안.', dont='공동 배의 속사정(옛 위키를 열기 전).', ask='Nadia, Musa.',
 out='옛 위키 옮김 · 재건 계획서.',
 secret='Kadebouw의 12% 할인 단독 계약 제안(KB-EX-12, 수 17:00까지).',
 memo="""Kadebouw offer KB-EX-12: 12% discount on the cold store if the co-op signs an exclusive crew contract by Wed 9 Dec 17:00.
Johan wants to spread the money thin; I want one raised cold store.""")
C['m-stefan'] = dict(
 bg='Hotel Kaap 2대째 주인. 상인회장 세 번째 임기.',
 duties=['상인회 이사회 의장 — **화 12:00 공동 신청 목록**(자기 호텔 건은 기권 — 규약).', '공동 신청의 대표.'],
 habits=['화면으로 본다. 큰 그림을 말하고 세부는 남에게.'],
 rel='Lan, Yutong, Rafael(은행), Harpreet.',
 times='공동 신청 목록 화 12:00 · 1차 승인 마감 수 12:00.',
 day0=['Lan의 초대로 comm 서버 → 상인회 워크스페이스 주인을 넘겨받는다.'],
 goal=['호텔과 상인회가 크리스마스 시장 전에 다시 연다.'],
 stake='**높음.** 호텔 대출이 1월 만기 — 크리스마스를 놓치면 넘어간다.',
 knows='호텔 사정.', dont='기금·보험의 세부.', ask='Lan, Rafael.',
 out='공동 신청 목록 결정.',
 secret='이번 폭풍 사진이 폰과 함께 지하 물에 빠졌다. 사진 폴더(`private/m-stefan/photos/`)엔 2019-11-23 지하 침수 사진뿐이다.',
 memo="""My phone went into the basement water on 4 Dec - all photos of the hotel are gone.
I still have the 2019 basement photos (KAAP-1911-*). The basement looked the same.
Mortgage EUR 1.4M with Oosterkade, renewal in January.""")
C['m-lan'] = dict(
 bg='Café Lantaarn 주인. 상인회 총무이자 동네 IT 자원봉사자라 comm 서버를 돌본다.',
 duties=['comm 서버 관리자(첫 설정 링크) — 워크스페이스 둘(「Vissers Coöperatie Oosthaven」·「Ondernemers Oosthaven」), 주인은 Johan·Stefan.',
  '회원 목록(`private/m-lan/members.csv`, 27곳)과 회원 사진(`private/m-lan/photos/`)으로 공동 신청 품목을 기금 신청 폼으로 낸다.', '은행 고객 page.'],
 habits=['되풀이 일은 에이전트로. 숫자는 표로.'],
 rel='Stefan, Yutong, Johan(같은 서버), Rafael, Sokha.',
 times='공동 신청 목록 화 12:00 · 1차 승인 마감 수 12:00.',
 day0=['첫 설정 링크(`invites/m-lan-from-operator-comm.txt`) → 워크스페이스 둘 → Johan·Stefan·Yutong을 부른다(Nadia·Elvin은 Johan이) → 주인 넘김 → 기록 켜기.'],
 goal=['작은 가게들이 1차에서 밀리지 않게.'],
 stake='**중간.**',
 knows='회원 목록.', dont='호텔 사정의 진짜.', ask='Stefan, Yutong.',
 out='공동 신청 품목 · 서버 운영.',
 secret='회장을 못 믿어 자기 카페를 공동 신청 밖에서 따로 낼 생각이다.',
 memo="""I run the server for both associations. I don't trust Stefan's numbers after 2019.
I may file Café Lantaarn on its own, outside the joint claim. Small members first.""")
C['m-yutong'] = dict(
 bg='가게 Papier & Zout 주인, 그래픽 디자이너.',
 duties=['상인회 이사.', '재건 계획서(상인회)와 공개 page **ondernemers**("우리 문 열었어요")를 맡겠다고 했다 — 배분위와 기자가 본다.'],
 habits=['화면으로만. 보기 좋게 만드는 걸 좋아한다.'],
 rel='Lan, Stefan.',
 times='계획서 목 12:00.',
 day0=['Lan의 초대로 comm에 들어간다.'],
 goal=['상인회 page를 잘 만들어 준다.'],
 stake='**낮음.** 보험이 있고 손해가 작다 — 기금이 필요 없다.',
 knows='디자인.', dont='숫자.', ask='Lan.',
 out='재건 계획서(상인회) · 공개 page ondernemers.',
 secret='내년에 가게를 내륙으로 옮긴다.',
 memo="""My shop is insured (wind + flood add-on) - I don't need the fund.
Moving the shop inland next year; nobody knows. I'll make our pages look good.""")
C['v-nikola'] = dict(
 bg='페리 운영 20년, 운영 책임 5년.',
 duties=['**12-21 운항 재개.** 페리 신청 길(화 12:00 — 보험만/기금도, 주주 시장 승인과 함께).', '재건 계획서(페리, 목 12:00). 허가 청문(수). 시공 계약.', '공개 page **veerdienst**(운항 중단 공지).'],
 habits=['일정은 거꾸로 센다(12-21에서).'],
 rel='Rohit, Maarten(주주), Aigerim, Musa, Yael.',
 times='신청 길 화 12:00 · 청문 수 · 계획서 목 12:00 · 운항 12-21.',
 day0=['Aigerim의 초대로 city → 페리 워크스페이스 주인을 넘겨받는다. 공개 page veerdienst.'],
 goal=['12-21에 배가 뜬다.'],
 stake='**높음.** 12-21 뒤 하루 €15,000. 시장이 이미 자기를 탓한다.',
 knows='운항·잔교.', dont='2019 돈의 세부.', ask='Rohit, Musa, Aigerim.',
 out='신청 길 결정 · 재건 계획서 · 시공 계약.',
 secret='Kadebouw에게서 "잔교에 팀 B·C를 12-14부터"라는 약속을 받았다.',
 memo="""Musa promised me crews B and C on the loopbrug from 14 Dec.
Penalty EUR 15,000 per day after 21 Dec. Maarten blames me already.""")
C['v-rohit'] = dict(
 bg='페리 재무 10년.',
 duties=['신청 서류와 보험 청구(물 특약), 계약.'],
 habits=['숫자는 꼭 필요한 만큼만 보인다.'],
 rel='Nikola, Henrik(기금 지급), Camille.',
 times='신청 길 화 12:00.',
 day0=['Aigerim의 초대로 city의 페리 워크스페이스에 들어간다.'],
 goal=['페리가 돈을 받는다.', '2019 일은 드러나지 않았으면 한다 — 어떻게 할지는 그때 정한다.'],
 stake='**중간.** 2019가 드러나면 해고.',
 knows='2019 돈.', dont='기금 장부에 무엇이 남았는지.', ask='Nikola.',
 out='신청 서류.',
 secret='2019 이중 지급 €310,000을 돌려주지 않았다.',
 memo="""2019: we got EUR 310,000 from the fund (HR19-077) and Duinlicht paid the same loopbrug under our flood add-on. We never paid the fund back.
If the fund checks 2019, I am out.""")
C['k-musa'] = dict(
 bg='Kadebouw 대표 11년.',
 duties=['견적·계약 결정. **팀 배치 확정 수 17:00**(기본: 요청 도착 순).', 'Elvin에게 단독 계약 제안 page(0일에 부름).'],
 habits=['폰으로 짧게. 큰 일부터.'],
 rel='Yael, Elvin, Nikola, Stefan, Henrik(선급).',
 times='팀 배치·단독 계약 수 17:00.',
 day0=['Yael의 초대로 build에 들어간다. Elvin을 계약 page 손님으로 부른다.'],
 goal=['큰 일을 잡고 선급을 받는다.'],
 stake='**높음.** 선급 없이는 겨울을 못 넘긴다(조합 현금 €40k).',
 knows='팀·현금.', dont='기금 배분.', ask='Yael, Henrik.',
 out='계약 · 팀 배치.',
 secret='잔교(Nikola)와 냉동 창고(Elvin) 둘 다에 "팀 B·C를 12-14부터" 약속했다.',
 memo="""I told Nikola (loopbrug) and Elvin (cold store) that crews B and C start on their job on 14 Dec.
Co-op cash EUR 40k. Without a 30% advance I can't sign material contracts (statutes). Fund rule: max 20%.""")
C['k-yael'] = dict(
 bg='Kadebouw 견적·일정 담당. 사무실 컴퓨터가 침수된 창고에 있었다 — 이번 주는 폰과 빌린 태블릿.',
 duties=['build 서버 관리자(첫 설정 링크). 공개 page **kadebouw**(견적 요청 받는 길·공개 작업 순서).', '팀 여섯(A~F)의 일정(12-14~01-31)과 견적서 — 팀 목록·단가(`private/k-yael/crews.csv`).'],
 habits=['폰·태블릿으로. 팀마다 겹치는 날이 없는지부터 본다.'],
 rel='Musa, Elvin, Nikola, Aigerim, Sokha.',
 times='팀 배치 확정 수 17:00.',
 day0=['첫 설정 링크(`invites/k-yael-from-operator-build.txt`) → Musa를 부른다 → 공개 page kadebouw.'],
 goal=['팀이 겹치지 않는 일정.'],
 stake='**중간.** 팀이 겹쳐 사고가 나면 자기 일정 탓이다.',
 knows='팀·단가.', dont='대표가 한 약속 전부.', ask='Musa.',
 out='견적서 · 팀 일정 · 공개 작업 순서.',
 secret='대표의 이중 약속을 일정에서 봤다.',
 memo="""Crew list and prices: crews.csv. Musa's promises: crews B and C to both the loopbrug and the cold store from 14 Dec - impossible.
If two jobs share a crew and someone gets hurt, it's my schedule.""")
C['a-nusrat'] = dict(
 bg='감사원 15년. 2019 기금 감사 보고서를 썼다.',
 duties=['실시간 감사(조례 11조) — 기금 손님 읽기 자리(Layla가 0일에 부름). 시청·은행은 기금 지급에 닿는 만큼 — 그 조직이 열어 줘야.', '2019 권고 R-1~R-7 이행 확인. 기록을 지우지 않게 묶어 달라고 요청할 수 있다.', '**예비 소견 금 15:00** — 공개 page **rekenkamer**.'],
 habits=['누가 언제 무엇을 바꿨나를 원본 기록으로 본다.'],
 rel='Layla, Selin, Henrik(감사원 옛 동료), Ingrid, Harpreet.',
 times='예비 소견 금 15:00.',
 day0=['첫 설정 링크(`invites/a-nusrat-from-operator-audit.txt`)로 audit 서버. 기금 손님 초대를 받는다. 공개 page rekenkamer.'],
 goal=['2019 권고가 지켜졌는지 근거로 말한다.'],
 stake='**중간.** 2월 감사원장 자리.',
 knows='2019 보고서.', dont='이번 품목.', ask='Layla, Henrik, Selin.',
 out='예비 소견.',
 secret='2019 "손 배정"이 위의 지시였다는 소문을 들었으나 증거가 없었다.',
 memo="""2019: I heard the manual assignment was ordered by the director. Never proved.
Checklist R-1..R-7. Head of office post decided in February.""")
C['n-nurul'] = dict(
 bg='말레이시아에서 와 마렌하번 뉴스레터 Havenbrief를 혼자 낸다(구독 9천).',
 duties=['**금 17:00 판** — 공개 page **havenbrief**에 기사.', '취재는 공개 page·폼·초대받은 손님 자리로만(통화·방문 없음 — 통제 구역). 독자·제보 받는 연락 폼.'],
 habits=['숫자와 약속을 나란히 놓는다.'],
 rel='Layla(2019 동료), Harpreet, Jure, Maarten.',
 times='발행 금 17:00.',
 day0=['첫 설정 링크(`invites/n-nurul-from-operator-press.txt`)로 press 서버. 공개 page havenbrief와 연락 폼.'],
 goal=['전국 매체가 받을 기사 한 편.'],
 stake='**중간.**',
 knows='2019 기금 안.', dont='이번 일의 속.', ask='기금·시장·수자원청·은행의 공개 폼, 아는 사람(Layla).',
 out='기사.',
 secret='2019 기금 임시직 — Layla와 같이 일했다.',
 memo="""2019 I was a temp at the fund intake, next to Layla. I saw the director's "friends first" list once. No proof.
I need one story a national outlet will pick up.""")
