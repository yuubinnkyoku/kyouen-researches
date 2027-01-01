# caps-m4row-t11exact-20270101 (K8431)

Theorem T11-EXACT: complete zero set of d_11(0)|(a,v). Fast lane,
2027-01-01 (0930z session, first publication).

## Theorem T11-EXACT (universal, hand proof)

    (1) For all integers a >= 12, v >= 0:
        d_11(0)|(a,v) = 0  <=>  0 <= v <= (a-12)//11.
        For a >= 14 the value is strictly positive outside that band.
    (2) a = 12 exception (exception row 1, a=k+1 shape, 7th
        consecutive proven instance):
        d_11(0)|(12,0) = 0;  d_11(0)|(12,1) = -17509025318400;
        d_11(0)|(12,2) = -404838740275200;  d_11(0)|(12,v) > 0 for
        v >= 3.
    (3) a = 13 exception (exception row 2, a=k+2 shape, 3rd
        consecutive proven instance after k=9, k=10):
        d_11(0)|(13,0) = 0;  d_11(0)|(13,1) = -139056080486400 < 0;
        d_11(0)|(13,v) > 0 for all v >= 2.
    (4) The a=k+3 row is CLEAN: d_11(14,1) = 2328867459072000 > 0
        (pinned in G5), so at k=11 the near-diagonal exception
        pattern is exactly the two rows a=k+1 and a=k+2.

This extends the t=0 column to k = 11: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), the column is now exactly
resolved for all k <= 11.  The a=k+1 row keeps its two-negative-point
shape (7th consecutive proven instance) and the a=k+2 row its single
negative point at v=1 (3rd consecutive instance) - upgrading the
K8425 T0-CORNER AK1-UNIV/AK2-ROWS census observations at k=11 to
proven.  The a=k+3 cleanliness repeats the K8428 k=10 finding
(2-row pattern), and the k=12 census peek (d_12(13,1) < 0,
d_12(13,2) < 0, d_12(14,1) < 0, d_12(14,2) > 0, d_12(15,1) > 0,
pinned in G5) shows the same 2-row pattern forming at k=12 (finite
observation - candidate for T12).

THRESHOLD: the out-regime certificate base is a >= 26 = a0(11),
exactly the K8422 THRESH-FLIP value floor(ln 11/ln(11/10))+1 = 26
(published bases 8/10/13/16/19/22/26 = a0(5..11)); fourth
predictive consumption of K8422 THRESH-FLIP.  The certificate
constant 11*10^15/11^15 = 11(10/11)^15 is exact at a = 26 (equality
pinned there), and the M11 sign scan shows negatives for a in
[12,25] and none from a = 26 (v <= 400, derivation; first-negative
drift 1,1,1,1,1,2,2,3,3,4,6,8,13,25,195).  Fifth consumption of
K8419 BRACKET-DECOMP:
B11 = 55 d_9 + 330 d_8 + 990 d_7 + 1848 d_6 + 2310 d_5
    + 1980 d_4 + 1155 d_3 + 440 d_2 + 99 d_1
(first bracket instance containing d_9; the d_j >= 0 re-tie
starts at a = 12 because of K8426's TWO exception rows for d_9,
a=10 {1,2} and a=11 {1} - one row more than the d_8 re-tie in
K8428, which only had to skip a=9).

Component lemma TT-POS-T11 (extends K8407/K8426/K8428
TT-POSITIVITY to t = 11, same threshold-substitution method): for
all integers a >= 12, v >= 0, NumL(11)|(a,v) = 0 iff v <= (a-12)//11
and NumL(11) > 0 beyond.  Proof: s := 11v-(a-11); P_11(a,s) :=
11^10 Q_11(a,(a-11+s)/11) has degree 10 in
s with integer coefficients C11_i(a) (deg_a <= 11); every C11_i has
an all-nonnegative Taylor certificate at a = 13 (positive constant
term; per-coefficient minimal bases range over {6,8,11,12,13}, the
uniform base 13 dominates), so P_11 > 0 for all integers a >= 13,
s >= 0; the single exception (a,t) = (12,11) is closed by an
all-positive Taylor certificate of P_11(12, 10+w) at s_min = 10
(v = 1 gives s = 10).  W_11 > 0 beyond the threshold.

T-FACTOR t=11 (K8423 tie-in): for t=11 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(11) = W_11 Q_11 holds for all a >= 11 (machine-complete in
G1, including the t=a borderline a=11, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..10} (finite
observation, also outside the K8423 scope).  Q11 lead
855935011833(a-5) = 3*11^11*(a-5) is the K8417 Q-LEAD t=11
instance.

## Proof (hand, universal; d_11 = NumL(11) - 11NumL(10)
          + 55NumL(9) - 165NumL(8) + 330NumL(7) - 462NumL(6)
          + 462NumL(5) - 330NumL(4) + 165NumL(3) - 55NumL(2)
          + 11NumL(1), NumL(0) = 0; band11 = (a-12)//11,
          band10 = (a-11)//10, band9 = (a-10)//9)

(i) v <= band11 (a >= 12): DK-ZEROS k=11 (K8406) - all six
    summands of NumL(11) vanish; NumL(t) = 0 for t <= 10 by
    BOARD-ZEROS (band11 <= band_t for t <= 10).  ->  d_11 = 0.

(ii) band11 < v <= band10: NumL(1..10) = 0 (BOARD-ZEROS), so
     d_11 = NumL(11) > 0 by TT-POS-T11 (above).  (Nonemptiness is
     not used: (ii)/(iii) always partition {v > band11}.)

(iii) v >= band10+1, a >= 26: K8419 BRACKET-DECOMP gives
     d_11 = M11 + B11 with M11 := NumL(11) - 11NumL(10) and
     B11 = 55 d_9 + 330 d_8 + 990 d_7 + 1848 d_6 + 2310 d_5
        + 1980 d_4 + 1155 d_3 + 440 d_2 + 99 d_1  >= 0
     by T9/T8/T7/T6/T5/T4/T3/T2/T1-EXACT
     (K8426/K8424/K8420/K8418/K8414/K8413/K8411/K8409/K8404; B11 = 0
     for v <= band9, B11 >= 55 d_9 > 0 for v >= band9+1; the d_9
     re-tie needs a >= 12 per K8426's a=10/a=11 exception rows).
     PAIR-10-11 (10(11v-m) - 11(10v-m) = m >= 0) gives the product
     inequality W_11 * 10^(a-11) * (10v-a+11) >= 11^(a-11) * W_10,
     hence M11 >= W_10 G11_a(v) / (10^(a-11)(10v-a+11)),
     G11_a(v) := 11^(a-11) Q_11(v) - 11*10^(a-11)(10v-a+11) Q_10(v),
     using Q_11 > 0, Q_10 > 0, W_10 > 0, 10v-a+11 = s+1 >= 1
     (s := 10v-a+10 >= 0 iff v >= band10+1).  Lemma G11-POS (new,
     universal for a >= 26): with u = a-10+s = 10v,
     10^10 G11 = 11^(a-11) R11(a,s) - 11*10^(a-11) R10(a,s),
     R11 = 10^10 Q_11(a,u/10), R10 = 10^10 (s+1) Q_10(a,u/10), both
     degree 10 in s with integer coefficients P_i/S_i (deg_a
     <= 11 / <= 10).  For a >= 26, 11(10/11)^(a-11) <= 11*10^15/11^15
     (equality exactly at a=26) and S_i(a) > 0 give
     c_i = 11^(a-11)P_i - 11*10^(a-11)S_i >= 11^(a-11) E26_i/11^15,
     E26_i = 11^15 P_i - 11*10^15 S_i; S_i and E26_i have
     all-positive Taylor certificates at a = 26.

(iv) a in {14..25} (below the a0(11)=26 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {14..22}; a in {23,24,25} have band11 = 1, zero set
     {0,1}, and need shift 2 - the structural K8428 a=21
     precedent repeating on three slices (non-exception slices
     with nontrivial band below the base).

(v) a = 13 (exception row 2): p(w+2) all positive ->
     d_11(13,v) > 0 for v >= 2;  d_11(13,1) = -139056080486400.

(vi) a = 12 (exception row 1): p(w+3) all positive ->
     d_11(12,v) > 0 for v >= 3;  d_11(12,1) = -17509025318400,
     d_11(12,2) = -404838740275200.

Census (finite observation, corroborating): d_11 zero set matches
band11 exactly on a in [12,45] x v in [0,89] except the two
exception rows (derivation); the kit G5/G5X re-checks
a in [12,31) x v in [0,51] and a in [12,61) x v in [0,150].

## Verification

`scripts/verify_t11exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~8.4 s, 80,819 checks), byte-identical re-run (output md5
d214c3118d04a28fad499b89c793b714):

- G1-REG: engine regression; T-FACTOR t in {2..11} per-a complete
  (t=11 new, a >= 11); Q11 closed form vs K8406 Q_poly(a,11)
  bivariate complete grid (deg_a 11, deg_v 10 -> 12x11); Q10
  re-tie; K8423 Qstar(t=11) == Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T11 - s-substitution complete grid,
  Taylor certificates at a=13, exception (12,11) at s_min=10,
  full engine sign census a in [12,52) x v in [0,86), W11 > 0.
- G4-OUT: regime (iii) - PAIR-10-11, product inequality,
  s-decomposition (complete bivariate grids 12x11), P/S/E26
  identities, Taylor certificates at 26, exponential bound
  (equality pinned at a=26), main chain, B11 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 12: d_9
  has the K8426 a=10 AND a=11 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [12,31) x v in [0,51] +
  sparse; a=12/a=13 exception values; a=14 v=1 clean pin;
  k=12 census peek pins (T12 candidate).
- G5X-EXT: a in [12,61) x v in [0,150].
- G6-SMALL: a=12..25 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=23/24/25 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..11} + EXACT converse
  cross-tie k in {2..11} (k=11 skips a in {12,13}; k=10 skips
  a=12, the K8428 exception row inside the range).

Tamper tests 10/10 detected (band+1, Q11 lead+1, P0 lead+1,
Taylor E26_0+1, Taylor S_0+1, engine t=11-selective +1, D11_12
v-coef+1, E26 identity corruption, B11 coeff 330->331, C11
Taylor const+1); all exit 1.
check.py/build.py not run (PC unreachable, scheduled task).
Verdicts NOT consumed; WIN/LOSS adjudication untouched.
11x11 empty board UNKNOWN.
