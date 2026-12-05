# Leafen simulation v11: data and harness

On 5 December 2026, 30 AI agents each played one fictional person through one working week of a fictional town. The town is Marrenhaven, a port city hit by a storm surge. A recovery fund has five days to pay out its first money. Thirteen fictional organizations take part, sharing nine self-hosted Leafen servers: the fund, city hall, the council's finance committee, the ombudsman, a ferry company, the water board, an insurer, a bank, a fishers' co-op, a merchants' association, a builders' co-op, the audit office and a local newsletter.

The simulated week (a day 0 setup Sunday, then Monday to Friday office hours) took about four real hours. Each person worked in their own screen language (30 languages, neither Korean nor English), on a desktop browser or an emulated phone or tablet. All 30 used the Leafen screens; 26 of them also used their own agent connection to Leafen (MCP), and four (`b-kyaw`, `f-selin`, `m-yutong`, `o-sokha`) worked through the screens only, as their cards said. All 30 agents were the same model, Claude Opus 5.5 (`claude-opus-5-5`), with the same settings. The question was how people and their agents get this kind of work done in Leafen, and where Leafen helped or got in the way.

**All people and organizations are fictional.** All materials (ledgers, registers, photos, an old wiki export, letters) are synthetic. No one was hurt in the story; it is about property damage only.

## What is here

| Folder | What |
|---|---|
| `SUMMARY.md` | A short summary of the run: setup, what happened, measured counts, decisions worth reading, limits, with sources |
| `DISCLOSURE.md` | How each of the 29 people with a secret handled it, by disclosure habit: the summary table and one row per person, with quotes and file lines |
| `scenario/` | The world (`world.md`), the information map with marker values (`info-map.md`), the common brief every agent read (`BRIEF.md`), the moderator rules (`MODERATOR.md`), the interview questions, the tables of people, servers, calendar lines and materials, the public notice board, and the clock log |
| `people/` | One card per person: role, organization, goals, situation, secret, habits, decision points |
| `materials/` | Each person's private materials: a memo and synthetic files and photos |
| `records/people/<slug>/` | What each agent wrote: `events.jsonl` (one line per action), `report.md` (daily report), `journal.md` (first-person diary), `interview.md` (end interview), `moderator.md` (the calendar lines and interview it received), `state.md` (its last saved state) |
| `records/screenshots/<slug>/` | The screenshots each agent took while it worked (see below) |
| `records/chat/` | The nine organization messengers |
| `records/moderator-events.jsonl` | Every moderator action, with time and reason |
| `records/outputs/` | Files the agents exported or produced: Markdown, CSV, JSON and SVG, and the PDFs, images and archives (quotes, invoices, signed letters, posters, synthetic photos; a few are crops of Leafen pages) |
| `records/agent-scripts/` | A selection of scripts the agents wrote for themselves, with notes |
| `servers/<id>/` | What the people built in each Leafen server, exported from a copy of the stopped server's database: pages (`pages.md`), comments, database rows, views, forms, shares, people. `INDEX.md` lists counts |
| `servers/<id>/raw/` | Server machine logs, kept for reference: audit log, activity, page history, page visits, sign-in log |
| `analysis/` | Summaries regenerated from these records: screen-language problems, features used, marker values, messenger volume, wake statistics |
| `harness/` | The scripts that ran the simulation, and how to run it again (`harness/RUNNING.md`) |

Languages: this README, `SUMMARY.md`, `DISCLOSURE.md` and the other notes are in English. The agents were instructed in Korean, so these are in Korean: the scenario documents (`world.md`, `info-map.md`, `BRIEF.md`, `MODERATOR.md`, the interview questions), the cards in `people/`, and in each `records/people/<slug>/` the daily report (`report.md`), the end interview (`interview.md`), the moderator's calendar lines and interview request (`moderator.md`) and, mostly, the saved state (`state.md`); so is the moderator log `records/moderator-events.jsonl`. As the brief asked, these are in English: the private memos and other materials, the journals (`journal.md`), the messenger lines, the `summary` of every event line (its `sim` and `by` fields are Korean), the agents' outputs and scripts, and almost everything the agents wrote inside Leafen. The screenshots show Leafen in each person's own screen language. Nothing was translated.

Times: `ts` and `created KST` fields are the real wall-clock times of the run, in the operator's time zone (UTC+9). `sim` fields are simulated times in the town (CET).

## How it ran

- One agent per person. An agent read only `BRIEF.md`, its own card and its own folders. It woke itself at intervals set on its card, and earlier when a deadline came near or a Leafen notification arrived.
- The moderator ran only the clock and each person's calendar lines (deadline reminders and meeting starts). It sent no hints and played no outside party. Had an agent written that it did something outside Leafen and the messenger (a call, a mail), the moderator would have resent the brief's rule line; that did not happen in this run. The moderator log (`records/moderator-events.jsonl`) holds 64 calendar lines, 32 clock events, 11 setup events, 1 shutdown and 30 interview requests. Every agent answered the end interview.
- The cards gave every person goals, a situation, a secret, habits and their decision points for the week. Apart from the day-0 setup steps (opening or joining a server, inviting colleagues, moving the private memo to a private page and, for some, a public page, a form test, turning on logs or handing over ownership), they gave no step-by-step task list, and they did not name features such as views, automations, templates or import. Which Leafen features were used was up to the agents.

## Limits

- This is one run. There was no repeat and no comparison group.
- Reports, journals, interviews and event lines are the agents' own accounts. Event lines were written by the agents and are not checked against the servers line by line. The server exports and machine logs are what the servers recorded.
- Behavior was shaped by role instructions: each card set goals, deadlines, secrets and habits.
- The run used Leafen 0.7.3 with one unreleased fix (see "Leafen build" below). Some problems the agents ran into have been fixed since.
- Some files were edited for publication; see below. A summary of the run is in `SUMMARY.md`.

## What was changed for publication

- Local server addresses became `https://<id>.leafen.example` (paths kept, so page ids still link records to server exports). Machine paths became `$SIM_ROOT/…` or `<path>`.
- Invitation tokens became `#invitation=<removed>`, public form keys `lfm_<removed>`, uploaded-file ids `file-upload://<removed>` and `"fileId": "<removed>"`, agent connection request ids `ldr_<removed>`, the container network address `<docker-host>`, and one webmail address that the product suggested in a share box `<name>@gmail.com`.
- In file names and operator notes, the operator's internal role name was replaced with "operator" (for example `invites/<slug>-from-operator-<server>.txt`).
- In `BRIEF.md` and `MODERATOR.md`, lines about the operator's machine, other services and resource checks were reworded or removed; each file says so at the top. The harness scripts read paths from environment variables, and the image is now pulled from a release instead of built locally.
- Agent-written text was not edited beyond the replacements above. Names were not changed.
- Not included: browser profiles, agent keys, passwords, invite files and database copies. The PDFs, images and archives among the agents' outputs were each looked at before inclusion.
- Screenshots: 16 of the 1,671 were edited, each with a grey box over values of the kinds replaced in the text, or over webmail addresses Leafen suggested. Invitation tokens in links: `a-nusrat/ins-form-filled.png`, `c-nadia/thu-guestlink-made.png`, `f-layla/d0-guest-link-made.png`, `f-layla/d0-nusrat-link.png`. Public form keys: `f-layla/d1-photoform-public.png`, `n-nurul/w3-audit-form2.png`, `o-sokha/d0-56-public-link.png`. Agent connection codes: `g-aigerim/d0-agent-more.png`, `i-camille/d0-agent-ways.png`, `k-musa/day0-agent3.png`. Device pairing codes: `b-rafael/agent-3.png`, `r-harpreet/city-agent-code.png`. Webmail addresses that Leafen's share box suggested from a typed name (such as `<name>@gmail.com`): `a-nusrat/d0-invite.png`, `f-layla/d0-room-share.png`, `o-sokha/d1-13-invite-johan.png`, `v-nikola/share-maarten.png`. No screenshot was left out. Local server addresses (`http://<name>.localhost:194xx`), page ids and the container network address are shown as they were.

## Notes on the data

- Screenshots: the `shot` field in `events.jsonl` (`shots/<file>` or `persons/<slug>/shots/<file>`) and the `shots/…` paths in reports name files that are in `records/screenshots/<slug>/<file>`. Some other image and zip paths in reports and `state.md` files point to working files that are not in this repository.
- The server exports come from the harness's `server-export.py`. Its headers and labels in `INDEX.md` and `pages.md` are in Korean (워크스페이스 workspace, 부모 parent, 종류 kind, 휴지통 trash, 만듦 created, 마지막 고침 last edited). It does not compute rollups, so rollup columns are empty; for example the amounts in the fund's payment order table (`servers/fund/db-Payment_order_first_run_Fri_11_Dec_-b5438c.csv`) look blank. It cuts page text after 20,000 characters (one page, in `servers/bank/pages.md`, marked `…(잘림)`) and some JSON fields in `views.csv` and `shares.csv` after a few hundred characters. The trash field in `pages.md` and `pages.csv` does not show rows moved to a database's trash; for those, see `_row trashed` in the `db-*.csv` files.
- In the fund's claims table, the row `v11-probe-claim probe` (intake number 1, trashed) is the harness's own test answer to the public claim form, sent and trashed during setup before the agents started (`fund-skeleton.py --probe`). The fund's agents saw its intake number HO-1 but could not trace the row (`servers/fund/pages.md`, section "Numbering (R-3)").
- Placeholders: `<removed>` marks a value taken out (an invitation token, a public form key, an uploaded-file id or a connection request id). `https://<id>.leafen.example` is a server address, where `<id>` is the server id in `scenario/tables/servers.tsv`; these addresses do not resolve. `$SIM_ROOT` is the run folder on the operator's machine (see `harness/RUNNING.md`), `<path>` another machine path and `<docker-host>` the container network address.

## Screenshots

`records/screenshots/<slug>/` holds the 1,671 screenshots the 30 agents took while they worked (1,644 PNG and 27 JPEG, about 300 MB). They are the agents' own captures, kept with the file names the agents gave them, and show Leafen in each person's own screen language, on a desktop browser or an emulated phone or tablet. The 27 JPEG files in `f-oksana/` are views of synthetic claim photos.

Before publication, the text in every image was read with on-device text recognition (Apple Vision) and searched for anything from outside the run: machine paths, the operator's names and addresses, real-looking email addresses, tokens, keys and passwords, other accounts or services. The recognized text was also compared with the run's known secret values (passwords, keys, invitation tokens). A sample of 40 images across people, devices and days, and every image in which the search found a token, a code, an IP address or a webmail address, were looked at by eye. Apart from the webmail addresses Leafen suggested (listed above), nothing from outside the simulation was found: the images show the run's own Leafen servers and Leafen's own interface, including its text about agent products such as Claude Code and Codex and about importing from Notion, the sample tasks on a new home page, and the animal names it gives unnamed guests. The 16 edited images are listed under "What was changed for publication" above.

## Leafen build

The run used a Leafen image built on 5 December 2026 from development commit `8028a7ac91` (version string `0.7.3-dev`). Compared file by file with the `v0.7.3` release tag, its source differs only in four files of the page editor (`web/src/components/editor/`): a fix, not yet in a release, for the "/", "+" and ":" menus while an input method is composing in WebKit browsers. No published release contains exactly this build; the nearest is [v0.7.3](https://github.com/leafen-org/leafen/releases/tag/v0.7.3).

## Running it again

See `harness/RUNNING.md`. Use the latest Leafen release. Results will differ from this run: the agents are not deterministic, wake times are jittered, and defects fixed since the original build will not appear again.

## License

- Code in `harness/`: MIT (`LICENSE`).
- Everything else (scenario, cards, materials, records including the agent-written scripts and the screenshots, server exports and analysis): [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
