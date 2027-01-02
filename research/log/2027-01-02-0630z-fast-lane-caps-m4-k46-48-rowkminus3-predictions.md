# 2027-01-02 0630z fast lane: caps m4 k=46..48 row k-3 count-5/exit predictions (post-K8506 addendum)

Eighth deliverable of this fast-lane execution (after K8505
3bbcdd5b, K8506 67ee789f): the row k-3 side of the k=46..48
prediction set, complementing the parallel 0545z run's row k-2
predictions (2c8b43ab).  All exact-arithmetic computations from
the K8505/K8506 closed forms (Lemma C and ROW-KMINUS3 are
machine-verified for k <= 45; the D5 exit law and the C9
count-5 equivalence are hand-proved universal under the chain
conditions, which are verified below at each canonical base).
No new kit; recorded as a prediction note.

## Predictions

```
k   a0(k)  canon  NEXP  N3(k)  N2(k)  B3(k)  count-5 at canonical
46   175    173    129    126    127     56    HOLDS
47   180    178    133    130    131     62    HOLDS
48   184    182    136    134    135     71    HOLDS
```

- a0(k) and N2(k) match the parallel run's k=46..48 predictions
  (2c8b43ab: a0 = 175/180/184, N2 = 127/131/135) exactly -
  independent cross-check PASS in both directions (different
  kits, same closed forms).
- For the k=46 prelim table (whenever it is produced): row 43
  (family row k-3) should FAIL exactly on N <= 125 = N3(46)-1
  with count exactly 5 on the whole failing range (no dip:
  B3(46) = 56 << canonical 173, so h3 > 0 there; r(125) <= t_0
  verified exactly), EXIT at N = 126 = N3(46).
- Segments (extending D7 to k = 46..48 as predictions):
  [N3, N2) = [126, 127) failing set {45: 3, 44: 4} (length 1);
  [N2, NEXP) = [127, 129) pure {45: 3} (length 2).
  Together with the row k-2 prediction (row 44 exits at 127
  with count 4 throughout), the full three-deepest-rows picture
  at k = 46: row 43 exits 126, row 44 exits 127, row 45 exits
  129 = NEXP, staircase N3 < N2 < NEXP strictly.
- k = 47: row 44 exits 130, segments [130, 131) = {46: 3,
  45: 4}, [131, 133) = {46: 3}.  k = 48: row 45 exits 134,
  segments [134, 135) = {47: 3, 46: 4}, [135, 136) = {47: 3}.
- The K8506 watch risk (B3(k) > a0(k)-2 forcing a canonical
  count-5 failure) does NOT materialize at k = 46..48: B3 =
  56/62/71, all far below the canonical bases, and the B3(k)
  sequence 51 (k=45), 56, 62, 71 stays mild (vs B1's 702 spike
  at k=23).  Whether B3 stays below a0(k)-2 for all k >= 46
  is open (no monotonicity claim; B3 is not monotone: 125 at
  k=44 then 51 at k=45).
- Chain conditions verified at each canonical base (t_0 < t_1 <
  t_2 < t_3 and ncP[k-3][0..3] > 0, exact arithmetic), so the
  D5 exit law and C9 apply by their hand proofs; the genuinely
  falsifiable content is whether the Lemma C / ROW-KMINUS3
  closed forms (grid-verified only to k = 45) continue to
  match the engine at k = 46..48 - the first live test is the
  k=46 table's row 43.

## Limits

Finite exact computations for k = 46..48 from proved universal
formulas (machine-verified to k = 45); not a new universal
claim about B3 or the closed forms beyond k = 45.
check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN; verdicts NOT consumed.
