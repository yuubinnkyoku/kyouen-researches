# caps-m4row-t8exact-20270101 (K8424)

Theorem T8-EXACT: complete zero set of d_8(0)|(a,v). Fast lane,
2027-01-01 (0820z session, continuation 5).

## Theorem T8-EXACT (universal, hand proof)

    (1) For all integers a >= 9, v >= 0:
        d_8(0)|(a,v) = 0  <=>  0 <= v <= (a-9)//8.
        For a >= 10 the value is strictly positive outside that band.
    (2) a = 9 exception (fully characterized):
        d_8(0)|(9,0) = 0;  d_8(0)|(9,1) = -518999040 < 0;
        d_8(0)|(9,2) = -446100480 < 0;  d_8(0)|(9,v) > 0 for all v >= 3.

This extends the t=0 column to k = 8: with K8409 (k=2), K8411 (k=3),
K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), the column is now
exactly resolved for all k <= 8. The a = k+1 row is again the only
non-clean slice, with exactly two negative points at v in {1,2} and
positivity from v = 3 on (4th consecutive proven instance: k = 5, 6, 7,
8; the k=9 census row d_9(10,.) shows the same pattern, K-log addendum
2027-01-01 1be2d526).

THRESHOLD: the out-regime certificate base is a >= 16 = a0(8), exactly
the K8422 THRESH-FLIP value floor(ln 8/ln(8/7))+1 = 16 (the first k
where the certificate base is 2k rather than 2k-2 or 2k-1: published
bases 8/10/13/16 = a0(5)/a0(6)/a0(7)/a0(8)). The certificate constant
46118408/16777216 = 8(7/8)^8 is exact at a = 16. This is the second
consumption of K8422 THRESH-FLIP (after its own obstruction theorem)
and the second consumption of K8419 BRACKET-DECOMP (after K8420):
B8 = 28 d_6 + 112 d_5 + 210 d_4 + 224 d_3 + 140 d_2 + 48 d_1.

T-FACTOR t=8 (K8423 tie-in): for t=8 the K8423 corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(8) = W_8 Q_8 holds for all a >= 8 (machine-complete in G1,
including the t=a borderline a=8, which lies outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..7} (finite observation,
also outside the K8423 scope). Q8 lead 50331648(a-5) = 3*8^8*(a-5)
is the K8417 Q-LEAD t=8 instance.

## Proof (hand, universal; d_8 = NumL(8) - 8NumL(7) + 28NumL(6)
          - 56NumL(5) + 70NumL(4) - 56NumL(3) + 28NumL(2) - 8NumL(1),
          NumL(0) = 0; band8 = (a-9)//8, band7 = (a-8)//7,
          band6 = (a-7)//6, band5 = (a-6)//5)

(i) v <= band8 (a >= 9): DK-ZEROS k=8 (K8406) - all six summands of
    NumL(8) vanish; NumL(t) = 0 for t <= 7 by BOARD-ZEROS (band8 <=
    band_t for t <= 7).  ->  d_8 = 0.

(ii) band8 < v <= band7 (nonempty iff a >= 15): NumL(1..7) = 0
     (BOARD-ZEROS), so d_8 = NumL(8) > 0 by TT-POSITIVITY-T18 t=8
     (K8407, a >= 10).

(iii) v >= band7+1, a >= 16: K8419 BRACKET-DECOMP gives
     d_8 = M87 + B8 with M87 := NumL(8) - 8NumL(7) and
     B8 = 28 d_6 + 112 d_5 + 210 d_4 + 224 d_3 + 140 d_2 + 48 d_1
     >= 0 by T6/T5/T4/T3/T2/T1-EXACT
     (K8418/K8414/K8413/K8411/K8409/K8404; B8 = 0 for v <= band6,
     B8 >= 28 d_6 > 0 for v >= band6+1).  PAIR-87
     (7(8v-m) - 8(7v-m) = m >= 0) gives the product inequality
     W8 * 7^(a-8) * (7v-a+8) >= 8^(a-8) * W7, hence
     M87 >= W_7 G8_a(v) / (7^(a-8)(7v-a+8)),
     G8_a(v) := 8^(a-8) Q_8(v) - 8*7^(a-8)(7v-a+8) Q_7(v),
     using Q_8 > 0, Q_7 > 0, W_7 > 0, 7v-a+8 = s+1 >= 1
     (s := 7v-a+7 >= 0 iff v >= band7+1).  Lemma G8-POS (new,
     universal for a >= 16): with u = a-7+s = 7v,
     7^7 G8 = 8^(a-8) R8(a,s) - 8*7^(a-8) R7(a,s),
     R8 = 7^7 Q_8(a,u/7), R7 = 7^7 (s+1) Q_7(a,u/7), both degree 7
     in s with integer coefficients P_i/S_i (deg_a <= 8 / <= 7).
     For a >= 16, 8(7/8)^(a-8) <= 46118408/16777216 (equality
     exactly at a=16) and S_i(a) > 0 give
     c_i = 8^(a-8)P_i - 8*7^(a-8)S_i >= 8^(a-8) E16_i / 8^8,
     E16_i = 16777216 P_i - 46118408 S_i; S_i and E16_i have
     all-positive Taylor certificates at a = 16 -> positive for all
     real a >= 16 -> all c_i > 0 -> 7^7 G8 > 0 for s >= 0 ->
     M87 > 0 in the regime -> d_8 > 0.

(iv) a in {10..15} (below the a0(8)=16 base): per-a complete
     polynomial identities, all-positive shift at v=1 (G6-SMALL).
     a=15 is the slice where the dead 2k-2=14 and 2k-1=15 patterns
     would have had to work; both fail (M87 < 0 there), the
     explicit closure is load-bearing.

(v) a = 9: d_8(0)|(9,v) = 4999680v + 8547840v^2 - 61931520v^3
     - 230146560v^4 - 273772800v^5 - 93058560v^6 + 108944640v^7
     + 17418240v^8; p(w+3) all positive -> d_8(9,v) > 0 for v >= 3;
     d_8(9,1) = -518999040, d_8(9,2) = -446100480 explicit.

Census (finite observation, corroborating): d_8 zero set matches
band8 exactly on a in [9,40] x v in [0,79] (published as log
addendum 1be2d526 before this kit).

## Verification

`scripts/verify_t8exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~3.8 s, 69,639 checks), byte-identical re-run (output md5
573e75a3a92b30cb68c06a3be13aedc0):

- G1-REG: engine regression; T-FACTOR t in {2..8} per-a complete
  (t=8 new, a >= 8); Q8 closed form vs K8406 Q_poly(a,8) bivariate
  complete grid (deg_a 8, deg_v 7 -> 9x8); Q7 re-tie; K8423
  Qstar(t=8) == Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-MID: regime (ii).
- G4-OUT: regime (iii) - PAIR-87, product inequality,
  s-decomposition (complete bivariate grids 9x8), P/S/E16
  identities, Taylor certificates at 16, exponential bound
  (equality pinned at a=16), main chain, B8 decomposition +
  d_j >= 0 re-tie (a >= 8: d_6 has the K8418 a=7 exception,
  d_5 the K8414 a=6 exception), sub-ranges.
- G5-CENSUS: zero set exact match a in [9,30] x v in [0,50] +
  sparse; a=9 exception values.
- G5X-EXT: a in [9,60] x v in [0,150].
- G6-SMALL: a=9,10,11,12,13,14,15 explicit polynomials (per-a
  complete identities, shifted all-positive forms, exception
  values).
- G7-DKX: DK-ZEROS cross-tie k in {1..8} + EXACT converse
  cross-tie k in {2..8}.

Tamper tests 9/9 detected (band+1, Q8 lead+1, P0 lead+1, Taylor
E16_0+1, Taylor S_0+1, engine t=8-selective +1, D8_9 v-coef+1,
E16 identity corruption, B8 coeff 112->113); all exit 1.
check.py/build.py not run (PC unreachable, scheduled task).
Verdicts NOT consumed; WIN/LOSS adjudication untouched.
