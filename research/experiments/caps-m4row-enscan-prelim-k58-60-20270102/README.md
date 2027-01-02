# caps-m4row-enscan-prelim-k58-60-20270102

0830z fast lane, first deliverable: first full en-scan threshold
table computation at k = 58, 59, 60, plus the K8508 E2 exit-law
crosscheck extended to k = 46..60 (15/15) and the a0(k)
characterization series extended to k = 170.  (Session lineage:
891f124a k=46..48, 19d9664a k=49..51, 8d656ec6 k=52..54,
82f9be18 k=55..57.)

## Headline results

- a0(58)=234, a0(59)=239, a0(60)=244: the K8511 a0series
  characterization values are now TABLE-CONFIRMED (single first pass
  at NEXP = a0-k = 176/180/184, persistence clean).  The a0-k
  first-pass law is now **26 consecutive k** (k=35..60); the
  THRESH-FLIP characterization is table-confirmed through k=60.
- **K8508 E2 exit law crosschecked at k=46..60, 15/15**: the row
  k-4 table exit equals the base-free closed form N4*(k) at every k
  (..., 168, 173, 177, 181).  Inputs are the published outputs of the
  four earlier kits (byte-verified against main) plus this kit's
  outputs.
- **Two-step exit dips are a RECURRING phenomenon, not a k=56
  fluke**: k=59 rows 7 and 8 and k=60 rows 7, 8 and 10 all show a
  pre-dip at exit-2 before the deep exit-1 dip (k=56 row 9 was the
  only prior instance).  The "all anomalies at exit-1" observation
  now reads: holds at k=46..55, 58; broken at k=56, 59, 60.
- **Dip depth record 49** (k=59, row 8 at N=65: count 4 vs staircase
  53), then 48 (k=60, row 10 at N=79: count 4 vs 52).  Prior record
  was 45 (k=56).
- **Row k-5 exit = N4*-2 at k=58** (171 vs N4*=173): the second
  N4*-2 exception after k=52; k=59/60 return to N4*-1 (176/180).
  Census k=46..60 (machine-verified over the 15 published tables):
  13 of 15 at N4*-1, exceptions k=52 and k=58 (both N4*-2).
- **k=59 tail crash cluster**: rows k-6 (53), k-5 (54), k-3 (56) and
  k-2 (57) all dip at exit-1 (counts 1/4/3/1); k=60 moves the crash
  to rows k-7 (53) and k-6 (54).  k=58's tail dips sit at rows k-4
  and k-3.  The tail-crash location drifts with k; no row k-1 crash
  reappears in k=58..60.
- **Staircase law at N=55 breaks at k=58 via the head row**: row 7
  is already mid-dip at the window start (count 48 vs staircase 53),
  then dips to 17 at N=56 and exits at 57.  k=59/60 are clean at
  N=55.  f(55) stays 7 at all three k (no drop to 6; the k=50->57
  descent rhythm did not continue to k=64 within this range).
- Series laws continue: lo = 33/34/34 (pair law 23+floor((k-37)/2)
  now **24 consecutive**, k=37..60), band break width 11/11/12
  (floor((k-36)/2) now **23 consecutive**, k=38..60; width 11 first
  at k=58, 12 first at k=60), G6 LP > (k-1)LS **26 consecutive**,
  NEXP-N2* gap 2/1/1 (k=46..60 series ..., 2, 2, 2, 2, 1, 1).
- Records: identical stalls 59 (k=58), 61 (k=59), 60 (k=60);
  deviant stalls 16 at k=60.
- a0 series extended to k=170 (THRESH-FLIP characterization, exact
  integer arithmetic): increment-6 events at k =
  64, 69, 73, 77, 80, 82, 85, ... with shrinking gaps
  (5, 4, 4, 3, 2, 3, 2, 2, ...), and the **first increment-7 at
  k=166** (a0(166)=847).  a0(61..64) = 249/254/259/265 confirms the
  K8511 reading (first +6 at k=64).

## Gates (fail-closed, all PASS)

P0 provenance (T35-EXACT engine blob SHA 3f36104f...), P1 a0
literals (K8511 characterization values; the first-pass gate is the
table-confirmation test), C1 construction, A2 two-route table
agreement + first-pass + persistence + sign identity, G6 + ncp
laws.  The n4star mode REQUIRES the 15/15 closed-form equality.
Checks: prelim58 11870, prelim59 12253, prelim60 12642, a0series
56034, n4star15 63.  Re-runs byte-identical (prelim58, n4star15,
a0series).

## Files

- scripts/k58_60_prelim.py - extends the published k55-57 kit script
  (82f9be18) with prelim58/59/60 modes; a0series extended to k=170
  with increment-event recording; n4star mode takes any consecutive
  run from k=46 (15 used here).
- output/prelim58_report.json - k=58 run (11870 checks, PASS):
  staircase-at-55 broken by head row 7 (48 vs 53), row k-5 exit
  N4*-2 (second exception), tail dips at rows k-4/k-3, stalls 59.
- output/prelim59_report.json - k=59 run (12253 checks, PASS):
  two-step dips at rows 7 and 8, dip depth record 49, tail crash
  cluster rows k-6/k-5/k-3/k-2, lo 34, stalls 61.
- output/prelim60_report.json - k=60 run (12642 checks, PASS):
  two-step dips at rows 7, 8 and 10, dip depth 48, tail crash at
  rows k-7/k-6, band width 12 first, lo 34.
- output/a0series_report.json - a0(k) characterization k=49..170
  (56034 checks, PASS): first increment-7 at k=166, increment-6
  event list with shrinking gaps.
- output/n4star15_report.json - 15/15 crosscheck k=46..60 (63
  checks, PASS).

## Reproduce

    python3 scripts/k58_60_prelim.py <repo_root> prelim58|prelim59|prelim60
    python3 scripts/k58_60_prelim.py <repo_root> a0series
    python3 scripts/k58_60_prelim.py <repo_root> n4star <15 report paths k=46..60>

## Limits

- Finite exact computations; series readings are observations.
- a0(61)..a0(170) are characterization values (table-confirmed only
  through k=60); NEXP predictions beyond k=60 rest on the unproven
  26-consecutive first-pass law.
- The two-step dip recurrence (k=56, 59, 60) is a recorded
  observation; no closed form for its location is claimed.  The
  structural companion kit caps-m4row-crossorder-20270102 (same
  session) shows all dip crossed-sets are contiguous j-blocks and
  all two-step rows sit in the j-descending region.
- 11x11 empty board remains UNKNOWN, no verdicts consumed, no
  WIN/LOSS adjudication.  check.py/build.py not run (no PC access,
  scheduled task).
