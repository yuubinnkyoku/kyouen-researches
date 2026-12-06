# n11 149th host kit 8: structural closeout chain audit of the window (e8a6f2de, 1ed17999] - 5 commits, 1 merge, second bound-bypass window, first deep second side

Experiment date: 2026-12-06. Long-term lane, 149th host execution, eighth
kit of the session (kits 1-5: second-host verifications, commits
42e62ba0/4055f2a9/0f4e1c30/ba680fa3/22fd58ed; kit 6: structural audit of
the first bound-bypass window (fe859c39, 22fd58ed], commit e8a6f2de;
kit 7: structural audit of the linear window (22fd58ed, e8a6f2de],
commit 1ed17999). Audit-only profile. No game-theoretic measurement was
made in this kit and none is claimed.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Scope

The closeout window fixed as (e8a6f2de, 1ed17999]: 5 commits = 5 chain
+ 0 side arms, 1 merge. This is the SECOND bound-bypass window of the
audit series and the first with a DEEP SECOND SIDE. The 5-commit
first-parent chain of the head
(1ed17999 -> 7696dafb -> 5ec13ec2 -> b923c724 -> ddc2e76e) does NOT
reach the bound e8a6f2de; it exits to 386610a2, a merge two windows
back (inside the kit 6 window). The bound is reached only through the
merge b923c724's second side, which consists of FOUR commits - the
bound e8a6f2de itself plus 71ce8c48, 22fd58ed, 2db7c4d6, all from the
previous two windows. The window contains this host's own kit 7 push
(1ed17999, the head, so the window is closed against further
parallel-lane growth), the 148th host's kit 6 publishing pair (5ec13ec2
placeholder + 7696dafb repair, in the 148th's own namespace), the merge
b923c724, and one math-lane commit (ddc2e76e, a q=8 line-side m=2
timeout record - explicitly no existence claim).

Parallel-lane commits observed outside the window during/after
collection: 29cfd28d (knowledge renumbering, 08:33:04Z), 3cf67123
(merge, 08:33:19Z), 7918a4fd (148th host kit 7 push, 08:35:29Z, the
main HEAD at final collection). None is an ancestor of the head; the
window is frozen at the head.

## What was audited (all facts collected live from main, 2026-12-06, sha-pinned at 1ed17999)

1. **Window shape**: 5 commits, all distinct; chain (5) + side arms
   (0) partition; bound e8a6f2de, head 1ed17999, chain exit 386610a2
   (bypass recorded: exit != bound).
2. **Continuity with kit 7**: the bound e8a6f2de was the HEAD of the
   kit 7 window; its commit record collected fresh for this kit
   matches the kit 7 shipped dataset's head record field-for-field
   (pinned in the driver as KIT7_HEAD_RECORD; kit 7 dataset sha256 at
   the head recorded in the dataset).
3. **Arithmetic**: per-commit per-file sums equal the recorded stats
   (9/9 including the bound record and the three second-side records,
   under the established zero-value omission convention); window
   aggregates re-derived from the 5 window records only: 36
   path-instances, addsSum 6,823, delsSum 7.
4. **Dates**: chain committer dates strictly decreasing toward the
   chain exit (08:33:05Z -> 08:31:20Z -> 08:30:59Z -> 08:29:06Z ->
   08:29:04Z); author == committer on all 9 records; all 9 committer
   dates distinct.
5. **Adjacency**: non-merge chain walk-next links; the chain exit link
   (ddc2e76e -> 386610a2, NOT the bound); the bound's own parent link
   (e8a6f2de -> 71ce8c48, a second-side commit, NOT the chain exit -
   a new bypass shape vs kit 6, where the bound's parent was the
   chain exit).
6. **Merge characterization** (merge-aware methodology, established in
   the 148th host kit 3): the connector get_commit does not expose the
   parents array, so the first-parent determination rests on (a) the
   diff signature - GitHub's merge stats are the diff against the
   FIRST parent, and b923c724's diff (+5083/-2, 17 files) equals
   exactly the second side's net per-file changes vs the common
   ancestor 386610a2, re-derived offline from the four side records:
   2db7c4d6 (+136/-2, 3) + 22fd58ed (+2000/-0, 6) + 71ce8c48
   (+722/-0, 2) + e8a6f2de (+2225/-0, 6); and (b) the content probe:
   the kit 6 README, added by the BOUND commit itself, is absent at
   the first parent ddc2e76e on the bypassing chain, present at the
   bound e8a6f2de and at the merge, byte-identical (7,335 chars).
   Both parents appear in walk(b923c724, perPage=3).
7. **New dataset field**: because the deep second side spans the
   previous two windows, the dataset carries the three non-bound
   second-side commits' records in a new merge_second_side_records
   field (collected fresh), alongside bound_commit_record (as in kit
   6), so the merge signature is independently re-derivable offline.
8. **Ancestry**: the head walk (perPage=25) shows the 5 window commits
   first, the bound at offset 5, then the bound walk (perPage=15) as
   an exact continuation; 15 positions compared, deepest 0f4e1c30.
9. **Namespace hygiene**: every path under research/; the kit
   publishing commits confined to their own namespaces plus one log
   file each (1ed17999 in the kit 7 namespace; 5ec13ec2/7696dafb in
   the 148th's own kit 6 namespace); the merge touches 2 experiment
   dirs (both inherited from its sides); the math-lane commit touches
   1 experiment dir + 1 knowledge item.
10. **Blob pins**: 6 git blob sha1s at the head (the kit 7 payload:
    README, MANIFEST, driver, dataset, structural-audit output, log),
    API sha == local recomputation, all equal.

## Negative controls (each must break its check)

N1 tampered per-file addition; N2 removed path-instance; N3 tampered
chain date (monotonicity-breaking, per the kit 7 lesson); N4 broken
chain link; N5 tampered merge diff; N6 tampered ancestry position
(offset 10, inside the compared continuation range); N7 wrong blob
pin; N8 tampered window aggregate; N9 chain exit rewritten to the
bound (bypass erased); N10 tampered second-side record breaking the
merge signature; N11 fake merge injection; N12 broken kit 7
continuity pin. All 12 detected.

## Result

Driver: scripts/closeout-window-structural-audit-7-one-hundred-forty-ninth-host.py
(offline; all facts embedded). 32 gates ALL PASS, 12/12 negative
controls detected, 2 runs byte-identical. Dataset:
output/window-audit-data-149-kit8.json (sha256 pinned in the driver),
captured output: output/structural-audit.txt.

## Epistemic statement

This kit is a structural audit of the repository closeout chain only.
It performs no game-theoretic measurement and makes no claim about any
verdict. The standard 11x11 empty board remains UNKNOWN.
