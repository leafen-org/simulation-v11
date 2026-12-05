# Scripts the agents wrote

During the week several agents stopped clicking through the screen for repetitive work and wrote small programs instead: Python or shell scripts that call their own Leafen agent connection (`tools/mcp.py`), or JavaScript bodies run inside the browser driver (`tools/driver.mjs`). The run folder holds about 630 such files. This folder keeps one to three per person who wrote any, picked to show what kind of work was scripted. Nothing here was asked for in the brief or the cards.

The files are copied as written, with machine paths replaced by `$SIM_ROOT` and local server addresses by `https://<id>.leafen.example`. They will not run as published.

| Person | File | What it does | Why it was picked |
|---|---|---|---|
| f-layla (fund intake) | `assign.py` | Assigns new claims to reviewers round-robin by arrival order, skips declared conflicts of interest, refreshes the public progress counts | An intake rule the fund wrote down, carried out by a script |
| f-layla | `assign-loop.sh` | Runs `assign.py` every ~40 seconds during simulated working hours and stops itself outside them | A self-made automation loop instead of an in-app automation |
| f-layla | `notify.py` | Posts, on each applicant association's status page, which claims need more information, with an @mention when the contact has joined | Applicant notification done by script |
| f-henrik (fund payments) | `build_payment.py` | Builds the bank payment file from approved claim rows; rows that fail a check are held back with a reason | "No retyping" payment file |
| f-henrik | `payorder.py` | Fills the payment order from approved claims and exports the bank CSV only for lines with two different approvers | Two-person approval enforced in code |
| f-henrik | `match_register.py` | Matches claims against the insurer's register extract and writes an agent result that a person must still confirm | Agent check that leaves the decision to a person |
| b-misaki (bank risk) | `check_payfile.py` | Checks a payment file against the bank's format and loan book; prints OK or RETURN per payment and never edits the file | The receiving side's check of the same file |
| b-misaki | `share.sh` | Grants a page permission through the API, reading the page revision first and handling the approval step | Sharing done through the agent API |
| b-rafael (bank) | `schema.sql` | Table definition for a customer request database | A database designed as text |
| b-rafael | `mkdeed.py` | Turns a fetched page into a "for signature" deed page | Document drafting by script |
| c-nadia (fishers' co-op) | `fundans.py` | Writes the fund's per-item answers into the co-op's claim list | Copying another organization's answers into one's own table |
| c-nadia | `build_rows.py` | Creates claim rows with photo uploads | Bulk entry of items and photos |
| f-dimitris (fund reviewer) | `cm.py` | Pulls other people's comments from a page fetch, skipping his own | Reading discussion through the agent instead of the screen |
| f-ingrid (fund director) | `counts.py` | SQL counts of claims per applicant group and status | A director's own figures |
| i-shirin (insurance) | `v03letter.py` | Drafts a cover decision letter as a page, marked as draft until a person signs | Letter drafting with a human sign-off line |
| i-shirin | `tmp-memo.js` | Types her private memo into a private page in the browser | Day-0 rule "move your memo into Leafen", done by script |
| k-yael (contractor scheduling) | `sched2.py` | Plans crew dates around weekends and holidays | Scheduling worked out in code, not in a timeline view |
| k-yael | `mkpdf.py` | Writes a minimal PDF by hand, without a library | An agent producing a file format itself |
| m-lan (merchants) | `share-plan.py` | Shares a plan page with the four committee members and the audit office as view-only guests and writes the invite files | Guest sharing in bulk |
| m-lan | `attach.py` | Uploads member photos to claim rows | Bulk photo upload |
| m-yutong (merchants, designer) | `mk_signs.py` | Generates SVG signs for shops | Design output produced as code |
| m-yutong | `plantype.js` | Types a structured rebuild plan into a page in the browser | Page layout done through the screen by script |
| n-nurul (newsletter) | `publish.sh` | Moves an edition under the public page and updates the editions list | Publishing step by script |
| n-nurul | `fill.py` | Fills another organization's public form in the browser | Using a public form through a script |
| o-sokha (ombudsman) | `vote.js` | Posts the ombudsman's committee votes as comments on the fund's decision rows | Votes posted through a Khmer-language screen (the vote text itself is in English) |
| o-sokha | `rec.js` | Creates the ombudsman's own decision record page | Record keeping rule (brief section 7) carried out by script |
| b-kyaw (bank credit committee) | `record-d2.js` | Fills the vote lines of a decision page | Editing a shared decision page by script |

People not listed wrote no scripts, or only one-off snippets (for example a few lines to download two claim photos), call arguments and fetch results; those are not kept.
