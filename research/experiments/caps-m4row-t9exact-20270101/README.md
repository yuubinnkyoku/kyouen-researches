# caps-m4row-t9exact-20270101 (K8426)

Theorem T9-EXACT: complete zero set of d_9(0)|(a,v). Fast lane,
2027-01-01 (0820z session, continuation 6).

## Theorem T9-EXACT (universal, hand proof)

    (1) For all integers a >= 10, v >= 0:
        d_9(0)|(a,v) = 0  <=>  0 <= v <= (a-10)//9.
        For a >= 12 the value is strictly positive outside that band.
    (2) a = 10 exception (exception row 1, same shape as a=k+1 for
        k = 5..8): d_9(0)|(10,0) = 0;  d_9(0)|(10,1) = -16016071680;
        d_9(0)|(10,2) = -67010146560;  d_9(0)|(10,v) > 0 for v >= 3.
    (3) a = 11 exception (NEW: the first k with a SECOND exception
        row): d_9(0)|(11,0) = 0;  d_9(0)|(11,1) = -22678548480 < 0;
        d_9(0)|(11,v) > 0 for all v >= 2.

This extends the t=0 column to k = 9: with K8409 (k=2), K8411 (k=3),
K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424 (k=8), the
column is now exactly resolved for all k <= 9. The a = k+1 row keeps
its two-negative-point shape (5th consecutive proven instance), and
k = 9 is the first k where the a = k+2 row is also non-clean: exactly
one negative point at v = 1, positivity from v = 2 on. This turns the
K8411 near-diagonal census observation "d_{k+2}(0)|(k+2... i.e.
a=k+2, v=1 negative for k >= 9" into a load-bearing proven instance
at k = 9 (the k=10,11 instances d_10(12,1), d_11(13,1) remain census
observations, see below).

THRESHOLD: the out-regime certificate base is a >= 19 = a0(9), exactly
the K8422 THRESH-FLIP value floor(ln 9/ln(9/8))+1 = 19 (published bases
8/10/13/16/19 = a0(5)/a0(6)/a0(7)/a0(8)/a0(9)). The certificate
constant 9663676416/3486784401 = 9(8/9)^10 is exact at a = 19 (third
consumption of K8422 THRESH-FLIP) and the exponential bound has
equality pinned at a = 19. Third consumption of K8419 BRACKET-DECOMP:
B9 = 36 d_7 + 168 d_6 + 378 d_5 + 504 d_4 + 420 d_3 + 216 d_2
+ 63 d_1 (d_7 needs a >= 9 per the K8420 a=8 exception).

Component lemma TT-POS-T9 (extends K8407 TT-POSITIVITY-T18 from
t in [1,8] to t = 9, same threshold-substitution method; the K8407
README already noted t >= 9 needs only the same machinery):
for all integers a >= 10, v >= 0, NumL(9)|(a,v) = 0 iff v <= (a-10)//9
and NumL(9) > 0 beyond. Proof: s := 9v-(a-9); P_9(a,s) :=
9^8 Q_9(a,(a-9+s)/9) has degree 8 in s with integer coefficients
C9_i(a) (deg_a <= 9); every C9_i has an all-nonnegative Taylor
certificate at a = 11 (positive constant term), so P_9 > 0 for all
integers a >= 11, s >= 0; the single exception (a,t) = (10,9) is
closed by an all-positive Taylor certificate of P_9(10, 8+w) at
s_min = 8 (v = 1 gives s = 8). W_9 > 0 beyond the threshold, so
NumL(9) = W_9 Q_9 > 0 there.

T-FACTOR t=9 (K8423 tie-in): for t=9 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(9) = W_9 Q_9 holds for all a >= 9 (machine-complete in G1,
including the t=a borderline a=9, outside the K8423 UNIV scope
t <= a-1), and fails for all a in {2..8} (finite observation,
also outside the K8423 scope). Q9 lead 1162261467(a-5) =
3*9^9*(a-5) is the K8417 Q-LEAD t=9 instance.

## Proof (hand, universal; d_9 = NumL(9) - 9NumL(8) + 36NumL(7)
          - 84NumL(6) + 126NumL(5) - 126NumL(4) + 84NumL(3)
          - 36NumL(2) + 9NumL(1), NumL(0) = 0; band9 = (a-10)//9,
          band8 = (a-9)//8, band7 = (a-8)//7)

(i) v <= band9 (a >= 10): DK-ZEROS k=9 (K8406) - all six summands
    of NumL(9) vanish; NumL(t) = 0 for t <= 8 by BOARD-ZEROS
    (band9 <= band_t for t <= 8).  ->  d_9 = 0.

(ii) band9 < v <= band8 (nonempty iff a >= 19): NumL(1..8) = 0
     (BOARD-ZEROS), so d_9 = NumL(9) > 0 by TT-POS-T9 (above).

(iii) v >= band8+1, a >= 19: K8419 BRACKET-DECOMP gives
     d_9 = M98 + B9 with M98 := NumL(9) - 9NumL(8) and
     B9 = 36 d_7 + 168 d_6 + 378 d_5 + 504 d_4 + 420 d_3
        + 216 d_2 + 63 d_1  >= 0
     by T7/T6/T5/T4/T3/T2/T1-EXACT
     (K8420/K8418/K8414/K8413/K8411/K8409/K8404; B9 = 0 for
     v <= band7, B9 >= 36 d_7 > 0 for v >= band7+1).  PAIR-98
     (8(9v-m) - 9(8v-m) = m >= 0) gives the product inequality
     W_9 * 8^(a-9) * (8v-a+9) >= 9^(a-9) * W_8, hence
     M98 >= W_8 G9_a(v) / (8^(a-9)(8v-a+9)),
     G9_a(v) := 9^(a-9) Q_9(v) - 9*8^(a-9)(8v-a+9) Q_8(v),
     using Q_9 > 0, Q_8 > 0, W_8 > 0, 8v-a+9 = s+1 >= 1
     (s := 8v-a+8 >= 0 iff v >= band8+1).  Lemma G9-POS (new,
     universal for a >= 19): with u = a-8+s = 8v,
     8^8 G9 = 9^(a-9) R9(a,s) - 9*8^(a-9) R8(a,s),
     R9 = 8^8 Q_9(a,u/8), R8 = 8^8 (s+1) Q_8(a,u/8), both degree 8
     in s with integer coefficients P_i/S_i (deg_a <= 9 / <= 8).
     For a >= 19, 9(8/9)^(a-9) <= 9663676416/3486784401
     (equality exactly at a=19) and S_i(a) > 0 give
     c_i = 9^(a-9)P_i - 9*8^(a-9)S_i >= 9^(a-9) E19_i / 9^10,
     E19_i = 3486784401 P_i - 9663676416 S_i; S_i and E19_i have
     all-positive Taylor certificates at a = 19 -> positive for all
     real a >= 19 -> all c_i > 0 -> 8^8 G9 > 0 for s >= 0 ->
     M98 > 0 in the regime -> d_9 > 0.

(iv) a in {12..18} (below the a0(9)=19 base): per-a complete
     polynomial identities, all-positive shift at v=1 (G6-SMALL).

(v) a = 11 (exception row 2): d_9(0)|(11,v) polynomial identity;
     p(w+2) all positive -> d_9(11,v) > 0 for v >= 2;
     d_9(11,1) = -22678548480 explicit.

(vi) a = 10 (exception row 1): p(w+3) all positive ->
     d_9(10,v) > 0 for v >= 3;  d_9(10,1) = -16016071680,
     d_9(10,2) = -67010146560 explicit.

Census (finite observation, corroborating): d_9 zero set matches
band9 exactly on a in [10,40] x v in [0,79] except the two exception
rows; the only violations of "a=k+2, v=1 clean" in that census are
at (11,1) (proven here) and, one row further out, d_10(12,1) < 0,
d_11(13,1) < 0 (census only, NOT proven - candidates for T10/T11).

## Verification

`scripts/verify_t9exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~4.6 s, 76,032 checks), byte-identical re-run (output md5
15e72e5cf4a96d28b6efe8be0e558eee):

- G1-REG: engine regression; T-FACTOR t in {2..9} per-a complete
  (t=9 new, a >= 9); Q9 closed form vs K8406 Q_poly(a,9) bivariate
  complete grid (deg_a 9, deg_v 8 -> 10x9); Q8 re-tie; K8423
  Qstar(t=9) == Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T9 - s-substitution complete grid, Taylor
  certificates at a=11, exception (10,9) at s_min=8, full engine
  sign census a in [10,46) x v in [0,71), W9 > 0.
- G4-OUT: regime (iii) - PAIR-98, product inequality, s-decomposition
  (complete bivariate grids 10x9), P/S/E19 identities, Taylor
  certificates at 19, exponential bound (equality pinned at a=19),
  main chain, B9 decomposition + d_j >= 0 re-tie (a >= 9: d_7 has
  the K8420 a=8 exception), sub-ranges.
- G5-CENSUS: zero set exact match a in [10,30] x v in [0,50] +
  sparse; a=10 and a=11 exception values.
- G5X-EXT: a in [10,60] x v in [0,150].
- G6-SMALL: a=10,11,12,13,14,15,16,17,18 explicit polynomials
  (per-a complete identities, shifted all-positive forms, exception
  values).
- G7-DKX: DK-ZEROS cross-tie k in {1..9} + EXACT converse
  cross-tie k in {2..9} (k=9 converse skips a in {10,11},
  the two proven exception rows).

Tamper tests 10/10 detected (band+1, Q9 lead+1, P0 lead+1, Taylor
E19_0+1, Taylor S_0+1, engine t=9-selective +1, D9_10 v-coef+1,
E19 identity corruption, B9 coeff 168->169, C9 Taylor const+1);
all exit 1.
check.py/build.py not run (PC unreachable, scheduled task).
Verdicts NOT consumed; WIN/LOSS adjudication untouched.
