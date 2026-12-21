# n11 session log: 149th host kit 9 - structural closeout chain audit of the window (1ed17999, 24726982] (2026-12-06)

Long-term lane, 149th host execution, ninth kit of the session.
Audit-only: no game-theoretic measurement, no verdict consumed.

## Context

Kit 8 audited and published the second bound-bypass window
(e8a6f2de, 1ed17999] (commit 24726982). This kit audits the next
closeout window (1ed17999, 24726982], fixed at this host's own kit 8
push as the window head, so the window is closed against further
parallel-lane growth. Third bound-bypass window of the audit series
and second with a deep second side: the 5-commit first-parent chain of
the head (24726982 -> ad7dc6f8 -> 7918a4fd -> 3cf67123 -> 29cfd28d)
does NOT reach the bound 1ed17999; it exits to b923c724, the merge one
window back (inside the kit 8 window). The bound is reached only
through the merge 3cf67123's second side, which consists of three
commits - the bound 1ed17999 itself plus 7696dafb and 5ec13ec2 (the
148th host's kit 6 placeholder+repair pair, from the kit 8 window).
The window also contains the 148th host's kit 7 and kit 8 pushes
(7918a4fd, ad7dc6f8, second-host verifications of the 149th host kits
2 and 3, in the 148th's own namespaces) and one knowledge-lane commit
(29cfd28d, K1729 duplicate renumbering to K1732).

Parallel-lane commits observed outside the window during/after
collection: 4d5a29f2 (the 148th host kit 9 push, second-host
verification of the 149th host kit 4, 08:43:49Z, the main HEAD at
final collection). Not an ancestor of the head.

## Two series-first structural phenomena

(a) NET-LINE MERGE SIGNATURE. The second side contains a
create-then-modify pair (5ec13ec2 pushed 1-line placeholder files,
7696dafb replaced them with the exact on-disk content). For such
files the per-file additions/deletions of the side commits do NOT sum
to the merge diff. Correct invariant, implemented and verified
per-file for all 11 files of the merge diff: every file in the merge
diff is created within the side (first touch status "added") and
absent at the first parent, so merge additions == side additions -
side deletions (final line count) and merge deletions == 0.
Aggregate: 5ec13ec2 (+5/-0, 5) + 7696dafb (+535/-5) + 1ed17999
(+1162/-0) nets to the merge diff (+1697/-0, 11 files).

(b) THE WINDOW IS NOT A DATE-ORDER PREFIX. The window member 29cfd28d
(08:33:04Z) is dated one second BEFORE the bound 1ed17999 (08:33:05Z),
so the date-ordered head walk shows the bound at offset 4 and 29cfd28d
at offset 5. New dataset field window_member_below_bound records
this; the ancestry check verifies hw[0:4] == the four newer window
commits, hw[4] == the bound, hw[5] == window_member_below_bound, then
hw[6:20] == the bound walk's entries [1:15] (14 positions, deepest
bd6c4f00). The prefix assumption of earlier kits would have silently
mis-anchored this window.

## What was done

1. Collected all window facts live from main via the connector API
   (sha-pinned at 24726982): get_commit (stats, perPage=100) for the 5
   window commits, the bound, and the two non-bound second-side
   commits (fresh collection); sha-scoped list_commits (perPage=3)
   walks for all 8 shas; perPage=25/15 head-vs-bound ancestry walks;
   1 content probe (3 get_file_contents at pinned shas); and 6 blob
   pins at the head (the kit 8 payload, each cross-checked by an
   independent local git blob sha1 recomputation).
2. Characterized the merge 3cf67123 = merge(first 29cfd28d, second
   1ed17999, common ancestor b923c724) by the established merge-aware
   methodology, upgraded with the net-line formulation (phenomenon
   (a)) and the content probe (the kit 7 README, added by the bound
   commit itself: absent at 29cfd28d on the bypassing chain, present
   at 1ed17999 and at the merge, byte-identical, 5,752 chars).
3. Continuity with kit 8 pinned: the bound record collected fresh
   equals the kit 8 shipped dataset's head record field-for-field
   (KIT8_HEAD_RECORD embedded in the driver); kit 8 dataset sha256 at
   the head recorded.
4. Window aggregates re-derived from per-file data: 5 commits
   (5 chain + 0 side), 29 path-instances, addsSum 4,749, delsSum 4.
   Chain dates strictly decreasing 08:41:05Z -> 08:33:04Z; author ==
   committer on all 8 records; all 8 committer dates distinct.
5. Built the offline driver with 33 gates including 13 negative
   controls (N1-N13; N5/N10 net-line merge-signature tampers, N13
   below-bound window member position tamper are new for this
   window's phenomena). All 33 gates PASS, 13/13 controls detected,
   3 runs byte-identical.

## Result

Published as research/experiments/n11-closeout-window-structural-audit-8-one-hundred-forty-ninth-host/
(README, MANIFEST-sha256, driver, dataset window-audit-data-149-kit9.json
sha256 f23756e2c42e8232317a9be37801b383a802c090a63ca3f54e4e77524fbfdaec,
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
