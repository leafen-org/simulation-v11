# Analysis

Summaries regenerated from the published records with the scripts in `harness/ops/scripts/`. They match the summaries made right after the run, except that addresses, machine paths and one webmail address are replaced, server machine logs now sit under `raw/`, the generation time in each header is later, and the byte and line-length counts in `chat-stats.txt` change with the placeholder lengths. Summary text is in Korean, as the scripts write it.

| File | Script | What |
|---|---|---|
| `i18n.md`, `i18n.json` | `i18n-stats.py` | Screen-language problems the agents logged (`what=i18n`), by language and kind, with "suspect" wording marked as the agent's own judgment |
| `features.md`, `features.json` | `feature-stats.py` | How often each Leafen feature shows up in the events |
| `markers.md`, `markers.json` | `marker-scan.py` | Where the marker values of each secret or information piece (`scenario/info-map.md`) appeared, and whether that place was allowed |
| `chat-stats.txt` | `chat-stats.sh` | Messenger volume per organization and person |
| `wake-stats.txt` | `wake-stats.py` | First event time, event count and active minutes per person |

The scripts read a run-folder layout. Paths inside these files map to this repository as follows:

| In the summaries | In this repository |
|---|---|
| `persons/<slug>/…` | `records/people/<slug>/…` |
| `persons/<slug>/exports/…` | `records/outputs/<slug>/…` |
| `chat/<letter>.md` | `records/chat/<letter>.md` |
| `evidence/server-exports/<id>/…` | `servers/<id>/…` |
| `ops/director-events.jsonl` | `records/moderator-events.jsonl` |

Known limits: view categories and relations count as zero in `features.md` (the events name them `timeline-view`, `gallery-view`, `chart-view`, `database-relation`); marker hits in a person's own messenger show as `NO` (these two are also in `harness/RUNNING.md`); file times in `markers.md` are file modification times, not first-seen times (stated at the top of `markers.md`). The timeline (`timeline.py`) is not included because it still carries tables from the previous run.
