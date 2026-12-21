# n11 149th host kit 9: structural closeout chain audit of the window (1ed17999, 24726982] - 5 commits, 1 merge, third bound-bypass window, two series-first structural phenomena

Experiment date: 2026-12-06. Long-term lane, 149th host execution, ninth
kit of the session (kits 1-5: second-host verifications, commits
42e62ba0/4055f2a9/0f4e1c30/ba680fa3/22fd58ed; kit 6: structural audit
of the first bound-bypass window (fe859c39, 22fd58ed], commit e8a6f2de;
kit 7: structural audit of the linear window (22fd58ed, e8a6f2de],
commit 1ed17999; kit 8: structural audit of the second bound-bypass
window (e8a6f2de, 1ed17999], commit 24726982). Audit-only profile. No
game-theoretic measurement was made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The closeout window fixed as (1ed17999, 24726982]: 5 commits = 5 chain
+ 0 side arms, 1 merge. This is the THIRD bound-bypass window of the
audit series and the second with a deep second side. The 5-commit
first-parent chain of the head
(24726982 -> ad7dc6f8 -> 7918a4fd -> 3cf67123 -> 29cfd28d) does NOT
reach the bound 1ed17999; it exits to b923c724, the merge one window
back (inside the kit 8 window). The bound is reached only through the
merge 3cf67123's second side, which consists of THREE commits - the
bound 1ed17999 itself plus 7696dafb and 5ec13ec2 (the 148th host's
kit 6 placeholder+repair pair, from the kit 8 window) - carried as
bound_commit_record + merge_second_side_records. The window contains
this host's own kit 8 push (24726982, the head, so the window is
closed against further parallel-lane growth), the 148th host's kit 7
and kit 8 pushes (7918a4fd and ad7dc6f8, second-host verifications of
the 149th host kits 2 and 3, in the 148th's own namespaces), the merge
3cf67123, and one knowledge-lane commit (29cfd28d, K1729 duplicate
renumbering to K1732).

Parallel-lane commits observed outside the window during/after
collection: 4d5a29f2 (the 148th host kit 9 push, second-host
verification of the 149th host kit 4, 08:43:49Z, the main HEAD at
final collection). It is not an ancestor of the head; the window is
frozen at the head.

## Two series-first structural phenomena

(a) **NET-LINE MERGE SIGNATURE.** The second side contains a
create-then-modify pair (5ec13ec2 pushed 1-line placeholder files,
7696dafb replaced them with the exact on-disk content). For such files
the per-file additions/deletions of the side commits do NOT sum to the
merge diff (placeholder +1 then +107/-1 nets to a 107-line file, not
108/-1). The correct invariant, implemented and verified per-file for
all 11 files of the merge diff: every file in the merge diff is created
within the side (first touch status "added") and absent at the first
parent, so merge additions == side additions - side deletions (the
final line count) and merge deletions == 0. Aggregate check:
5ec13ec2 (+5/-0, 5 placeholders) + 7696dafb (+535/-5, repair) +
1ed17999 (+1162/-0, kit 7 payload) nets to the merge diff
(+1697/-0, 11 files).

(b) **THE WINDOW IS NOT A DATE-ORDER PREFIX.** The window member
29cfd28d (08:33:04Z) is dated one second BEFORE the bound 1ed17999
(08:33:05Z), so the date-ordered head walk shows the bound at offset 4
and 29cfd28d at offset 5 (recorded as the new dataset field
window_member_below_bound). The ancestry check verifies hw[0:4] == the
four newer window commits, hw[4] == the bound, hw[5] ==
window_member_below_bound, then hw[6:20] continues the bound walk from
its second entry (14 positions, deepest bd6c4f00). The prefix assumption
of earlier kits would have silently mis-anchored this window.

## What was audited (all facts collected live from main, 2026-12-06, sha-pinned at 24726982)

1. **Window shape**: 5 commits, all distinct; chain (5) + side arms
   (0) partition; bound 1ed17999, head 24726982, chain exit b923c724
   (bypass recorded: exit != bound).
2. **Continuity with kit 8**: the bound 1ed17999 was the HEAD of the
   kit 8 window; its commit record collected fresh for this kit
   matches the kit 8 shipped dataset's head record field-for-field
   (pinned in the driver as KIT8_HEAD_RECORD; kit 8 dataset sha256 at
   the head recorded in the dataset).
3. **Arithmetic**: per-commit per-file sums equal the recorded stats
   (8/8 including the bound record and the two second-side records,
   under the established zero-value omission convention); window
   aggregates re-derived from the 5 window records only: 29
   path-instances, addsSum 4,749, delsSum 4.
4. **Dates**: chain committer dates strictly decreasing toward the
   chain exit (08:41:05Z -> 08:38:51Z -> 08:35:29Z -> 08:33:19Z ->
   08:33:04Z); author == committer on all 8 records; all 8 committer
   dates distinct.
5. **Adjacency**: non-merge chain walk-next links; the chain exit link
   (29cfd28d -> b923c724, NOT the bound); the bound's own parent link
   (1ed17999 -> 7696dafb, a second-side commit, NOT the chain exit).
6. **Merge characterization** (merge-aware methodology, established in
   the 148th host kit 3): the connector get_commit does not expose the
   parents array, so the first-parent determination rests on (a) the
   net-line diff signature above (phenomenon (a)), and (b) the content
   probe: the kit 7 README, added by the BOUND commit itself, is absent
   at the first parent 29cfd28d on the bypassing chain, present at the
   bound 1ed17999 and at the merge, byte-identical (5,752 chars). Both
   parents appear in walk(3cf67123, perPage=3).
7. **Ancestry (non-prefix shape)**: phenomenon (b) above; the head walk
   (perPage=25) shows the four newer window commits first, the bound at
   offset 4, window_member_below_bound at offset 5, then the bound walk
   (perPage=15) as an exact continuation from its second entry;
   14 positions compared, deepest bd6c4f00.
8. **Namespace hygiene**: every path under research/; the kit
   publishing commits confined to their own namespaces plus one log
   file each (24726982 in the kit 8 namespace; ad7dc6f8 in the 148th's
   own kit 3-verification namespace; 7918a4fd in the 148th's own
   kit 2-verification namespace); the merge touches 2 experiment dirs
   (both inherited from its sides); the knowledge-lane commit touches
   only the knowledge file.
9. **Blob pins**: 6 git blob sha1s at the head (the kit 8 payload:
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
merge injection; N12 broken kit 8 continuity pin; N13 tampered
below-bound window member position (offset 5). All 13 detected.

## Result

Driver: scripts/closeout-window-structural-audit-8-one-hundred-forty-ninth-host.py
(offline; all facts embedded). 33 gates ALL PASS, 13/13 negative
controls detected, 3 runs byte-identical. Dataset:
output/window-audit-data-149-kit9.json (sha256 pinned in the driver),
captured output: output/structural-audit.txt.

## Epistemic statement

This kit is a structural audit of the repository closeout chain only.
It performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board remains UNKNOWN.
