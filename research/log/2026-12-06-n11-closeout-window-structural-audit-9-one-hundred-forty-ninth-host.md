# n11 session log: 149th host kit 10 - structural closeout chain audit of the window (24726982, 3db2b139] (2026-12-06)

Long-term lane, 149th host execution, tenth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

Kit 9 audited and published the third bound-bypass window
(1ed17999, 24726982] (commit 3db2b139). This kit audits the next
closeout window (24726982, 3db2b139], fixed at this host's own kit 9
push as the window head, so the window is closed against further
parallel-lane growth. Fourth bound-bypass window of the audit series
and third with a deep second side: the 3-commit first-parent chain of
the head (3db2b139 -> e505fa2f -> 11f63d62) does NOT reach the bound
24726982; it exits to 3cf67123, the merge one window back (inside the
kit 9 window, itself a window member of that kit). The bound is reached
only through the merge e505fa2f's second side, which consists of FIVE
commits - the deepest second side of the series so far: cb763d00 (the
second parent, itself a window side arm) -> 4d5a29f2 (window side arm)
-> 24726982 (the bound) -> ad7dc6f8 -> 7918a4fd (both window members of
the kit 9 window), common ancestor 3cf67123. The window also contains
one math-lane commit on the chain (11f63d62, Q(4,3)/Q(4,5) direct
quadric construction, K1733 added + K1731 corrected) and the 148th
host's kit 9 and kit 10 pushes (4d5a29f2, cb763d00, second-host
verifications of the 149th host kits 4 and 5) as side arms.

No parallel-lane commits outside the window at collection time: the
main HEAD observed at final collection was the window head 3db2b139
itself.

## New bypass variant vs kits 8-9

In kits 8 and 9 the merge's second parent was the bound itself. Here
the second parent cb763d00 is a window SIDE ARM and the bound sits two
commits deeper in the side. The window has non-empty side arms (2) for
the first time since kit 6, and the side arms are exactly the two
newest commits of the merge's second side. The driver gates this
geometry explicitly: second parent in side_arms, bound in
side_commits, side-arm walk-next links into the side
(cb763d00 -> 4d5a29f2 -> 24726982), bound parent link distinct from
the chain exit. Prefix shape restored: all five window members are
dated after the bound (hw[5] == bound), in contrast to kit 9's
non-prefix phenomenon; the generalized ancestry check handles both
shapes.

## What was done

1. Collected all window facts live from main via the connector API
   (sha-pinned at 3db2b139): get_commit (stats, perPage=100) for the 5
   window commits, the bound, and the two non-window second-side
   commits (fresh collection); sha-scoped list_commits (perPage=3)
   walks for all 8 shas; perPage=25/15 head-vs-bound ancestry walks;
   1 content probe (3 get_file_contents at pinned shas); and 6 blob
   pins at the head (the kit 9 payload, each cross-checked by an
   independent local git blob sha1 recomputation).
2. Characterized the merge e505fa2f = merge(first 11f63d62, second
   cb763d00, common ancestor 3cf67123) by the established merge-aware
   methodology with the net-line formulation (kit 9's phenomenon (a)):
   the merge diff (+4191/-0, 26 files) equals exactly the 5-commit
   second side's net per-file changes vs the common ancestor
   (7918a4fd +508 (5) + ad7dc6f8 +505 (5) + 24726982 +2035 (6) +
   4d5a29f2 +611 (5) + cb763d00 +532 (5)); the math commit's own files
   (q4q-direct-20261206, K1731, K1733) do NOT appear, so they are
   already in the first parent. Content probe: the kit 8 README, added
   by the BOUND commit itself, absent at the first parent 11f63d62 on
   the bypassing chain, present at the second parent cb763d00 and at
   the merge, byte-identical (6,657 chars).
3. Continuity with kit 9 pinned: the bound record collected fresh
   equals the kit 9 shipped dataset's head record field-for-field
   (KIT9_HEAD_RECORD embedded in the driver); kit 9 dataset sha256 at
   the head recorded.
4. Window aggregates re-derived from per-file data: 5 commits
   (3 chain + 2 side arms), 50 path-instances, addsSum 8,657, delsSum
   64. Chain dates strictly decreasing 08:47:21Z -> 08:46:54Z; author
   == committer on all 8 records; all 8 committer dates distinct.
   Ancestry: head walk (25) window [0:5] (chain then side arms), bound
   at offset 5, bound walk (15) exact continuation, deepest 386610a2.
5. Built the offline driver with 33 gates including 13 negative
   controls (N1-N13; N13 side-arm position tamper is new for this
   window's side-arm shape; N5/N10 exercise the net-line merge
   signature). All 33 gates PASS, 13/13 controls detected, 3 runs
   byte-identical.

## Result

Published as research/experiments/n11-closeout-window-structural-audit-9-one-hundred-forty-ninth-host/
(README, MANIFEST-sha256, driver, dataset window-audit-data-149-kit10.json
sha256 d5533a3333e781aabe39e580b76114fe8252aafc59e72b1d8d9b8e02b240ae26,
captured output structural-audit.txt) plus this log. Dataset
self-contained: all 8 commit records, 8 walks, merge characterization,
probe, ancestry walks, blob pins embedded; every aggregate re-derived
offline by the driver.

## Epistemic statement

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes remain UNKNOWN at every
point of this kit. This kit is a structural audit of the repository
closeout chain only; it performs no game-theoretic measurement and
makes no claim about any verdict.
