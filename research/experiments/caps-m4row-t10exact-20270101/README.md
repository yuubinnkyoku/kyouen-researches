# caps-m4row-t10exact-20270101 (K8428)

Theorem T10-EXACT: complete zero set of d_10(0)|(a,v). Fast lane,
2027-01-01 (0820z session, continuation 6, second publication).

## Theorem T10-EXACT (universal, hand proof)

    (1) For all integers a >= 11, v >= 0:
        d_10(0)|(a,v) = 0  <=>  0 <= v <= (a-11)//10.
        For a >= 13 the value is strictly positive outside that band.
    (2) a = 11 exception (exception row 1, a=k+1 shape, 6th
        consecutive proven instance):
        d_10(0)|(11,0) = 0;  d_10(0)|(11,1) = -517532198400;
        d_10(0)|(11,2) = -5697448243200;  d_10(0)|(11,v) > 0 for
        v >= 3.
    (3) a = 12 exception (exception row 2, a=k+2 shape, 2nd
        consecutive instance after k=9):
        d_10(0)|(12,0) = 0;  d_10(0)|(12,1) = -2349372211200 < 0;
        d_10(0)|(12,v) > 0 for all v >= 2.
    (4) The a=k+3 row is CLEAN: d_10(13,1) = 79053030604800 > 0
        (pinned in G5), so at k=10 the near-diagonal exception
        pattern is exactly the two rows a=k+1 and a=k+2.

This extends the t=0 column to k = 10: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), the column is now exactly resolved for all
k <= 10.  The a=k+1 row keeps its two-negative-point shape (6th
consecutive proven instance) and the a=k+2 row its single
negative point at v=1 (2nd consecutive instance) - upgrading the
K8425 T0-CORNER AK1-UNIV/AK2-ROWS census observations at k=10 to
proven (k=11 remains census: d_11(13,1) < 0 observed).

THRESHOLD: the out-regime certificate base is a >= 22 = a0(10),
exactly the K8422 THRESH-FLIP value floor(ln 10/ln(10/9))+1 = 22
(published bases 8/10/13/16/19/22 = a0(5..10)); third predictive
consumption of K8422 THRESH-FLIP.  The certificate constant
10*9^12/10^12 = 10(9/10)^12 is exact at a = 22 (equality pinned
there), and the M910 sign scan shows negatives for a in [11,21]
and none from a = 22 (v <= 400, derivation).  Fourth consumption
of K8419 BRACKET-DECOMP:
B10 = 45 d_8 + 240 d_7 + 630 d_6 + 1008 d_5 + 1050 d_4
    + 720 d_3 + 315 d_2 + 80 d_1
(first bracket instance containing d_8; the d_j >= 0 re-tie
starts at a = 10 because of K8424's a=9 exception for d_8).

Component lemma TT-POS-T10 (extends K8407/K8426 TT-POSITIVITY to
t = 10, same threshold-substitution method): for all integers
a >= 10... a >= 11, v >= 0, NumL(10)|(a,v) = 0 iff v <= (a-11)//10
and NumL(10) > 0 beyond.  Proof: s := 10v-(a-10); P_10(a,s) :=
10^9 Q_10(a,(a-10+s)/10) has degree 9 in s with integer
coefficients C10_i(a) (deg_a <= 10); every C10_i has an
all-nonnegative Taylor certificate at a = 12 (positive constant
term; per-coefficient minimal bases range over {6,8,10,11,12},
the uniform base 12 dominates), so P_10 > 0 for all integers
a >= 12, s >= 0; the single exception (a,t) = (11,10) is closed
by an all-positive Taylor certificate of P_10(11, 9+w) at
s_min = 9 (v = 1 gives s = 9).  W_10 > 0 beyond the threshold.

T-FACTOR t=10 (K8423 tie-in): for t=10 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(10) = W_10 Q_10 holds for all a >= 10 (machine-complete in
G1, including the t=a borderline a=10, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..9} (finite
observation, also outside the K8423 scope).  Q10 lead
30000000000(a-5) = 3*10^10*(a-5) is the K8417 Q-LEAD t=10
instance.

## Proof (hand, universal; d_10 = NumL(10) - 10NumL(9)
          + 45NumL(8) - 120NumL(7) + 210NumL(6) - 252NumL(5)
          + 210NumL(4) - 120NumL(3) + 45NumL(2) - 10NumL(1),
          NumL(0) = 0; band10 = (a-11)//10, band9 = (a-10)//9,
          band8 = (a-9)//8)

(i) v <= band10 (a >= 11): DK-ZEROS k=10 (K8406) - all six
    summands of NumL(10) vanish; NumL(t) = 0 for t <= 9 by
    BOARD-ZEROS (band10 <= band_t for t <= 9).  ->  d_10 = 0.

(ii) band10 < v <= band9 (nonempty iff a >= 20): NumL(1..9) = 0
     (BOARD-ZEROS), so d_10 = NumL(10) > 0 by TT-POS-T10 (above).

(iii) v >= band9+1, a >= 22: K8419 BRACKET-DECOMP gives
     d_10 = M910 + B10 with M910 := NumL(10) - 10NumL(9) and
     B10 = 45 d_8 + 240 d_7 + 630 d_6 + 1008 d_5 + 1050 d_4
        + 720 d_3 + 315 d_2 + 80 d_1  >= 0
     by T8/T7/T6/T5/T4/T3/T2/T1-EXACT
     (K8424/K8420/K8418/K8414/K8413/K8411/K8409/K8404; B10 = 0
     for v <= band8, B10 >= 45 d_8 > 0 for v >= band8+1).
     PAIR-910 (9(10v-m) - 10(9v-m) = m >= 0) gives the product
     inequality W_10 * 9^(a-10) * (9v-a+10) >= 10^(a-10) * W_9,
     hence M910 >= W_9 G10_a(v) / (9^(a-10)(9v-a+10)),
     G10_a(v) := 10^(a-10) Q_10(v) - 10*9^(a-10)(9v-a+10) Q_9(v),
     using Q_10 > 0, Q_9 > 0, W_9 > 0, 9v-a+10 = s+1 >= 1
     (s := 9v-a+9 >= 0 iff v >= band9+1).  Lemma G10-POS (new,
     universal for a >= 22): with u = a-9+s = 9v,
     9^9 G10 = 10^(a-10) R10(a,s) - 10*9^(a-10) R9(a,s),
     R10 = 9^9 Q_10(a,u/9), R9 = 9^9 (s+1) Q_9(a,u/9), both
     degree 9 in s with integer coefficients P_i/S_i (deg_a
     <= 10 / <= 9).  For a >= 22, 10(9/10)^(a-10) <= 10*9^12/10^12
     (equality exactly at a=22) and S_i(a) > 0 give
     c_i = 10^(a-10)P_i - 10*9^(a-10)S_i >= 10^(a-10) E22_i/10^12,
     E22_i = 10^12 P_i - 10*9^12 S_i; S_i and E22_i have
     all-positive Taylor certificates at a = 22.

(iv) a in {13..21} (below the a0(10)=22 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {13..20}; NOTE a=21 (the slice just below the base)
     has band10(21) = 1, zero set {0,1}, and needs shift 2 -
     the first non-exception slice in the series whose band is
     nontrivial (structural, not a sign pathology).

(v) a = 12 (exception row 2): p(w+2) all positive ->
     d_10(12,v) > 0 for v >= 2;  d_10(12,1) = -2349372211200.

(vi) a = 11 (exception row 1): p(w+3) all positive ->
     d_10(11,v) > 0 for v >= 3;  d_10(11,1) = -517532198400,
     d_10(11,2) = -5697448243200.

Census (finite observation, corroborating): d_10 zero set matches
band10 exactly on a in [11,45] x v in [0,89] except the two
exception rows; d_10(13,1) > 0 (a=k+3 clean), d_11(13,1) < 0
(k=11's a=k+2 row, census only - candidate for T11).

## Verification

`scripts/verify_t10exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~7.8 s, 79,431 checks), byte-identical re-run (output md5
f34a8ec86ccbb9381229b0e28ab6e7ee):

- G1-REG: engine regression; T-FACTOR t in {2..10} per-a complete
  (t=10 new, a >= 10); Q10 closed form vs K8406 Q_poly(a,10)
  bivariate complete grid (deg_a 10, deg_v 9 -> 11x10); Q9
  re-tie; K8423 Qstar(t=10) == Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T10 - s-substitution complete grid,
  Taylor certificates at a=12, exception (11,10) at s_min=9,
  full engine sign census a in [11,51) x v in [0,81), W10 > 0.
- G4-OUT: regime (iii) - PAIR-910, product inequality,
  s-decomposition (complete bivariate grids 11x10), P/S/E22
  identities, Taylor certificates at 22, exponential bound
  (equality pinned at a=22), main chain, B10 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 10: d_8
  has the K8424 a=9 exception), sub-ranges.
- G5-CENSUS: zero set exact match a in [11,30] x v in [0,50] +
  sparse; a=11/a=12 exception values; a=13 v=1 clean pin.
- G5X-EXT: a in [11,60] x v in [0,150].
- G6-SMALL: a=11..21 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=21 zero set {0,1} structural pin).
- G7-DKX: DK-ZEROS cross-tie k in {1..10} + EXACT converse
  cross-tie k in {2..10} (k=10 skips a in {11,12}; k=9 skips
  a=11, the K8426 exception row inside the range).

Tamper tests 10/10 detected (band+1, Q10 lead+1, P0 lead+1,
Taylor E22_0+1, Taylor S_0+1, engine t=10-selective +1, D10_11
v-coef+1, E22 identity corruption, B10 coeff 240->241, C10
Taylor const+1); all exit 1.
check.py/build.py not run (PC unreachable, scheduled task).
Verdicts NOT consumed; WIN/LOSS adjudication untouched.
