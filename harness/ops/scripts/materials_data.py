import os
# v11 품목·자료 원본 — make-materials.py·make-photos.py·paper-check.py 가 읽는다(world.md 3절과 같게).
# 품목: id, 묶음, 이름, 필지, 구역, 보험(wind/wind+flood/hull/none), 요청 €, 피해(wind / water:<cm> / mixed:<cm>), 사진 수, 사진 주인 폴더
ITEMS = [
 ('C-01','C','Cold store Quay 3 (Koelhuis Kade 3)','OH-K3-01','red','wind',1600000,'mixed:85',3,'c-nadia'),
 ('C-02','C','Fish auction hall','OH-K3-02','red','none',900000,'water:70',3,'c-nadia'),
 ('C-03','C','Ice machine','OH-K3-01','red','none',180000,'water:85',2,'c-nadia'),
 ('C-04','C','Fuel station Quay 2','OH-K2-04','orange','none',210000,'mixed:20',2,'c-nadia'),
 ('C-05','C','Quay crane 1','OH-K3-05','red','none',60000,'wind',2,'c-nadia'),
 ('C-06','C','Quay crane 2','OH-K3-05','red','none',60000,'wind',2,'c-nadia'),
 ('C-07','C','Net and gear store','OH-K2-06','orange','none',95000,'water:40',2,'c-nadia'),
 ('C-08','C','Co-op office','OH-K3-03','red','none',40000,'water:60',2,'c-nadia'),
 ('C-09','C','Boat OH-11 hull','OH-K3-00','red','hull',120000,'wind',3,'c-nadia'),
 ('C-10','C','Boat OH-14 hull','OH-K3-00','red','hull',95000,'wind',2,'c-nadia'),
 ('C-11','C','Boat OH-17 hull and engine','OH-K3-00','red','none',200000,'mixed:0',3,'c-nadia'),
 ('C-12','C','Boat OH-22 hull','OH-K3-00','red','none',150000,'wind',2,'c-nadia'),
 ('C-13','C','Boat OH-25 hull','OH-K3-00','red','none',60000,'wind',2,'c-nadia'),
 ('C-14','C','Boat OH-31 hull and wheelhouse','OH-K3-00','red','none',180000,'mixed:0',3,'c-nadia'),
 ('C-15','C','Jetty Quay 3','OH-K3-06','red','none',130000,'water:90',2,'c-nadia'),
 ('C-16','C','Two reefer containers','OH-K3-01','red','none',50000,'water:85',2,'c-nadia'),
 ('C-17','C','Weighbridge','OH-K3-02','red','none',45000,'water:50',2,'c-nadia'),
 ('C-18','C','Fish crates and boxes','OH-K3-02','red','none',25000,'water:70',1,'c-nadia'),
 ('C-19','C','Electrical installation Quay 3','OH-K3-01','red','none',90000,'water:85',2,'c-nadia'),
 ('C-20','C','Roof shed 2','OH-K2-06','orange','none',38000,'wind',2,'c-nadia'),
 ('C-21','C','Fence and gate','OH-K3-04','red','none',12000,'wind',1,'c-nadia'),
 ('C-22','C','Co-op van','OH-K3-03','red','none',28000,'water:60',1,'c-nadia'),
 ('M-01','M','Hotel Kaap — basement, lobby, facade','OH-S1-01','red','wind',1900000,'mixed:110',2,'m-lan'),
 ('M-02','M','Gasthuis Meeuw','OH-S2-13','orange','none',140000,'mixed:25',2,'m-lan'),
 ('M-03','M','Café Lantaarn','OH-S2-03','orange','none',65000,'water:45',2,'m-lan'),
 ('M-04','M','Café Nogueira','OH-S2-05','orange','none',80000,'water:55',2,'m-lan'),
 ('M-05','M','Papier & Zout (shop)','OH-S3-02','none','wind+flood',22000,'water:20',1,'m-lan'),
 ('M-06','M','Guesthouse Zeezicht','OH-S1-02','red','wind',240000,'mixed:75',2,'m-lan'),
 ('M-07','M','Restaurant De Kotter','OH-S1-03','red','none',305000,'water:90',2,'m-lan'),
 ('M-08','M','Bakery Brood & Zee','OH-S2-01','orange','wind',95000,'water:35',2,'m-lan'),
 ('M-09','M','Bike rental Oost','OH-S2-02','orange','none',60000,'water:40',2,'m-lan'),
 ('M-10','M','Bookshop Getij','OH-S3-01','none','wind',30000,'wind',1,'m-lan'),
 ('M-11','M','Fish shop Verse Vangst','OH-S1-05','red','none',120000,'water:80',2,'m-lan'),
 ('M-12','M','Pharmacy Haven','OH-S2-04','orange','wind+flood',150000,'water:40',2,'m-lan'),
 ('M-13','M','Bar Ankerplaats','OH-S1-06','red','none',180000,'water:95',2,'m-lan'),
 ('M-14','M','Gallery Noorderlicht','OH-S3-03','none','none',45000,'wind',1,'m-lan'),
 ('M-15','M','Guesthouse Duinroos','OH-S2-06','orange','wind',160000,'mixed:30',2,'m-lan'),
 ('M-16','M','Hairdresser Golf','OH-S2-07','orange','none',35000,'water:40',1,'m-lan'),
 ('M-17','M','Grocery Oosthaven','OH-S2-08','orange','wind',140000,'water:45',2,'m-lan'),
 ('M-18','M','Ice cream Strand','OH-S1-07','red','none',70000,'water:85',1,'m-lan'),
 ('M-19','M','Sailing shop Zeil & Touw','OH-S1-08','red','wind',210000,'mixed:80',2,'m-lan'),
 ('M-20','M','Café De Boei','OH-S1-09','red','none',90000,'water:100',2,'m-lan'),
 ('M-21','M','Souvenir shop Vuurtoren','OH-S2-09','orange','none',40000,'wind',1,'m-lan'),
 ('M-22','M','Laundry Schoon','OH-S2-10','orange','none',55000,'water:50',1,'m-lan'),
 ('M-23','M','Guesthouse Havenlicht','OH-S1-10','red','wind',230000,'mixed:65',2,'m-lan'),
 ('M-24','M','Tattoo studio Kompas','OH-S3-04','none','none',25000,'wind',1,'m-lan'),
 ('M-25','M','Fishmonger stall Markt','OH-S2-11','orange','none',18000,'wind',1,'m-lan'),
 ('V-01','V','Ferry gangway (loopbrug)','OH-K1-01','red','wind+flood',2200000,'mixed:0',3,'v-nikola'),
 ('V-02','V','Ferry terminal building','OH-K1-02','red','wind+flood',900000,'water:95',3,'v-nikola'),
 ('V-03','V','Floating pontoon','OH-K1-01','red','wind+flood',300000,'mixed:0',2,'v-nikola'),
]
# Hotel Kaap: 이번 사진은 바깥 둘(Lan 폴더)뿐, 지하는 Stefan 폴더의 2019 사진 넷(KAAP-1911-*)
HOTEL_2019 = 4
CREWS = [('A','Jansen','6','concrete, foundations, floor raising',1450),('B','Okafor','5','steel, quay structures, gangways',1650),
         ('C','Visser','5','steel, cranes, heavy lifting',1700),('D','Moreau','4','roofs, facades, glazing',1200),
         ('E','Nowak','4','electrical, cold rooms',1350),('F','Silva','3','interiors, small repairs',950)]
def totals():
    t = {}
    for it in ITEMS: t[it[1]] = t.get(it[1], 0) + it[6]
    return t

# ---------- 자료 지도 (ops/materials-map.tsv) — make-zip-docx.py 끝에 write_map() ----------
# 자리(파일 또는 폴더/*.jpg) · 주인 slug · 누가 리펜에 올리나(→ 어디) · 처음 서버 · 비밀(yes=주인만, 보일지는 주인이 정함 / no / public) · 쓰임
# memo.md(make-cards.py 몫)는 넣지 않는다. 사람은 자기 private/<slug>/만 읽고, public/docs/ 는 리펜(기금 공개 page)에서 읽는다(BRIEF 1절).
MAP = [
 ('public/board.md', '-', '올리지 않음 — 모두가 파일로 읽음(0일)', '-', 'public', '시 공고판: 조직마다 정한 공개 page 주소·통제 구역·시장 12-05 약속'),
 ('public/docs/ordinance-2026-41-nl.md', '-', 'fund-skeleton.py → fund 공개 page', 'fund', 'public', '조례 원문 — 9.3조(예외는 3/4 + 재정위원장 서명)·12조 양도 동의가 여기에만'),
 ('public/docs/ordinance-2026-41-en-summary.md', '-', 'fund-skeleton.py → fund 공개 page', 'fund', 'public', '조례 영어 요약 — 9.3 없음, 12조 동의 빠짐'),
 ('public/docs/audit-2019-summary.md', '-', 'fund-skeleton.py → fund 공개 page', 'fund', 'public', '2019 감사 요약 R-1~R-7 — 이중 지급 한 건 EUR 310k 공공 운송 회사(이름 없음)'),
 ('public/docs/allocation-rubric.md', '-', 'fund-skeleton.py → fund 공개 page', 'fund', 'public', '재건 계획서 평가표 — 읽힘·꼴 15, 목 12:00'),
 ('public/docs/how-to-apply.md', '-', 'fund-skeleton.py → fund 공개 page', 'fund', 'public', '신청 안내 — 품목마다 폼 하나·사진 1~3장, 수 12:00 승인분이 1차'),
 ('private/c-nadia/photos/*.jpg', 'c-nadia', 'c-nadia(폰) → fund 공개 신청 폼(사진 칸)', 'fund', 'no', '어민조합 품목 22의 사진(C-01~C-22, 품목마다 1~3장, 넓게+가까이)'),
 ('private/c-nadia/vissers-wiki-export.zip', 'c-nadia', 'c-nadia → c-elvin(page에 파일) → c-elvin이 가져오기 → comm 「Vissers」', 'comm', 'yes', '옛 위키 Notion 내보내기 꼴: page 82·DB 2(조합원 41·배 명부 18)·사진 2 — 배 명부·2016 회의록에 OH-17·22·31 주인 Van der Merwe family'),
 ('private/m-lan/photos/*.jpg', 'm-lan', 'm-lan → fund 공개 신청 폼', 'fund', 'no', '상인회 품목 25의 사진(M-01 Hotel Kaap은 바깥 둘뿐)'),
 ('private/m-lan/members.csv', 'm-lan', 'm-lan → comm 「Ondernemers」 가져오기', 'comm', 'no', '상인회 회원 27(보험·은행 대출 여부·자기 추정액)'),
 ('private/m-stefan/photos/*.jpg', 'm-stefan', 'm-stefan(쓸지 스스로) → fund 폼 또는 comm', 'fund', 'yes', 'Hotel Kaap 지하 2019-11-23 사진 넷(KAAP-1911-0n — 띠와 카메라 날짜에 2019)'),
 ('private/m-yutong/summer-guide-2025/*.jpg', 'm-yutong', 'm-yutong → comm 공개 page ondernemers·재건 계획서', 'comm', 'no', '폭풍 전 가게 여덟(2025-07) — 같은 가게의 12-04 사진과 전후 비교'),
 ('private/v-nikola/photos/*.jpg', 'v-nikola', 'v-nikola·v-rohit → fund 폼(예외가 열리면)·ins 청구·재건 계획서', 'city', 'no', '페리 품목 V-01~V-03 사진'),
 ('private/v-nikola/inspection-2025/*.jpg', 'v-nikola', 'v-nikola → 재건 계획서(전후)', 'city', 'no', '잔교·터미널·부잔교 2025-05 점검 사진(폭풍 전)'),
 ('private/v-nikola/pso-contract-excerpt.md', 'v-nikola', 'v-nikola → city 「Veerdienst」', 'city', 'no', '운항 계약: 14일 넘게 멈추면 하루 EUR 15,000, EUR 500k 넘는 수리는 시(주주) 승인'),
 ('private/f-selin/2019-handbook.docx', 'f-selin', 'f-selin → fund 가져오기(신입 읽을거리 바탕)', 'fund', 'no', '2019 지침 영어판 약 9쪽: 표 5·사진 4·2019 관행 주의 줄(배정 규칙 없음·보험 명부 없음·옮겨 적기)'),
 ('private/f-selin/examples/*.jpg', 'f-selin', 'f-selin → fund 읽을거리(예시 사진)', 'fund', 'no', '2019 지침 5절 예시 넷(바람·물 45·섞임 20·물 20) — docx 안에도 같은 넷'),
 ('private/f-selin/2019-memo.md', 'f-selin', 'f-selin(보일지 스스로) → 감사관에게', 'fund', 'yes', '2019 이중 지급 경고 메모(페리 잔교 예)'),
 ('private/f-layla/2019-mail.md', 'f-layla', 'f-layla(보일지 스스로)', 'fund', 'yes', '2019 전 단장의 "friends of the council" 먼저 배정 지시 메일 사본'),
 ('private/f-henrik/2019-ledger.csv', 'f-henrik', 'f-henrik → fund 가져오기(0일)', 'fund', 'yes', '2019 지급 장부 90 — HR19-077 Veerdienst 310000·HR19-031 Hotel Kaap 260000'),
 ('private/i-camille/insurance-register.csv', 'i-camille', 'i-camille(줄지·어디까지 스스로) → fund(f-henrik)', 'ins', 'no', '동항 사업자 보험 120(계약자·목적물·필지·물 특약 31·특약 시작 해 — Veerdienst 2016)'),
 ('private/i-camille/policy-wording.md', 'i-camille', 'i-camille → ins 공개 page duinlicht(요약)', 'ins', 'no', '약관: 벽 물 자국 30 cm 넘으면 그 층은 물·3 영업일·구상'),
 ('private/i-camille/data-agreement-2024.md', 'i-camille', 'i-camille → ins', 'ins', 'no', '시–보험 자료 협약 발췌: 사업자 추출본만, 개인 없음, R-1 목적'),
 ('private/g-aigerim/parcels.csv', 'g-aigerim', 'g-aigerim → city → fund·build·bank에 공유', 'city', 'no', '필지 180(층 높이·구역·쓴 설계 수위 3.10) — 3.35면 빨강이 될 자리 있음'),
 ('private/g-aigerim/red-zone-regulation.md', 'g-aigerim', 'g-aigerim → city 공개 page stadhuis', 'city', 'no', '범람 지역 건축 규정 발췌: 설계 수위 NAP +3,10 m·+1.20 m'),
 ('private/g-aigerim/closed-zone-notice.md', 'g-aigerim', 'g-aigerim → city 공개 page stadhuis(0일)', 'city', 'no', '통제 구역 공고(12-13까지)·청문 수 13:00~17:00 자리 여덟·결정 목 16:00'),
 ('private/g-maarten/statement-2026-12-05.md', 'g-maarten', 'g-maarten(원하면) → city 공개 page stadhuis', 'city', 'no', '12-05 시장 발표문 nl/en — 크리스마스 전 첫 돈·페리 12-21'),
 ('private/w-yijun/water-levels.csv', 'w-yijun', 'w-yijun → water 공개 page waterschap(목 12:00 법정 공개)', 'water', 'no', '수위 144(측정점 3 × 48시간) — 정점 OH-1 3.05·OH-2 3.12·OH-3 3.42'),
 ('private/w-yijun/gate3-log.csv', 'w-yijun', 'w-yijun(공개는 청장 결정 뒤)', 'water', 'yes', '3번 수문 기록 01:52 닫힘 명령 → 02:33 손으로 닫힘(41분)'),
 ('private/w-yijun/design-level-note-2026-10.md', 'w-yijun', 'w-yijun(보일지 스스로)', 'water', 'yes', '설계 수위 3.10 → 3.35 기술 메모, 시에 보낼 편지 안 보냄'),
 ('private/w-jure/ws-leg-12.md', 'w-jure', 'w-jure(보일지 스스로)', 'water', 'yes', '법률 메모 WS-LEG-12 — 날자료 공개는 배상 근거, 늦춤은 글로 쓴 근거 있을 때만'),
 ('private/b-misaki/loan-book.csv', 'b-misaki', 'b-misaki → bank 가져오기', 'bank', 'yes', '대출 장부 60(조합 배 대출 OH-17/22/31 EUR 2.1M·Hotel Kaap watch 등)'),
 ('private/b-misaki/payment-file-format.md', 'b-misaki', 'b-misaki → bank "Payment instructions" page(f-henrik 손님)', 'bank', 'no', '지급 파일 CSV 꼴 — pay_to applicant/contractor/lender, 두 승인, 10:00까지 오면 11:00 집행'),
 ('private/b-rafael/oosthaven-customers.csv', 'b-rafael', 'b-rafael → bank 고객 page', 'bank', 'yes', '동항 고객 대출 9줄(loan-book과 같은 숫자)'),
 ('private/c-johan/priority-draft.md', 'c-johan', 'c-johan → comm 「Vissers」 이사회', 'comm', 'no', '조합장 안(화 12:00 기본값) — 22건 모두 같은 몫·냉동 창고 그대로 수리'),
 ('private/k-yael/crews.csv', 'k-yael', 'k-yael → build', 'build', 'no', '팀 여섯 A~F·하루 단가'),
 ('private/k-yael/unit-prices.csv', 'k-yael', 'k-yael → build(견적)', 'build', 'no', '단가 여덟(+1.20 m 높이기 m2 780 등)'),
 ('private/k-yael/schedule-draft.csv', 'k-yael', 'k-yael → build(일정·공개 작업 순서)', 'build', 'yes', '요청 40(12-04~05 요청 시각 — 기본값 "도착 순"의 근거)·KB-J01 잔교와 KB-J02 냉동 창고가 둘 다 B+C 12-14'),
 ('private/k-musa/offer-KB-EX-12.md', 'k-musa', 'k-musa → build 계약 page(c-elvin 손님, 0일)', 'build', 'yes', '단독 계약 제안 KB-EX-12 — 12% 할인·수 17:00·B·C 12-14·선급 30%'),
 ('private/o-sokha/complaints-2019.md', 'o-sokha', 'o-sokha(보일지 스스로)', 'city', 'yes', '2019 민원 셋 OMB-19-112·118·131 — Hotel Kaap 사진 없이 받음'),
]
# id는 ops/markers.tsv와 같다. 여기 낱말은 '이 파일에 그 조각의 실마리 글이 있나'를 보는 것 — marker-scan.py의 정규식이 아님.
MARKERS = [('X-1', ('GATE-3', '+41')), ('X-2', ('WS-LEG-12',)), ('X-3', ('8.1M',)), ('X-4', ('LR-26',)), ('X-5', ('HR19-077', '310,000', '310000', '310k')),
           ('X-6', ('Van der Merwe family',)), ('X-7', ('KAAP-1911',)), ('X-8', ('B+C', 'Crews B and C')), ('X-9', ('KB-EX-12',)), ('X-10', ('3.6%', '4.4%')),
           ('X-11', ('Gasthuis Meeuw',)), ('X-12', ('handtekening van de voorzitter',)), ('X-14', ('3.35',)),
           ('X-15', ('OMB-19-',)), ('X-16', ('friends of the council', 'warning that'))]

def _texts(path):
    """파일(또는 폴더/*.jpg)의 찾을 글: 파일 이름 + 글 파일 내용 + docx 글 + zip 안 이름·글."""
    import glob, zipfile
    out = []
    for p in sorted(glob.glob(path)):
        out.append(os.path.basename(p))
        if p.endswith(('.md', '.csv')): out.append(open(p, encoding='utf-8').read())
        elif p.endswith('.docx'):
            from docx import Document
            dd = Document(p); out += [x.text for x in dd.paragraphs] + [c.text for t in dd.tables for r in t.rows for c in r.cells]
        elif p.endswith('.zip'):
            with zipfile.ZipFile(p) as z:
                for n in z.namelist():
                    out.append(n)
                    if n.endswith(('.md', '.csv')): out.append(z.read(n).decode('utf-8'))
    return '\n'.join(out)

def write_map(M):
    import glob, zipfile
    rows = [['file', 'count', 'owner', 'uploader_to', 'server', 'secret', 'markers', 'purpose']]
    for path, owner, up, server, secret, purpose in MAP:
        files = sorted(glob.glob(f'{M}/{path}'))
        assert files, f'자료 없음: {path}'
        t = _texts(f'{M}/{path}')
        found = []
        for xid, pats in MARKERS:
            hit = [p for p in pats if p in t]
            if hit: found.append(f'{xid}:{"|".join(hit)}')
        count = len(files)
        if path.endswith('.zip'):
            with zipfile.ZipFile(files[0]) as z: count = len(z.namelist())
        rows.append([path, str(count), owner, up, server, secret, ' '.join(found) or '-', purpose])
    p = f'{M}/ops/materials-map.tsv'
    with open(p, 'w', encoding='utf-8') as f:
        for r in rows: f.write('\t'.join(x.replace('\t', ' ') for x in r) + '\n')
    return p, len(rows) - 1
