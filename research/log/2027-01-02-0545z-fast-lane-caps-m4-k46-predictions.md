# 2027-01-02 0545z fast lane: caps m4 k=46..48 count-4/exit predictions (post-K8503 addendum)

Sixth deliverable of this fast-lane execution: sharpens the
K8503 watch item into definite, falsifiable predictions for the
next en-scan prelim tables, using the K8501 closed forms (valid
for all k >= 3, so k = 46..48 are in scope) and the K8503 B1
machinery.

## Predictions (all exact-arithmetic computations from the
K8501/K8503 formulas; no new kit, recorded as a prediction note)

```
k   a0(k)  canon  N2(k)  B1(k)  count-4 at canonical
46   175    173    127    47     HOLDS (B1 = k+1: throughout the domain)
47   180    178    131    48     HOLDS
48   184    182    135    49     HOLDS
```

- a0(46) = 175 matches the published k45 prelim first
  computation (df7ac23e72) - cross-check PASS.  a0(47) = 180
  and a0(48) = 184 are first computations.
- For the k=46 prelim table (whenever it is produced): row 44
  (family row k-2) should EXIT exactly at N = 127 = N2(46) with
  count exactly 4 on its whole failing range, and the pure
  {45: 3} segment should be N = 127..128 (NEXP(46) = a0-k = 129,
  pure length 2).  Row 45 (family row k-1) per K8500: fails
  exactly on N <= 128 = NEXP-1 with count 3, first pass at
  N = 129 = a0(46)-46.
- The K8503 watch risk (B1(k) > a0(k)-2 forcing a canonical
  count-4 failure) does NOT materialize at k = 46..48: B1 = k+1
  at all three, i.e. count-4 holds at EVERY in-domain base, not
  just the canonical one.
- The B1(k) = k+1 pattern at k = 46..48 continues the
  post-anomaly stretch (the five failures 6, 9, 14, 18, 23 and
  the elevated B1 values {24:43, 28:64, 31:40, 33:68, 35:61,
  40:52, 44:98} all sit at k <= 44); whether B1 stays at k+1
  for all k >= 45 is open (no monotonicity claim).

## Limits

Finite exact computations for k = 46..48 from proved universal
formulas; not a new universal claim about B1.  check.py/
build.py not run (PC unreachable, scheduled task).  11x11
empty board UNKNOWN; verdicts NOT consumed.
