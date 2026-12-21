# n11 session log: 149th host kit 8 - structural closeout chain audit of the window (e8a6f2de, 1ed17999] (2026-12-06)

Long-term lane, 149th host execution, eighth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

Kit 7 audited and published the linear window (22fd58ed, e8a6f2de]
(commit 1ed17999). This kit audits the next closeout window
(e8a6f2de, 1ed17999], fixed at this host's own kit 7 push as the
window head, so the window is closed against further parallel-lane
growth. Second bound-bypass window of the audit series and the first
with a DEEP SECOND SIDE: the 5-commit first-parent chain of the head
(1ed17999 -> 7696dafb -> 5ec13ec2 -> b923c724 -> ddc2e76e) does NOT
reach the bound e8a6f2de; it exits to 386610a2, a merge two windows
back (inside the kit 6 window). The bound is reached only through the
merge b923c724's second side, which consists of four commits - the
bound e8a6f2de itself plus 71ce8c48, 22fd58ed, 2db7c4d6, all from the
previous two windows. The window also contains the 148th host's kit 6
publishing pair (5ec13ec2 placeholder + 7696dafb repair, in the 148th's
own namespace) and one math-lane commit (ddc2e76e, a q=8 line-side
m=2 timeout record - explicitly no existence claim).

Parallel-lane commits observed outside the window during/after
collection: 29cfd28d (knowledge renumbering, 08:33:04Z), 3cf67123
(merge, 08:33:19Z), 7918a4fd (148th host kit 7 push, 08:35:29Z, the
main HEAD at final collection). None is an ancestor of the head.

## What was done

1. Collected all window facts live from main via the connector API
   (sha-pinned at 1ed17999): get_commit (stats, perPage=100) for the 5
   window commits, the bound, and the three non-bound second-side
   commits (fresh collection); sha-scoped list_commits (perPage=3)
   walks for all 9 shas; perPage=25/15 head-vs-bound ancestry walks;
   1 content probe (3 get_file_contents at pinned shas); and 6 blob
   pins at the head (the kit 7 payload, each cross-checked by an
   independent local git blob sha1 recomputation).
2. Characterized the merge b923c724 = merge(first ddc2e76e, second
   e8a6f2de, common ancestor 386610a2) by the established merge-aware
   methodology: the diff signature (merge diff +5083/-2, 17 files ==
   2db7c4d6 +136/-2 (3) + 22fd58ed +2000 (6) + 71ce8c48 +722 (2) +
   e8a6f2de +2225 (6), re-derived offline from per-file records) and
   the content probe (the kit 6 README, added by the bound commit
   itself: absent at ddc2e76e on the bypassing chain, present at
   e8a6f2de and at the merge, byte-identical).
3. New dataset field merge_second_side_records: because the deep
   second side spans the previous two windows, the three non-bound
   second-side commits' records are carried in the dataset (fresh
   collection) alongside bound_commit_record, so the merge signature
   is independently re-derivable offline.
4. New bypass shape recorded and gated: unlike kit 6 (where the
   bound's own parent was the chain exit), here the bound's parent
   71ce8c48 is a second-side commit, distinct from the chain exit
   386610a2; both links are checked separately.
5. Continuity with kit 7 pinned: the bound record collected fresh
   equals the kit 7 shipped dataset's head record field-for-field
   (KIT7_HEAD_RECORD embedded in the driver); kit 7 dataset sha256 at
   the head recorded.
6. Window aggregates re-derived from per-file data: 5 commits
   (5 chain + 0 side), 36 path-instances, addsSum 6,823, delsSum 7.
   Chain dates strictly decreasing 08:33:05Z -> 08:29:04Z; author ==
   committer on all 9 records; all 9 committer dates distinct.
   Ancestry: head walk (25) window [0:5], bound at offset 5, bound
   walk (15) exact continuation, deepest 0f4e1c30.
7. Built the offline driver with 32 gates including 12 negative
   controls (N1-N12; N10 second-side record tamper, N11 fake merge
   injection, N12 broken continuity pin are new for the deep-second-
   side/bypass shape). All 32 gates PASS, 12/12 controls detected,
   3 runs byte-identical.

## Result

Published as research/experiments/n11-closeout-window-structural-audit-7-one-hundred-forty-ninth-host/
(README, MANIFEST-sha256, driver, dataset window-audit-data-149-kit8.json
sha256 fc3a723316af58957f169ba5766989d7e39db9e234a958f43debf7dd778fec2c,
captured output structural-audit.txt) plus this log. Dataset
self-contained: all 9 commit records, 9 walks, merge characterization,
probe, ancestry walks, blob pins embedded; every aggregate re-derived
offline by the driver.

## Epistemic statement

Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third
move {100,108}, S2 and all closure classes remain UNKNOWN at every
point of this kit. This kit is a structural audit of the repository
closeout chain only; it performs no game-theoretic measurement and
makes no claim about any verdict.
