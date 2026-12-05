# 기능 쓴 횟수 — 2026-12-05T22:02:12+09:00

- events.jsonl 4709줄. "feature" 칸이 있으면 그것(field), 없으면 summary·page 낱말 짐작(keyword) — keyword는 넘치거나 모자랄 수 있어 보기 줄로 확인.
- 갈래는 10명 판 SUMMARY 4절과 같다(자동화·보기·필터/정렬/묶기·수식/롤업·템플릿·폼·DB·멘션/댓글·공유/손님·버전 기록/SQL/폰).

## 기능별

| 기능 | 횟수 | field/keyword | 사람 수 | 회사별 | 보기 |
|---|---|---|---|---|---|
| 자동화 (`automation`) | 1 | 0/1 | 1 | M1 | m-lan: Correction to my defect note: form answers can notify through a database automation (row added → send notifica |
| 보드 보기 (`view:board`) | **0** | 0/0 | 0 | - |  |
| 달력 보기 (`view:calendar`) | **0** | 0/0 | 0 | - |  |
| 타임라인 보기 (`view:timeline`) | **0** | 0/0 | 0 | - |  |
| 갤러리 보기 (`view:gallery`) | **0** | 0/0 | 0 | - |  |
| 리스트 보기 (`view:list`) | **0** | 0/0 | 0 | - |  |
| 차트 보기 (`view:chart`) | **0** | 0/0 | 0 | - |  |
| 보기 추가(종류 모름) (`view`) | **0** | 0/0 | 0 | - |  |
| 필터 (`filter`) | 1 | 0/1 | 1 | I1 | i-shirin: The posted hull letters carried my internal draft banner for about two minutes (fetch returned <b> not **, my  |
| 정렬 (`sort`) | **0** | 0/0 | 0 | - |  |
| 묶기 (`group`) | **0** | 0/0 | 0 | - |  |
| 수식 (`formula`) | 6 | 0/6 | 5 | F3 G1 I1 M1 | f-henrik: Ingrid agreed to Run 1 EUR on Claims (agent fill from the Thu decision, whole euros rounded down, run total vs / f-ingrid: Agreed Henrik adds a "Run 1 EUR" column on Claims, agent-filled from the Thursday allocation decision, whole e |
| 롤업 (`rollup`) | 7 | 2/5 | 2 | A1 F6 | a-nusrat: Henrik replaced the typed payee and account columns with rollups from the linked Claims row; export refuses do / f-henrik: Payment order database (lines linked to Claims rows, amount by rollup of Approved EUR, approvers as persons) + |
| 관계 (`relation`) | **0** | 0/0 | 0 | - |  |
| 템플릿 (`template`) | 2 | 0/2 | 2 | K1 M1 | k-musa: Added "To sign by Wed 09:00" section to offer KB-EX-12: letter template to the fund (art. 12) and accepted-quo / m-lan: Corrected HO-26 for the fund: drop broken windows (my template sentence; a stall has no windows); no other pho |
| 폼 (`form`) | 283 | 63/220 | 28 | A6 B7 C78 F39 G12 I10 K33 M40 N15 O9 R8 V19 W7 | a-nusrat: Made a contact form (database under my private audit hub) and opened it to anyone with the link; linked it fro / a-nusrat: Sent Duinlicht organisations contact form: did Duinlicht pay Veerdienst in 2019 for the loopbrug loss (HR19-07 |
| 폼 만듦·게시 (`form:created`) | 96 | 57/39 | 22 | A2 B2 C38 F6 G3 I3 K7 M15 N2 O4 R3 V6 W5 | a-nusrat: Made a contact form (database under my private audit hub) and opened it to anyone with the link; linked it fro / a-nusrat: Sent Duinlicht organisations contact form: did Duinlicht pay Veerdienst in 2019 for the loopbrug loss (HR19-07 |
| 폼 제출 성공 (`form:submitted`) | 20 | 0/20 | 12 | A1 B1 C4 F3 K3 M1 N3 O1 R2 V1 | a-nusrat: Asked Layla who can fill the payment account form (link vs signed-in, anonymous) and which row counts if two g / b-rafael: Asked Duinlicht legal (Camille) via form how surge water is treated on the two wind policies pledged to us |
| 폼 실패(ok=false) (`form:failed`) | 21 | 5/16 | 10 | C1 F3 G1 K4 M6 N3 R2 W1 | c-johan: Fund Account for payment form: IBAN is a required free-text field with no option for "bank matches by name"; t / f-henrik: Oosterkade customer request form says "not publicly available, log in" although the bank page says no login ne |
| DB (`database`) | 50 | 10/40 | 23 | A3 B4 C3 F6 G4 I11 K4 M6 N2 V1 W6 | a-nusrat: Created audit hub page, working rules page and an R-1..R-7 follow-up database / a-nusrat: New database default view is named "Default view" in English on a Bangla screen |
| DB 만듦 (`database:created`) | 10 | 9/1 | 8 | A1 B3 F1 I2 K1 M1 N1 | a-nusrat: Created audit hub page, working rules page and an R-1..R-7 follow-up database / b-misaki: Created Payment instructions page with Payment files database (CSV upload rows, status, results) |
| 손님 (`guest`) | 239 | 0/239 | 27 | A1 B22 C10 F17 G12 I72 K9 M21 N9 O13 R2 V20 W31 | a-nusrat: As a can-view guest I cannot comment on the fund room page, although the page says to ask there with an @-ment / b-kyaw: Asked Henrik (fund payments, guest) for the fund route and timing of allocation committee consent for an art.  |
| 손님 공유·초대·합류 (`guest-share`) | 16 | 4/12 | 8 | B5 F4 G4 W3 | b-misaki: Verified moved Kaap row: under internal team page, no guest access, no web share / b-rafael: Invited Lan (Ondernemers) as guest, can edit; first "Copiar link do convite" click gave nothing, second click  |
| 웹 게시 (`publish-web`) | 86 | 0/86 | 22 | A1 B5 C4 F5 G8 I3 K15 M12 N6 R7 V7 W13 | a-nusrat: Ingrid: the fund closed all four points Fri 16:50 (export and bank approver list, price-check tick and note on / b-misaki: Checked city public page: no guarantee scheme; red-zone rebuild +1.20 m and permit decisions Thu 16:00 |
| 버전 기록 (`version-history`) | 7 | 4/3 | 5 | A1 B1 G1 M3 W1 | a-nusrat: Checked Claims page history myself for HO-1: no trace; recorded R-3 as partly met (pre-opening gap, shared set / b-rafael: Looked for a way to delete one page version (leafen_operations history): none — only named-version bookmarks a |
| SQL (`sql`) | 2 | 0/2 | 1 | F2 | f-henrik: Payment order: 12 Draft lines from approved claims (EUR 220,716 approved); export reads rollups via rows mode  / f-henrik: Agent SQL query cannot read rollup columns ("rollup property, which SQL cannot query"); rows mode returns them |
| 내보내기·PDF (`export`) | 48 | 0/48 | 13 | A4 B4 C11 F17 K10 M1 O1 | a-nusrat: Henrik replaced the typed payee and account columns with rollups from the linked Claims row; export refuses do / a-nusrat: Henrik: export reads accounts from the form table, holds lines with conflicting IBANs or unchecked accounts; L |
| 결재 (`approval-app`) | **0** | 0/0 | 0 | - |  |
| access-request (`access-request`) | 1 | 1/0 | 1 | C1 | c-johan: Approved access requests to the rebuild plan for Harpreet, Sokha and Nusrat (committee) as view-only, around t |
| add-device (`add-device`) | 2 | 2/0 | 1 | R2 | r-harpreet: Logged in on my phone (fund, guest) with Add device code from the workspace menu; no password; opened straight / r-harpreet: Logged my phone into the city server with an Add device code |
| agent-approval (`agent-approval`) | 3 | 3/0 | 3 | C1 G1 I1 | c-johan: Said yes to my agent publishing the site at address vissers (one-time approval) / g-aigerim: Agent asked to share handover pages; Leafen held it for my approval (428 approval needed for sharing changes) |
| agent-code-exchange (`agent-code-exchange`) | 10 | 10/0 | 9 | C1 F5 I2 V1 W1 | c-elvin: Got comm agent key through the one-time code exchange (other agent path), key kept in my secrets only / f-dimitris: Connected my agent to fund via one-time code exchange (other-agent path), key kept in my secrets only |
| agent-connect (`agent-connect`) | 7 | 7/0 | 6 | B1 C1 I1 K1 N2 V1 | b-misaki: Got agent key via code exchange (other agent) path; did not run the install command / c-johan: Connected my agent to the comm server: took only the key through the other-agent code exchange, did not run th |
| agent-connect-code (`agent-connect-code`) | 9 | 9/0 | 5 | F2 G2 M4 W1 | f-henrik: Connected my agent to fund via one-time code exchange (other-agent path), key kept in my secrets only / f-henrik: Connected my agent to the bank server as guest (one-time code exchange) so my inbox watch covers bank comments |
| agent-connect-code-exchange (`agent-connect-code-exchange`) | 3 | 3/0 | 2 | A2 G1 | a-nusrat: Got an agent key for the audit server via the code-exchange path (did not run the curl¦sh installer) / a-nusrat: Got an agent key for the fund server as guest (code exchange; the copy button gave nothing, had to reopen "tex |
| agent-connect-dialog (`agent-connect-dialog`) | 1 | 1/0 | 1 | B1 | b-kyaw: Opened AI agent connect dialog; I work by screen only, so I did not connect an agent or take a key |
| agent-connect-guest (`agent-connect-guest`) | 1 | 1/0 | 1 | M1 | m-stefan: Got agent key for bank (guest: reaches only shared pages) via code exchange |
| agent-create-database (`agent-create-database`) | 1 | 1/0 | 1 | F1 | f-ingrid: Made a conflict-of-interest register database under the rules page and added my own declaration |
| agent-create-page (`agent-create-page`) | 1 | 1/0 | 1 | F1 | f-ingrid: Agent drafted Fund working-rules page (ordinance, R-1..R-7 owners, decision rules, key times); I checked it |
| agent-device-code (`agent-device-code`) | 5 | 5/0 | 3 | B2 C2 R1 | b-rafael: Connected my agent to bank Leafen via device-code exchange (code typed in Settings > Agents > other computer); / b-rafael: Connected my agent to Duinlicht server as guest via device code (to watch the ins inbox too) |
| agent-device-code-guest (`agent-device-code-guest`) | 2 | 2/0 | 1 | R2 | r-harpreet: Connected my agent to the fund server as a guest by device code (workspace menu > Connect an AI agent); it see / r-harpreet: Guest agent allow dialog says the agent can do everything in all my workspaces, while the guest note just abov |
| agent-file-upload (`agent-file-upload`) | 5 | 5/0 | 1 | K5 | k-musa: Agent uploaded invoice PDF (file upload) and attached it in a comment mentioning Yael / k-musa: Agent uploaded KB-Q06 PDF (shed 2 roof, auction hall) to Henrik fund page for Vissers |
| agent-fill-check (`agent-fill-check`) | 1 | 1/0 | 1 | F1 | f-ingrid: Checked the agent-filled Run 1 EUR row by row: 34 rows, EUR 987,767; HO-8 142,080; HO-20 64,000; others equal  |
| agent-key (`agent-key`) | 4 | 4/0 | 1 | K4 | k-musa: Got agent key for build via other-agent code exchange (did not run the curl¦sh installer); key kept in my secr / k-musa: Got agent key for city server (guest scope) via code exchange, so my agent can read Nikola page and my city in |
| agent-read-comments (`agent-read-comments`) | 1 | 1/0 | 1 | G1 | g-maarten: Could not find Layla 12:00 comment on the phone (the inbox link jumps to the page top, the panel list did not  |
| agent-script (`agent-script`) | 6 | 6/0 | 1 | F6 | f-layla: Created Reviewer rotation table (Dimitris, Selin active; Oksana from Tue) and assignment script rule v1 (round / f-layla: Intake rule v1 running: my agent assigns new claims every ~40 s in arrival order (HO-3..HO-7 so far) and refre |
| agent-sql (`agent-sql`) | 1 | 1/0 | 1 | F1 | f-dimitris: notion-query-data-sources SQL leaves out formula columns (city Parcels & zones: Zone NAP +3.35 and Zone change |
| agent-update-content (`agent-update-content`) | 2 | 2/0 | 2 | G1 W1 | g-aigerim: update_content old_str must match the escaped stored text (colons stored as "13\:30"); fixed by matching a sho / w-jure: Fixed private page line breaks with agent update_content |
| agent-update-page (`agent-update-page`) | 1 | 1/0 | 1 | I1 | i-lorenzo: Standard v2 via my agent: whole floor follows wording above 30 cm, doubt = WIND below 30 cm, recovery fields a |
| approval (`approval`) | 12 | 12/0 | 1 | F12 | f-selin: Approved 10 items assessed by Dimitris (HO-3,5,7,9,11,13,15,17,21,39) = EUR 179,696; insurance 2nd check on HO / f-selin: Approved my own 9 rows after Dimitris second read (HO-4,6,10,18,22,24,30,34,36) = EUR 197,961; Pay to = member |
| assessment (`assessment`) | 17 | 17/0 | 1 | F17 | f-selin: Assessed HO-6 Bakery Brood & Zee: water 35 cm, Duinlicht wind-only; returned for m2 / f-selin: Assessed HO-10 Bar Ankerplaats: water 92 cm; returned for m2 |
| audit (`audit`) | 1 | 1/0 | 1 | F1 | f-selin: Answered Nusrat on HO-8: no benchmark before approval (my omission); added Annex C like-for-like ~EUR 1,077,00 |
| audit-log (`audit-log`) | 5 | 5/0 | 5 | A1 B1 I1 N1 W1 | a-nusrat: Server audit log and read log were already on; set request log to keep all successful requests / b-misaki: Checked logs: org audit log recording, server read log enabled |
| audit-log-settings (`audit-log-settings`) | 1 | 1/0 | 1 | F1 | f-layla: Server audit: read log already on; set request log to keep all successful requests and keep logs 90 days |
| audit-read-log (`audit-read-log`) | 2 | 2/0 | 2 | G1 M1 | g-aigerim: Checked server audit log and read log: read logging already on, audit log records sign-ins and admin changes / m-lan: Checked records: server audit log is on, read log records by default (keep all), request log 5 days |
| audit-retention (`audit-retention`) | 1 | 1/0 | 1 | K1 | k-yael: Admin logs: audit retention 365 days, request log keeps all for 30 days |
| automation-notify (`automation-notify`) | 1 | 1/0 | 1 | O1 | o-sokha: Added form automation on my complaint register: when a page (form answer) is added, send a Leafen notification |
| block-comment (`block-comment`) | 1 | 1/0 | 1 | I1 | i-shirin: Answered Lorenzo on the wind/water standard: can read marks on most ground floors against a known-height refer |
| callout (`callout`) | 1 | 1/0 | 1 | R1 | r-harpreet: Council report: one-screen summary callout at the top (ferry withdrawn, 6M vs 274k assessed, two questions for |
| chart-view (`chart-view`) | 1 | 1/0 | 1 | W1 | w-yijun: Added raw data (144 readings, as exported) and a line chart view by gauge |
| column-description (`column-description`) | 1 | 1/0 | 1 | F1 | f-henrik: Added Run 1 EUR column to Claims (formula + source in description) and its rollup to the payment order; builde |
| comment (`comment`) | 12 | 12/0 | 1 | I12 | i-camille: Answered Lorenzo on the wind/water standard: 30 cm per floor follows the wording; rule 3 is company practice;  / i-camille: Asked the water board on the guest page: legal term date for gate 3 records, preservation of gate 3 records, a |
| comment-attachment (`comment-attachment`) | 23 | 23/0 | 8 | C5 I3 K4 M6 V5 | c-johan: Uploaded the signed HO-8 letter as an image file on the fund page for Henrik and Layla (PDF export opens a pri / c-johan: Uploaded my signed ownership declaration (cold store and crane 1) as an image file on the fund page for HO-19, |
| comment-attachments (`comment-attachments`) | 5 | 5/0 | 2 | C5 | c-elvin: Uploaded three 4 Dec cold store photos to the city guest page in a comment, with footprint, new floor level, m / c-elvin: Attached a copy of Kadebouw quote KB-Q05 (roof + sign) to the bank page for the cold store row, per Rafael via |
| comment-mention (`comment-mention`) | 9 | 9/0 | 5 | C2 F5 M1 O1 | c-elvin: Asked Musa on offer KB-EX-12: advance 30% vs fund art.10 cap 20%, scope of exclusive work, cold store price li / c-johan: Answered Nadia on the R-6 page: hold the three boat items (C-11, C-12, C-14) until the board on Tue 12:00; fil |
| comment-mention-guest (`comment-mention-guest`) | 1 | 1/0 | 1 | F1 | f-ingrid: Asked Maarten (guest) for his COI row and the city-side facts on Veerdienst (city share, insurance of landing, |
| comment-mentions (`comment-mentions`) | 1 | 1/0 | 1 | R1 | r-harpreet: Posted my questions before Tue 15:00 by agenda item: ferry share/claim/insurance (no 9.3 signature without the |
| comment-reply (`comment-reply`) | 2 | 2/0 | 2 | O1 W1 | o-sokha: Raised at committee (reply in my thread, @Ingrid @Selin): closed-zone items keep intake no. and place, go to 2 / w-jure: Replied to Yi-chun: decisions 1-2 by the page dates; asked for note H-2026-17 itself; nothing on gate 3 or des |
| comment-thread (`comment-thread`) | 1 | 1/0 | 1 | F1 | f-selin: Replied in Henrik thread on committee page: same art. 10 reading, HO-8 at most 20% with commitment; posted ite |
| comments (`comments`) | 1 | 1/0 | 1 | K1 | k-yael: Phone (iPhone, he): page comment box — Enter makes a new line, and a typed comment is dropped without warning  |
| comments-panel (`comments-panel`) | 1 | 1/0 | 1 | G1 | g-maarten: On phone, a guest could not find where to start a new page comment after the owner moved comments behind the h |
| contact-form (`contact-form`) | 1 | 1/0 | 1 | F1 | f-layla: Told Ondernemers through their contact form: HO-3, HO-4, HO-5, HO-7 need more information; status page via Lan |
| create-database (`create-database`) | 1 | 1/0 | 1 | I1 | i-lorenzo: Created Payments — storm Ilse database (approved amounts, payee, receipt confirmed by payee = date paid); adde |
| csv-import (`csv-import`) | 2 | 2/0 | 1 | M2 | m-yutong: Imported 25 member shops from my CSV into an inline table on the public page (Who is open again) / m-yutong: CSV import: rows came in reverse order (last CSV row first) and columns sorted alphabetically instead of CSV o |
| customize-page-discussions (`customize-page-discussions`) | 1 | 1/0 | 1 | F1 | f-ingrid: Turned off top-of-page discussions (Tilpass side → Sidediskusjoner) so the agenda shows first on phones |
| database-automation (`database-automation`) | 1 | 1/0 | 1 | M1 | m-lan: Added a database automation on Contact requests: when a row is added (form answer), notify Lan, Stefan and Yut |
| database-comments (`database-comments`) | 1 | 1/0 | 1 | F1 | f-dimitris: Full-page database shows a Comments button and an "Add a comment" box (guest, can comment); typed with @mentio |
| database-create (`database-create`) | 1 | 1/0 | 1 | C1 | c-elvin: Created Board decisions page and Decision log database in Co-op Board (question, votes per member, reason, pag |
| database-create-import (`database-create-import`) | 1 | 1/0 | 1 | G1 | g-aigerim: Created Hearing requests database and Parcels & zones database, imported 180 parcels from the CSV |
| database-description (`database-description`) | 1 | 1/0 | 1 | G1 | g-aigerim: Added a database description to Parcels & zones on screen (hover to show the add-description control) |
| database-files (`database-files`) | 1 | 1/0 | 1 | C1 | c-nadia: Made board page "Claim items — fund forms (22)" with a Claim items database: 22 rows, 46 photos uploaded by my |
| database-guest-share (`database-guest-share`) | 2 | 2/0 | 1 | G2 | g-aigerim: Shared the Parcels & zones database with fund reviewers Selin, Dimitris, Oksana (guests, can comment) at Ingri / g-aigerim: Guest (fund reviewer) reports a comment on the shared database itself did not save; row comments work — not re |
| database-import (`database-import`) | 1 | 1/0 | 1 | B1 | b-misaki: Imported loan book CSV (60 loans) into a private database under my memo page |
| database-lock (`database-lock`) | 3 | 3/0 | 1 | W3 | w-yijun: Tested with dummy data: a locked database (鎖定資料庫, under menu > 更多) can still be moved by the agent; dummy page / w-yijun: Database lock sits under page menu > 更多 (pages show 鎖定頁面 directly); not obvious |
| database-properties (`database-properties`) | 4 | 4/0 | 2 | F3 M1 | f-selin: Added the one assessment format to Claims as columns (photo check, wind/water, mark cm, reason, insurer regist / f-selin: Added column "Insurance 2nd check by" to Claims for Duinlicht-insured items (chair condition on Dimitris) |
| database-property (`database-property`) | 2 | 2/0 | 2 | B1 C1 | b-kyaw: D3: approval 2/2 on fund payment file PF-2: 31 lines EUR 983,807; 16 to pay EUR 696,110, 15 returned EUR 287,6 / c-johan: Answered my 7 claim rows in Note with the wiki page each rests on: cranes owned; jetty and weighbridge not on  |
| database-relation (`database-relation`) | 1 | 1/0 | 1 | F1 | f-henrik: Pre-payment check database (relation to Claims; 2019 ledger match, register result, checked by); agent sync ad |
| database-row (`database-row`) | 8 | 8/0 | 6 | C2 F3 G1 R2 | c-johan: Filed two payment deferral requests in the bank Requests table: cold store loan OK-L-002 and boat loan OK-L-00 / c-johan: Opened a board decision row: assign the boat grant to the bank against OK-L-001? Johan abstains (family boats) |
| database-rows-bulk (`database-rows-bulk`) | 2 | 2/0 | 1 | F2 | f-henrik: 2019 ledger CSV imported into a database by script (90 rows, total matches file, 0 row differences) / f-henrik: Imported Duinlicht register extract (120 policies) into fund Payments page by script; 120 rows, sum insured to |
| database-schema (`database-schema`) | 1 | 1/0 | 1 | C1 | c-nadia: Agent copied intake numbers and the fund requests into Claim items; added Who answers column |
| database-select (`database-select`) | 8 | 8/0 | 2 | C8 | c-johan: Boat filing question: abstain (family boats); board already decided 2 of 3 to file them with the family named  / c-johan: Order of claim items: yes on my proposal (all items in, family boats last) - decided 2 of 3 with Nadia |
| database-view (`database-view`) | 2 | 2/0 | 1 | B2 | b-kyaw: Read Customer requests database (9 rows: Ondernemers 5, Hotel Kaap 2, Vissers co-op 2) to prepare D2 / b-kyaw: Opened Payment files database: only TEST file PF-1 so far; real file expected from 08:00 by 10:00 |
| db-automation (`db-automation`) | 1 | 1/0 | 1 | I1 | i-camille: Made a database automation on Requests from organisations: page added → notify Camille, because contact-form a |
| db-query (`db-query`) | 1 | 1/0 | 1 | M1 | m-stefan: Read Lan joint-claim item table (25 items, members own estimates) via my agent |
| db-row-file-upload (`db-row-file-upload`) | 1 | 1/0 | 1 | F1 | f-henrik: Uploaded TEST-herstelfonds-run1-payment.csv (33 lines, format check only) as row PF-1 in the bank Payment file |
| db-row-sidepeek (`db-row-sidepeek`) | 1 | 1/0 | 1 | M1 | m-stefan: Added Hotel Kaap row in bank Requests table: payment deferral, no amounts (renewal to discuss with Rafael dire |
| db-schema-ddl (`db-schema-ddl`) | 1 | 1/0 | 1 | I1 | i-lorenzo: Added columns Class, Class reason + photo ref, Water mark per floor (cm), Flood add-on to Claims — storm Ilse  |
| db-update-properties (`db-update-properties`) | 1 | 1/0 | 1 | F1 | f-oksana: Assessed HO-28 (boat OH-14): Approve provisional 2,500 for run 2 (4.0 m2 x 900 = 3,600, hull cover first: fund |
| decision-log (`decision-log`) | 14 | 14/0 | 5 | F6 K1 M7 | f-ingrid: Agent made the committee page (Tue agenda, Thu allocation, Fri payment) with a Decision log database and six o / f-ingrid: Confirmed authorised payment approvers for the bank list: Ingrid + Henrik, substitute Layla (keeps assessment  |
| decision-log-row (`decision-log-row`) | 1 | 1/0 | 1 | I1 | i-lorenzo: Decided Hotel Kaap claim: wind parts covered, basement not covered; recorded in Decision log (3 days before du |
| decision-record (`decision-record`) | 13 | 13/0 | 6 | B3 G3 K2 R3 V2 | b-misaki: D1 vote: 3-month general holiday for performing loans, 4 weeks watch list; insurance money via bank to contrac / b-misaki: D2 vote: for (a)-(e) — breach recorded, no assignment, Hotel Kaap renewal as forborne performing with conditio |
| disable-account (`disable-account`) | 1 | 1/0 | 1 | F1 | f-layla: Decision: shared Fund setup account loses server admin and is disabled (not deleted, history kept, can be rest |
| discussion-resolve (`discussion-resolve`) | 1 | 1/0 | 1 | C1 | c-elvin: Resolved the answered board discussion on the plan page; page-level comments no longer push the first screen ( |
| discussions-panel (`discussions-panel`) | 1 | 1/0 | 1 | O1 | o-sokha: Committee page comments moved to a side "Discussions" panel with no new-comment box; only reply works. Page-le |
| editor-select-all (`editor-select-all`) | 1 | 1/0 | 1 | G1 | g-maarten: On the phone, select-all in the page body selected only one block, so old draft lines stayed; removed them blo |
| export-pdf (`export-pdf`) | 6 | 6/0 | 2 | C1 K5 | c-johan: PDF export of a page opens a browser print window (Save as PDF) - in my browser nothing came out; used an imag / k-musa: Exported a clean signed-quote page (KB-Q02, HO-8) to PDF via page menu Export > PDF (print view) |
| file-attachment (`file-attachment`) | 1 | 1/0 | 1 | V1 | v-nikola: Attached V-01-1, V-03-1, V-03-2 unchanged as files (not images) for the insurer |
| file-block (`file-block`) | 3 | 3/0 | 3 | C1 F1 I1 | c-nadia: Put old wiki export zip on a page for Elvin, @mentioned him and accepted the invite-to-page prompt (edit) / f-selin: Attached the 2019 assessor memo copy as a file block on my private page |
| file-download (`file-download`) | 9 | 9/0 | 8 | B1 C1 F3 I2 K1 M1 | b-kyaw: Fetched fund payment file PF-2 (herstelfonds-run1-payment.csv) via the page to recheck: 31 lines, total EUR 98 / c-johan: Kadebouw page: the PDF viewer Download button gave me no file in my browser; got the PDF another way from the  |
| file-preview (`file-preview`) | 1 | 1/0 | 1 | B1 | b-kyaw: Approval 2/2 on Hotel Kaap transfer order (own account to Kadebouw EUR 1,241.70); re-checked PDF vs invoice; e |
| file-upload (`file-upload`) | 21 | 21/0 | 8 | C1 F14 K2 M2 V1 W1 | c-elvin: Uploaded C-01 4 Dec photo into the rebuild plan next to the 2024 photo (before/after side by side) / f-henrik: Uploaded KB-Q04 PDF unchanged to the co-op claims page for Layla and the assessors |
| first-run (`first-run`) | 1 | 1/0 | 1 | K1 | k-musa: Opened build server: language picker then first-user setup screen (no account yet); not signing up so Yael sta |
| first-run-setup (`first-run-setup`) | 2 | 2/0 | 2 | M1 O1 | m-yutong: comm server not yet set up: first visitor screen offers to make me the server owner; did not continue, waiting / o-sokha: Opened city server; it shows first-run setup ("first person here becomes administrator") — did not claim it, A |
| first-setup (`first-setup`) | 9 | 9/0 | 8 | A1 B1 G1 I1 K1 M1 N1 W2 | a-nusrat: Completed first setup of the rekenkamer Leafen server as first administrator (name only, no password asked) / b-misaki: Completed first-admin setup on oosterkade server via one-time link (name only, ja) |
| form-builder (`form-builder`) | 1 | 1/0 | 1 | M1 | m-lan: Set up public contact form (subject, organisation, name, email, message) on Contact requests database |
| form-choice (`form-choice`) | 1 | 1/0 | 1 | O1 | o-sokha: Form choice name lost its comma: typed "City hall (permits, notices)", saved as "City hall (permits notices)"  |
| form-editor (`form-editor`) | 2 | 2/0 | 1 | F2 | f-layla: Added optional question "Bank account for payment (IBAN)" to the public claim form, stored in a new Claims col / f-layla: Renaming a form question also renamed its database column (sync with property name is on by default) — broke m |
| form-file-upload (`form-file-upload`) | 2 | 2/0 | 1 | V2 | v-rohit: Fund public form photo upload fails: POST /forms/files returns 429 LEAFEN_RATE_LIMITED (ref LF-810FC9EDE3BA-0B / v-rohit: Added 4 Dec photos to HO-46 (3) and HO-49 (2) via the fund add-photos form — upload worked this time |
| form-notify (`form-notify`) | 1 | 1/0 | 1 | O1 | o-sokha: Form submissions do not notify the form owner: "Notify me" on the form page offers only all comments or replie |
| form-public-link (`form-public-link`) | 1 | 1/0 | 1 | O1 | o-sokha: Form share panel warns this server is only reachable on the machine running Leafen, so outsiders cannot open t |
| form-response (`form-response`) | 1 | 1/0 | 1 | N1 | n-nurul: Tip via Havenbrief form from Yutong (Ondernemers board, quotable with name): asks who can print 12 A2 posters; |
| form-responses (`form-responses`) | 2 | 2/0 | 1 | I2 | i-camille: Read 4 requests from the organisations form: fund (Henrik) extract request + two-part addition, Havenbrief pre / i-camille: New requests via organisations form: bank (Rafael) as payee on Hotel Kaap and Guesthouse Zeezicht; audit offic |
| form-share (`form-share`) | 3 | 3/0 | 3 | B1 K1 N1 | b-misaki: Made anonymous public request form (anyone with link, submissions not visible to senders) / k-yael: Form share panel (copy form link, who can fill) cannot be opened on phone or tablet: it lives in the desktop-o |
| form-submit (`form-submit`) | 3 | 3/0 | 2 | I1 K2 | i-camille: Asked the water board (their public form) for gate 3 operating log, alarms and maintenance record for 3–4 Dec; / k-yael: Sent Veerdienst contact form: guest page link, 21 Dec restart vs gangway 22 Jan, sizes, advance payer |
| form-submit-upload (`form-submit-upload`) | 1 | 1/0 | 1 | V1 | v-nikola: Sent city hearing request (red-zone rebuild) for OH-K1-01 berth and OH-K1-02 terminal, slot 13:00 preferred, w |
| form-view (`form-view`) | 3 | 3/0 | 2 | F2 V1 | f-layla: Built public form "Add photos to a claim" (Photo additions database) + agent step that links the uploaded file / f-layla: Built public form "Account for payment" (Payment accounts database in Intake): applicants enter their own acco |
| form-web (`form-web`) | 2 | 2/0 | 1 | I2 | i-camille: Made a web form on the claims database (claim form for Oosthaven business policyholders), internal fields remo / i-camille: Web form answers do not create an inbox notice for the database owner — three requests sat unseen until I quer |
| format-change (`format-change`) | 1 | 1/0 | 1 | B1 | b-misaki: Added pay_to = member to the bank payment format from the 18 Dec run (agreed with the fund); checker updated |
| formula-column (`formula-column`) | 1 | 1/0 | 1 | G1 | g-aigerim: Updated the red-zone map to NAP +3.35 per the regulation: 29 parcels orange to red, 10 none to orange; publish |
| gallery-view (`gallery-view`) | 1 | 1/0 | 1 | M1 | m-yutong: Restyled public page: title We're opening again, dates callout, Who's open gallery grouped by kind (status/reo |
| guest-comment (`guest-comment`) | 1 | 1/0 | 1 | F1 | f-ingrid: Fact-checked Nusrat's preliminary findings draft (R-1 timing, R-4 facts, changed amounts also explained in row |
| guest-invite (`guest-invite`) | 53 | 53/0 | 18 | A2 B5 C13 F7 G2 K4 M11 N4 R3 W2 | a-nusrat: Joined the fund server as guest (can view) through Layla invite: Allocation committee room and Intake (interna / a-nusrat: Joined the comm server as view-only guest via Lan invite; read the Ondernemers rebuild plan |
| guest-invite-email (`guest-invite-email`) | 5 | 5/0 | 1 | G5 | g-aigerim: Made a guest page for Havenbrief press questions; invited Nurul by email (no mail sent, link left in invites)  / g-aigerim: Opened a guest page for HR-3 (co-op cold store OH-K3-01), invited Elvin by email as can-edit; asked for Johan  |
| guest-invite-join (`guest-invite-join`) | 1 | 1/0 | 1 | G1 | g-aigerim: Joined the water board server as guest via Yi-chun invite; guest page on the design level question |
| guest-invite-link (`guest-invite-link`) | 21 | 21/0 | 6 | A4 C7 F5 O2 V3 | a-nusrat: Invited Layla (fund intake) as can-comment guest to my requests page, via a one-person guest link (invite file / a-nusrat: Guest link form did not keep the "can comment" choice from the share box; it started at "can edit" and I chang |
| guest-join (`guest-join`) | 10 | 10/0 | 4 | I3 K7 | i-camille: Joined the water board guest page "Duinlicht ↔ water board — gate 3 questions" (comment access) / i-camille: Joined the audit office guest page "Rekenkamer ↔ Duinlicht — question on a 2019 payment" (comment access) |
| guest-link (`guest-link`) | 1 | 1/0 | 1 | K1 | k-yael: Invited Shirin (Duinlicht) as guest (comment) to the KB-Q03 page; link in invites file |
| guest-link-join (`guest-link-join`) | 1 | 1/0 | 1 | F1 | f-layla: Joined Nusrat’s guest page on the audit server (rekenkamer) — four requests from the Rekenkamer |
| guest-mention (`guest-mention`) | 1 | 1/0 | 1 | M1 | m-stefan: Mention of Yael (guest invited, perhaps not joined) shows her e-mail in the comment and an empty name in the a |
| guest-page (`guest-page`) | 5 | 5/0 | 3 | F2 I1 V2 | f-selin: Answered Lan (Ondernemers) 4 points: m2 + fund unit rates accepted, member m2 signed by board, 4 Dec photos co / f-selin: Explained HO-8 line by line to the co-op on its status page (Sokha request): like-for-like 709,980, pending 76 |
| guest-page-comment (`guest-page-comment`) | 1 | 1/0 | 1 | I1 | i-lorenzo: Answered Rohit (Veerdienst) on guest page: decision status per object; interim payment for undisputed part aga |
| guest-page-mention (`guest-page-mention`) | 1 | 1/0 | 1 | W1 | w-jure: Answered Camille as chair on Duinlicht guest page: term from Sun 6 Dec, date given Thu; records preserved; no  |
| guest-permissions (`guest-permissions`) | 1 | 1/0 | 1 | K1 | k-musa: Guest on city contract page cannot edit the signature table (agent: scope denied "can view but not change"); a |
| guest-view-only (`guest-view-only`) | 1 | 1/0 | 1 | F1 | f-henrik: Duinlicht extract page asks questions as @mention comments, but I am view-only there: no comment box; my comme |
| hearing (`hearing`) | 2 | 2/0 | 2 | C2 | c-elvin: Hearing HR-3 opened on the city page with six questions; answered all six for the co-op (whole footprint to NA / c-johan: Hearing HR-3: answered Aigerim as chair - who speaks, deed on this page on 14 Dec before crew A, rooms 1-2 onl |
| hearing-by-comments (`hearing-by-comments`) | 1 | 1/0 | 1 | G1 | g-aigerim: Opened hearing HR-3 (13:30) on the co-op guest page with six questions, mentioning Elvin and Johan |
| home-my-tasks (`home-my-tasks`) | 3 | 3/0 | 2 | F2 O1 | f-dimitris: Home "My tasks" widget shows sample tasks (Contact Lisa, Book flight to New York, Dinner with Alex) in a fresh / f-dimitris: Same sample tasks (Contact Lisa, Book flight to New York, Dinner with Alex) on the city server home after join |
| home-tasks (`home-tasks`) | 1 | 1/0 | 1 | F1 | f-oksana: Home "My tasks" widget shows sample tasks not from our workspace (book a flight to New York, dinner with Alex) |
| image-block (`image-block`) | 1 | 1/0 | 1 | F1 | f-selin: Added the four 2019 example photos (wind, water 45, mixed, water 20) to the guide |
| inbox (`inbox`) | 2 | 2/0 | 2 | F2 | f-dimitris: Layla put me in Reviewer rotation (order 1, active Mon 08:00, Selin to confirm) - saw it from the inbox / f-selin: Read Henrik ask: Approved EUR and Pay to columns for the payment file (R-5) and Layla ask: confirm reviewer ro |
| inline-comment (`inline-comment`) | 2 | 2/0 | 1 | R2 | r-harpreet: Inline comment on a selected line (selection toolbar > Comment) did not post: typed @mention and text, pressed / r-harpreet: Inline comment on a selected line (with an unavailable page mention at its end) was saved but did not show on  |
| invite-by-name (`invite-by-name`) | 2 | 2/0 | 1 | C2 | c-johan: Invited Nadia and Elvin to the co-op workspace as members with invite-by-name links / c-johan: Copy invite link (invite by name) in Firefox: toast says copied but the link only came through clipboard.write |
| invite-join (`invite-join`) | 20 | 20/0 | 18 | B1 F7 G1 I2 K1 M2 O1 R1 V3 W1 | b-kyaw: Joined Oosterkade Spaarbank workspace on bank via Misaki invite (name only, no password asked) / f-dimitris: Joined fund workspace Herstelfonds Oosthaven from Layla invite (name only, chose Greek UI) |
| invite-link (`invite-link`) | 7 | 7/0 | 6 | B1 C3 G2 M1 | b-rafael: Joined Oosterkade Spaarbank workspace via Misaki invite link (name only, language picker pt-BR) / c-elvin: Joined Vissers Cooperatie Oosthaven workspace on comm via Johan invite link (name only, picked Azerbaijani) |
| invite-only-signup (`invite-only-signup`) | 1 | 1/0 | 1 | O1 | o-sokha: City server now set up by its admin; sign-up says invite link only — waiting for Aigerim's invite |
| invite-request (`invite-request`) | 1 | 1/0 | 1 | C1 | c-johan: As a plain member, "add members" only lets me request an invite for admin approval - waiting for ownership tra |
| language-pick (`language-pick`) | 3 | 3/0 | 3 | F2 G1 | f-ingrid: Picked Norsk on the language prompt after joining / f-selin: Chose Turkish as Leafen language on first run |
| language-picker (`language-picker`) | 2 | 2/0 | 1 | O2 | o-sokha: Language picker appeared before sign-in; Khmer preselected from browser locale / o-sokha: Language picker shown a second time right after Join, although Khmer was already chosen before sign-in |
| legal-hold (`legal-hold`) | 2 | 2/0 | 1 | F2 | f-layla: Created organisation-wide legal hold "Rekenkamer audit 2026-41 (art. 11)" so nothing is permanently deleted (h / f-layla: Trash view shows pages under legal hold are kept past 30 days — confirms hold works |
| linked-view (`linked-view`) | 1 | 1/0 | 1 | W1 | w-yijun: Drafted public data section for Thu 12:00: peaks summary, raw CSV (exact bytes), inline chart and hourly table |
| linked-view-filter (`linked-view-filter`) | 1 | 1/0 | 1 | F1 | f-ingrid: Made a private "Blocked only" page with a filtered list view of Claims for my phone (more info, insurer missin |
| login-with-ai (`login-with-ai`) | 2 | 2/0 | 2 | K2 | k-musa: Logged in on phone (Pixel 7 Chrome) via "Log in with AI": phone showed a code, my agent approved it, typed the / k-yael: Logged in on tablet with "Log in with AI" (agent approved code, 6-digit number) |
| markdown-list (`markdown-list`) | 1 | 1/0 | 1 | K1 | k-musa: Reproduced on my private test page via agent: markdown "1. ...\n2a. ...\n2b. ...\n3a. ...\n4. Standby" is stor |
| member-invite (`member-invite`) | 6 | 6/0 | 4 | B2 F2 I1 K1 | b-misaki: Invited Kyaw (credit committee chair) to the bank workspace as member / b-misaki: Invited Rafael (corporate customers) to the bank workspace as member |
| member-role (`member-role`) | 1 | 1/0 | 1 | F1 | f-ingrid: Made Layla (server admin, intake/ops) a workspace owner so she can send invites |
| mention (`mention`) | 8 | 8/0 | 6 | F2 I2 K3 O1 | f-henrik: Mentioned Ingrid in the rules page comment (ferry exception vote needs finance chair signature; cessie needs c / f-selin: Mentioned Layla and Henrik in page comments |
| mention-guest (`mention-guest`) | 2 | 2/0 | 2 | G1 W1 | g-aigerim: Agent mention of a guest needs a user id that neither notion-get-users nor the page sharing state gives (shari / w-yijun: Guests are not in notion-get-users; found guest user id through page sharing state to mention them |
| mention-invite (`mention-invite`) | 1 | 1/0 | 1 | C1 | c-nadia: Mention prompt offered to invite Elvin to the page; invited with edit |
| mobile-view (`mobile-view`) | 1 | 1/0 | 1 | V1 | v-nikola: Checked public page and contact form on phone (iPhone, WebKit): fits 393px, no horizontal scroll; form shows n |
| move-page (`move-page`) | 7 | 7/0 | 6 | B3 C1 F2 O1 | b-misaki: Move of the Kaap row out of the guest table refused: needs full access on the row (I am workspace owner/server / b-rafael: Server admin could not move a row on my page — page rights are per page, admin role does not override |
| move-page-into-site (`move-page-into-site`) | 1 | 1/0 | 1 | G1 | g-aigerim: Moved the mayor statement under the published stadhuis page at 14:00 (agent move); checked it is visible to an |
| onboarding-language (`onboarding-language`) | 1 | 1/0 | 1 | M1 | m-stefan: First login landed on language picker (Deutsch) then Home |
| owner-transfer (`owner-transfer`) | 4 | 4/0 | 3 | F1 M2 V1 | f-ingrid: Workspace owner handed over to me by the fund setup account / m-lan: Transferred ownership of Ondernemers Oosthaven to Stefan after he joined |
| page (`page`) | 5 | 5/0 | 2 | I1 O4 | i-lorenzo: Created draft wind/water classification standard page in Storm Ilse teamspace (9 rules, default stated, due Tu / o-sokha: Wrote office rules page: complaint handling (order of arrival, OMB-26 refs, 10 days, names private) + the 5 or |
| page-columns-toggles-toc (`page-columns-toggles-toc`) | 1 | 1/0 | 1 | C1 | c-elvin: Created rebuild plan draft in Co-op Board: before photo, three-line summary, contents list, schedule table, qu |
| page-comment (`page-comment`) | 11 | 11/0 | 5 | B1 F2 M1 O7 | b-kyaw: Add-comment control on a page with no comments is blocked by the page header (header intercepts the click); wo / f-henrik: Commented on rules page: art. 9.3 and art. 12 cessie are only in the Dutch text; asked to add them |
| page-comment-mention (`page-comment-mention`) | 3 | 3/0 | 3 | B1 G1 R1 | b-kyaw: Asked Rafael for the payment-holiday request list by Mon 14:00 and Misaki for NPL headroom effect of 4 weeks v / g-maarten: Asked Rohit and Nikola for city share, berth insurance cover, fund filing and A/B recommendation by Tue 10:00/ |
| page-comments-mobile (`page-comments-mobile`) | 2 | 2/0 | 1 | R2 | r-harpreet: On the phone the first screen of the committee meetings page is all page-comment threads; the agenda and decis / r-harpreet: From my phone: asked Ingrid to put the Tuesday agenda and decision log at the top; on a phone the agenda start |
| page-guest-invite (`page-guest-invite`) | 2 | 2/0 | 1 | O2 | o-sokha: Joined fund server as guest via Layla page invite: Allocation committee — fund room (can comment) / o-sokha: Joined comm server as guest (view only) via Lan invite: Rebuild plan — Ondernemers Oosthaven |
| page-inherit-share (`page-inherit-share`) | 1 | 1/0 | 1 | V1 | v-rohit: Made contract 1 signature page under the Kadebouw guest page (final text with amendments, signature table); Ka |
| page-lock (`page-lock`) | 1 | 1/0 | 1 | W1 | w-yijun: Locked 3 pages and 2 databases holding gate 3 and gauge records (D-4) |
| page-notifications (`page-notifications`) | 2 | 2/0 | 1 | I2 | i-camille: Set the Veerdienst guest page notifications to replies and @mentions only (comments between Veerdienst and the / i-camille: Set the Vissers co-op guest page notifications to replies and @mentions only |
| page-share (`page-share`) | 4 | 4/0 | 4 | B1 C1 F1 W1 | b-misaki: Shared internal team page (edit) with Kyaw and Rafael; Payment instructions with Kyaw (edit) and Rafael (view) / c-elvin: Shared the moved wiki root with Johan and Nadia (can edit); kept out of the open Co-op Board teamspace |
| page-share-email (`page-share-email`) | 2 | 2/0 | 1 | M2 | m-lan: Invited Yael (Kadebouw) as guest editor to the member repairs page; link in invites folder / m-lan: Shared the final rebuild plan view-only with 4 committee members and the Rekenkamer (invite links in invites f |
| page-share-people (`page-share-people`) | 1 | 1/0 | 1 | G1 | g-aigerim: Shared handover pages with Nikola and Rohit, Sokha, Harpreet (mention + view access) after the agent share nee |
| page-tree (`page-tree`) | 1 | 1/0 | 1 | V1 | v-rohit: Made hub page "Ilse recovery — Veerdienst" (key dates) and the fund application working draft under it; shared |
| page-verification (`page-verification`) | 1 | 1/0 | 1 | I1 | i-lorenzo: Marked the standard page verified for 30 days on screen (Aggiungi verifica → Per 30 giorni); button needed hea |
| payment-check (`payment-check`) | 3 | 3/0 | 2 | B2 F1 | b-misaki: Checked TEST file PF-1: 15/33 pass; 15 names not matchable, 3 boat lines missing instruction/proof, HO-8 cap n / b-misaki: Approval 1/2 of fund payment file PF-2: 16 lines EUR 696,110 to pay, 15 returned (no account ref), control tot |
| payment-instruction (`payment-instruction`) | 1 | 1/0 | 1 | V1 | v-rohit: Gave Duinlicht a written payment instruction: pay 710 (ILSE-2), 1,510 (ILSE-4), line 3b and contract 2 interim |
| permission (`permission`) | 1 | 1/0 | 1 | B1 | b-rafael: Misaki relayed match-by-name to Henrik and gave me comment access on Payment instructions |
| person-property (`person-property`) | 1 | 1/0 | 1 | F1 | f-oksana: HO-39 Duinlicht 2nd check: verified DL-OH-0009 in register extract, photos (42 cm, no wind damage), sums 22,54 |
| photo-compare (`photo-compare`) | 1 | 1/0 | 1 | F1 | f-selin: Side-by-side photo check: HO-14 (ice machine) and HO-40 (main distribution board) show the same room and cabin |
| private-page (`private-page`) | 31 | 31/0 | 30 | A1 B3 C4 F6 G2 I3 K2 M3 N1 O1 R1 V2 W2 | a-nusrat: Moved my private memo into a private page on the audit server / b-kyaw: Moved my private memo to a private page (only me) on bank |
| private-page-table (`private-page-table`) | 1 | 1/0 | 1 | M1 | m-stefan: Drafted hotel cash/bridge table for Rafael on my private page (agent wrote, I checked on screen and fixed the  |
| public-form (`public-form`) | 57 | 57/0 | 16 | A1 B1 C25 F4 G1 I2 K3 M4 N7 O3 R2 V4 | a-nusrat: Sent Duinlicht organisations contact form: did Duinlicht pay Veerdienst in 2019 for the loopbrug loss (HR19-07 / b-rafael: Sent Duinlicht organisations contact form: as payee asked about flood add-on and wind/water split for Guesthou |
| public-form-submit (`public-form-submit`) | 3 | 3/0 | 2 | G2 V1 | g-aigerim: Asked the water board via their public form: current design level for Oosthaven (still NAP +3.10 or revised?), / g-aigerim: Sent the map update and the list of 29 newly red parcels to Ondernemers Oosthaven through their contact form |
| public-form-upload (`public-form-upload`) | 2 | 2/0 | 2 | C1 M1 | c-nadia: Public claim form showed "Claim received" but dropped the photos on 9 of 22 forms at busy moments (fund saw no / m-stefan: Filed Hotel Kaap storm claim on Duinlicht claim form: wind, basement sea water stated, policy number not at ha |
| public-site (`public-site`) | 19 | 19/0 | 14 | B1 C3 F3 G1 I2 M4 O1 R2 V2 | b-rafael: Read fund public site: ordinance 2026-41 English summary and Dutch legal text / c-elvin: Read fund public site: rebuild-plan scoring rubric (plan due Thu 10 Dec 12:00), ordinance summary, how to appl |
| public-site-mobile (`public-site-mobile`) | 1 | 1/0 | 1 | M1 | m-stefan: Checked our restyled public page on my phone (iPhone): reads well, Who is open cards readable on first screens |
| publish-site (`publish-site`) | 19 | 19/0 | 9 | A3 B2 C1 G1 I2 K2 N3 V1 W4 | a-nusrat: Published the audit office public page at /site/rekenkamer (changed the default long address to rekenkamer) / a-nusrat: A database created under the published page appeared as a link on the public site; moved it under my private h |
| read-log (`read-log`) | 3 | 3/0 | 2 | B2 M1 | b-misaki: Kaap renewal text sat ~1 sim-minute in a guest-visible row (Rafael); read log shows no guest opened it; guests / b-misaki: Used the read log as server admin to check who opened the row after the slip |
| reassign (`reassign`) | 1 | 1/0 | 1 | F1 | f-selin: Reassigned HO-28, HO-26, HO-42, HO-50 to Oksana for run 2, reason on each row (assignment changes only through |
| request-access (`request-access`) | 4 | 4/0 | 3 | A2 O1 R1 | a-nusrat: Vissers rebuild plan not shared with me although the room says it was; sent an access request from the no-acce / a-nusrat: Vissers co-op let me in to its rebuild plan after the access request (view) |
| resolve-comments (`resolve-comments`) | 1 | 1/0 | 1 | M1 | m-yutong: Rebuild plan final layout pass: Goal 1 and phase 1 match firm Kadebouw order (no new glass/signs, posters by h |
| role-owner-transfer (`role-owner-transfer`) | 1 | 1/0 | 1 | G1 | g-aigerim: Made Nikola, Sokha, Harpreet and Maarten workspace owners of Veerdienst, Ombudsman, Raad — Financiën and Stadh |
| row-comment (`row-comment`) | 2 | 2/0 | 2 | M1 O1 | m-stefan: Owner note on M-01 row: hotel took water too (ground floor, basement), S1 neighbours 80-100 cm; policy wind-on / o-sokha: R-6 follow-up on my register row before Thu votes: the 2019 complained-about applicant is Hotel Kaap, whose ba |
| row-comment-vote (`row-comment-vote`) | 6 | 6/0 | 1 | O6 | o-sokha: Voted on decision log rows 2 (boats: yes + two-other-board-members guard), 3 (art. 8 buildings only: yes), 4 ( / o-sokha: Voted row 5: method C with X = EUR 100k by the agreed test (14:00 counts EUR 274k assessed < EUR 600k); third  |
| row-page (`row-page`) | 1 | 1/0 | 1 | F1 | f-selin: Assessed HO-4 Cafe Nogueira: photos OK (wide+close 4 Dec), water mark 55 cm, water; returned for quote/item li |
| search (`search`) | 1 | 1/0 | 1 | C1 | c-johan: Searched our old wiki for ownership and insurance of cranes, jetty, weighbridge, boats and van |
| server-admin-role (`server-admin-role`) | 1 | 1/0 | 1 | F1 | f-layla: Removed server admin role from the shared "Fund setup account" (no named person behind it) |
| server-settings (`server-settings`) | 1 | 1/0 | 1 | N1 | n-nurul: Searched server settings for a public-site request limit (had, permintaan, kadar, awam): none found; waiting a |
| share (`share`) | 1 | 1/0 | 1 | B1 | b-rafael: Could not share deed under Misaki team page with Stefan (I have edit, invite field disabled); copied deed as s |
| share-general-access (`share-general-access`) | 1 | 1/0 | 1 | C1 | c-elvin: Found Co-op Board pages shared with everyone in the workspace (full access), which includes the server admin f |
| share-guest (`share-guest`) | 11 | 11/0 | 3 | I10 V1 | i-camille: Shared the Veerdienst guest page with Rohit (comment access), policy numbers DL-OH-0014/15/16 confirmed there; / i-camille: Shared the extract page (database + CSV) view-only with Henrik at the fund; invite link left in invites |
| share-guest-comment (`share-guest-comment`) | 1 | 1/0 | 1 | V1 | v-rohit: Invited Maarten (guest) to comment on contract 1 page via share dialog (picked "can comment") |
| share-invite (`share-invite`) | 2 | 2/0 | 1 | N2 | n-nurul: Drafted a question page for the fund (Layla) but could not invite: page and workspace invites need an email an / n-nurul: Fishers co-op and Kadebouw ask to be invited to a guest page, but page invites need an e-mail and neither list |
| share-linked-closed (`share-linked-closed`) | 1 | 1/0 | 1 | F1 | f-ingrid: Share dialog offer "Gi lesetilgang" for linked rules page did not grant access (rules page still had no guest  |
| share-page (`share-page`) | 1 | 1/0 | 1 | G1 | g-maarten: Shared my Friday statement draft with Aigerim (full access so she can check permit facts and move it under the |
| share-role (`share-role`) | 1 | 1/0 | 1 | I1 | i-camille: Raised Henrik (fund) from view to comment on the extract page so he can ask there, as the page says |
| share-workspace (`share-workspace`) | 3 | 3/0 | 3 | B1 F1 V1 | b-rafael: Shared Vissers customer page with all bank members (can edit) / f-ingrid: Shared the rules page with everyone in Herstelfonds Oosthaven (can edit) so staff can add COI rows |
| sign-by-comment (`sign-by-comment`) | 1 | 1/0 | 1 | M1 | m-stefan: Read the deed of renewal on screen and signed it by comment (Signed for Hotel Kaap, Stefan Brandt, owner, 10 D |
| sign-on-page (`sign-on-page`) | 3 | 3/0 | 1 | K3 | k-musa: Signed quote KB-Q02 for Kadebouw (phased rebuild, HO-8, EUR 1,471,404 excl. VAT after discount) and changed ad / k-musa: Countersigned contract 1 for Kadebouw on screen (own comment "I sign contract 1 for Kadebouw"), mentioned Rohi |
| site-address (`site-address`) | 1 | 1/0 | 1 | C1 | c-johan: Could not find where to change the site address on screen (publish popover, site style, manage sites) - my age |
| site-embedded-form (`site-embedded-form`) | 1 | 1/0 | 1 | O1 | o-sokha: Form embedded in a published site page exposes its Responses tab (table with all question columns) to signed-o |
| site-publish (`site-publish`) | 3 | 3/0 | 1 | O3 | o-sokha: Published public page at /site/ombudsman (renamed address from long default) with complaint form link / o-sokha: Publish panel had "Duplicate as template" switched on by default |
| sql-query (`sql-query`) | 1 | 1/0 | 1 | K1 | k-musa: Agent SQL check of Jobs before D-3: 33 scheduled rows, 0 crew overlaps (A-F timelines read) |
| status-option (`status-option`) | 1 | 1/0 | 1 | F1 | f-dimitris: Set new status Held - closed zone on HO-25, HO-29, HO-31, HO-35 (committee item 7): only the zone stops them ( |
| sub-page (`sub-page`) | 1 | 1/0 | 1 | M1 | m-stefan: Wrote owner written statement for HO-50 under the hotel row (basement ~1 m on 4 Dec, no photo because my phone |
| sub-page-table (`sub-page-table`) | 1 | 1/0 | 1 | F1 | f-ingrid: Drafted item 5 page: method A (proportional, art. 9.2) vs B (plan scores) side by side, per-group table to fil |
| subpage (`subpage`) | 2 | 2/0 | 2 | B1 F1 | b-kyaw: Created credit committee decision record page (D1 Mon 16:00 moratorium, D2 Thu 10:00 assignment/bridge/guarant / f-selin: Wrote the assessor guide for new staff (start here) under Intake, based on 2019 handbook + ordinance 2026-41,  |
| table (`table`) | 1 | 1/0 | 1 | C1 | c-johan: Wrote my R-6 line: the three boats OH-17/22/31 (C-11, C-12, C-14) belong to my family, registered to the co-op |
| table-edit (`table-edit`) | 2 | 2/0 | 2 | G1 V1 | g-maarten: Shareholder approval: ferry route A (insurance + company cash), withdraw fund claims HO-46/HO-49 and art 9.3 r / v-rohit: Confirmed my contract 1 signature on screen in the signature table (person, not agent) |
| teamspace (`teamspace`) | 5 | 5/0 | 5 | C1 I1 M2 W1 | c-johan: Made the Co-op Board teamspace (open) and put our working rules page in it / i-camille: Created teamspace "Storm Ilse — Oosthaven" (open to workspace members) |
| teamspace-join (`teamspace-join`) | 3 | 3/0 | 3 | C1 I2 | c-elvin: Joined Co-op Board teamspace (screen: Other teamspaces > menu > Join) / i-lorenzo: Joined open teamspace Storm Ilse — Oosthaven from Library > Altri teamspace (row menu); it was not in my sideb |
| teamspace-pages (`teamspace-pages`) | 1 | 1/0 | 1 | G1 | g-aigerim: Made teamspace pages: public notice page, closed-zone notice, regulation extract, internal permits desk, worki |
| teamspace-private (`teamspace-private`) | 1 | 1/0 | 1 | C1 | c-johan: Made the Co-op Board teamspace private (Johan, Nadia, Elvin only); added Nadia as member first; everyone else  |
| timeline-view (`timeline-view`) | 1 | 1/0 | 1 | K1 | k-yael: Draft 1 crew allocation written to Jobs: 18 jobs slotted 14 Dec-29 Jan with no crew overlap, 23 on Feb waiting |
| toc-toggle-cover (`toc-toggle-cover`) | 1 | 1/0 | 1 | M1 | m-yutong: Rebuild plan readability per the fund's scoring rubric: 3-line summary on first screen, contents list, Risks s |
| todo-blocks (`todo-blocks`) | 1 | 1/0 | 1 | C1 | c-elvin: Plan: added Monday 14 Dec checklist (permit conditions: deed, wall statement, roof check over rooms 1-2; photo |
| todo-checklist (`todo-checklist`) | 1 | 1/0 | 1 | G1 | g-aigerim: Added a follow-up checklist of permit conditions (from 14 Dec) to the decision record |
| two-approver-payment (`two-approver-payment`) | 1 | 1/0 | 1 | F1 | f-ingrid: Second signature on the first-run payment order (R-4): checked all 31 lines against Claims, set Approved by 1  |
| two-person-approval (`two-person-approval`) | 3 | 3/0 | 1 | B3 | b-misaki: Approval 1/2 of Hotel Kaap transfer order to Kadebouw EUR 1,241.70 after checking order file against invoice K / b-misaki: Executed fund payment file PF-2: 16 lines EUR 696,110 paid by 11:00 on two approvals; 15 lines EUR 287,697 ret |
| unique-id (`unique-id`) | 2 | 2/0 | 2 | F1 I1 | f-layla: Added intake fields to Claims: Intake no. (HO-n), Status, Reviewer, Assigned by rule, Missing info, Applicant  / i-camille: Added a claim number column (ILSE-n) to the claims database so policyholders can quote it |
| vote-by-comment (`vote-by-comment`) | 3 | 3/0 | 1 | F3 | f-ingrid: Added "How we vote" (comment on each decision row, 14:00–16:00, links 0–7) to the top of the committee page / f-ingrid: Voted on items 2–7 as committee member: 2 yes (pay owner on co-op instruction), 3 yes (fund art. 8/10 reading) |
| vote-by-row-comment (`vote-by-row-comment`) | 2 | 2/0 | 1 | R2 | r-harpreet: Item 2 joint boats: yes — hull insurance first, pay the member owner on the co-op written instruction with pro / r-harpreet: Row page comment box differs from a normal page: no hover Add comment in the header; the box is at the bottom  |
| workspace-create (`workspace-create`) | 2 | 2/0 | 2 | G1 M1 | g-aigerim: Renamed my workspace to Stadhuis and created workspaces Raad — Financiën, Ombudsman, Veerdienst / m-lan: Renamed first workspace to Ondernemers Oosthaven and created Vissers Coöperatie Oosthaven |
| workspace-invite (`workspace-invite`) | 1 | 1/0 | 1 | W1 | w-yijun: Invited Jure (water board chair) to the workspace as member; invite link left for him |
| workspace-members (`workspace-members`) | 2 | 2/0 | 2 | O1 R1 | o-sokha: Removed Aigerim (server admin) from Ombudsman workspace for independence, as her handover suggested; I am sole / r-harpreet: Removed Aigerim (city hall, server admin) as member of the council finance workspace, as she offered; council  |
| workspace-owner (`workspace-owner`) | 1 | 1/0 | 1 | W1 | w-yijun: Made Jure workspace owner after he joined (both of us owners now) |
| workspace-ownership (`workspace-ownership`) | 1 | 1/0 | 1 | M1 | m-stefan: Checked Settings > People: I am workspace owner now (Lan member, Yutong pending/no teamspace access) |
| workspace-rename (`workspace-rename`) | 1 | 1/0 | 1 | A1 | a-nusrat: Renamed workspace to Rekenkamer Marrenhaven (rename needed a separate save confirmation when leaving the field |
| workspace-settings (`workspace-settings`) | 4 | 4/0 | 4 | I1 K1 N1 W1 | i-camille: Renamed the workspace to Duinlicht Verzekeringen / k-yael: Renamed workspace to Kadebouw |
| zip-import (`zip-import`) | 1 | 1/0 | 1 | C1 | c-elvin: Imported old wiki zip through Settings > Import into my private pages: 85 pages + 2 attachments, CSVs became d |

## what (멘션·댓글·물음·답·공유 등)

| what | 줄 |
|---|---|
| answer | 1195 |
| edit | 481 |
| other | 430 |
| ask | 355 |
| reply | 321 |
| comment | 172 |
| create | 166 |
| decision | 163 |
| chat | 134 |
| mention | 119 |
| i18n | 118 |
| join | 94 |
| vote | 90 |
| form | 80 |
| approve | 80 |
| search | 67 |
| notify | 65 |
| upload | 64 |
| incident | 58 |
| defect | 56 |
| setup | 55 |
| invite | 46 |
| share | 42 |
| publish | 40 |
| download | 34 |
| agent | 32 |
| permission | 28 |
| read | 21 |
| login | 16 |
| write | 14 |
| refused | 13 |
| pay | 9 |
| import | 6 |
| check | 6 |
| record | 6 |
| delete | 4 |
| fix | 4 |
| pass_on | 3 |
| update | 2 |
| export | 2 |
| confirm | 2 |
| interview | 2 |
| note | 2 |
| journal | 2 |
| public_page | 2 |
| close | 1 |
| restart | 1 |
| post | 1 |
| day_end | 1 |
| report | 1 |
| wake | 1 |
| money | 1 |
| end | 1 |

## via · by · ok=false

- via: screen 2167 · agent 1685 · phone 384 · chat 270 · script 103 · tablet 100
- by: 사람 3277 · 에이전트 1432
- ok=false: 177
  - a-nusrat defect: As a can-view guest I cannot comment on the fund room page, although the page says to ask there with an @-mention or comment
  - b-kyaw defect: Add-comment control on a page with no comments is blocked by the page header (header intercepts the click); works only after hovering the he
  - b-misaki permission: Move of the Kaap row out of the guest table refused: needs full access on the row (I am workspace owner/server admin but not full access on 
  - b-misaki incident: My reply on the Kadebouw page mentioned Henrik (fund) instead of Musa by a wrong user id; fixed the mention; Henrik has no access to the pag
  - b-rafael other: Our bank public page (site/oosterkade) not published yet - page not found
  - b-rafael other: Vissers and Ondernemers public pages not published yet
  - b-rafael defect: Home "Minhas tarefas" shows sample tasks nobody created (Fazer follow-up com Lisa, Reservar voo para NYC, Jantar com Alex) in a fresh worksp
  - b-rafael other: Missed Camille 11:15 mention for 2 sim hours: I only watch the bank inbox (no agent key on ins, inbox-watch covers bank,comm)
  - b-rafael defect: Guest home on Duinlicht also shows the same sample tasks (Lisa follow-up, NYC flight, dinner with Alex) — reproduces on a second server
  - b-rafael permission: Cannot comment on Payment instructions page (view-only for me); agent got SCOPE_DENIED; asked Misaki in chat to relay to Henrik or grant com
  - b-rafael incident: Briefly wrote renewal details into the Hotel Kaap row on the Ondernemers page (visible to Lan) — Stefan asked renewal be kept separate; reve
  - b-rafael permission: Server admin could not move a row on my page — page rights are per page, admin role does not override
  - b-rafael permission: Could not share deed under Misaki team page with Stefan (I have edit, invite field disabled); copied deed as sub-page of my Hotel Kaap page 
  - b-rafael permission: Cannot open the Kadebouw page Misaki cites (LEAFEN_PAGE_NOT_FOUND for me) — cannot verify the authorisation; asked Misaki to share or quote 
  - b-rafael incident: My Friday message to Lan said the five items were paid to contractors — taken from pay_to column in fund CSV, which contradicts the associat
  - c-elvin defect: Brand-new member home shows sample tasks in My tasks (Lisa, NYC flight, dinner with Alex) that are not mine
  - c-elvin defect: Page-header Add comment button only clickable after hovering the header; the header div intercepts pointer events otherwise
  - c-elvin defect: Correction: the {{ }} braces around the new database url in the agent create-database answer are an agent answer format issue, not a screen-
  - c-elvin defect: Could not download a PDF attached to a guest page from the screen: clicking the file name gives no download and no download button appears
  - c-elvin defect: On a 390 px phone width the page body is only 198 px wide (96 px left padding, outline rail on the right); a long title and the first callou
  - c-elvin defect: Multi-use guest invite link for the plan: 0 joined although posted on the fund page Monday; committee members ended up requesting access on 
  - c-johan defect: Home "My tasks" widget shows sample tasks (follow up with Lisa, book flight to NYC, dinner with Alex) for a brand-new member
  - c-johan defect: Copy invite link (invite by name) in Firefox: toast says copied but the link only came through clipboard.write, not writeText - had to read 
  - c-johan other: Could not find where to change the site address on screen (publish popover, site style, manage sites) - my agent set it with the publish ope
  - c-johan defect: Typing into a long text property cell: End and Ctrl+End did not move to the end of the text, so my words landed mid-sentence; fixed with my 

## 회사 × 기능

| 기능 | A | B | C | F | G | I | K | M | N | O | R | V | W | X |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 자동화 |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| 필터 |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |
| 수식 |  |  |  | 3 | 1 | 1 |  | 1 |  |  |  |  |  |  |
| 롤업 | 1 |  |  | 6 |  |  |  |  |  |  |  |  |  |  |
| 템플릿 |  |  |  |  |  |  | 1 | 1 |  |  |  |  |  |  |
| 폼 | 6 | 7 | 78 | 39 | 12 | 10 | 33 | 40 | 15 | 9 | 8 | 19 | 7 |  |
| 폼 만듦·게시 | 2 | 2 | 38 | 6 | 3 | 3 | 7 | 15 | 2 | 4 | 3 | 6 | 5 |  |
| 폼 제출 성공 | 1 | 1 | 4 | 3 |  |  | 3 | 1 | 3 | 1 | 2 | 1 |  |  |
| 폼 실패(ok=false) |  |  | 1 | 3 | 1 |  | 4 | 6 | 3 |  | 2 |  | 1 |  |
| DB | 3 | 4 | 3 | 6 | 4 | 11 | 4 | 6 | 2 |  |  | 1 | 6 |  |
| DB 만듦 | 1 | 3 |  | 1 |  | 2 | 1 | 1 | 1 |  |  |  |  |  |
| 손님 | 1 | 22 | 10 | 17 | 12 | 72 | 9 | 21 | 9 | 13 | 2 | 20 | 31 |  |
| 손님 공유·초대·합류 |  | 5 |  | 4 | 4 |  |  |  |  |  |  |  | 3 |  |
| 웹 게시 | 1 | 5 | 4 | 5 | 8 | 3 | 15 | 12 | 6 |  | 7 | 7 | 13 |  |
| 버전 기록 | 1 | 1 |  |  | 1 |  |  | 3 |  |  |  |  | 1 |  |
| SQL |  |  |  | 2 |  |  |  |  |  |  |  |  |  |  |
| 내보내기·PDF | 4 | 4 | 11 | 17 |  |  | 10 | 1 |  | 1 |  |  |  |  |
| access-request |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| add-device |  |  |  |  |  |  |  |  |  |  | 2 |  |  |  |
| agent-approval |  |  | 1 |  | 1 | 1 |  |  |  |  |  |  |  |  |
| agent-code-exchange |  |  | 1 | 5 |  | 2 |  |  |  |  |  | 1 | 1 |  |
| agent-connect |  | 1 | 1 |  |  | 1 | 1 |  | 2 |  |  | 1 |  |  |
| agent-connect-code |  |  |  | 2 | 2 |  |  | 4 |  |  |  |  | 1 |  |
| agent-connect-code-exchange | 2 |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| agent-connect-dialog |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |
| agent-connect-guest |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| agent-create-database |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| agent-create-page |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| agent-device-code |  | 2 | 2 |  |  |  |  |  |  |  | 1 |  |  |  |
| agent-device-code-guest |  |  |  |  |  |  |  |  |  |  | 2 |  |  |  |
| agent-file-upload |  |  |  |  |  |  | 5 |  |  |  |  |  |  |  |
| agent-fill-check |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| agent-key |  |  |  |  |  |  | 4 |  |  |  |  |  |  |  |
| agent-read-comments |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| agent-script |  |  |  | 6 |  |  |  |  |  |  |  |  |  |  |
| agent-sql |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| agent-update-content |  |  |  |  | 1 |  |  |  |  |  |  |  | 1 |  |
| agent-update-page |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |
| approval |  |  |  | 12 |  |  |  |  |  |  |  |  |  |  |
| assessment |  |  |  | 17 |  |  |  |  |  |  |  |  |  |  |
| audit |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| audit-log | 1 | 1 |  |  |  | 1 |  |  | 1 |  |  |  | 1 |  |
| audit-log-settings |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| audit-read-log |  |  |  |  | 1 |  |  | 1 |  |  |  |  |  |  |
| audit-retention |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |
| automation-notify |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |
| block-comment |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |
| callout |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |
| chart-view |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| column-description |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| comment |  |  |  |  |  | 12 |  |  |  |  |  |  |  |  |
| comment-attachment |  |  | 5 |  |  | 3 | 4 | 6 |  |  |  | 5 |  |  |
| comment-attachments |  |  | 5 |  |  |  |  |  |  |  |  |  |  |  |
| comment-mention |  |  | 2 | 5 |  |  |  | 1 |  | 1 |  |  |  |  |
| comment-mention-guest |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| comment-mentions |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  |
| comment-reply |  |  |  |  |  |  |  |  |  | 1 |  |  | 1 |  |
| comment-thread |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| comments |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |
| comments-panel |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| contact-form |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| create-database |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |
| csv-import |  |  |  |  |  |  |  | 2 |  |  |  |  |  |  |
| customize-page-discussions |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| database-automation |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| database-comments |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| database-create |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| database-create-import |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| database-description |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| database-files |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| database-guest-share |  |  |  |  | 2 |  |  |  |  |  |  |  |  |  |
| database-import |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |
| database-lock |  |  |  |  |  |  |  |  |  |  |  |  | 3 |  |
| database-properties |  |  |  | 3 |  |  |  | 1 |  |  |  |  |  |  |
| database-property |  | 1 | 1 |  |  |  |  |  |  |  |  |  |  |  |
| database-relation |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| database-row |  |  | 2 | 3 | 1 |  |  |  |  |  | 2 |  |  |  |
| database-rows-bulk |  |  |  | 2 |  |  |  |  |  |  |  |  |  |  |
| database-schema |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| database-select |  |  | 8 |  |  |  |  |  |  |  |  |  |  |  |
| database-view |  | 2 |  |  |  |  |  |  |  |  |  |  |  |  |
| db-automation |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |
| db-query |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| db-row-file-upload |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| db-row-sidepeek |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| db-schema-ddl |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |
| db-update-properties |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| decision-log |  |  |  | 6 |  |  | 1 | 7 |  |  |  |  |  |  |
| decision-log-row |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |
| decision-record |  | 3 |  |  | 3 |  | 2 |  |  |  | 3 | 2 |  |  |
| disable-account |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| discussion-resolve |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| discussions-panel |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |
| editor-select-all |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| export-pdf |  |  | 1 |  |  |  | 5 |  |  |  |  |  |  |  |
| file-attachment |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |
| file-block |  |  | 1 | 1 |  | 1 |  |  |  |  |  |  |  |  |
| file-download |  | 1 | 1 | 3 |  | 2 | 1 | 1 |  |  |  |  |  |  |
| file-preview |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |
| file-upload |  |  | 1 | 14 |  |  | 2 | 2 |  |  |  | 1 | 1 |  |
| first-run |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |
| first-run-setup |  |  |  |  |  |  |  | 1 |  | 1 |  |  |  |  |
| first-setup | 1 | 1 |  |  | 1 | 1 | 1 | 1 | 1 |  |  |  | 2 |  |
| form-builder |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| form-choice |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |
| form-editor |  |  |  | 2 |  |  |  |  |  |  |  |  |  |  |
| form-file-upload |  |  |  |  |  |  |  |  |  |  |  | 2 |  |  |
| form-notify |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |
| form-public-link |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |
| form-response |  |  |  |  |  |  |  |  | 1 |  |  |  |  |  |
| form-responses |  |  |  |  |  | 2 |  |  |  |  |  |  |  |  |
| form-share |  | 1 |  |  |  |  | 1 |  | 1 |  |  |  |  |  |
| form-submit |  |  |  |  |  | 1 | 2 |  |  |  |  |  |  |  |
| form-submit-upload |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |
| form-view |  |  |  | 2 |  |  |  |  |  |  |  | 1 |  |  |
| form-web |  |  |  |  |  | 2 |  |  |  |  |  |  |  |  |
| format-change |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |
| formula-column |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| gallery-view |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| guest-comment |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| guest-invite | 2 | 5 | 13 | 7 | 2 |  | 4 | 11 | 4 |  | 3 |  | 2 |  |
| guest-invite-email |  |  |  |  | 5 |  |  |  |  |  |  |  |  |  |
| guest-invite-join |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| guest-invite-link | 4 |  | 7 | 5 |  |  |  |  |  | 2 |  | 3 |  |  |
| guest-join |  |  |  |  |  | 3 | 7 |  |  |  |  |  |  |  |
| guest-link |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |
| guest-link-join |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| guest-mention |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| guest-page |  |  |  | 2 |  | 1 |  |  |  |  |  | 2 |  |  |
| guest-page-comment |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |
| guest-page-mention |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| guest-permissions |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |
| guest-view-only |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| hearing |  |  | 2 |  |  |  |  |  |  |  |  |  |  |  |
| hearing-by-comments |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| home-my-tasks |  |  |  | 2 |  |  |  |  |  | 1 |  |  |  |  |
| home-tasks |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| image-block |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| inbox |  |  |  | 2 |  |  |  |  |  |  |  |  |  |  |
| inline-comment |  |  |  |  |  |  |  |  |  |  | 2 |  |  |  |
| invite-by-name |  |  | 2 |  |  |  |  |  |  |  |  |  |  |  |
| invite-join |  | 1 |  | 7 | 1 | 2 | 1 | 2 |  | 1 | 1 | 3 | 1 |  |
| invite-link |  | 1 | 3 |  | 2 |  |  | 1 |  |  |  |  |  |  |
| invite-only-signup |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |
| invite-request |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| language-pick |  |  |  | 2 | 1 |  |  |  |  |  |  |  |  |  |
| language-picker |  |  |  |  |  |  |  |  |  | 2 |  |  |  |  |
| legal-hold |  |  |  | 2 |  |  |  |  |  |  |  |  |  |  |
| linked-view |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| linked-view-filter |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| login-with-ai |  |  |  |  |  |  | 2 |  |  |  |  |  |  |  |
| markdown-list |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |
| member-invite |  | 2 |  | 2 |  | 1 | 1 |  |  |  |  |  |  |  |
| member-role |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| mention |  |  |  | 2 |  | 2 | 3 |  |  | 1 |  |  |  |  |
| mention-guest |  |  |  |  | 1 |  |  |  |  |  |  |  | 1 |  |
| mention-invite |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| mobile-view |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |
| move-page |  | 3 | 1 | 2 |  |  |  |  |  | 1 |  |  |  |  |
| move-page-into-site |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| onboarding-language |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| owner-transfer |  |  |  | 1 |  |  |  | 2 |  |  |  | 1 |  |  |
| page |  |  |  |  |  | 1 |  |  |  | 4 |  |  |  |  |
| page-columns-toggles-toc |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| page-comment |  | 1 |  | 2 |  |  |  | 1 |  | 7 |  |  |  |  |
| page-comment-mention |  | 1 |  |  | 1 |  |  |  |  |  | 1 |  |  |  |
| page-comments-mobile |  |  |  |  |  |  |  |  |  |  | 2 |  |  |  |
| page-guest-invite |  |  |  |  |  |  |  |  |  | 2 |  |  |  |  |
| page-inherit-share |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |
| page-lock |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| page-notifications |  |  |  |  |  | 2 |  |  |  |  |  |  |  |  |
| page-share |  | 1 | 1 | 1 |  |  |  |  |  |  |  |  | 1 |  |
| page-share-email |  |  |  |  |  |  |  | 2 |  |  |  |  |  |  |
| page-share-people |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| page-tree |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |
| page-verification |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |
| payment-check |  | 2 |  | 1 |  |  |  |  |  |  |  |  |  |  |
| payment-instruction |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |
| permission |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |
| person-property |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| photo-compare |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| private-page | 1 | 3 | 4 | 6 | 2 | 3 | 2 | 3 | 1 | 1 | 1 | 2 | 2 |  |
| private-page-table |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| public-form | 1 | 1 | 25 | 4 | 1 | 2 | 3 | 4 | 7 | 3 | 2 | 4 |  |  |
| public-form-submit |  |  |  |  | 2 |  |  |  |  |  |  | 1 |  |  |
| public-form-upload |  |  | 1 |  |  |  |  | 1 |  |  |  |  |  |  |
| public-site |  | 1 | 3 | 3 | 1 | 2 |  | 4 |  | 1 | 2 | 2 |  |  |
| public-site-mobile |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| publish-site | 3 | 2 | 1 |  | 1 | 2 | 2 |  | 3 |  |  | 1 | 4 |  |
| read-log |  | 2 |  |  |  |  |  | 1 |  |  |  |  |  |  |
| reassign |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| request-access | 2 |  |  |  |  |  |  |  |  | 1 | 1 |  |  |  |
| resolve-comments |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| role-owner-transfer |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| row-comment |  |  |  |  |  |  |  | 1 |  | 1 |  |  |  |  |
| row-comment-vote |  |  |  |  |  |  |  |  |  | 6 |  |  |  |  |
| row-page |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| search |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| server-admin-role |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| server-settings |  |  |  |  |  |  |  |  | 1 |  |  |  |  |  |
| share |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |
| share-general-access |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| share-guest |  |  |  |  |  | 10 |  |  |  |  |  | 1 |  |  |
| share-guest-comment |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  |
| share-invite |  |  |  |  |  |  |  |  | 2 |  |  |  |  |  |
| share-linked-closed |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| share-page |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| share-role |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |
| share-workspace |  | 1 |  | 1 |  |  |  |  |  |  |  | 1 |  |  |
| sign-by-comment |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| sign-on-page |  |  |  |  |  |  | 3 |  |  |  |  |  |  |  |
| site-address |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| site-embedded-form |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  |
| site-publish |  |  |  |  |  |  |  |  |  | 3 |  |  |  |  |
| sql-query |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |
| status-option |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| sub-page |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| sub-page-table |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| subpage |  | 1 |  | 1 |  |  |  |  |  |  |  |  |  |  |
| table |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| table-edit |  |  |  |  | 1 |  |  |  |  |  |  | 1 |  |  |
| teamspace |  |  | 1 |  |  | 1 |  | 2 |  |  |  |  | 1 |  |
| teamspace-join |  |  | 1 |  |  | 2 |  |  |  |  |  |  |  |  |
| teamspace-pages |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| teamspace-private |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| timeline-view |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |
| toc-toggle-cover |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| todo-blocks |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |
| todo-checklist |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  |
| two-approver-payment |  |  |  | 1 |  |  |  |  |  |  |  |  |  |  |
| two-person-approval |  | 3 |  |  |  |  |  |  |  |  |  |  |  |  |
| unique-id |  |  |  | 1 |  | 1 |  |  |  |  |  |  |  |  |
| vote-by-comment |  |  |  | 3 |  |  |  |  |  |  |  |  |  |  |
| vote-by-row-comment |  |  |  |  |  |  |  |  |  |  | 2 |  |  |  |
| workspace-create |  |  |  |  | 1 |  |  | 1 |  |  |  |  |  |  |
| workspace-invite |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| workspace-members |  |  |  |  |  |  |  |  |  | 1 | 1 |  |  |  |
| workspace-owner |  |  |  |  |  |  |  |  |  |  |  |  | 1 |  |
| workspace-ownership |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |
| workspace-rename | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| workspace-settings |  |  |  |  |  | 1 | 1 |  | 1 |  |  |  | 1 |  |
| zip-import |  |  | 1 |  |  |  |  |  |  |  |  |  |  |  |

## 사람별 (기능만)

| 사람 | 회사 | 기능 |
|---|---|---|
| a-nusrat | A | agent-connect-code-exchange 2, audit-log 1, DB 3, DB 만듦 1, 내보내기·PDF 4, first-setup 1, 폼 6, 폼 만듦·게시 2, 폼 제출 성공 1, 손님 1, guest-invite 2, guest-invite-link 4, private-page 1, public-form 1, publish-site 3, 웹 게시 1, request-access 2, 롤업 1, 버전 기록 1, workspace-rename 1 |
| b-kyaw | B | agent-connect-dialog 1, DB 1, database-property 1, database-view 2, file-download 1, file-preview 1, 손님 2, invite-join 1, page-comment 1, page-comment-mention 1, private-page 1, subpage 1 |
| b-misaki | B | agent-connect 1, audit-log 1, DB 1, database-import 1, DB 만듦 1, decision-record 2, 내보내기·PDF 1, first-setup 1, 폼 2, form-share 1, 폼 만듦·게시 1, format-change 1, 손님 1, guest-invite 3, 손님 공유·초대·합류 1, member-invite 2, move-page 1, page-share 1, payment-check 2, private-page 1, publish-site 2, 웹 게시 1, read-log 2, two-person-approval 3 |
| b-rafael | B | agent-device-code 2, DB 2, DB 만듦 2, decision-record 1, 내보내기·PDF 3, 폼 5, 폼 만듦·게시 1, 폼 제출 성공 1, 손님 19, guest-invite 2, 손님 공유·초대·합류 4, invite-link 1, move-page 2, permission 1, private-page 1, public-form 1, public-site 1, 웹 게시 4, share 1, share-workspace 1, 버전 기록 1 |
| c-elvin | C | agent-code-exchange 1, comment-attachments 4, comment-mention 1, DB 2, database-create 1, discussion-resolve 1, 내보내기·PDF 9, file-upload 1, 폼 6, 폼 만듦·게시 4, 손님 4, guest-invite 5, guest-invite-link 5, hearing 1, invite-link 1, page-columns-toggles-toc 1, page-share 1, private-page 1, public-form 3, public-site 1, 웹 게시 1, share-general-access 1, teamspace-join 1, todo-blocks 1, zip-import 1 |
| c-johan | C | access-request 1, agent-approval 1, agent-connect 1, comment-attachment 5, comment-mention 1, database-property 1, database-row 2, database-select 7, 내보내기·PDF 1, export-pdf 1, file-download 1, 폼 19, 폼 만듦·게시 2, 폼 실패(ok=false) 1, 폼 제출 성공 3, 손님 3, guest-invite 5, hearing 1, invite-by-name 2, invite-link 1, invite-request 1, move-page 1, private-page 2, public-site 1, publish-site 1, 웹 게시 3, search 1, site-address 1, table 1, teamspace 1, teamspace-private 1 |
| c-nadia | C | agent-device-code 2, comment-attachments 1, DB 1, database-files 1, database-schema 1, database-select 1, 내보내기·PDF 1, file-block 1, 폼 53, 폼 만듦·게시 32, 폼 제출 성공 1, 손님 3, guest-invite 3, guest-invite-link 2, invite-link 1, mention-invite 1, private-page 1, public-form 22, public-form-upload 1, public-site 1 |
| f-dimitris | F | agent-code-exchange 2, agent-sql 1, comment-mention 5, DB 1, database-comments 1, database-row 1, 내보내기·PDF 2, 폼 1, home-my-tasks 2, inbox 1, invite-join 2, private-page 1, public-site 2, 웹 게시 1, status-option 1 |
| f-henrik | F | agent-connect-code 2, column-description 1, DB 1, database-relation 1, database-rows-bulk 2, db-row-file-upload 1, 내보내기·PDF 13, file-download 2, file-upload 4, 폼 16, 폼 만듦·게시 2, 폼 실패(ok=false) 2, 폼 제출 성공 2, 수식 1, 손님 3, guest-invite 2, guest-view-only 1, invite-join 1, mention 1, move-page 1, page-comment 1, private-page 1, public-form 1, 롤업 6, SQL 2 |
| f-ingrid | F | agent-code-exchange 1, agent-create-database 1, agent-create-page 1, agent-fill-check 1, comment-mention-guest 1, customize-page-discussions 1, DB 1, decision-log 4, 내보내기·PDF 2, 폼 4, 폼 제출 성공 1, 수식 2, 손님 9, guest-comment 1, guest-invite 3, 손님 공유·초대·합류 2, invite-join 1, language-pick 1, linked-view-filter 1, member-role 1, owner-transfer 1, private-page 1, 웹 게시 1, share-linked-closed 1, share-workspace 1, sub-page-table 1, two-approver-payment 1, vote-by-comment 3 |
| f-layla | F | agent-code-exchange 1, agent-script 6, audit-log-settings 1, contact-form 1, DB 2, DB 만듦 1, disable-account 1, file-upload 10, 폼 16, form-editor 2, form-view 2, 폼 만듦·게시 4, 손님 5, guest-invite-link 5, guest-link-join 1, 손님 공유·초대·합류 2, invite-join 1, legal-hold 2, member-invite 2, page-share 1, private-page 1, public-form 3, public-site 1, 웹 게시 3, server-admin-role 1, unique-id 1 |
| f-oksana | F | agent-code-exchange 1, DB 1, database-row 1, db-update-properties 1, file-download 1, guest-invite 1, home-tasks 1, invite-join 1, person-property 1, private-page 1 |
| f-selin | F | approval 12, assessment 17, audit 1, comment-thread 1, database-properties 3, database-row 1, decision-log 2, file-block 1, 폼 2, 폼 실패(ok=false) 1, guest-invite 1, guest-page 2, image-block 1, inbox 1, invite-join 1, language-pick 1, mention 1, move-page 1, page-comment 1, payment-check 1, photo-compare 1, private-page 1, reassign 1, row-page 1, subpage 1 |
| g-aigerim | G | agent-approval 1, agent-connect-code-exchange 1, agent-update-content 1, audit-read-log 1, DB 4, database-create-import 1, database-description 1, database-guest-share 2, decision-record 3, first-setup 1, 폼 9, 폼 만듦·게시 3, 폼 실패(ok=false) 1, 수식 1, formula-column 1, 손님 9, guest-invite-email 5, guest-invite-join 1, 손님 공유·초대·합류 3, hearing-by-comments 1, invite-link 2, mention-guest 1, move-page-into-site 1, page-share-people 1, private-page 1, public-form 1, public-form-submit 2, publish-site 1, 웹 게시 6, role-owner-transfer 1, teamspace-pages 1, todo-checklist 1, 버전 기록 1, workspace-create 1 |
| g-maarten | G | agent-connect-code 2, agent-read-comments 1, comments-panel 1, database-row 1, editor-select-all 1, 폼 3, 손님 3, guest-invite 2, 손님 공유·초대·합류 1, invite-join 1, language-pick 1, page-comment-mention 1, private-page 1, public-site 1, 웹 게시 2, share-page 1, table-edit 1 |
| i-camille | I | agent-approval 1, agent-connect 1, audit-log 1, comment 12, DB 2, DB 만듦 2, db-automation 1, file-block 1, file-download 1, first-setup 1, 폼 2, form-responses 2, form-submit 1, form-web 2, 폼 만듦·게시 1, 손님 22, guest-join 2, member-invite 1, mention 1, page-notifications 2, private-page 1, publish-site 2, share-guest 9, share-role 1, teamspace 1, unique-id 1, workspace-settings 1 |
| i-lorenzo | I | agent-code-exchange 1, agent-update-page 1, comment-attachment 3, create-database 1, DB 7, db-schema-ddl 1, decision-log-row 1, 폼 2, 수식 1, 손님 17, guest-page-comment 1, invite-join 1, mention 1, page 1, page-verification 1, private-page 1, public-site 2, 웹 게시 1, teamspace-join 1 |
| i-shirin | I | agent-code-exchange 1, block-comment 1, DB 2, file-download 1, 필터 1, 폼 6, 폼 만듦·게시 2, 손님 33, guest-join 1, guest-page 1, invite-join 1, private-page 1, public-form 2, 웹 게시 2, share-guest 1, teamspace-join 1 |
| k-musa | K | agent-file-upload 5, agent-key 4, comment-attachment 3, decision-log 1, 내보내기·PDF 6, export-pdf 5, file-download 1, first-run 1, 폼 25, 폼 만듦·게시 4, 폼 실패(ok=false) 1, 폼 제출 성공 3, 손님 7, guest-invite 4, guest-join 4, guest-permissions 1, invite-join 1, login-with-ai 1, markdown-list 1, private-page 1, public-form 3, 웹 게시 3, sign-on-page 3, sql-query 1, 템플릿 1 |
| k-yael | K | agent-connect 1, audit-retention 1, comment-attachment 1, comments 1, DB 4, DB 만듦 1, decision-record 2, 내보내기·PDF 4, file-upload 2, first-setup 1, 폼 8, form-share 1, form-submit 2, 폼 만듦·게시 3, 폼 실패(ok=false) 3, 손님 2, guest-join 3, guest-link 1, login-with-ai 1, member-invite 1, mention 3, private-page 1, publish-site 2, 웹 게시 12, timeline-view 1, workspace-settings 1 |
| m-lan | M | agent-connect-code 3, audit-read-log 1, 자동화 1, comment-attachment 1, DB 3, database-automation 1, DB 만듦 1, decision-log 1, file-upload 1, first-setup 1, 폼 29, form-builder 1, 폼 만듦·게시 11, 폼 실패(ok=false) 6, 손님 10, guest-invite 5, invite-link 1, owner-transfer 2, page-share-email 2, private-page 1, public-site 1, teamspace 1, 템플릿 1, workspace-create 1 |
| m-stefan | M | agent-connect-code 1, agent-connect-guest 1, comment-attachment 4, DB 2, db-query 1, db-row-sidepeek 1, decision-log 6, 내보내기·PDF 1, file-download 1, 폼 8, 폼 만듦·게시 3, 손님 4, guest-invite 4, guest-mention 1, invite-join 1, onboarding-language 1, page-comment 1, private-page 1, private-page-table 1, public-form 3, public-form-upload 1, public-site 1, public-site-mobile 1, 웹 게시 5, read-log 1, row-comment 1, sign-by-comment 1, sub-page 1, 버전 기록 3, workspace-ownership 1 |
| m-yutong | M | comment-attachment 1, comment-mention 1, csv-import 2, DB 1, database-properties 1, file-upload 1, first-run-setup 1, 폼 3, 폼 만듦·게시 1, 폼 제출 성공 1, 수식 1, gallery-view 1, 손님 7, guest-invite 2, invite-join 1, private-page 1, public-form 1, public-site 2, 웹 게시 7, resolve-comments 1, teamspace 1, toc-toggle-cover 1 |
| n-nurul | N | agent-connect 2, audit-log 1, DB 2, DB 만듦 1, first-setup 1, 폼 15, form-response 1, form-share 1, 폼 만듦·게시 2, 폼 실패(ok=false) 3, 폼 제출 성공 3, 손님 9, guest-invite 4, private-page 1, public-form 7, publish-site 3, 웹 게시 6, server-settings 1, share-invite 2, workspace-settings 1 |
| o-sokha | O | automation-notify 1, comment-mention 1, comment-reply 1, discussions-panel 1, 내보내기·PDF 1, first-run-setup 1, 폼 9, form-choice 1, form-notify 1, form-public-link 1, 폼 만듦·게시 4, 폼 제출 성공 1, 손님 13, guest-invite-link 2, home-my-tasks 1, invite-join 1, invite-only-signup 1, language-picker 2, mention 1, move-page 1, page 4, page-comment 7, page-guest-invite 2, private-page 1, public-form 3, public-site 1, request-access 1, row-comment 1, row-comment-vote 6, site-embedded-form 1, site-publish 3, workspace-members 1 |
| r-harpreet | R | add-device 2, agent-device-code 1, agent-device-code-guest 2, callout 1, comment-mentions 1, database-row 2, decision-record 3, 폼 8, 폼 만듦·게시 3, 폼 실패(ok=false) 2, 폼 제출 성공 2, 손님 2, guest-invite 3, inline-comment 2, invite-join 1, page-comment-mention 1, page-comments-mobile 2, private-page 1, public-form 2, public-site 2, 웹 게시 7, request-access 1, vote-by-row-comment 2, workspace-members 1 |
| v-nikola | V | agent-connect 1, DB 1, file-attachment 1, file-upload 1, 폼 8, form-submit-upload 1, form-view 1, 폼 만듦·게시 2, 폼 제출 성공 1, 손님 7, guest-invite-link 3, invite-join 2, mobile-view 1, owner-transfer 1, private-page 1, public-form 1, public-form-submit 1, publish-site 1, 웹 게시 3, share-guest 1 |
| v-rohit | V | agent-code-exchange 1, comment-attachment 5, decision-record 2, 폼 11, form-file-upload 2, 폼 만듦·게시 4, 손님 13, guest-page 2, invite-join 1, page-inherit-share 1, page-tree 1, payment-instruction 1, private-page 1, public-form 3, public-site 2, 웹 게시 4, share-guest-comment 1, share-workspace 1, table-edit 1 |
| w-jure | W | agent-code-exchange 1, agent-update-content 1, comment-reply 1, DB 4, 폼 1, 손님 21, guest-page-mention 1, 손님 공유·초대·합류 2, invite-join 1, private-page 1, 웹 게시 9 |
| w-yijun | W | agent-connect-code 1, audit-log 1, chart-view 1, DB 2, database-lock 3, file-upload 1, first-setup 2, 폼 6, 폼 만듦·게시 5, 폼 실패(ok=false) 1, 손님 10, guest-invite 2, 손님 공유·초대·합류 1, linked-view 1, mention-guest 1, page-lock 1, page-share 1, private-page 1, publish-site 4, 웹 게시 4, teamspace 1, 버전 기록 1, workspace-invite 1, workspace-owner 1, workspace-settings 1 |

## 아무도 안 쓴 기능

보드 보기, 달력 보기, 타임라인 보기, 갤러리 보기, 리스트 보기, 차트 보기, 보기 추가(종류 모름), 정렬, 묶기, 관계, 결재
