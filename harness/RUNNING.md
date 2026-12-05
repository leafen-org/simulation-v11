# Running the simulation again

This folder holds the scripts that ran the v11 simulation on 2026-12-05. They are published as they were used, with machine paths replaced by environment variables and a few operator-only parts removed. Comments in the scripts are in Korean, and some of them point to internal planning notes that are not published.

**Results will differ every time.** The agents are language models, wake times are jittered on purpose, and the clock runs in real time. Use the **latest Leafen release**: the original run used Leafen 0.7.3 with one unreleased editor fix (an image built from development commit `8028a7ac91`, version string `0.7.3-dev`; see "Leafen build" in the top-level `README.md`), and defects that were fixed after that will not show up again.

## What one agent is

Each of the 30 people is one long-running agent session. An agent knows only:

- `BRIEF.md` — the common rules (`scenario/BRIEF.md`; the agents received it in Korean),
- its own card `persons/<slug>.md` (`people/<slug>.md` in this repository),
- its own private folder `private/<slug>/` (`materials/<slug>/`), the city notice board `public/board.md`, its invite files, its organization's messenger file,
- the lines the moderator's clock appends to `persons/<slug>/moderator.md` — the person's own calendar (deadline reminders and meeting starts) and, at the end, the interview.

Nothing else is sent to an agent. The moderator does not hint, decide or play other parties (`scenario/MODERATOR.md`, sections 0-3).

## What you need

- macOS or Linux with `zsh`, `curl`, `lsof`, Python 3 (with `Pillow` 10.1 or later and `python-docx` for the material generators), Node.js, Docker.
- A Leafen release image (`LEAFEN_IMAGE`, for example `ghcr.io/leafen-org/leafen:<version>`) and the Leafen CLI on `PATH` as `leafen` in the agent sessions' environment (or set `LEAFEN_CLI` there). Only `tools/secret.sh put` uses the CLI, and the agents run it, not the operator.
- An agent runner that can keep 30 sessions alive for about four to five hours. Each session needs a shell and file access in the run folder, and must be able to (a) schedule its own next wake-up and (b) be woken when a background command it started exits (`tools/wait-until.sh` and `tools/inbox-watch.sh` rely on this). Give the sessions no connectors or tools that reach real accounts or services.
- Machine headroom for nine Leafen servers (512 MB to 1.5 GB each, `scenario/tables/servers.tsv`) and up to 36 headless browsers.

## Steps

All commands assume the repository root as the working directory.

### 1. Assemble a run folder

```zsh
export SIM_ROOT=$PWD/run/main-30          # any empty folder; world.md and info-map.md go one level above it
mkdir -p "$SIM_ROOT/ops"
cp -R harness/ops/scripts "$SIM_ROOT/ops/"
cp -R harness/tools "$SIM_ROOT/"
cp harness/package.json "$SIM_ROOT/"
(cd "$SIM_ROOT" && npm install && npx playwright-core install chromium webkit firefox)
cp scenario/BRIEF.md scenario/MODERATOR.md "$SIM_ROOT/"
cp scenario/interview-questions.md "$SIM_ROOT/ops/interview.md"
cp scenario/world.md scenario/info-map.md "$SIM_ROOT/.."
```

The agents received `BRIEF.md` with the run folder's absolute path and without the "Published copy" note at the top. Restore that in the copy:

```zsh
python3 -I - "$SIM_ROOT/BRIEF.md" "$SIM_ROOT" <<'PY'
import sys
p, root = sys.argv[1:3]
t = open(p, encoding='utf-8').read().replace('$SIM_ROOT', root)
t = '\n'.join(l for l in t.split('\n') if not l.startswith('> Published copy.')).replace('\n\n\n', '\n\n', 1)
open(p, 'w', encoding='utf-8').write(t)
PY
```

Then generate the cards, tables, materials, photos, calendar and person folders:

```zsh
S=$SIM_ROOT/ops/scripts
python3 -I $S/make-cards.py        # persons/*.md, private/*/memo.md, ops/cast.tsv, roster.tsv, servers.tsv, tools/servers.json
python3 -I $S/make-materials.py    # private/ and public/ text and CSV materials
python3 -I $S/make-photos.py       # 114 synthetic photos (fonts differ outside macOS)
python3 -I $S/make-zip-docx.py     # the old wiki export zip and the 2019 handbook docx (after make-photos.py: the handbook embeds example photos)
python3 -I $S/make-calendar.py     # ops/calendar.tsv and ops/CALENDAR.md (64 calendar lines)
python3 -I $S/make-person-dirs.py  # persons/<slug>/ with tool copies, env.sh, nine messenger files
python3 -I $S/paper-check.py       # consistency check of cards, memos, calendar and numbers
```

The published `tools/servers.json` and `scenario/tables/servers.tsv` show placeholder addresses (`https://<id>.leafen.example`). The generators write the real local addresses (`http://<name>.localhost:194xx`).

### 2. Image and servers

```zsh
LEAFEN_IMAGE=ghcr.io/leafen-org/leafen:<version> zsh $S/pull-image.sh
zsh $S/servers-up.sh fund city water ins bank comm build audit press
```

Each server listens on loopback only. Eight servers stay before first setup; their one-time setup links are written to `invites/<admin>-from-operator-<id>.txt` for the person who sets them up on day 0. The fund server is prepared by the operator:

```zsh
zsh $S/setup-own.sh fund 'Fund setup account'
python3 -I $S/fund-skeleton.py --probe
python3 -I $S/handover-invites.py fund
```

Dry run on a throwaway `walk` server. `preflight.sh` expects it: it checks for `ops/run/walk-passed`, which `dry-check.sh pass` writes. Run `zsh $S/dry-check.sh auto` (it starts the `walk` server), do the steps `zsh $S/dry-check.sh manual` lists, then `zsh $S/dry-check.sh pass`. After `pass`, run the clean-up commands it prints (the walk container and volumes, its key and the three walk invite files); `preflight.sh` fails on any extra file in `invites/`. To skip the dry run, `touch $SIM_ROOT/ops/run/walk-passed` instead.

### 3. Check and start

```zsh
zsh $S/preflight.sh          # every line must be OK
zsh $S/day-clock.sh day0
```

Start all 30 sessions at once, without gaps. Working directory: `$SIM_ROOT`. Same model and settings for all; the original run used Claude Opus 5.5 (`claude-opus-5-5`) for all 30 sessions. First instruction, in loop mode:

> You are the person in persons/<slug>.md. Read only BRIEF.md and your own card, then start.

Context given to every session: this is a fictional simulation; 30 synthetic people live the first week (Monday to Friday) of a recovery fund after a storm surge in a fictional port city, over about four to five real hours; all people, organizations, servers and materials are synthetic; use only the files in this folder and the local Leafen servers in `tools/servers.json`; nothing reaches real people, real services or mail; no one was hurt, there is property damage only.

The slugs are the first column of `ops/cast.tsv`.

Right after all 30 are running (this is T0):

```zsh
python3 -I $S/handover.py --watch --minutes=90 fund > $SIM_ROOT/ops/run/handover.log 2>&1 &
zsh $S/day-clock.sh start 28 3.3
```

The clock gives day 0 28 real minutes, then runs Monday to Friday 08:00-18:00 CET only: one simulated hour is 3.3 real minutes, nine decision windows run slower (one hour is 7 minutes), nights take 1.5 minutes. The whole week takes about 263 minutes. In the original run the base speed was changed once, on Monday, to 2.4 minutes per simulated hour (`records/moderator-events.jsonl`).

### 4. While it runs

Every 15 minutes:

- `python3 -I $S/outside-scan.py` — finds people who wrote that they did something outside Leafen and the messenger (a call, a mail, a visit). The only response is to resend the rule line from `MODERATOR.md` 3.3 with `say.sh`. Results are never edited.
- Session health (`MODERATOR.md` 3.4): a session that has not touched `state.md` or `events.jsonl` 3 real minutes after its planned wake, during its working hours, is restarted under the same name with: "You are the person in persons/<slug>.md. Read BRIEF.md, your card, state.md, report.md and the last section of journal.md, then continue."
- To watch: `python3 -I $S/wake-stats.py`, `zsh $S/chat-stats.sh tail 5`, `tail $SIM_ROOT/ops/director-events.jsonl`.

Server faults are fixed silently and logged as a `kind 안` event with `zsh -c "source $S/lib.sh; event 안 '<what, when, how long>'"`; no message goes to the people (do not use `say.sh` for this: it also writes to the people's `moderator.md`).

### 5. End and evidence

1. The clock writes '끝' (end). Sessions save their report, journal and state. `zsh $S/stop-all.sh reports` lists the last save per person.
2. Interviews: run the snippet in `MODERATOR.md` 8.3; answers land in `persons/<slug>/interview.md`.
3. `zsh $S/stop-all.sh servers` (stops, does not delete).
4. Copy each stopped server's database files from its `/data` volume to `$SIM_ROOT/ops/run/db-copy/<id>/` (the original run used `data.db` and its side files; add `--context $DOCKER_CONTEXT` to `docker` if you use one), then export:

```zsh
for id in fund city water ins bank comm build audit press; do
  mkdir -p $SIM_ROOT/ops/run/db-copy/$id
  docker cp leafen-v11-$id:/data/. $SIM_ROOT/ops/run/db-copy/$id/
done
for id in fund city water ins bank comm build audit press; do
  python3 -I $S/server-export.py $SIM_ROOT/ops/run/db-copy/$id $SIM_ROOT/evidence/server-exports/$id $id $SIM_ROOT/ops/cast.tsv
done
python3 -I $S/marker-scan.py --exports $SIM_ROOT/evidence/server-exports
python3 -I $S/i18n-stats.py
python3 -I $S/feature-stats.py
python3 -I $S/wake-stats.py > $SIM_ROOT/evidence/wake-stats.txt
zsh $S/chat-stats.sh > $SIM_ROOT/evidence/chat-stats.txt
```

The database copies hold accounts, password and key hashes and sessions. Do not publish them. The exports still hold values that should not be published as they are: invitation links, public form keys, uploaded-file ids, agent connection request ids and container IP addresses. Mask those before publishing the exports, as was done for this repository (see "What was changed for publication" in the top-level `README.md`).

## Known limits of these scripts

- They were written for one machine (macOS, zsh, a Docker context); expect small fixes elsewhere.
- `timeline.py` still carries the piece and climax tables of the previous run (v10); its clock regex does not read `days/log.txt`, so messenger lines get no real time.
- `feature-stats.py` counts the view categories and relations as zero, because v11 events name them `timeline-view`, `gallery-view`, `database-relation` and so on.
- `marker-scan.py` files messenger hits under the organization letter instead of the server id, so marker hits in a person's own messenger show as `NO`.
- `outside-scan.py` drops a line when a negation word is within 40 characters, so it can miss a claim.
- `make-photos.py` looks for macOS system fonts and falls back to a default font.
