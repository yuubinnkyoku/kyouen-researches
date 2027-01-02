# 2027-01-02 0245z fast lane: caps m4 k=36 E_N scan prelim (base 126)

Fifth deliverable of the 0245z fast-lane session (caps m4 row),
after T33-EXACT (K8488, 857ec134), T34-EXACT (K8489, cee0a009),
T35-EXACT (K8493, 79e42333) and the k=36 depth-3 pin log
(7d1e1c6f).  This pre-runs the G4 E_N scan that the future
T36-EXACT kit will need, on the published T35 kit machinery,
and records the failure table as a finite observation.  It also
resolves the K8493 T36 outlook item "NEXP expected 92" and
delivers an independent predictive confirmation of the
K8490/K8491 single-scalar threshold mechanism at a new k.

## Method

The published T35-EXACT kit (K8493, commit 79e42333) was
imported main-guard-safe from the freshly fetched published
bytes.  The k=36 G-decomposition objects were built with the
kit's own polynomial machinery and the S-side convention
(7th consumption at k=35, 8th here): R_36(a,s) = 35^35
Q_36(a,(a-35+s)/35) and R_35'(a,s) = 35^35 (s+1) Q_35(a,
(a-35+s)/35) - the subst mult power is the divisor 35 = k-1
itself, which at k=36 also equals deg(Q_36) = 35, so both
sides have s-degree 35 (36 integer coefficients each).  All
checks below ran clean on the first attempt:

- integrality of R_36/R_35' s-coefficients over the family
  grids apts = 48..84 (37 pts, deg_a <= 36) and spts = 48..83
  (36 pts, deg_a <= 35) and at a in {128, 129, 165};
- the bivariate identity 35^35 G_36 = 36^(a-36) R_36 -
  36*35^(a-36) R_35' (with s = 35v-a+35, v = (a-35+s)/35)
  verified exactly on a in {128, 129, 150} x s in 0..35;
- family degree validation at a in {128, 129, 165} (36/36
  coefficients each side).

E_N scan at base 126 = a0(36)-2, rows i = 0..35, N = 55..92:
E_N_i = 36^N P_i - 36*35^N S_i, Newton form over 36 points
a = 126..161, counting negative Newton coefficients (const
<= 0 counted as bad), exactly mirroring the T35 kit's G4 scan
at base 121.

## Results (finite observation)

1. N = 92 = a0(36) - 36 is the FIRST all-nonneg pass.  The
   minimality pattern N = a0(k) - k CONTINUES at k = 36,
   exactly as the K8493 T36 outlook forecast (NEXP 92).

2. The DEGENERATE SAME-ROW PAIR RETURNS at k = 36: both
   N = 91 and N = 90 fail ONLY on row i = 35 (3 negative
   Newton entries each), exactly the k = 32 shape (N = 77/76
   both {31: 3}) and the k = 34 shape (N = 84/83 both
   {33: 3}), and unlike the odd k solo shape (k = 33: N = 80
   alone {32: 3}; k = 35: N = 87 alone {34: 3}).  The failure
   type over k = 32..36 is now pair -> solo -> pair -> solo ->
   pair: the solo/pair type STRICTLY ALTERNATES with the
   parity of k (five consecutive k, finite observation).
   This is an independent predictive CONFIRMATION of the
   K8490/K8491 single-scalar threshold mechanism at k = 36:
   their reading (degenerate pairs at k = 32/34 are the usual
   final stall, failure tables determined by the scalar
   r(N) = k^(N-1)/(k-1)^N) predicted exactly this pair shape
   at the next even k, before this scan was run.

3. Failure table tail: N = 89 on {34: 4, 35: 3}; N = 88 on
   {33: 5, 34: 4, 35: 3}; N = 87 on {32: 6, 33: 5, 34: 4,
   35: 3}; N = 86 on {31: 7, ..., 35: 3}; N = 85 on
   {30: 8, ..., 35: 3} - the same shifted-staircase family as
   k = 35, one row deeper.

4. N = 55 fails on rows 13..35 (23 rows, 322 negative
   entries, counts 25, 24, ..., 3): the staircase
   count(i) = 38 - i = (k+2) - i, one row deeper and one
   count up from k = 35's 37 - i over rows 14..34 - the
   K8490/K8491 staircase law (k+2) - i holds at k = 36
   exactly.  Mid-table single-row count anomalies of the
   kind k = 35 showed at N = 57 appear here at N = 56
   (row 13: 22) and N = 83 (row 28: 8).

The T36-EXACT kit remains the owner of the universal proof;
its G4 scan at base 126 should reproduce this table exactly.
a0(36) = 128 itself is exact-confirmed (K8493 session,
A = 127 fails cond2).

## Session notes

All computation ran from the PUBLISHED T35 kit bytes fetched
fresh from main (no unreproducible local state; the sandbox
workspace was reset earlier in the session and every
deliverable since was rebuilt from published bytes).
check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN; verdicts NOT consumed; WIN/LOSS
adjudication is the chain owner's prerogative.
