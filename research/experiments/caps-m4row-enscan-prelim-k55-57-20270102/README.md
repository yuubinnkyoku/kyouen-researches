# caps-m4row-enscan-prelim-k55-57-20270102

Fourth deliverable of the 0745z fast lane: first full en-scan
threshold table computation at k = 55, 56, 57, plus the K8508 E2
exit-law crosscheck extended to k = 46..57 (12/12).  (Session:
891f124a k=46..48, 19d9664a k=49..51, 8d656ec6 k=52..54.)

## Headline results

- a0(55)=219, a0(56)=224, a0(57)=229: the K8511 a0series
  characterization values are now TABLE-CONFIRMED (single first
  pass at NEXP = a0-k = 164/168/172, persistence clean).  The
  a0-k first-pass law is now **23 consecutive k** (k=35..57);
  the THRESH-FLIP characterization is table-confirmed through
  k=57.
- **K8508 E2 exit law crosschecked at k=46..57, 12/12**: the row
  k-4 table exit equals the base-free closed form N4*(k) at every
  k (..., 156, 160, 164, 168).  The n4star mode now accepts any
  consecutive report run from k=46; its 12 inputs are the
  published outputs of the three earlier kits (byte-verified
  against main) plus this kit's outputs.
- **Head row drops to 7 at k=57** - first time below 8 (f(55)
  was 9 for k=46..49, 8 for k=50..56).  Row 7 dips at N=55 itself
  (count 18 vs staircase 52, depth 34) and exits at 56 (startgap
  1), mirroring the k=50 drop-to-8 event.
- **First two-step exit dip (k=56, row 9)**: the count-anomaly
  location law "every anomaly sits at N = exit-1" (machine-
  verified at k=46..55) breaks at k=56 - row 9 shows a pre-dip
  at N=67 = exit-2 (count 44 vs staircase 49) before its record
  deep dip at N=68 = exit-1 (count 4, **dip depth 45, new
  program record**).  All other anomalies at k=55..57 remain at
  exit-1.
- All tail rows (k-1..k-5) are CLEAN at k=55, 56, 57: no exit-1
  crashes, row k-5 exit = N4*-1 at all three (159/163/167 vs
  N4* 160/164/168; now 10 of 12 in k=46..57, the only exception
  being the k=52 N4*-2 shift).  The k=50..52 crash cluster
  remains unique in k=46..57.
- Series laws continue: lo = 32/32/33 (pair law
  23+floor((k-37)/2) now **21 consecutive**, k=37..57), band
  break width 9/10/10 (floor((k-36)/2) now **20 consecutive**,
  k=38..57; width 10 first at k=56), G6 LP > (k-1)LS **23
  consecutive** (bits 561/554, 574/567, 588/580), NEXP-N2* gap
  2 at all three (k=46..57 series 2,2,1,1,1,1,2,2,2,2,2,2).
- Records: identical stalls 52 (k=55), then **57 (k=56, tied by
  k=57)**.

## Gates (fail-closed, all PASS)

Same structure as the earlier prelim kits: P0 provenance, P1 a0
literals, C1 construction, A2 two-route table agreement +
first-pass + persistence + sign identity, G6 + ncp laws.  The
n4star mode REQUIRES the 12/12 closed-form equality.

## Files

- scripts/k49_57_prelim.py - extends the published k52-54 kit
  script (8d656ec6) with prelim55/56/57 modes; the n4star mode
  now accepts any consecutive k-run from 46.
- output/prelim55_report.json - k=55 run (10757 checks, PASS):
  clean, stalls 52, lo 32, bw 9.
- output/prelim56_report.json - k=56 run (11122 checks, PASS):
  the two-step-dip k (row 9 pre-dip 44 at exit-2 + record depth
  45 at exit-1), stalls 57, bw 10 first.
- output/prelim57_report.json - k=57 run (11493 checks, PASS):
  head row drops to 7 (row 7 dip at N=55, exits 56), lo 33,
  stalls 57.
- output/n4star12_report.json - 12/12 crosscheck k=46..57
  (51 checks, PASS).

## Reproduce

    python3 scripts/k49_57_prelim.py <repo_root> prelim55|prelim56|prelim57
    python3 scripts/k49_57_prelim.py <repo_root> a0series
    python3 scripts/k49_57_prelim.py <repo_root> n4star <12 report paths k=46..57>

Re-runs byte-identical (prelim55, n4star12).

## Limits

- Finite exact computations; series readings are observations.
- The k=56 two-step dip is a new anomaly-shape data point; the
  "all anomalies at exit-1" reading was an observation over
  k=46..55, not a published theorem, and is now recorded as
  broken at k=56 (pre-dip at exit-2).
- a0(58)..a0(64) remain characterization-only; NEXP predictions
  for k=58..64 rest on the unproven 23-consecutive first-pass
  law.
- 11x11 empty board remains UNKNOWN, no verdicts consumed, no
  WIN/LOSS adjudication.  check.py/build.py not run (no PC
  access, scheduled task).
