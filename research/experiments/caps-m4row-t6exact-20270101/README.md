# caps-m4row-t6exact-20270101 (K8418)

Theorem T6-EXACT: complete zero set of d_6(0)|(a,v). Fast lane,
2027-01-01 (0820z session, continuation 3).

## Theorem T6-EXACT (universal, hand proof)

    (1) For all integers a >= 8, v >= 0:
        d_6(0)|(a,v) = 0  <=>  0 <= v <= (a-7)//6,
        strictly positive outside that band.
    (2) a = 7 exception (fully characterized):
        d_6(0)|(7,0) = 0;  d_6(0)|(7,1) = -643680 < 0;
        d_6(0)|(7,2) = -924480 < 0;  d_6(0)|(7,v) > 0 for all v >= 3.

This discharges the K8414 open task "k=6 EXACT": the converse direction
of K8406 DK-ZEROS for k=6 (no extra zeros beyond the band), with the
outside-band sign fully determined. Together with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), the t=0 column is now exactly
resolved for all k <= 6. The k=6 slice repeats the k=5 pattern: the
a = k+1 row is the only non-clean slice, with exactly two negative
points at v in {1,2} and positivity from v = 3 on.

## Proof (hand, universal; d_6 = NumL(6) - 6NumL(5) + 15NumL(4)
          - 20NumL(3) + 15NumL(2) - 6NumL(1), NumL(0) = 0)

band := (a-7)//6, band5 := (a-6)//5, band4 := (a-5)//4.

(i) v <= band (a >= 7): DK-ZEROS k=6 (K8406). All six summands of
    NumL(6) vanish individually (v = 0 via the tv factors; v >= 1 via
    j = 6v+6 in [4,a-1] (t1/t2) and [1,a-1] (t3/t4), i = 6v in
    [0,a-1] (t5) and [0,a-2) (t6); 6v <= a-7 used throughout).
    NumL(t) = 0 for t in [1,5] since band <= band_t (BOARD-ZEROS,
    K8406). Hence d_6 = 0.
(ii) band < v <= band5 (a >= 8): NumL(1..5) = 0 (v <= band5 <=
    band_t), so d_6 = NumL(6) > 0 by TT-POSITIVITY-T18 t=6 (K8407,
    needs a >= 7; the t=6 sign determination including the (7,6)
    exception slice is exactly K8407's M3 case).
(iii) v >= band5+1, a >= 10: BRACKET DECOMPOSITION (new):
    d_6 = [NumL(6) - 6NumL(5)] + B6 with
    B6 = 15NumL(4) - 20NumL(3) + 15NumL(2) - 6NumL(1)
       = 15 d_4 + 40 d_3 + 45 d_2 + 24 d_1   (exact combination).
    By T4-EXACT (K8413), T3-EXACT (K8411), T2-EXACT (K8409) and
    T1-CLOSED-FORM (K8404), each d_j >= 0 on the whole plane a >= 6;
    moreover d_j = 0 for v <= band_j. Since band5 < v <= band4 forces
    v <= band_j for j in {1,2,3,4}, B6 = 0 there, while v >= band4+1
    gives d_4 > 0 hence B6 >= 15 d_4 > 0.
    Main comparison PAIR-65: 5(6v-m) - 6(5v-m) = m >= 0 for
    m in [0,a-7], with all factors positive in the regime
    (5v-m >= 5v-a+7 >= 2, 6v-m >= 6v-a+7 >= 0.2a+1), gives
    W_6 >= (6/5)^(a-6) W_5/(5v-a+6). With Q_6 > 0 (TT-POSITIVITY
    t=6 + W_6 > 0 + T-FACTOR K8406) and W_5 > 0, 5v-a+6 = s+1 >= 1
    (s := 5v-a+5 >= 0 iff v >= band5+1):
    NumL(6) - 6NumL(5) >= W_5 G6_a(v)/(5^(a-6)(5v-a+6)),
    G6_a(v) := 6^(a-6) Q_6(a,v) - 6*5^(a-6)(5v-a+6) Q_5(a,v).

    Lemma G6-POS (new, universal for a >= 10): with s = 5v-a+5 and
    u = a-5+s = 5v, 5^5 G6 = 6^(a-6) R6(a,s) - 6*5^(a-6) R5(a,s),
    R6 = 5^5 Q_6(a,u/5) and R5 = 5^5 (s+1) Q_5(a,u/5), both quintic
    in s with integer-polynomial coefficients P_i(a)/S_i(a)
    (deg_a <= 6 / <= 5; closed forms pinned and grid-verified).
    For a >= 10, 6(5/6)^(a-6) <= 625/216 (equality exactly at a=10;
    same structure as T5's 320/125 = 5(4/5)^3 exact at a=8) and
    S_i(a) > 0 give c_i = 6^(a-6)P_i - 6*5^(a-6)S_i >=
    6^(a-6) E10_i(a)/216 with E10_i = 216 P_i - 625 S_i. S_i and
    E10_i have all-positive Taylor certificates at a = 10
    (e.g. S_5 = 234375 + 46875(a-10), E10_5 = 4681065 + 936213(a-10))
    -> positive for all real a >= 10 -> all c_i > 0 -> 5^5 G6 > 0
    for all s >= 0 -> NumL(6) - 6NumL(5) > 0 in the regime.
    Hence d_6 > 0 for v >= band5+1 (strict in both sub-ranges).
(iv) a = 8, 9 (genuinely outside the G6-POS regime: M65 < 0 there,
    e.g. M65(8,2) = -4872960, M65(9,8) < 0, so the explicit closure
    is load-bearing exactly like a = 7 in T5-EXACT):
    d_6(0)|(8,v) = -187200v + 352800v^2 + 2109600v^3 + 735120v^4
      - 5184000v^5 + 4147920v^6 + 1723680v^7 (per-a complete
      identity), p(w+1) = 3697920 + 20820960w + 57668400w^2
      + 96497280w^3 + 97362720w^4 + 55900800w^5 + 16213680w^6
      + 1723680w^7 all positive -> d_6(8,v) > 0 for v >= 1.
    d_6(0)|(9,v) = 1071360v - 3366720v^2 - 8029440v^3 + 11550240v^4
      + 51187680v^5 - 55046880v^6 + 43535520v^7 + 22861440v^8,
      p(w+1) = 63763200 + 429747840w + 1282386240w^2 + 2253094560w^3
      + 2565829440w^4 + 1915392960w^5 + 889822080w^6 + 226427040w^7
      + 22861440w^8 all positive -> d_6(9,v) > 0 for v >= 1.
    In both cases the zero set is {0} = band and there are no
    negative values.
(v)  a = 7: d_6(0)|(7,v) = 43200v + 32400v^2 - 362880v^3 - 641520v^4
      + 194400v^5 + 90720v^6 (per-a complete identity);
    p(w+3) = 52034400 + 132157440w + 124837200w^2 + 58423680w^3
      + 14521680w^4 + 1827360w^5 + 90720w^6 all positive
    -> d_6(7,v) > 0 for v >= 3; d_6(7,1) = -643680,
    d_6(7,2) = -924480 explicit.

## Structural notes

- The certificate constant 625/216 = 6(5/6)^4 is exact at a = 10
  (a - t + 1 = 4), mirroring T5's 320/125 = 5(4/5)^3 exact at a = 8.
  In both kits the base a_0 = 2k-2 makes the exponential bound tight.
- The BRACKET DECOMPOSITION B6 = 15 d_4 + 40 d_3 + 45 d_2 + 24 d_1
  is new machinery: instead of T5's three E_a sub-ranges for
  BRACKET = 10NumL(3) - 10NumL(2) + 5NumL(1), the k=6 bracket is an
  exact positive combination of the already-proven T_j-EXACT
  nonnegativities (j <= 4). Coefficient check:
  15d_4 + 40d_3 + 45d_2 + 24d_1 = 15NumL(4) - 20NumL(3) + 15NumL(2)
  - 6NumL(1). This pattern should generalize: the bracket of
  d_{k+1} is a positive combination of d_1..d_{k-1} (open: the
  general coefficient formula; k=7 bracket would be
  B7 = 21NumL(5) - ... in terms of d_1..d_5).
- K8417 Q-LEAD's universal lead 3t^t(a-5) appears here as
  q_5(a) = 139968(a-5) = 3*6^6*(a-5), and P_5 = q_5, S_5 = 5^5-scaled
  Q5 lead: the s^5 dominance E10_5 = 936213(a-5) > 0 is a direct
  consequence.

## Verifier

`scripts/verify_t6exact.py` (stdlib only, exact Fraction arithmetic,
deterministic, fail-closed). Gates (ALL PASS, ~2.6 s, 60,955 checks):

- G1-REG 6,618: engine NumL(0); T1 per-a complete; T-FACTOR
  t in {2..6} per-a complete (t=6 is new: NumL(6) = W_6 Q_6 on
  a in [6,40] x v in [0,a]); Q6 closed form vs K8406 Q_poly(a,6)
  bivariate complete grid (deg_a 6, deg_v 5 -> 7x6) + support;
  Q2..Q5 re-tie.
- G2-BAND 3,510: DK-ZEROS k=6 mechanism (six summands vanish
  individually), NumL(t <= 5) = 0, d_6 = 0 on the band.
- G3-MID 472: regime (ii).
- G4-OUT 32,861: PAIR-65 factor identity; regime signs (W_5, W_6,
  5v-a+6, NumL(6), Q_6 > 0); product inequality; s-decomposition
  per-a complete grids (R6/R5 vs direct construction, deg pairs
  (6,5)/(5,5)); P/S support; E10 identities; Taylor certificates
  at a=10 (all-positive, identity grids); S_i/E10_i direct
  positivity; exponential bound 216*6*5^(a-6) <= 625*6^(a-6)
  (a in [10,300], equality at a=10); c_i > 0 and 5^5 G6 > 0 on
  s-grid; main chain M65 >= W_5 G6/(5^(a-6)(5v-a+6)) > 0; B6
  decomposition identity; d_j >= 0 re-tie (T_j-EXACT support);
  sub-range structure (B6 = 0 / d_4 > 0) and d_6 = M65 + B6 split.
- G5-CENSUS 1,274: zero set exact match a in [7,30] x v in [0,50]
  + sparse {50,100} + a=7 exception values.
- G5X-EXT 8,154: extended census a in [7,60] x v in [0,150].
- G6-SMALL 183: a=7,8,9 explicit polynomials (per-a complete
  identities on v in [0,30], taylor_shift reproduction, all-positive
  shifted forms, exception values).
- G7-DKX 7,883: DK-ZEROS cross-tie k in {1..6} + EXACT converse
  cross-tie k in {2..6} (mutual consistency with K8409/K8411/
  K8413/K8414 zero sets).

Tamper tests 9/9 fail-closed: band boundary +1, Q6 lead +1, P_0
lead +1, Taylor E10_0 constant +1, Taylor S_0 constant +1, engine
t=6 selective +1, D6_7 v-coefficient +1, E10_5 constant +1, B6
coefficient 40 -> 41. Deterministic: md5 254c1d0f431b828c8cf3df0304879dde
(byte-identical across reruns; timing field excluded from the hash).

## Relations

- Extends K8406 (DK-ZEROS k=6 converse), K8414 (t=0 column k <= 5 ->
  k <= 6; same a=k+1 exception pattern), K8417 (Q6 lead used).
- Depends on K8404, K8406, K8407 (t=6 sign), K8409, K8411, K8413.
- Open: k=7 EXACT (bracket B7 = positive combination of d_1..d_5?
  PAIR-76 with certificate base a=12 = 2k-2, constant 7(6/7)^5
  exact at a=12; a in {9,10,11} likely need explicit closure),
  general k (the bracket-coefficient formula is the key open
  structural question).
