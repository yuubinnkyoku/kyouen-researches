# 2027-01-02 0745z fast lane (fourth deliverable): caps m4 k=55..57 en-scan prelim + K8508 E2 exit-law crosscheck extended to k=46..57 (12/12) — head row drops to 7 at k=57 (first time), first two-step exit dip at k=56 (pre-dip at exit−2 breaks the all-anomalies-at-exit−1 reading), dip depth record 45, tail rows clean at all three k

Fourth deliverable of the 0745z session (891f124a, 19d9664a,
8d656ec6).  The k = 55, 56, 57 en_scan tables are computed for the
first time, published as kit `caps-m4row-enscan-prelim-k55-57-20270102`
+ provisional K8513, with the K8508 E2 crosscheck extended to 12
points.

## 1. Measurements (10757 / 11122 / 11493 checks, all PASS, rerun byte-identical)

- a0(55)=219, a0(56)=224, a0(57)=229 — the K8511 a0series
  characterization values are TABLE-CONFIRMED (single first pass
  at NEXP = a0−k = 164/168/172, persistence clean).  The a0−k
  first-pass law is now **23 consecutive k** (k=35..57); the
  THRESH-FLIP characterization is table-confirmed through k=57.
- **K8508 E2 exit law crosschecked at k=46..57, 12/12** (n4star
  mode, 51 checks): the row k−4 table exit equals the base-free
  closed form at every k (..., 156, 160, 164, 168).  The mode now
  accepts any consecutive report run from k=46; the 12 inputs are
  the published outputs of the three earlier session kits
  (byte-verified against main) plus this kit's outputs.
- Tail rows (k−1..k−5) are CLEAN at all three k: no exit−1
  crashes, staircase counts held to the exits, row k−5 exit =
  N4*−1 at all three (159/163/167 vs N4* 160/164/168; 10 of 12 in
  k=46..57, the only exception being the k=52 N4*−2 shift).  The
  k=50..52 crash cluster remains unique in k=46..57.
- Series laws continue: lo = 32/32/33 (pair law 23+⌊(k−37)/2⌋ now
  **21 consecutive**, k=37..57), band break width 9/10/10
  (⌊(k−36)/2⌋ now **20 consecutive**, k=38..57; width 10 first at
  k=56), G6 LP > (k−1)·LS **23 consecutive** (bits 561/554,
  574/567, 588/580), NEXP−N2* gap 2 at all three (k=46..57
  series 2,2,1,1,1,1,2,2,2,2,2,2).
- Records: identical stalls 52 (k=55), then **57 (k=56, tied by
  k=57)**.

## 2. Structural news

- **Head row drops to 7 at k=57** — first time below 8 (f(55) was
  9 for k=46..49, 8 for k=50..56).  Row 7 dips at N=55 itself
  (count 18 vs staircase 52, depth 34) and exits at 56 (startgap
  1), mirroring the k=50 drop-to-8 event (which was row 8,
  count 5 vs 44).
- **First two-step exit dip (k=56, row 9)**: the count-anomaly
  location reading "every anomaly sits at N = exit−1"
  (machine-verified at k=46..55) breaks at k=56 — row 9 shows a
  PRE-DIP at N=67 = exit−2 (count 44 vs staircase 49) before its
  deep dip at N=68 = exit−1 (count 4, **dip depth 45, new program
  record**, previous 40 at k=54).  All other anomalies at
  k=55..57 remain at exit−1.  This was an observation, not a
  published theorem; it is now recorded as broken at k=56.

## 3. Method

Same provenance chain and gate structure as the earlier prelim
kits (fail-closed on engine invariants + a0 literals; structural
quantities recorded, not required; n4star REQUIRES the closed-
form equality).  Re-runs byte-identical (prelim55, n4star12).

## 4. Watch items for the next prelim (k=58..60)

- a0(58)=234, a0(59)=239, a0(60)=244 (characterization); NEXP
  predictions by the first-pass law: 176 / 180 / 184.
- f(55): 7 continues or drops to 6?  Does the drop pattern
  (9→8 at k=50, 8→7 at k=57) suggest 7→6 near k=64 (a0's first
  +6 increment)?
- Two-step dips: does the pre-dip shape recur or spread?
- lo: 33 pairs (k=57,58) then 34 at k=59?  Band width 10 pairs
  (k=56,57) then 11 at k=58?  (⌊(k−36)/2⌋: k=58 → 11.)
- Row k−5 exit = N4*−1: 11th of 13?  Another crash cluster?
- a0 increments: +5 through k=63, then +6 at k=64 — does the
  +6 persist at k=65 (a0(65) characterization pending)?

## Limits

Finite exact computations; series readings are observations, not
universal claims; a0(58)..a0(64) remain characterization-only;
11×11 empty board remains UNKNOWN, no verdicts consumed, no
WIN/LOSS adjudication; check.py / build.py not run (no PC access,
scheduled task).  K8513 is a provisional number.
