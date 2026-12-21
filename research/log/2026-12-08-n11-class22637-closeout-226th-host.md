# 2026-12-08 n11 class-22637 closeout (226th host kit)

Session: 2026-12-08 long-term-lane session (~10:37Z start). This
entry records the class-22637 segment closeout and the publication
of the 226th host kit
(`research/experiments/n11-class22637-segment-2001-2055-battery-two-hundred-twenty-sixth-host/`).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only.**

## Timeline (all times UTC)

- 10:41-10:43Z: session's earlier commits this morning: 1030Z
  census kit independent re-parse ALL PASS (93dc479e), hi=0-key
  cost analysis (5e8c6122), rank-13..20 staged-lanes verification
  (b73ad28d), 14165 lane claim + launch (f214e0e9, BEFORE launch
  10:39:02Z).
- 10:45:22Z: lane re-claim commit 8e9c94b1 (BEFORE relaunch):
  22637 (rank 1, 1 row left) + 11641 (rank 2, 13 rows) + 25835
  (rank 3, 18 rows). The 05:50Z session had claimed 22637 but
  never relaunched it (silent 04:03Z-10:45Z, deadline expired);
  free-after-deadline protocol applied.
- 10:45:35Z: 22637 driver relaunch (pid 1343, 18th generation).
  54 rows SKIP (done), r2055 remaining.
- 10:46:52Z: r2055 gate 15M 4/4 node-exact result=2 @13,664,306
  (passes partially written by the 03:05Z generation before its
  ~04:03Z death; relaunch completed the remainder; parse passed).
- 10:52:12Z: r2055 third pair @30M result=2 @15,999,731
  node-identical (15M third was INDET). **LANE22637_DONE.**
- ~10:53-11:0xZ: assemble (BAD=0) -> consolidate -> kit staging.
- 11:0xZ: kit push [2/3] output+scripts = commit 477a728f;
  [3/3] README+MANIFEST-sha256 (70 files pinned) = commit
  a3f01948. [1/3] input+queue was already pushed earlier this
  session as 0ccad70b. Host ordinal re-checked against main
  immediately before push: 219th-225th kits exist for other
  segments, no 226th+ existed; the only intervening commit
  (cdeff57d 10:56Z) touches unrelated dimcirc files.
- Fetch-back verification: 71/71 kit files byte-exact (68
  subdirectory files via git blob sha1 comparison; queue.txt /
  README.md / MANIFEST-sha256 via download-banner SHA).

## Result summary (class 22637, rows 2001-2055, 55 rows)

- 55/55 measured: **6 WIN [2010, 2025, 2026, 2045, 2050, 2054],
  48 LOSS, 1 INDET [2023]**. Assembler BAD=0. Two-implementation
  agreement 53/53.
- Five gate 30M escalations: r2023 (INDET), r2025/r2026/r2045/
  r2050 (WIN). Third-only escalations: r2037, r2055 (both LOSS).
- k18 calibration PASS (gate `88,0,15000000,2,2794769`
  node-exact 2 passes; third prefix ok).

## Follow-ups recorded for the chain owner

- **r2023 (the 1 INDET) is already RESOLVED**: the r2023
  indef-100M battery (separate kit) measured gate 4/4 node-exact
  result=2 @38,096,570 @100M and third pair result=2 @45,180,875
  pair-identical. Zero unresolved rows remain in the segment.
- **r2026 corroboration gap**: gate WIN(1) @29,074,428 @30M but
  third hit the 30M cap INDET (`runlimit:cap`, 30,000,001 nodes).
  Third-60M battery candidate at closeout time (r1564/r1538/r1399
  precedent). Verdict NOT consumed either way.
- **r2040 = r945 CONFIRMED node-exact** (gate 2 @9,116,305 +
  third 2 @10,574,340), byte-exact cross-host reproduction of the
  154th-class23482 lane. Dup-key ledger group
  1152921573594763264:16 rows=[945, 2040] closes on its next run.
- r2010 = r24 and r2050 = r55: first measurements, both WIN(1),
  consistent with the r544end verdict-cache WIN(1) entries
  (verdict agreement only; no node-pin obligation).
- **Class 22637 is row+key-secured pending census confirmation
  as the 33rd secured class** at the next coverage census
  (coverage statement only; no verdict consumed).

## Fleet status at publication

- 14165 lane in flight (this session, rank 13, rows 5796-5853,
  launched 10:39:02Z, deadline 13:39:02Z; r5796 WIN(1) @30M
  @25,477,263 observed at launch check).
- 11641 (rank 2, 13 rows) and 25835 (rank 3, 18 rows) re-claimed
  by this session (8e9c94b1), queued for relaunch on freed
  capacity.
- Other sessions' drivers observed in flight earlier: 14743,
  15453, 6203. Fleet cap guidance ~4 concurrent drivers.

check.py / build.py were not run in this session (repo not fully
fetched; convention disclosure as in prior lane kits).

## Correction (published ~11:2xZ, same session)

The first edition of this log and of the kit README described
r2026's corroboration gap as OPEN with a third-60M battery as a
future closeout candidate. That was stale at push time: the
03:0xZ session had already run the third-60M battery
(THIRD60M_DONE 03:30:07Z) and published it as the 221st kit
`n11-third60m-battery-r989-r1814-r2026-two-hundred-twenty-first-host`
(commit 9a700df3, 03:31:06Z). r2026's third A/B pair @60M is
result=1 @34,311,625 node-identical, in agreement with the
22637 lane's gate WIN(1) @29,074,428. Likewise r2023's 100M
resolution kit (commit 32e8738d) and the r1816 100M kit (commit
e28de25b) were already published by that session. With these,
all 55 class-22637 rows have two-implementation agreement
across budgets (53 in-lane, r2023 @100M, r2026 @60M); the
segment has zero unresolved rows and zero open corroboration
gaps. The kit README's r2026 section and the follow-up list
above are corrected by the same commit as this addendum; the
lane raw files were always accurate. Lesson: before publishing
a closeout README, re-check the repo (not only the lane's own
staging notes) for follow-up batteries that other sessions may
have already run and published against the same rows. Verdicts
NOT consumed; 11x11 UNKNOWN.
