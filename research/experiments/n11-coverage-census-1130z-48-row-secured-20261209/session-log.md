# 2026-12-09 n11 coverage census 1130Z (seventh edition)

Third-party session (owns no lane, no battery, no driver; earlier in
this session it published the r5961 independent-implementation kit
re-parse, commit aa87cf62). The 14165/14170 drivers, the r5964 and
r1449 third-60M batteries are owned by a parallel session (reclaim
b5f22cac, relaunch ~11:25Z).

## What was done

- Gather v3 extended +8 DIRS vs the 0800Z edition (r5796 / r5931 /
  r5952 third-60M batteries, r5950 / r5961 indef-100M batteries,
  r5964 / r1399-r1449 / r1449 third-60M batteries; header diff
  disclosed). Run with 5 resume invocations (slow mount, ~23 s/dir;
  atomic sections made resumes lossless).
- Snapshot: 12,627 lines, 59 sections (17 of 76 DIRS without
  r*.done markers), 4,209 marker headers, 0 same-row gate true
  conflicts.
- Parser v4 + planner v4 (byte-identical pinned scripts,
  sha256-verified) run twice each: all five outputs byte-identical.

## Results (vs the 0800Z sixth edition)

- measured keys 2,585 -> **2,635** (+50); measured rows 2,773 ->
  2,824.
- row-secured 45 -> **48**: 15601 (56/56, LANE15601_DONE 08:47:16Z),
  5160 (55/55, LANE5160_DONE 10:10:31Z), 8583 (58/58,
  LANE8583_DONE 09:35:39Z). key-secured 48, gap 0.
- closed dup groups 40 -> **43**, all PASS node-exact, 0 FAIL:
  newly r5830==r588 (gate LOSS(2) @4,227,341 @15M), r5838==r641
  (gate LOSS(2) @4,301,131 @15M), r5960==r5794 (gate @11,227,634 +
  third @13,241,289 @15M, both sides) - all three matching the pinned
  dup-partner predictions byte-for-byte.
- csv-format gate markers 9 -> 11 (+r5950 @36,145,025, +r5961
  @33,441,202, both @100M).
- closeout queue: 14170 remaining 2 keys (54/58 rows, active lane of
  the parallel session), 14165 remaining 8 (46/58, active), 5746: 30,
  1016: 45, then 9001/11426/11779 (4/59 keys via cross-class dups).
- Integrity: 58/59 sections OK; 1 explained FAIL (14165 snap=91
  live=93, file-list growth from the active driver's r5840/r5841
  completions after gather).

## Post-snapshot events (recorded for the next census, not counted here)

- r5964 third-60M battery ALL_COMPLETE 11:39:53Z: third pair
  node-identical LOSS(2) @33,381,208 @60M (gate LOSS(2) @28,217,209
  @30M); closes the third side of BOTH r5964 and r5853 (dupkey,
  reverse prereg 41902921).
- r1449 third-60M battery ALL_COMPLETE 11:38:54Z: third pair
  node-identical WIN(1) @31,830,372 @60M (gate WIN(1) @26,964,405
  @30M); closes 5160's last two-impl-open row.
- 14165 driver progressed r5840 -> r5842 during the census; the
  r5844==r5791 dup obligation (WIN(1) @14,107,041 reproduction) is
  the most important pending machine check when it lands.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN at
all times. No verdict consumed; every row remains adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes are df-pn
bookkeeping. check.py / build.py not run (no repo checkout;
standing disclosure). User's computer unreachable (scheduled task
run).
