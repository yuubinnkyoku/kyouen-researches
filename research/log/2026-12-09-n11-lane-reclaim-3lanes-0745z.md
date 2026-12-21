# n11 lane reclaim x3 (BEFORE relaunch): 14171 / 15601 / 5160 owner session env-death (~07:02Z)

Session: 2026-12-09 ~07:45Z long-term-lane session (third party to the
3-lane owner lineage: claim 1dd81a4d 06:00Z -> 06:25Z relaunch with
deadline 1796805660 = 08:41Z; that owner session's publications were the
census 0545Z kit, the 14161/34197 closeout preverify kits and erratum
7e7278e8 ~06:40Z). This session does not consume verdicts.

## Owner death evidence (all timestamps UTC, from on-disk logs)

- The 3 lanes share one owner session (06:25Z relaunch, deadline
  08:41Z). DEADLINE_STOP has NOT fired (claim time ~07:44Z), so this is
  env death, not a deadline stop.
- Per-stream last writes, then all-stream silence with each stream's
  NEXT obligated artifact absent (historical per-pass cadence 3-8 min
  @15M, 7-10 min @30M; third pairs complete in 5-15 min):
  - 14171 lane: 07:01:49 "r2779 15M 4/4 node-exact result=2
    nodes=7147849" (gate closed, r2779.done written).
    r2779.third.A.15000000 never created (42+ min absent at claim
    time).
  - 15601 lane: 07:01:02 "r2826 30M 4/4 node-exact result=1
    nodes=22303664" (gate closed, r2826.done written).
    r2826.third.A.30000000 never created.
  - 5160 lane: 07:01 r1436.15000000.pp2.out (carries "# replay_done",
    result=1 @11,802,261). pp3 never created.
- All 3 streams died inside a 2-minute window (07:01:00-07:01:49),
  consistent with the fleet's recurring progressive env-death teardown
  pattern (waves documented at ~02:37, ~02:55, ~03:36, ~04:52,
  ~05:41Z today).
- No reclaim for this death on main as of the 07:42Z re-fetch (latest
  commits 81bb3866 / b90e1127 / 0fee1943 at 07:38-07:40Z belong to the
  14170/8583 owner session and the dup-group sessions; different lanes
  and file paths, no overlap with this claim).

## In-flight states disclosed (resume-safe, no data loss)

- 14171: r2779 gate closed @15M 4/4 node-exact LOSS(2) @7,147,849
  (.done "2 7147849 15000000"); third pair pending fresh. r2779 is the
  FINAL queue row (56/56) -> the lane completes (LANE14171_DONE) after
  this third pair.
- 15601: r2826 gate closed @30M 4/4 node-exact WIN(1) @22,303,664
  (.done "1 22303664 30000000"); third pair pending fresh at the 30M
  cap; remaining rows r2827..r2835 (9).
- 5160: r1436 15M gate pp1/pp2 complete with replay_done (both
  result=1 @11,802,261, node-exact); pp3/pp4 pending, then third pair;
  remaining r1437..r1450 (14).

## Pins verified (fleet-identical, this session, on-disk sha256)

- host_bin 36542394eb3f7ab0 (3/3), third_impl.js 08ea958ff59c3234
  (3/3), probe-worklist.csv 202992f5434aeeaa (63,758 rows),
  k18.input.csv 40a6aa78aa4eb769; bash -n 3/3 OK.

## Unpublished closed rows (on-disk machine-checked .done/.third.done
+ lane-log cross-check; closed after the 06:25Z relaunch, to be picked
up by the next owner kit publication; earlier rows r2775 / r2820-r2822
/ r1429-r1430 were already disclosed in claim 1dd81a4d)

- 14171: r2776 LOSS(2) two-impl @15M (gate 4/4 @7,921,737 06:31:36 +
  third pair node-identical @9,384,299 06:34:56); r2777 LOSS(2)
  two-impl @15M (gate @10,287,374 06:40:05 + third @12,166,790
  06:44:32; node-exact match with supplement B's r5911==r2777
  prediction); r2778 LOSS(2) two-impl @15M (gate @10,292,575 06:52:49 +
  third @12,165,925 06:57:39).
- 15601: r2823 LOSS(2) two-impl @15M (gate @7,550,996 06:25:42 + third
  @8,644,967 06:29:34); r2824 LOSS(2) two-impl @15M (gate @3,753,492
  06:31:15 + third @4,321,042 06:32:59); r2825 WIN(1) two-impl @15M
  (gate @8,527,300 06:37:13 + third @10,008,791 06:40:46).
- 5160: r1431 LOSS(2) two-impl @15M (gate @4,123,778 06:30:18 + third
  @4,760,366 06:32:14); r1432 LOSS(2) two-impl @15M (gate @6,713,545
  06:35:04 + third @7,913,685 06:38:22); r1433 WIN(1) two-impl @15M
  (gate @4,195,616 06:40:29 + third @4,794,658 06:42:21); r1434 WIN(1)
  two-impl @15M (gate @8,273,256 06:46:11 + third @9,745,780 06:52:32);
  r1435 WIN(1) two-impl @15M (gate @6,438,245 06:55:40 + third
  @7,424,163 06:58:00).

## Battery candidate disclosed (NOT launched by this claim; separate
prereg required first)

- 14171 r2774: gate 4/4 node-exact LOSS(2) @26,832,817 @30M + third
  A/B runlimit:cap @30M (30,000,001 nodes, .third.done "0 30000001
  30000000 indef") -> third-60M battery candidate, same pattern as
  r2773 (250th kit) and r1399. The claiming session plans a separate
  prereg + launch AFTER the 14171 driver completes its final row
  (keeps concurrent streams <= 6; battery un-niced per the r5778
  starvation lesson).

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (14171/15601/5160
included) remain UNKNOWN at all times; verdicts not consumed; all rows
adoption-pending scratch; WIN/LOSS rulings are the chain owner's alone;
nodes/wall_s are df-pn bookkeeping, not game outcomes or distances;
check.py/build.py not run (no repo checkout, customary disclosure);
computer unreachable (scheduled-task run).
