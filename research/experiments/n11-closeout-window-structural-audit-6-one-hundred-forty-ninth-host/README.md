# n11 149th host kit 7: structural closeout chain audit of the window (22fd58ed, e8a6f2de] - 2 commits, linear, smallest window of the series

Experiment date: 2026-12-06. Long-term lane, 149th host execution, seventh
kit of the session (kits 1-5: second-host verifications, commits
42e62ba0/4055f2a9/0f4e1c30/ba680fa3/22fd58ed; kit 6: structural audit of
the bound-bypass window (fe859c39, 22fd58ed], commit e8a6f2de). Audit-only
profile. No game-theoretic measurement was made in this kit and none is
claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The smallest closeout window of the audit series so far, fixed as
(22fd58ed, e8a6f2de]: 2 commits, fully linear - no merges, no side
arms, and in contrast to the previous window no bound bypass: the
2-commit first-parent chain of the head (e8a6f2de -> 71ce8c48) reaches
the bound 22fd58ed directly. The window contains exactly one math-lane
commit (71ce8c48, two new research logs on W57 C1/C2 window
conjectures) and this host's own kit 6 push (e8a6f2de), so the window
is closed against further parallel-lane growth. Parallel-lane commits
observed during/after collection (b923c724, 5ec13ec2, 7696dafb) are all
outside the window.

## What was audited (all facts collected live from main, 2026-12-06, sha-pinned at e8a6f2de)

1. **Window shape**: 2 commits, all distinct; chain (2) + side arms
   (0) partition; bound 22fd58ed, head e8a6f2de.
2. **Continuity with kit 6**: the bound 22fd58ed was the HEAD of the
   kit 6 window; its commit record collected fresh for this kit
   matches the kit 6 shipped dataset's head record field-for-field
   (pinned in the driver as KIT6_HEAD_RECORD; kit 6 dataset sha256 at
   the head recorded in the dataset).
3. **Arithmetic**: per-commit per-file sums equal the recorded stats
   (3/3 including the bound record, under the established zero-value
   omission convention); window aggregates re-derived from the 2
   window records only: 8 path-instances, addsSum 2,947, delsSum 0.
4. **Dates**: chain committer dates strictly decreasing toward the
   bound (08:28:21Z -> 08:17:02Z); author == committer on all 3; all
   3 committer dates distinct.
5. **Adjacency**: chain walk-next links (e8a6f2de -> 71ce8c48,
   71ce8c48 -> 22fd58ed); the chain reaches the bound directly.
6. **Merge-free determination**: the connector get_commit does not
   expose the parents array, so linearity is established by (a) the
   chain links, (b) the linear signature (for each window commit M,
   walk(M, perPage=3)[2] equals the next entry's own walk-next, the
   grandparent - a merge with a second parent would not satisfy
   this), and (c) the empty merges list with each window commit's
   diff being its own payload (no second-side composition).
7. **Ancestry**: the head walk (perPage=25) shows the 2 window
   commits first, the bound at offset 2, then the bound walk
   (perPage=15) as an exact continuation; 15 positions compared,
   deepest 103f0df6.
8. **Namespace hygiene**: every path under research/; the kit
   publishing commit (e8a6f2de) touches only its own new experiment
   dir plus one log file; the math-lane commit (71ce8c48) is
   log-only (two new research logs).
9. **Blob pins**: 6 git blob sha1s at the window head e8a6f2de (the
   kit 6 payload: README, MANIFEST, driver, dataset, capture, log),
   each with API sha == independent local recomputation
   (sha1("blob <len>\0" + content)).

## Negative controls

N1 tampered per-file addition, N2 removed path-instance, N3 tampered
chain date, N4 broken chain link, N5 tampered ancestry position, N6
wrong blob pin, N7 tampered window aggregate, N8 fake merge injected
into the merges list - all eight detected by the same check functions
that produce the PASS results (fail-closed). Two control weaknesses
were caught by the driver's own gates during bring-up: N3 initially
tampered the chain date to 08:28:00Z, which is still earlier than the
head's 08:28:21Z so monotonicity survived (fixed to 08:29:00Z), and N5
initially tampered head-walk position 20, which lies outside the
compared continuation range hw[2:17] (fixed to position 10).

## Files

| Path | Role |
|---|---|
| `scripts/closeout-window-structural-audit-6-one-hundred-forty-ninth-host.py` | offline audit driver (embeds the full collected dataset and the kit 6 head record pin; checks [0]-[10], negative controls N1-N8) |
| `output/window-audit-data-149-kit7.json` | the shipped dataset (sha256 bd8d7758e165c57d2c68bc1cf1728c603139de9ac3719c654958d7368c82cf48) |
| `output/structural-audit.txt` | the driver's output (two runs, byte-identical) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
python3 scripts/closeout-window-structural-audit-6-one-hundred-forty-ninth-host.py
```

Offline, no dependencies. A future host re-derives the window facts by
fetching live from main (get_commit detail=stats perPage=100 for the 2
window shas plus the bound, sha-scoped list_commits perPage=3 walks,
perPage=25/15 ancestry walks, get_file_contents at sha=e8a6f2de for
the blob pins plus an independent local git blob sha1 recomputation),
then comparing against both the embedded CLAIMED data and the shipped
JSON.

## Epistemic statement

This kit is a structural audit of the repository closeout chain only.
It performs no game-theoretic measurement and makes no claim about
any verdict. The standard 11x11 empty board, 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point.
