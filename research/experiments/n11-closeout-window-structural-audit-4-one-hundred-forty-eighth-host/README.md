# n11 148th host kit 5: structural closeout chain audit of the window (23801146, fe859c39] - 15 commits, 4 merges

Experiment date: 2026-12-06. Long-term lane, 148th host execution, fifth
kit of the session (kit 1: second-host verification of the 147th kit 1,
commit 2ccc042c; kit 2: second-host verification of the 147th kit 3,
commit 23801146; kit 3: merge-aware structural audit of (451ff71a,
23801146], commit 674a23c2; kit 4: second-host verification of the
147th kit 2, commit fe859c39). Audit-only profile. No game-theoretic
measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758, 14103, 16513
included) are UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the chain
owner, nodes/wall_s are df-pn bookkeeping.**

## Scope

The second merge-bearing closeout window of the audit series, fixed as
(23801146, fe859c39]: 15 commits = a 10-commit first-parent spine plus
5 side-arm commits, with 4 merge commits (the previous window had 3).
The window head fe859c39 is this host's own kit 4 push, so the window
is closed against further parallel-lane growth.

## What was audited (all facts collected live from main, 2026-12-06)

1. **Window shape**: 15 commits, all distinct; spine (10) + side arms
   (5) partition; bound 23801146, head fe859c39.
2. **Arithmetic**: per-commit per-file sums equal the recorded stats
   (15/15, per-file deletions derived as changes - additions under the
   established zero-value omission convention); window aggregates
   re-derived from per-file data: 106 path-instances, addsSum 14,744,
   delsSum 15.
3. **Dates**: spine committer dates strictly decreasing toward the
   bound (07:59:21Z -> 07:34:16Z); author == committer on all 15; all
   15 committer dates distinct.
4. **Adjacency**: non-merge spine walk-next links, side-arm links
   (0f4e1c30 -> c2ffea74, 4055f2a9 -> 17ede095, 42e62ba0 -> 07d6cacf,
   674a23c2 -> 80e5564e, 80e5564e -> 23801146), and the bound link
   (0cd1084c -> 23801146).
5. **Merge characterization x4** (merge-aware methodology of kit 3):
   both parents visible in walk(M, perPage=3); the merge diff equals
   the second-parent side's net per-file changes vs the common
   ancestor, re-derived from the side commits' own records; content
   probes (a second-side file absent at the first parent, present at
   the second side, present at the merge, byte lengths equal) - 4
   probes, all consistent. In this window walk-next happens to be the
   FIRST parent for all 4 merges (unlike kit 3's 437caaa6), so the
   first-parent determination rests on the diff signature and probes:
   - 07d6cacf = merge(first 0cd1084c, second-side 80e5564e -> 674a23c2
     from 23801146): diff +3357/-2, 24 files == 80e5564e (+997/-2, 18)
     + 674a23c2 (+2360/-0, 6)
   - 50493fa5 = merge(first d3a6bf70, second-side 42e62ba0 from
     07d6cacf): diff +376/-0, 5 files == 42e62ba0
   - c2ffea74 = merge(first 103f0df6, second-side 4055f2a9 from
     17ede095): diff +1293/-0, 6 files == 4055f2a9. Both parents
     (103f0df6, 4055f2a9) have the SAME parent 17ede095 - a
     concurrent-push fork resolved by the merge.
   - 43e45348 = merge(first 947a0bdf, second-side 0f4e1c30 from
     c2ffea74): diff +1420/-0, 6 files == 0f4e1c30. Both parents have
     the same parent c2ffea74 - the same concurrent-push pattern.
6. **Ancestry**: the head walk (perPage=25) contains the bound walk
   (perPage=15) as an exact prefix at offset 15; 10 positions compared,
   deepest bf3e4eeb.
7. **Namespace hygiene**: every path under research/; each of the 5
   kit-publishing commits (fe859c39, 674a23c2, 42e62ba0, 4055f2a9,
   0f4e1c30) touches only its own new experiment dir plus one log
   file; the math-lane commits (947a0bdf, 103f0df6, 17ede095,
   d3a6bf70, 0cd1084c, 80e5564e) touch existing dirs as disclosed
   in-place updates; at most 2 experiment dirs per commit.
8. **Blob pins**: 11 git blob sha1s at the window head fe859c39 (this
   kit 4's five payload files, the three 149th-host kit READMEs, the
   148th kit 3 README, and the K1731/K1716 knowledge items), each with
   API sha == independent local recomputation
   (sha1("blob <len>\0" + content)).

## Negative controls

N1 tampered per-file addition, N2 removed path-instance, N3 tampered
spine date, N4 broken side-arm link, N5 tampered merge diff signature,
N6 tampered ancestry position, N7 wrong blob pin, N8 tampered window
aggregate - all eight detected by the same check functions that
produce the PASS results (fail-closed). Two driver bugs were caught by
the driver's own gates during bring-up: the c2ffea74 common ancestor
was initially mis-recorded as 50493fa5 (correct: 17ede095, both
parents share it; caught by gate 5.4's side-start check), and N3
initially tampered a side-arm date invisible to the spine date check
(fixed to tamper the spine commit 103f0df6).

## Files

| Path | Role |
|---|---|
| `scripts/closeout-window-structural-audit-4-one-hundred-forty-eighth-host.py` | offline audit driver (embeds the full collected dataset; checks [0]-[10], negative controls N1-N8) |
| `output/window-audit-data-148-kit5.json` | the shipped dataset (sha256 fe5bb7741c33dfa27221caa6671e68304dd2df39a7b068edc62c9cdfe1eb6150) |
| `output/structural-audit.txt` | the driver's output (two runs, byte-identical) |
| `MANIFEST-sha256` | sha256 of every payload file |

## Reproduction

```sh
python3 scripts/closeout-window-structural-audit-4-one-hundred-forty-eighth-host.py
```

Offline, no dependencies. A future host re-derives the window facts by
fetching live from main (get_commit detail=stats perPage=100 for the
15 shas, sha-scoped list_commits perPage=3 walks, perPage=25/15
ancestry walks, get_file_contents at sha=fe859c39 for the blob pins
plus an independent local git blob sha1 recomputation, and 3-point
content probes per merge), then comparing against both the embedded
CLAIMED data and the shipped JSON.

## Epistemic statement

This kit is a structural audit of the repository closeout chain only.
It performs no game-theoretic measurement and makes no claim about
any verdict. The standard 11x11 empty board, 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes remain
UNKNOWN at every point.
