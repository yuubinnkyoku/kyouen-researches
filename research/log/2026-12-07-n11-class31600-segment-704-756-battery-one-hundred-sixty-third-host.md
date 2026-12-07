# 2026-12-07 n11 class-31600 segment 704-756 battery (163rd host)

## What this session did

Closed and published the class-31600 frontier segment (probe-worklist rows
704..756, 53 rows), which had been stalled at 49/53 rows since the
2026-12-06 sandbox rotation killed the original 150th-prep lane driver
mid-r753.

1. Resumed the lane driver (same pinned binaries, same protocol,
   resume-safe guards skipped the 49 completed rows). Two restart
   incidents (see README incidents): lane150.sh lacks `mkdir -p $WORK`,
   so the first restart aborted at k18cal with an empty third value
   (logged, no corruption); after creating the work dir the calibration
   re-derived byte-exact and the battery resumed at r753.
2. Measured the remaining 4 rows: r753 LOSS(2) @30M 16,180,304,
   r754 WIN(1) @15M 5,822,601, r755 WIN(1) @15M 4,504,100,
   r756 WIN(1) @30M 15,559,759 (third pair 18,389,713 node-identical).
   LANE150_DONE 02:32:35Z. An infra error at ~02:20Z wiped the scratch
   dir and killed the driver mid-r756-third; the resume-safe restart
   completed the row without accepting any partial file.
3. Final assemble: 53/53 measured, **39 WIN, 12 LOSS, 2 gate-indef-30m
   (r735, r750)**, two-impl agreement 49/49 on rows resolved by both
   implementations, BAD=0. Two rows are gate-resolved with third INDET
   at the 30M cap (r724 WIN 26,474,935; r730 LOSS 25,735,327): the third
   implementation hit its cap without resolving; no verdict conflict.
   Consolidated raws: 1184 gate lines, 127 third lines, 9 k18 lines.
4. Published as the 163rd host (host numbering re-checked against latest
   main immediately before push; 160th/161st/162nd were taken by
   parallel sessions during this session's run). Kit:
   `research/experiments/n11-class31600-segment-704-756-battery-one-hundred-sixty-third-host/`
   (67 files + MANIFEST), 3 commits (input+queue, output+scripts,
   README+MANIFEST), fetch-back verified by git blob sha1.

## Session context (long-term lane, 2026-12-07 ~01:20Z run)

- Resumed from the 163rd/164th prep session state: 25835/30565 drivers
  running in the parallel 01:00-session sandbox (verified 20 done rows
  each, FAIL=0, before starting anything new).
- Started the two PREPARED lanes 5690 (rows 1075-1127) and 34263 (rows
  1128-1180) in this sandbox (k18cal byte-exact both), bringing the
  fleet to 4 concurrent drivers per the <=4 CPU guideline.
- Independently re-verified the 8956 and 34912 kits prepared by the
  parallel ~01:0x/~01:2x sessions (verify_kit.sh all PASS, assembler
  dry-runs 54 pending BAD=0 each, stale dry-run artifacts removed).
- Prepared and fully verified the next segment kit: class 5160, rows
  1396-1450, **55 rows** (first 55-row lane; run-size census below) in
  `_n11-167th-class5160-lane/` (PREPARED, NOT STARTED).
- Fixed `verify_done_rows.sh` (mid-progress verifier) to handle
  gate-indef rows and gate-resolved/third-indef rows correctly (previously
  reported a false FAIL for indef rows; now OK-INDEF /
  OK-GATE-RESOLVED-THIRD-INDEF with explicit labels).
- Frontier structure census (machine-derived from the pinned worklist):
  after row 1450, the remaining 62,308 rows form exactly **761 contiguous
  class runs** of 55..111 rows (mode 63), with zero class overlap across
  the row-1450 boundary. The battery series therefore has 761 remaining
  class batteries after the currently staged ones.
- Cross-segment WIN-density census (measurement bookkeeping, verdicts
  NOT consumed): 13758 3/53, 14103 11/53, 16513 46/53, 31600 39/53,
  10968 0/53, 16901 13/53, 19749 1/53, 23482 0/53; in-progress: 25835
  15/16, 30565 16/20, 5690 1/4, 34263 0/8 (early). Class-level WIN
  density dispersion remains extreme (0%..93%), the coordinator's
  prioritization signal.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (12643, 13758, 14103, 16513, 31600 included) remain
UNKNOWN. Nothing in this kit adopts a verdict, flips a class status, or
claims a board outcome. All rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner (the r544-end pin `21f6bf7f...`
remains the adoption frontier until the owner inserts the 545-703 and
704-756 scratch rows). Node counts are df-pn bookkeeping, not distance
or depth claims. check.py/build.py not run (no full repo checkout, per
convention).
