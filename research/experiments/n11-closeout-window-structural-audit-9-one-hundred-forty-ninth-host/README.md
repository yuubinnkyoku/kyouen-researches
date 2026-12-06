# n11 149th host kit 10: structural closeout chain audit of the window (24726982, 3db2b139] - 5 commits (3 chain + 2 side arms), 1 merge, fourth bound-bypass window, deepest second side of the series (5 commits)

Experiment date: 2026-12-06. Long-term lane, 149th host execution, tenth
kit of the session (kits 1-5: second-host verifications, commits
42e62ba0/4055f2a9/0f4e1c30/ba680fa3/22fd58ed; kit 6: structural audit
of the first bound-bypass window (fe859c39, 22fd58ed], commit e8a6f2de;
kit 7: structural audit of the linear window (22fd58ed, e8a6f2de],
commit 1ed17999; kit 8: structural audit of the second bound-bypass
window (e8a6f2de, 1ed17999], commit 24726982; kit 9: structural audit
of the third bound-bypass window (1ed17999, 24726982], commit 3db2b139).
Audit-only profile. No game-theoretic measurement was made in this kit
and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The closeout window fixed as (24726982, 3db2b139]: 5 commits = 3 chain
+ 2 side arms, 1 merge. This is the FOURTH bound-bypass window of the
audit series and the third with a deep second side. The 3-commit
first-parent chain of the head (3db2b139 -> e505fa2f -> 11f63d62) does
NOT reach the bound 24726982; it exits to 3cf67123, the merge one
window back (inside the kit 9 window, itself a window member of that
kit). The bound is reached only through the merge e505fa2f's second
side, which consists of FIVE commits - the deepest second side of the
series so far: cb763d00 (the second parent, itself a window side arm)
-> 4d5a29f2 (window side arm) -> 24726982 (the bound) -> ad7dc6f8 ->
7918a4fd (both window members of the kit 9 window), common ancestor
3cf67123. The window contains this host's own kit 9 push (3db2b139,
the head, so the window is closed against further parallel-lane
growth), the merge e505fa2f, one math-lane commit on the chain
(11f63d62, Q(4,3)/Q(4,5) direct quadric construction, K1733 added +
K1731 corrected), and the 148th host's kit 9 and kit 10 pushes
(4d5a29f2, cb763d00, second-host verifications of the 149th host kits
4 and 5, in the 148th's own namespaces) as side arms.

No parallel-lane commits outside the window at collection time: the
main HEAD observed at final collection was the window head 3db2b139
itself.

## New bypass variant vs kits 8-9

In kits 8 and 9 the merge's second parent was the bound itself. Here
the second parent cb763d00 is a window SIDE ARM and the bound sits two
commits deeper in the side. The window therefore has non-empty side
arms (2) for the first time since kit 6, and the side arms are exactly
the two newest commits of the merge's second side. The driver gates
this geometry explicitly: second parent in side_arms, bound in
side_commits, side-arm walk-next links into the side
(cb763d00 -> 4d5a29f2 -> 24726982), bound parent link distinct from
the chain exit.

Prefix shape restored: all five window members are dated after the
bound, so the date-ordered head walk shows the window at hw[0:5] and
the bound at hw[5] (contrast kit 9's non-prefix phenomenon, where a
window member was dated below the bound; the generalized ancestry
check introduced there handles both shapes).

## What was audited (all facts collected live from main, 2026-12-06, sha-pinned at 3db2b139)

1. **Window shape**: 5 commits, all distinct; chain (3) + side arms
   (2) partition; bound 24726982, head 3db2b139, chain exit 3cf67123
   (bypass recorded: exit != bound).
2. **Continuity with kit 9**: the bound 24726982 was the HEAD of the
   kit 9 window; its commit record collected fresh for this kit
   matches the kit 9 shipped dataset's head record field-for-field
   (pinned in the driver as KIT9_HEAD_RECORD; kit 9 dataset sha256 at
   the head recorded in the dataset).
3. **Arithmetic**: per-commit per-file sums equal the recorded stats
   (8/8 including the bound record and the two second-side records,
   under the established zero-value omission convention); window
   aggregates re-derived from the 5 window records only: 50
   path-instances, addsSum 8,657, delsSum 64.
4. **Dates**: chain committer dates strictly decreasing toward the
   chain exit (08:47:21Z -> 08:47:03Z -> 08:46:54Z); author ==
   committer on all 8 records; all 8 committer dates distinct.
5. **Adjacency**: non-merge chain walk-next links; the chain exit link
   (11f63d62 -> 3cf67123, NOT the bound); the bound's own parent link
   (24726982 -> ad7dc6f8, a second-side commit, NOT the chain exit);
   the side-arm links (cb763d00 -> 4d5a29f2 -> 24726982, i.e. the side
   arms chain into the bound inside the second side).
6. **Merge characterization** (merge-aware methodology, established in
   the 148th host kit 3): the connector get_commit does not expose the
   parents array, so the first-parent determination rests on (a) the
   net-line diff signature - e505fa2f's diff (+4191/-0, 26 files)
   equals exactly the 5-commit second side's net per-file changes vs
   the common ancestor 3cf67123, re-derived offline from the side
   records: 7918a4fd (+508, 5) + ad7dc6f8 (+505, 5) + 24726982
   (+2035, 6) + 4d5a29f2 (+611, 5) + cb763d00 (+532, 5); the math
   commit's own files (q4q-direct-20261206, K1731, K1733) do NOT
   appear, so they are already in the first parent; and (b) the content
   probe: the kit 8 README, added by the BOUND commit itself, is absent
   at the first parent 11f63d62 on the bypassing chain, present at the
   second parent cb763d00 and at the merge, byte-identical (6,657
   chars). Both parents appear in walk(e505fa2f, perPage=3).
7. **Ancestry (prefix shape)**: the head walk (perPage=25) shows the
   window at hw[0:5] (chain first, then the side arms in date order),
   the bound at offset 5, then the bound walk (perPage=15) as an exact
   continuation from its second entry; 14 positions compared, deepest
   386610a2.
8. **Namespace hygiene**: every path under research/; the kit
   publishing commits confined to their own namespaces plus one log
   file each (3db2b139 in the kit 9 namespace; cb763d00 and 4d5a29f2
   in the 148th's own kit 5 / kit 4 verification namespaces; the bound
   and second-side records in their own namespaces); the math commit
   confined to one experiment dir (q4q-direct-20261206) plus knowledge
   items (K1731 modified, K1733 added); the merge's experiment dirs
   exactly the second side's experiment dirs (5, all inherited from the
   side).
9. **Blob pins**: 6 git blob sha1s at the head (the kit 9 payload:
   README, MANIFEST, driver, dataset, structural-audit output, log),
   API sha == local recomputation, all equal.

## Negative controls (each must break its check)

N1 tampered per-file addition; N2 removed path-instance; N3 tampered
chain date (monotonicity-breaking, per the kit 7 lesson); N4 broken
chain link; N5 tampered merge diff (net-line formulation); N6 tampered
ancestry continuation position (offset 10, inside the compared
continuation range); N7 wrong blob pin; N8 tampered window aggregate;
N9 chain exit rewritten to the bound (bypass erased); N10 tampered
second-side record breaking the net-line merge signature; N11 fake
merge injection; N12 broken kit 9 continuity pin; N13 tampered
side-arm position (hw offset 3). All 13 detected.

## Result

Driver: scripts/closeout-window-structural-audit-9-one-hundred-forty-ninth-host.py
(offline; all facts embedded). 33 gates ALL PASS, 13/13 negative
controls detected, 3 runs byte-identical. Dataset:
output/window-audit-data-149-kit10.json (sha256 pinned in the driver),
captured output: output/structural-audit.txt.

## Epistemic statement

This kit is a structural audit of the repository closeout chain only.
It performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board remains UNKNOWN.
