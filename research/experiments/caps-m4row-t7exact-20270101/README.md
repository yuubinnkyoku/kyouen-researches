# caps-m4row-t7exact-20270101 (K8420)

Theorem T7-EXACT: complete zero set of d_7(0)|(a,v). Fast lane,
2027-01-01 (0820z session, continuation 4).

## Theorem T7-EXACT (universal, hand proof)

    (1) For all integers a >= 9, v >= 0:
        d_7(0)|(a,v) = 0  <=>  0 <= v <= (a-8)//7,
        strictly positive outside that band.
    (2) a = 8 exception (fully characterized):
        d_7(0)|(8,0) = 0;  d_7(0)|(8,1) = -17670240 < 0;
        d_7(0)|(8,2) = -1048320 < 0;  d_7(0)|(8,v) > 0 for all v >= 3.

This extends the t=0 column to k = 7: with K8409 (k=2), K8411 (k=3),
K8413 (k=4), K8414 (k=5), K8418 (k=6), the column is now exactly
resolved for all k <= 7. The a = k+1 row is again the only non-clean
slice, with exactly two negative points at v in {1,2} and positivity
from v = 3 on (third consecutive instance: k = 5, 6, 7).

NEW STRUCTURAL BREAK: the general out-regime threshold is a >= 13
= 2k-1, NOT 2k-2 = 12. M76 := NumL(7) - 7NumL(6) < 0 at a = 12
(first at v = 18), so the "threshold = 2k-2" pattern of K8414
(a >= 8 = 2*5-2) and K8418 (a >= 10 = 2*6-2) breaks at k = 7; the
K8419 README observation "base a0 = 2k-2" is corrected here. The
certificate constant 326592/117649 = 7(6/7)^6 is exact at a = 13.

## Proof (hand, universal; d_7 = NumL(7) - 7NumL(6) + 21NumL(5)
          - 35NumL(4) + 35NumL(3) - 21NumL(2) + 7NumL(1), NumL(0) = 0)

band7 := (a-8)//7, band6 := (a-7)//6, band5 := (a-6)//5.

(i)   v <= band7 (a >= 8): DK-ZEROS k=7 (K8406). All six summands
      of NumL(7) vanish individually (v = 0 via the tv factors;
      v >= 1 via j = 7v+7 in [4,a-1] (t1/t2) and [1,a-1] (t3/t4),
      i = 7v in [0,a-1] (t5) and [0,a-2) (t6); 7v <= a-8 used
      throughout). NumL(t) = 0 for t in [1,6] since band7 <= band_t
      (BOARD-ZEROS, K8406). Hence d_7 = 0.
(ii)  band7 < v <= band6 (a >= 9): NumL(1..6) = 0 (v <= band6 <=
      band_t), so d_7 = NumL(7) > 0 by TT-POSITIVITY-T18 t=7
      (K8407; the t=7 sign determination is clean for a >= 9).
(iii) v >= band6+1, a >= 13: BRACKET DECOMPOSITION (K8419):
      d_7 = [NumL(7) - 7NumL(6)] + B7 with
      B7 = 21NumL(5) - 35NumL(4) + 35NumL(3) - 21NumL(2) + 7NumL(1)
         = 21 d_5 + 70 d_4 + 105 d_3 + 84 d_2 + 35 d_1
      (exact combination; the general coefficient formula
      c_j = (k-1-j) C(k,j) of K8419 at k=7). By T5-EXACT (K8414),
      T4-EXACT (K8413), T3-EXACT (K8411), T2-EXACT (K8409) and
      T1-CLOSED-FORM (K8404), each d_j >= 0 on the whole plane
      a >= 7; moreover d_j = 0 for v <= band_j. Since band6 < v <=
      band5 forces v <= band_j for j in {1,..,5}, B7 = 0 there,
      while v >= band5+1 gives d_5 > 0 hence B7 >= 21 d_5 > 0.
      Main comparison PAIR-76: 6(7v-m) - 7(6v-m) = m >= 0 for
      m in [0,a-7], with all factors positive in the regime
      (6v-m >= 6v-a+7 >= 0.2a+1, 7v-m >= 7v-a+7 >= 2), gives
      W_7 >= (7/6)^(a-7) W_6/(6v-a+7). With Q_7 > 0
      (TT-POSITIVITY t=7 + W_7 > 0 + T-FACTOR K8406) and
      W_6 > 0, 6v-a+7 = s+1 >= 1 (s := 6v-a+6 >= 0 iff
      v >= band6+1):
      NumL(7) - 7NumL(6) >= W_6 G7_a(v)/(6^(a-7)(6v-a+7)),
      G7_a(v) := 7^(a-7) Q_7(a,v) - 7*6^(a-7)(6v-a+7) Q_6(a,v).

      Lemma G7-POS (new, universal for a >= 13): with s = 6v-a+6
      and u = a-6+s = 6v, 6^6 G7 = 7^(a-7) R7(a,s) -
      7*6^(a-7) R6(a,s), R7 = 6^6 Q_7(a,u/6) and
      R6 = 6^6 (s+1) Q_6(a,u/6), both degree 6 in s with
      integer-polynomial coefficients P_i(a)/S_i(a)
      (deg_a <= 7 / <= 6; closed forms pinned and grid-verified).
      For a >= 13, 7(6/7)^(a-7) <= 326592/117649 (equality exactly
      at a=13; same structure as T5's 320/125 = 5(4/5)^3 exact at
      a=8 and T6's 625/216 = 6(5/6)^4 exact at a=10, but at
      a = 2k-1 = 13 instead of 2k-2) and S_i(a) > 0 give
      c_i = 7^(a-7)P_i - 7*6^(a-7)S_i >= 7^(a-7) E13_i(a)/117649
      with E13_i = 117649 P_i - 326592 S_i. S_i and E13_i have
      all-positive Taylor certificates at a = 13
      -> positive for all real a >= 13 -> all c_i > 0
      -> 6^6 G7 > 0 for all s >= 0 -> NumL(7) - 7NumL(6) > 0 in
      the regime. Hence d_7 > 0 for v >= band6+1 (strict in both
      sub-ranges).
(iv)  a = 9, 10, 11, 12 (genuinely outside the G7-POS regime:
      M76 < 0 there, e.g. M76(12,18) < 0, so the explicit closure
      is load-bearing; a=12 is the first small case where the
      2k-2 base would have applied under the old pattern):
      d_7(0)|(9,v) = -2177280v + 3487680v^2 + 33344640v^3
        + 22952160v^4 - 43545600v^5 - 80871840v^6 + 107815680v^7
        + 27941760v^8 (per-a complete identity),
        p(w+1) = 68947200 + 471925440w + 1639199520w^2
        + 3410547840w^3 + 4321618560w^4 + 3300091200w^5
        + 1456207200w^6 + 331349760w^7 + 27941760w^8 all positive
        -> d_7(9,v) > 0 for v >= 1.
      d_7(0)|(10,v) = 13970880v - 41459040v^2 - 155917440v^3
        + 228276720v^4 + 588843360v^5 + 811964160v^6
        - 1060164000v^7 + 1423442160v^8 + 444528000v^9,
        p(w+1) all positive (9 coefficients, lead 444528000)
        -> d_7(10,v) > 0 for v >= 1.
      d_7(0)|(11,v) = -108380160v + 408401280v^2 + 743561280v^3
        - 2885480640v^4 - 1524096000v^5 - 3428369280v^6
        + 23883078240v^7 - 16842319200v^8 + 13711148640v^9
        + 5804900640v^10, p(w+1) all positive (lead 5804900640)
        -> d_7(11,v) > 0 for v >= 1.
      d_7(0)|(12,v) = 976872960v - 4185034560v^2 - 3204028800v^3
        + 28305330480v^4 - 16435082160v^5 + 57690244080v^6
        - 323704765440v^7 + 427799297520v^8 - 230112666000v^9
        + 90807781680v^10 + 66403592640v^11, p(w+1) all positive
        (lead 66403592640) -> d_7(12,v) > 0 for v >= 1.
      In all four cases the zero set is {0} = band and there are
      no negative values.
(v)   a = 8: d_7(0)|(8,v) = 443520v + 564480v^2 - 4536000v^3
        - 12035520v^4 - 8694000v^5 + 5317200v^6 + 1270080v^7
        (per-a complete identity);
      p(w+3) = 3450323520 + 9294148080w + 9904058640w^2
        + 5540542560w^3 + 1775602080w^4 + 327060720w^5
        + 31988880w^6 + 1270080w^7 all positive
      -> d_7(8,v) > 0 for v >= 3; d_7(8,1) = -17670240,
      d_7(8,2) = -1048320 explicit.

## Structural notes

- Threshold pattern: general-regime out-band positivity now needs
  a >= 2k-1 at k=7 (13), versus a >= 2k-2 at k=5 (8) and k=6 (10).
  The k=5/k=6 "2k-2" law does not persist; whether 2k-1 is the new
  stable law or the threshold drifts with k is the key open
  question for T8-EXACT (k=8: is the base a0 = 15 = 2k-1 or 14 =
  2k-2? M87 sign scan decides).
- Certificate constant: 326592/117649 = 7(6/7)^6, exact at the
  base a0 = 13. The general-k pattern is (t+1)(t/(t+1))^(t-1)
  exact at a0, now with a0 = 2k-1 for k=7.
- B7 = 21 d_5 + 70 d_4 + 105 d_3 + 84 d_2 + 35 d_1 is the K8419
  BRACKET-DECOMP instance c_j = (k-1-j) C(k,j) at k=7: this kit is
  the first consumer of the universal bracket law.
- Q7 closed form: degree 6 in v, degree <= 7 in a, lead
  2470629(a-5) = 3*7^7*(a-5), exactly the K8417 Q-LEAD t=7
  instance; Q-LEAD's universality (all t >= 1) is thereby tied
  into the k=7 proof.
- T-FACTOR t=7 holds for a >= 7; the a=6 slice fails, which lies
  outside the K8406 title domain t <= a-1 (t=7 needs a >= 7), so
  no conflict.
- a = k+1 exception row: k = 5, 6, 7 all have exactly two negative
  points at v in {1,2} with positivity from v = 3; the magnitude
  pattern is not monotone in k (d_7(8,1) = -17670240 vs
  d_6(7,1) = -643680 vs d_5(6,1) = -26880).

## Verifier

`scripts/verify_t7exact.py` (stdlib only, exact Fraction
arithmetic, deterministic, fail-closed). Gates (ALL PASS, ~3.1 s,
64,367 checks):

- G1-REG 7,382: engine NumL(0); T1 per-a complete; T-FACTOR
  t in {2..7} per-a complete (t=7 is new: NumL(7) = W_7 Q_7 on
  a in [7,40] x v in [0,a]); Q7 closed form vs K8406 Q_poly(a,7)
  bivariate complete grid (deg_a 7, deg_v 6 -> 8x7) + support;
  Q2..Q6 re-tie.
- G2-BAND 3,192: DK-ZEROS k=7 mechanism (six summands vanish
  individually), NumL(t <= 6) = 0, d_7 = 0 on the band.
- G3-MID 369: regime (ii).
- G4-OUT 34,978: PAIR-76 factor identity; regime signs (W_6, W_7,
  6v-a+7, NumL(7), Q_7 > 0); product inequality; s-decomposition
  per-a complete grids (R7/R6 vs direct construction, deg pairs
  (7,6)/(6,6)); P/S support; E13 identities; Taylor certificates
  at a=13 (all-positive, identity grids); S_i/E13_i direct
  positivity; exponential bound 117649*7*6^(a-7) <=
  326592*7^(a-7) (a in [13,300], equality at a=13); c_i > 0 and
  6^6 G7 > 0 on s-grid; main chain M76 >= W_6 G7/(6^(a-7)(6v-a+7))
  > 0; B7 decomposition identity; d_j >= 0 re-tie (T_j-EXACT
  support, a >= 7); sub-range structure (B7 = 0 / d_5 > 0) and
  d_7 = M76 + B7 split.
- G5-CENSUS 1,221: zero set exact match a in [8,30] x v in [0,50]
  + sparse {50,100} + a=8 exception values.
- G5X-EXT 8,003: extended census a in [8,60] x v in [0,150].
- G6-SMALL 340: a=8,9,10,11,12 explicit polynomials (per-a
  complete identities on v in [0,30], taylor_shift reproduction,
  all-positive shifted forms, exception values).
- G7-DKX 8,882: DK-ZEROS cross-tie k in {1..7} + EXACT converse
  cross-tie k in {2..7} (mutual consistency with K8409/K8411/
  K8413/K8414/K8418 zero sets).

Tamper tests 9/9 fail-closed: band boundary +1, Q7 lead +1, P_0
lead +1, Taylor E13_0 constant +1, Taylor S_0 constant +1, engine
t=7 selective +1, D7_8 v-coefficient +1, E13 identity +1, B7
coefficient 70 -> 71. Deterministic: md5 d0ee454166da5cb3cf67e77b5d18d377
(byte-identical across reruns; timing field excluded from the hash).

## Relations

- Extends K8406 (DK-ZEROS k=7 converse), K8418 (t=0 column k <= 6
  -> k <= 7; same a=k+1 exception pattern), K8419 (B7 bracket
  instance consumed), K8417 (Q7 lead used).
- Depends on K8404, K8406, K8407 (t=7 sign), K8409, K8411, K8413,
  K8414, K8419.
- Open: k=8 EXACT (T8: M87 sign scan to decide base a0 = 14 or
  15; bracket B8 = 28d_6+112d_5+280d_4+336d_3+210d_2+56d_1 from
  K8419; G8-POS certificate base a0 with constant 8(7/8)^7), the
  general-k threshold law (2k-2 vs 2k-1 vs drift), and the
  a=k+1 exception-row law (v in {1,2} negative, v >= 3 positive
  for k in {5,6,7} - prove or find a k where it breaks).
