# caps-m4row-t12exact-20270101 (K8433)

Theorem T12-EXACT: complete zero set of d_12(0)|(a,v). Fast lane,
2027-01-01 (0930z session, second publication).

## Theorem T12-EXACT (universal, hand proof)

    (1) For all integers a >= 13, v >= 0:
        d_12(0)|(a,v) = 0  <=>  0 <= v <= (a-13)//12.
        For a >= 15 the value is strictly positive outside that band.
    (2) a = 13 exception (exception row 1, a=k+1 shape, 8th
        consecutive proven instance):
        d_12(0)|(13,0) = 0;  d_12(0)|(13,1) = -620297491968000;
        d_12(0)|(13,2) = -26942006381875200;  d_12(0)|(13,v) > 0 for
        v >= 3.
    (3) a = 14 exception (exception row 2, a=k+2 shape, 4th
        consecutive proven instance after k=9, k=10, k=11):
        d_12(0)|(14,0) = 0;  d_12(0)|(14,1) = -7213994016768000 < 0;
        d_12(0)|(14,v) > 0 for all v >= 2.
    (4) The a=k+3 row is CLEAN: d_12(15,1) = 57401099255808000 > 0
        (pinned in G5), so at k=12 the near-diagonal exception
        pattern is exactly the two rows a=k+1 and a=k+2.

This extends the t=0 column to k = 12: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), the column is now
exactly resolved for all k <= 12.  The a=k+1 row keeps its
two-negative-point shape (8th consecutive proven instance) and the
a=k+2 row its single negative point at v=1 (4th consecutive
instance) - upgrading the K8425 T0-CORNER AK1-UNIV/AK2-ROWS census
observations at k=12 to proven.  The a=k+3 cleanliness repeats the
K8428/K8431 finding (2-row pattern, 3rd consecutive k), and the
k=13 census peek (d_13(14,1) < 0, d_13(14,2) < 0, d_13(15,1) < 0,
d_13(15,2) > 0, d_13(16,1) > 0, pinned in G5) shows the same 2-row
pattern forming at k=13 (finite observation - candidate for T13).

THRESHOLD: the out-regime certificate base is a >= 29 = a0(12),
exactly the K8422 THRESH-FLIP value floor(ln 12/ln(12/11))+1 = 29
(published bases 8/10/13/16/19/22/26/29 = a0(5..12)); fifth
predictive consumption of K8422 THRESH-FLIP.  The certificate
constant 12*11^17/12^17 = 12(11/12)^17 is exact at a = 29 (equality
pinned there), and the M12 sign scan shows negatives for a in
[12,28] and none from a = 29 (v <= 400, derivation; first-negative
drift 1,1,1,1,1,1,2,2,3,3,4,5,6,9,13,22,64).  Sixth consumption of
K8419 BRACKET-DECOMP:
B12 = 66 d_10 + 440 d_9 + 1485 d_8 + 3168 d_7 + 4620 d_6
    + 4752 d_5 + 3465 d_4 + 1760 d_3 + 594 d_2 + 120 d_1
(first bracket instance containing d_10; the d_j >= 0 re-tie
starts at a = 13 because of K8428's TWO exception rows for d_10,
a=11 {1,2} and a=12 {1} - the same two-row skip K8426 introduced
for d_9, now shifted one k up).

Component lemma TT-POS-T12 (extends K8407/K8426/K8428/K8431
TT-POSITIVITY to t = 12, same threshold-substitution method): for
all integers a >= 13, v >= 0, NumL(12)|(a,v) = 0 iff v <= (a-13)//12
and NumL(12) > 0 beyond.  Proof: s := 12v-(a-12); P_12(a,s) :=
12^11 Q_12(a,(a-12+s)/12) has degree 11 in s with integer
coefficients C12_i(a) (deg_a <= 12); every C12_i has an
all-nonnegative Taylor certificate at a = 14 (positive constant
term; per-coefficient minimal bases range over
{6,9,11,12,13,14}, the uniform base 14 dominates), so P_12 > 0 for
all integers a >= 14, s >= 0; the single exception (a,t) = (13,12)
is closed by an all-positive Taylor certificate of P_12(13, 11+w)
at s_min = 11 (v = 1 gives s = 11).  W_12 > 0 beyond the threshold.

T-FACTOR t=12 (K8423 tie-in): for t=12 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(12) = W_12 Q_12 holds for all a >= 12 (machine-complete in
G1, including the t=a borderline a=12, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..11} (finite
observation, also outside the K8423 scope).  Q12 lead
26748301344768(a-5) = 3*12^12*(a-5) is the K8417 Q-LEAD t=12
instance.

## Proof (hand, universal; d_12 = NumL(12) - 12NumL(11)
          + 66NumL(10) - 220NumL(9) + 495NumL(8) - 792NumL(7)
          + 924NumL(6) - 792NumL(5) + 495NumL(4) - 220NumL(3)
          + 66NumL(2) - 12NumL(1), NumL(0) = 0; band12 = (a-13)//12,
          band11 = (a-12)//11, band10 = (a-11)//10)

(i) v <= band12 (a >= 13): DK-ZEROS k=12 (K8406) - all six
    summands of NumL(12) vanish; NumL(t) = 0 for t <= 11 by
    BOARD-ZEROS (band12 <= band_t for t <= 11).  ->  d_12 = 0.

(ii) band12 < v <= band11: NumL(1..11) = 0 (BOARD-ZEROS), so
     d_12 = NumL(12) > 0 by TT-POS-T12 (above).  (Nonemptiness is
     not used: (ii)/(iii) always partition {v > band12}.)

(iii) v >= band11+1, a >= 29: K8419 BRACKET-DECOMP gives
     d_12 = M12 + B12 with M12 := NumL(12) - 12NumL(11) and
     B12 = 66 d_10 + 440 d_9 + 1485 d_8 + 3168 d_7 + 4620 d_6
        + 4752 d_5 + 3465 d_4 + 1760 d_3 + 594 d_2 + 120 d_1 >= 0
     by T10/T9/T8/T7/T6/T5/T4/T3/T2/T1-EXACT
     (K8428/K8426/K8424/K8420/K8418/K8414/K8413/K8411/K8409/K8404;
     B12 = 0 for v <= band10, B12 >= 66 d_10 > 0 for
     v >= band10+1; the d_10 re-tie needs a >= 13 per K8428's
     a=11/a=12 exception rows).  PAIR-11-12
     (11(12v-m) - 12(11v-m) = m >= 0) gives the product inequality
     W_12 * 11^(a-12) * (11v-a+12) >= 12^(a-12) * W_11, hence
     M12 >= W_11 G12_a(v) / (11^(a-12)(11v-a+12)),
     G12_a(v) := 12^(a-12) Q_12(v) - 12*11^(a-12)(11v-a+12) Q_11(v),
     using Q_12 > 0, Q_11 > 0, W_11 > 0, 11v-a+12 = s+1 >= 1
     (s := 11v-a+11 >= 0 iff v >= band11+1).  Lemma G12-POS (new,
     universal for a >= 29): with u = a-11+s = 11v,
     11^11 G12 = 12^(a-12) R12(a,s) - 12*11^(a-12) R11(a,s),
     R12 = 11^11 Q_12(a,u/11), R11 = 11^11 (s+1) Q_11(a,u/11),
     both degree 11 in s with integer coefficients P_i/S_i
     (deg_a <= 12 / <= 11).  For a >= 29, 12(11/12)^(a-12) <=
     12*11^17/12^17 (equality exactly at a=29) and S_i(a) > 0 give
     c_i = 12^(a-12)P_i - 12*11^(a-12)S_i >= 12^(a-12) E29_i/12^17,
     E29_i = 12^17 P_i - 12*11^17 S_i; S_i and E29_i have
     all-positive Taylor certificates at a = 29.

(iv) a in {15..28} (below the a0(12)=29 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {15..24}; a in {25,26,27,28} have band12 = 1, zero set
     {0,1}, and need shift 2 - the structural K8431 a=25
     precedent repeating on FOUR slices (non-exception slices with
     nontrivial band below the base; the count grew 1 (K8428,
     a=21) -> 3 (K8431, a=23..25) -> 4 (here, a=25..28)).

(v) a = 14 (exception row 2): p(w+2) all positive ->
     d_12(14,v) > 0 for v >= 2;  d_12(14,1) = -7213994016768000.

(vi) a = 13 (exception row 1): p(w+3) all positive ->
     d_12(13,v) > 0 for v >= 3;  d_12(13,1) = -620297491968000,
     d_12(13,2) = -26942006381875200.

Census (finite observation, corroborating): d_12 zero set matches
band12 exactly on a in [13,50] x v in [0,99] except the two
exception rows (derivation); the kit G5/G5X re-checks
a in [13,31) x v in [0,51] and a in [13,61) x v in [0,150].

## Verification

`scripts/verify_t12exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~9.3 s, 82,825 checks), byte-identical re-run (output md5
ab65188a9f6642a90256804c7a1a501c):

- G1-REG: engine regression; T-FACTOR t in {2..12} per-a complete
  (t=12 new, a >= 12); Q12 closed form vs K8406 Q_poly(a,12)
  bivariate complete grid (deg_a 12, deg_v 11 -> 13x12); Q11
  re-tie (K8431 table vs Q_poly(a,11)); K8423 Qstar(t=12) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T12 - s-substitution complete grid,
  Taylor certificates at a=14, exception (13,12) at s_min=11,
  full engine sign census a in [13,52) x v in [0,86), W12 > 0.
- G4-OUT: regime (iii) - PAIR-11-12, product inequality,
  s-decomposition (complete bivariate grids 13x12), P/S/E29
  identities, Taylor certificates at 29, exponential bound
  (equality pinned at a=29), main chain, B12 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 13: d_10
  has the K8428 a=11 AND a=12 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [13,31) x v in [0,51] +
  sparse; a=13/a=14 exception values; a=15 v=1 clean pin;
  k=13 census peek pins (T13 candidate).
- G5X-EXT: a in [13,61) x v in [0,150].
- G6-SMALL: a=13..28 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=25/26/27/28 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..12} + EXACT converse
  cross-tie k in {2..12} (k=12 skips a in {13,14}; k=11 skips
  a=13, the K8431 exception row inside the range).

Tamper tests 10/10 detected (band+1, Q12 lead+1, P0 lead+1,
Taylor E29_0+1, Taylor S_0+1, engine t=12-selective +1, D12_13
v-coef+1, E29 identity corruption, B12 coeff 440->441, C12
Taylor const+1); all exit 1.
check.py/build.py not run (PC unreachable, scheduled task).
Verdicts NOT consumed; WIN/LOSS adjudication untouched.
11x11 empty board UNKNOWN.
