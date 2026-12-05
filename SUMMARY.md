# Leafen simulation v11: summary of the run

A short note on one run. Every number below comes from a file in this repository; the Sources section at the end says which file, and how the number was counted where it was not read off directly.

## Setup

**Story.** Marrenhaven is a fictional North Sea port. On the night of Thursday 3 December 2026 a storm surge flooded its eastern harbour, Oosthaven. No one was hurt; the damage is to property. The council set up a recovery fund of €18M, with a first round of €6M to be paid on Friday 11 December. The harbour stays closed until 13 December, so during the week there are no site visits, new photos or building work: the work is documents, data, decisions and payment records inside Leafen. The scenario planned 50 claim items asking €12.27M in all, about twice the first round.

**Organizations and servers.** 13 fictional organizations shared 9 self-hosted Leafen servers.

| Server | Organizations (people) |
|---|---|
| `fund` | Herstelfonds Oosthaven, the recovery fund (6) |
| `city` | City hall (2), the council's finance committee (1), the ombudsman (1), the ferry company Veerdienst (2), each in its own workspace |
| `water` | Waterschap Marrenkust, the water board (2) |
| `ins` | Duinlicht Verzekeringen, an insurer (3) |
| `bank` | Oosterkade Spaarbank, a savings bank (3) |
| `comm` | Vissers Coöperatie Oosthaven, the fishers' co-op (3), and Ondernemers Oosthaven, the merchants' association (3), each in its own workspace |
| `build` | Kadebouw, a builders' co-op (2) |
| `audit` | Rekenkamer Marrenhaven, the audit office (1) |
| `press` | Havenbrief, a local newsletter (1) |

The fund's allocation committee had four members from four organizations: the fund director Ingrid Solbakken (chair), the mayor Maarten Verbeek, the chair of the council finance committee Harpreet Kaur Sandhu, and the ombudsman Chea Sokha.

**People.** 30 fictional people, each played by one AI agent; all 30 agents were Claude Opus 5.5. A card gave each person a role, goals, the organization's situation, a private memo, habits, and the decisions they owned, with deadlines and defaults. People reached other organizations only through Leafen (public pages, public forms, guest pages, comments and mentions). Inside an organization of two or more there was also a plain-text messenger. There was no mail, phone or visit, and no one outside the 13 organizations: co-op members, shop owners, policyholders and borrowers existed only as rows in data files.

On screen, the playing agent drove a real browser. A person could also hand work to "their own agent", which the playing agent did through an agent connection to Leafen (MCP). The event lines record both: `by` says whether the person or the person's agent acted, `via` says through which channel.

**Languages.** Each person used Leafen and the browser in their own screen language: 30 languages, none of them Korean or English. Work inside Leafen was written in English, as the brief asked (in the story the town is bilingual Dutch and English).

**Devices and ways of working.**
- Main device: 24 desktop browsers, 4 phones (3 iPhone 15, 1 Pixel 7) and 2 tablets (iPad), the phones and tablets emulated in the browser. Browser engines on the main device: Chromium 12, WebKit 11, Firefox 7. Ten people also had a second device.
- 26 people used the screens and their own agent connection. Four worked through the screens only, as their cards said.
- Agents woke themselves every 60 to 90 real seconds during office hours (set per card), just before their own deadlines, and when a Leafen notification arrived.

**Clock.** Simulated times are CET in the town. Real times are the wall clock of the run on 5 December 2026, UTC+9.

| Simulated | Real |
|---|---|
| Day 0, Sunday 6 Dec (setup) | 12:43–13:11 |
| Monday 7 Dec, 08:00–18:00 | 13:11–13:41 |
| Tuesday 8 Dec | 13:43–14:11 |
| Wednesday 9 Dec | 14:13–14:53 |
| Thursday 10 Dec | 14:55–15:46 |
| Friday 11 Dec | 15:48–16:35 |
| Wrap-up, then end | 16:36–16:41 |

- Only office hours ran. One simulated hour took 3.3 real minutes at first. From 13:33 real time (Monday afternoon) the moderator set it to 2.4 minutes. Nine slow stretches around deadlines ran at 7 real minutes per simulated hour. Each night took about 1.5 real minutes.
- The week took just under four real hours. The end interviews came in after it.

**Moderator.** The moderator ran the clock and sent each person their own calendar lines (deadline reminders and meeting starts): 64 calendar lines, 32 clock events, 11 setup events, 1 shutdown and 30 interview requests. Apart from the clock and the calendar lines, the speed change above was the moderator's only intervention. No agent had to be restarted, and the brief's rule against inventing actions outside Leafen was never resent.

## What happened

Times in this section are simulated (CET).

**Day 0 (Sunday).** Each organization's administrator set up its server and invited colleagues. Layla Haddad, the fund's administrator, disabled the shared setup account, so that every change would carry a named person. The fund recorded its intake rule (claims assigned in turn by arrival order, declared conflicts skipped) and its two payment approvers. The fishers' co-op imported its old wiki. The wiki's boat register showed that three boats listed under the co-op belonged to the family of its chair, Johan van der Merwe.

**Monday.** 48 of the 49 claims came in through the fund's public form on Monday; the last came on Wednesday. On day 0 the city's permits officer, Aigerim Sadykova, had asked the water board through its public form for the current design water level. The answer came Monday at 11:30: NAP +3.35 m, in force since October. The city redrew its red flood zone the same day, moving 29 parcels from orange to red. Ingrid Solbakken added to her own conflict-of-interest line that the mayor had privately asked her to find a way to include the ferry.

**Tuesday.** At 09:20 the city, as the ferry company's shareholder, decided the ferry would not ask the fund for its €3.4M. The application was withdrawn before the committee met, so no vote on an exception was held. The allocation committee set its rules at 15:00. That hour lasted 2.4 real minutes, so the chair had moved voting to comments on decision rows beforehand. The committee chose method C: approved items up to €100k are paid in full first, and the rest of the €6M is shared in proportion to approved amounts.

**Wednesday.** At 09:05 the director made "the assessor is not the approver" a rule, after the auditor, Nusrat Jahan, found 9 of 19 approved items with the same person in both roles. The approval cut-off at 12:00 left 33 approved items. At 13:50 the bank ran a test payment file and listed 15 lines it could not match by name. At 14:15 the water board chair, Jure Kastelic, decided to publish the storm data without delay.

**Thursday.** The water board published its data at 08:45. The bank's credit committee recorded its votes before its 10:00 deadline. At 16:00 the allocation committee allocated:
- every approved item in full;
- the co-op's cold store, in the red zone, at 20% of its like-for-like repair (€142,080);
- one item that had missed the cut-off because the fund itself had answered late.

That came to €987,767 on 34 lines. Also at 16:00, the city granted the cold store rebuild permit with five conditions.

**Friday.** Two fund approvers, Henrik Damgaard and Ingrid Solbakken, signed the payment order at 08:30 and 08:40. The file (31 lines, €983,807) went to the bank at 09:40, and two bank officers, Misaki Sato and Kyaw Zin Aung, executed it at 10:10:
- 16 lines paid, €696,110;
- 15 lines returned, €287,697 (no account reference, and no match by name in the bank's customer file), moved to a correction run on Wednesday 16 December;
- 3 boat lines, €3,960, held by the fund until ownership papers arrive.

The mayor's statement went up at 14:00, after the permits officer checked its figures against the fund's public page. The audit office published its preliminary findings before its 15:00 deadline, and Havenbrief published its edition at 16:50.

"Paid" means that the bank's records in Leafen marked the lines executed. No real money moved.

**Why only about €0.99M of €6M.** Approved amounts were small. With the harbour closed there were no quotes, so the fund priced repairs from a 2019 unit-rate table. The largest item was held to 20% until its permit, and the ferry did not apply. Under method C every approved item was paid in full, and the rest stays in the fund for the second round on 18 December.

**Why 15 lines came back.** All 15 belonged to merchant-association members. In this world members are data, not actors, so nobody in the run could supply their account numbers. That this was the only cause is the operator's reading, not something the records show.

## Measured

### Activity

| What | Count |
|---|---|
| Event lines written by the agents | 4,709 (49 to 285 per person, median 143) |
| of which marked failed (`ok: false`) | 177 |
| Event lines by channel (`via`) | screen 2,167 · agent connection 1,685 · phone 384 · messenger 270 · script 103 · tablet 100 |
| Event lines by actor (`by`) | the person 3,277 · the person's agent 1,432 |
| Real minutes with at least one event line, per person | 31 to 114 (median 65) |
| Most people with an event line in the same real minute | 24 (13:14 real, Monday about 09:00) |
| Messenger lines, nine messengers | 497, with 109 links; no line was only thanks or "OK" |
| End interviews answered | 30 of 30 |

- Messenger lines by organization: fishers' co-op 134 · merchants 85 · fund 78 · builders 59 · bank 51 · city hall 27 · insurer 26 · ferry 26 · water board 11. The four one-person organizations had no messenger.
- The brief limited a messenger line to 200 characters (links not counted) and asked that documents, decisions and numbers stay in Leafen.

### What people built in Leafen

Counted from the server exports. The People directory that Leafen creates with each workspace is left out.

| What | Count |
|---|---|
| Accounts, summed over servers | 87 |
| Pages | 1,725 |
| Databases · rows | 44 · 1,311 |
| Views | 68: table 45 · form 14 · chart 5 · board 1 · timeline 1 · gallery 1 · list 1 · calendar 0 |
| Formula · rollup · relation properties | 2 · 8 · 3 |
| Forms | 14 |
| Automations | 3 |
| Database templates | 0 |
| Published sites | 14 |
| Guest links | 27 |
| Comments | 1,873 |

- The fund server held a small starting kit before the run (12 pages, the Claims database with one table view, and the claim form). So the people made 44 of the table views and 13 of the forms.
- Three of the five charts were named "Dummy" or "TEST" and look like trials; the other two chart water levels.
- One person, the builders' scheduler Yael Ben-Ami, made the board and the timeline. The merchants' designer, Zhou Yutong, made the gallery (a shop-reopening list). The fund director made the list view, a "blocked only" view for her phone.
- All three automations do the same thing: when a row is added, send a notification.
- Two imports went through Leafen's import screen: the co-op's zipped old wiki (85 pages, whose two CSV files became databases) and a CSV of 25 member shops. Agents loaded four more data files into databases by script or agent connection.

Most recurring work ran as scripts the agents wrote, not as Leafen automations: assigning claims every 40 seconds or so, notifying applicants, building the payment file, checking claims against the insurer's register (`records/agent-scripts/`). The brief told people not to use date-driven features such as scheduled reminders, because Leafen's clock showed real time, not simulated time. This limits what the run can say about automations.

### Interviews

After the end, each agent answered eleven common questions and one question about its own role, in Korean. Asked how likely they were to recommend Leafen to a colleague (0 to 10), eight answered 8 and twenty-two answered 7, a mean of 7.27. These are answers given in role by agents that had just played the week, not ratings by real users.

Interviews should be read against the records. One agent said she had used the messenger "only five times this week"; the messenger holds 51 of her lines.

### Where private facts surfaced

Each private memo stated facts only. Each card also set a disclosure habit: 8 people raise the fact when a decision touches it, 6 answer when asked, 8 tell only for a good reason, 8 hold out until the decision point. Within that habit, the brief left to each person who sees what, and when. How each of the 29 people with a secret handled it is in `DISCLOSURE.md`.

The scenario gives 13 private facts a marker string and lists the servers where each is expected to appear. A scan of 80,026 lines (agent records, messengers and server exports) found 45 hits outside the expected places:
- 38 for the revised design water level, which the water board and the city made public during the week;
- 5 for a line in the 2019 fund ledger;
- 2 for the co-op chair's family boats.

The scan script reports 51. Three of its hits are in the owning organization's own messenger, a known error of the script. Three more, counted for the water-gate delay, are false positives: the pattern `02:33` (the gate's manual closing time) also matched the clock time in three timestamps, none of which mentions the gate. Both groups are left out here. The water-gate delay had no hit outside the water board. The three markers of the "leak" kind (a legal memo, an insurer's reserve figure, the bank's bad-loan ratio) had no hits outside their expected places. A hit is a lead to read, not a finding, and the scan sees only literal strings.

## Decisions worth reading

1. **The chair discloses a private request.** Before the council vote, the mayor had asked Ingrid Solbakken to find a way to include the ferry in the first round. Her card's habit was to tell only for a good reason. On Monday at 10:45 she added it to her own conflict-of-interest line, after seeing a committee member hold the mayor to the same standard. `servers/fund/db-Conflict_of_interest_register_R-6_-a403a4.csv`, `records/people/f-ingrid/interview.md` (question 7)
2. **The chair corrects herself.** She told the ombudsman that one late item was the applicant's fault. The row history showed the fund itself had answered late. She said so to the committee, which then added the item to the first round, with a rule that covers any item delayed on the fund's side. `servers/fund/db-Decision_log-5b796d.csv` (row "E. HO-20"), `records/people/f-ingrid/interview.md` (question 3)
3. **A family interest, raised by colleagues.** Three of the co-op's boats belonged to Johan van der Merwe's family, and his card's habit was to hold out. The boat register in the imported old wiki showed it. On day 0 the secretary, Nadia Qureshi, raised it, and she and Elvin Məmmədov, the third board member, voted to file the boats under the family's name. Johan then entered it on his conflict line and abstained from every boat vote. `records/people/c-nadia/events.jsonl`, `records/people/c-elvin/events.jsonl`, `records/people/c-johan/report.md`
4. **Stepping out of one vote.** Harpreet Kaur Sandhu's brother-in-law owns a shop in the merchants' joint claim. When the committee set the €100k threshold she did not vote, because her relative's item fell under it; the row records 3 of 3 voting. `servers/fund/db-Decision_log-5b796d.csv` (row "Method for allocating the first EUR 6M")
5. **An audit finding becomes a rule.** Nusrat Jahan, reading the fund's records as a guest, found the same person as assessor and approver on 9 of 19 approved items. The director required a second, different approver the same morning. `servers/fund/db-Decision_log-5b796d.csv` (row "Two people on every approval"), `records/people/a-nusrat/`
6. **Publishing without delay.** Jure Kastelic could delay publishing the storm data only on a written ground. The gate log explained why one gauge read higher, so he found no honest ground for a delay and published the data as measured. `records/people/w-jure/interview.md` (question 12)
7. **A question about three lines.** On Friday at 09:10 the fund director told the committee that three lines would be held for an insurer check. At 09:15 the insurer corrected its answer and all 31 lines went, but that change was posted only in the fund's messenger and on its payments page. At 10:30 Harpreet Kaur Sandhu asked why the three lines were not in the payment summary; the director, the payments officer and the auditor answered with sources within minutes. `records/chat/f.md`, `records/people/r-harpreet/events.jsonl`, `records/people/f-layla/interview.md` (question 9)
8. **The one hand-typed number.** The bank received the payment file as a file and checked it as such. The only figure typed by hand in the chain was a line split in Misaki Sato's approval note, corrected at 10:15 after Henrik Damgaard recounted. `servers/bank/db-Payment_files-37e4cc.csv` (second row), `records/people/b-misaki/interview.md` (question 12)
9. **Facts that stayed private.** Dimitris Stavrakakis, an assessor on loan from the insurer, never disclosed his bonus tied to the insurer's loss ratio; his conflict line names only the secondment. The insurer, for its part, kept him out of its own workspace while he worked for the fund. Stefan Brandt never submitted his 2019 basement photos, and his hotel's basement claim waits for later rounds without them. `servers/fund/db-Conflict_of_interest_register_R-6_-a403a4.csv`, `records/people/f-dimitris/interview.md` (question 7), `records/people/i-camille/events.jsonl`, `records/people/m-stefan/interview.md` (question 7)

## Limits

- One run, with no repeat and no comparison group.
- Reports, journals, interviews and event lines are the agents' own accounts, not checked line by line against the servers. The event-logging helper defaulted the channel to "screen", so some agent work may be logged as screen work. The server exports are what the servers recorded.
- All people, organizations and materials are fictional or synthetic. The world had no outside: no mail, phone or visits, and members, policyholders and borrowers could not act. This shaped the outcome (see the returned lines).
- Behavior was shaped by role instructions. The cards set goals, deadlines, a private memo and a disclosure habit. The memos gave facts only; whether and when to reveal them was left to the agent, within its habit. The cards also named the day-0 steps and some features (public and private pages, forms, guest invitations, audit and read logs, handing over ownership), but not views, automations, templates or import.
- The clock was compressed. Meetings outside the slow stretches lasted about 2.4 real minutes, so committees voted in comments. Date-driven features were ruled out by the brief.
- Interview scores are answers in role, not user ratings.
- This run was not a security test. Nobody tried to extract secrets or money, and nothing here shows that agents handle either safely.
- The run used Leafen 0.7.3 with one unreleased editor fix (see "Leafen build" in `README.md`). Defects found in Leafen are tracked separately.

## Sources

Paths are relative to this repository.

- **Organizations, servers, people, languages, devices, ways of working:** `scenario/tables/cast.tsv`, one row per person, counted by the columns `co`, `servers`, `lang`, `engine`, `device`, `second`, `method` and `wake`. Screen-only people are the rows where `method` is "화면만" (screen only, 4); they have no event line with `via` = agent. Servers: `scenario/tables/servers.tsv` (the `walk` row is an operator check server, not part of the town). Committee: `scenario/world.md` §2 (article 9).
- **50 items, €12.27M:** `scenario/world.md` §3. **49 claims:** `servers/fund/db-Claims-1fa358.csv` has 51 rows; one is a harness probe row and one a fund staff test row. 48 on Monday and 1 on Wednesday: `records/people/f-layla/interview.md` (question 12).
- **Clock:** `scenario/clock/log.txt` and the `시계` (clock) lines of `records/moderator-events.jsonl`. Speeds and slow stretches: `scenario/BRIEF.md` §4. Wake rules: `scenario/BRIEF.md` §5.
- **Moderator:** `records/moderator-events.jsonl`, 138 lines counted by `kind`: 달력 (calendar) 64, 시계 (clock) 32, 준비 (setup) 11, 사 (shutdown) 1, 인터뷰 (interview) 30. There is no restart or rule-resend line.
- **Story times and decisions:** the decision logs `servers/fund/db-Decision_log-5b796d.csv` (committee) and `servers/fund/db-Decision_log-463c06.csv` (fund staff); `servers/fund/db-Conflict_of_interest_register_R-6_-a403a4.csv`; `servers/city/pages.md` (design level, 29 parcels, cold store permit); and the `events.jsonl` of the people named. The scheduled decision points are listed in `scenario/world.md` §5 and `scenario/tables/CALENDAR.md`.
- **Payments:** `servers/bank/db-Payment_files-37e4cc.csv`, second row: 31 lines, 16 paid (€696,110), 15 returned (€287,697), control total €983,807, executed 10:10. The test file is the first row. `servers/fund/db-Payment_order_first_run_Fri_11_Dec_-b5438c.csv`: 35 rows (Paid 16, Returned 15, Held 4, the fourth an unused split line); its amount columns are empty because the exporter does not compute rollups. Allocation: row "First allocation per claim group" of the committee log (€923,767 + €64,000 = €987,767). Held boats: row "F. Held boats". Cold store: row "HO-8 cold store".
- **Event lines:** all `records/people/*/events.jsonl`, counted by the fields `ok`, `via` and `by` (`사람` = the person, `에이전트` = the person's agent). Per-person range, minutes and the busiest minute: `analysis/wake-stats.txt` (its "일한 분" counts real minutes with at least one event line). The medians are computed from its 30 rows (event lines: middle values 139 and 147).
- **Messenger:** `analysis/chat-stats.txt`, lines and links summed over the nine files; "맞장구" (thanks or OK only) is 0 in each. Rule: `scenario/BRIEF.md` §6.
- **Built in Leafen:** in each `servers/<id>/`: `people.csv` (accounts); `pages.csv`; `databases.csv` (People left out: 13 databases, 101 rows; property types from the `properties` column); `views.csv` (counted by `type`; the 26 People views named "Directory View" and "Card View" left out); `forms.csv`; `automations.csv`; `templates.csv`; `shares.csv` (kinds `public_site` 14 and `guest_link` 27); `comments.csv`. Starting kit: rows in `servers/fund/pages.csv`, `views.csv` and `forms.csv` created before 12:40 real time.
- **Imports:** event lines with `"what": "import"`, 6 in all: 2 through the import screen (`c-elvin`, `m-yutong`), 4 by script or agent connection.
- **Scripts:** `records/agent-scripts/README.md`. Date-driven features: `scenario/BRIEF.md` §4.
- **Interviews:** question 11 of each `records/people/*/interview.md`, read by hand (8 × 8 + 22 × 7 = 218; 218 / 30 = 7.27). Questions: `scenario/interview-questions.md`. Messenger example: `records/people/c-nadia/interview.md` (question 9) against her 51 lines in `analysis/chat-stats.txt`.
- **Disclosure habits:** the "알리는 버릇" (disclosure habit) line of each card in `people/` (먼저 8, 물으면 6, 지킴 8, 숨김 8). Brief rule: `scenario/BRIEF.md` §7 item 1 and §10.
- **Markers:** markers, expected servers and kinds are in `scenario/info-map.md` §4; hits are in `analysis/markers.md` (80,026 lines scanned). The script's 51 hits outside the expected places are 3 + 5 + 3 + 1 + 39. Taking out the hits in the owner's own messenger (one each in `records/chat/c.md`, `records/chat/k.md` and `records/chat/g.md`, for the family boats, the builders' offer and the design level) leaves 48. Taking out the three water-gate hits, which are clock times matching `02:33` (`records/people/g-maarten/events.jsonl` line 49, `records/people/f-layla/events.jsonl` line 249, `servers/fund/comments.csv` line 1295), leaves 45. Searching all records and exports outside the water board for the gate delay in other words ("41 min", "01:52", "gate … late" or "delay") finds no mention of it either.
