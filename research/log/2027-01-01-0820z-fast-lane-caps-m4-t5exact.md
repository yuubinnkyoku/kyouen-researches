# 2027-01-01 0820z fast lane: caps-m4 T5-EXACT (K8414)

Session: fast lane, continuation after K8413 (T4-EXACT, same lane).

## Result

Theorem T5-EXACT published as K8414 with kit
research/experiments/caps-m4row-t5exact-20270101/:

    (1) a >= 7:  d_5(0)|(a,v) = 0  <=>  0 <= v <= (a-6)//5,
        strictly positive outside;
    (2) a = 6 exception fully characterized: zero at v = 0,
        negative at v in {1,2} (-26880, -129360), positive for
        all v >= 3.

This resolves the K8413 open task "k=5 EXACT" and promotes the k=5
slice of the K8411 G7-KMAP observation to a universal theorem with
the a=k+1 violation set exactly characterized. The t=0 column is
now exactly resolved for all k <= 5 (K8409, K8411, K8413, K8414).

## New structures

1. T-FACTOR t=5 (per-a complete, a in [6,29] x v in [0,a]): the
   product form NumL(5) = W_5 Q_5 holds with
   W_5 = prod_{m=0}^{a-6}(5v-m) and Q_5 quartic in v, lead
   9375(a-5) = 3*5^5*(a-5) -- further confirming the general
   lead(Q_t) = 3 t^t (a-5) pattern (t in [1,5] now).

2. Lemma G-POS (the k=5 analogue of K8413's F-POS): with
   s = 4v-a+4, 256G = 5^(a-5)R_5 - 5*4^(a-5)R_4, quartic in s.
   The K8413-style crude domination constant 16/5 FAILS
   (E_4 = 5P_4 - 16S_4 < 0 for a <= 10); the correct certificate
   is E8_i = 125P_i - 320S_i with constant 320/125 = 2.56 =
   5(4/5)^3 exactly the a=8 threshold value, and both S_i and
   E8_i have all-positive Taylor certificates at a = 8 (uniform
   base, no finite prefix needed). The a=7 slice genuinely fails
   (c_4(7) < 0, G < 0 for v >= 18) -- the first k where the
   comparison lane needs a separate small-a closure.

3. Small-a closure technique: for fixed a in {6,7}, d_5(0)|(a,v)
   is an explicit univariate polynomial (per-a complete identity,
   degree 5 resp. 6); shifting v = w+c (c=1 for a=7, c=3 for a=6)
   gives all-positive coefficient forms, closing positivity for
   all v >= c in one line each. The a=6 negative points
   (v in {1,2}) are explicit values. This is the designated
   template for k >= 6 (a = k+1 closures).

4. Three-term bracket: 10NumL(3) - 10NumL(2) + 5NumL(1) >= 0
   needs only the K8411 E_a chain (NumL(3)-NumL(2) >=
   W_2 E_a/(2^(a-3)(2v-a+3)) > 0 for v >= v_lo) plus
   NumL(1) >= 0 (T1) -- the E_a positivity theorem is reused
   verbatim as a black box, no new bracket certificate needed.

## Verification

Kit: 8 gates, 51,252 checks, ALL PASS ~1.3 s, deterministic
(byte-identical, md5 4b9b4fd77bebbc6507ccf54093b083fb), stdlib
only, exact Fractions, fail-closed. 8/8 tamper tests detected.
check.py/build.py not run (PC unreachable). Verdicts not consumed.

## Process notes

- taylor_shift bug found and fixed during kit construction: the
  synthetic-division quotient is new[1:] (new[0] is the
  remainder), not new[:-1]. The buggy version produced wrong
  (but all-positive!) Taylor lists; the kit's complete-grid
  identity checks caught it (G4-OUT "Stay" failures). All
  certificates were recomputed with the fixed function and
  re-verified against interpolation. K8413's kit is unaffected
  (its certificates pass complete-grid identity checks).
- K number: K8414 confirmed free via commit-message scan (latest
  K item is K8413, commit 72159926; the only later commit is a
  long-lane battery commit without a K item).

## Notes for the next session

- k=6 EXACT is the next slice: expect (a) an explicit polynomial
  closure at a = 7 (= k+1, KMAP observes violations there),
  (b) a G-POS-type certificate with constant 6(5/6)^(a-6) at the
  base a = k+2 = 8 (value 250/36 ~ 6.94) -- the base search may
  need a finite prefix if a=8 certificates are not all-positive,
  (c) Q_6 closed form via Q_poly (t=6 product formula; lead
  should be 3*6^6*(a-5) = 139968(a-5)).
- lead(Q_t) = 3 t^t (a-5) now confirmed for t in [1,5]; worth a
  general-t lemma from the T-FACTOR product formula (the K8406
  Q_poly structure makes the lead term identifiable directly).
- The KMAP a=k+2 (k >= 9) violations will eventually need the
  same explicit-polynomial treatment at a = k+2 for large k.
