# caps-m4row-t13exact-20270101 (K8437)

Theorem T13-EXACT: complete zero set of d_13(0)|(a,v). Fast lane,
2027-01-01 (0930z session, third publication).

## Theorem T13-EXACT (universal, hand proof)

    (1) For all integers a >= 14, v >= 0:
        d_13(0)|(a,v) = 0  <=>  0 <= v <= (a-14)//13.
        For a >= 16 the value is strictly positive outside that band.
    (2) a = 14 exception (exception row 1, a=k+1 shape, 9th
        consecutive proven instance):
        d_13(0)|(14,0) = 0;  d_13(0)|(14,1) = -23007272646758400;
        d_13(0)|(14,2) = -1760473418422118400;  d_13(0)|(14,v) > 0
        for v >= 3.
    (3) a = 15 exception (exception row 2, a=k+2 shape, 5th
        consecutive proven instance after k=10, k=11, k=12):
        d_13(0)|(15,0) = 0;  d_13(0)|(15,1) = -359192892093235200
        < 0;  d_13(0)|(15,v) > 0 for all v >= 2.
    (4) The a=k+3 row is CLEAN at k=13: d_13(16,1) =
        605072736505036800 > 0 (pinned in G5), so at k=13 the
        near-diagonal exception pattern is exactly the two rows
        a=k+1 and a=k+2 (4th consecutive k).  BUT the k=14 peek
        shows d_14(17,1) = -63667145764660838400 < 0: the a=k+3
        cleanliness BREAKS at k=14.  New finite observation
        (BANDWIDTH): the near-diagonal exception band width w(k)
        grows linearly, w ~ k/4.5 - w=2 for k in [10,13], w=3 for
        [14,17], w=4 for [18,22], w=5 for [23,26], w=6 for
        [27,31], w=7 [32,35], w=8 [36,39], w=9 [40,44], w=10 at
        k=45 (probed to k=45, offsets <= 11, v in {1,2}).
        Widening points k = 14, 18, 23, 27, 32, 36, 40, 45.
        T14-EXACT will need THREE exception rows (a=15,16,17).

This extends the t=0 column to k = 13: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12),
the column is now exactly resolved for all k <= 13.  The a=k+1 row
keeps its two-negative-point shape (9th consecutive proven
instance) and the a=k+2 row its single negative point at v=1 (5th
consecutive instance) - upgrading the K8425 T0-CORNER
AK1-UNIV/AK2-ROWS census observations at k=13 to proven.  The
a=k+3 cleanliness repeats the K8428/K8431/K8433 finding (4th
consecutive k), and the k=14 census peek (d_14(15,1) < 0,
d_14(15,2) < 0, d_14(16,1) < 0, d_14(16,2) > 0, d_14(17,1) < 0,
d_14(18,1) > 0, pinned in G5) shows the 2-row pattern BREAKING at
k=14: a=k+3 goes negative - the first three-row exception band
(finite observation - T14 candidate, see BANDWIDTH above).

THRESHOLD: the out-regime certificate base is a >= 33 = a0(13),
exactly the K8422 THRESH-FLIP value floor(ln 13/ln(13/12))+1 = 33;
sixth predictive consumption of K8422 THRESH-FLIP (published
bases 8/10/13/16/19/22/26/29/33 = a0(5..13)).  The certificate
constant 13*12^20/13^20 = 13(12/13)^20 is exact at a = 33
(equality pinned there; exponent 20 = a0-k), and the M13 sign scan
shows negatives for a in [13,31] and none from a = 32 (v <= 400,
derivation; first-negative drift
1,1,1,1,1,1,2,2,2,3,3,4,4,5,7,9,12,19,39).  Seventh consumption
of K8419 BRACKET-DECOMP:
B13 = 78 d_11 + 572 d_10 + 2145 d_9 + 5148 d_8 + 8580 d_7
    + 10296 d_6 + 9009 d_5 + 5720 d_4 + 2574 d_3 + 780 d_2
    + 143 d_1
(first bracket instance containing d_11; the d_j >= 0 re-tie
starts at a = 14 because of K8431's TWO exception rows for d_11,
a=12 {1,2} and a=13 {1} - the two-row skip structure shifted one
k up again, d_9 -> d_10 -> d_11).

Component lemma TT-POS-T13 (extends K8407/K8426/K8428/K8431/K8433
TT-POSITIVITY to t = 13, same threshold-substitution method): for
all integers a >= 14, v >= 0, NumL(13)|(a,v) = 0 iff
v <= (a-14)//13 and NumL(13) > 0 beyond.  Proof: s := 13v-(a-13);
P_13(a,s) := 13^12 Q_13(a,(a-13+s)/13) has degree 12 in s with
integer coefficients C13_i(a) (deg_a <= 13); every C13_i has an
all-nonnegative Taylor certificate at a = 15 (positive constant
term; per-coefficient minimal bases range over
{6,9,12,13,14,15}, the uniform base 15 dominates), so P_13 > 0
for all integers a >= 15, s >= 0; the single exception
(a,t) = (14,13) is closed by an all-positive Taylor certificate
of P_13(14, 12+w) at s_min = 12 (v = 1 gives s = 12).  W_13 > 0
beyond the threshold.

T-FACTOR t=13 (K8423 tie-in): for t=13 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(13) = W_13 Q_13 holds for all a >= 13 (machine-complete in
G1, including the t=a borderline a=13, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..12} (finite
observation, also outside the K8423 scope).  Q13 lead
908625319776759(a-5) = 3*13^13*(a-5) is the K8417 Q-LEAD t=13
instance.

## Proof (hand, universal; d_13 = NumL(13) - 13NumL(12)
          + 78NumL(11) - 286NumL(10) + 715NumL(9) - 1287NumL(8)
          + 1716NumL(7) - 1716NumL(6) + 1287NumL(5) - 715NumL(4)
          + 286NumL(3) - 78NumL(2) + 13NumL(1), NumL(0) = 0;
          band13 = (a-14)//13, band12 = (a-13)//12,
          band11 = (a-12)//11)

(i) v <= band13 (a >= 14): DK-ZEROS k=13 (K8406) - all six
    summands of NumL(13) vanish; NumL(t) = 0 for t <= 12 by
    BOARD-ZEROS (band13 <= band_t for t <= 12).  ->  d_13 = 0.

(ii) band13 < v <= band12: NumL(1..12) = 0 (BOARD-ZEROS), so
     d_13 = NumL(13) > 0 by TT-POS-T13 (above).  (Nonemptiness is
     not used: (ii)/(iii) always partition {v > band13}.)

(iii) v >= band12+1, a >= 33: K8419 BRACKET-DECOMP gives
     d_13 = M13 + B13 with M13 := NumL(13) - 13NumL(12) and
     B13 = 78 d_11 + 572 d_10 + 2145 d_9 + 5148 d_8 + 8580 d_7
        + 10296 d_6 + 9009 d_5 + 5720 d_4 + 2574 d_3
        + 780 d_2 + 143 d_1 >= 0
     by T11/T10/T9/T8/T7/T6/T5/T4/T3/T2/T1-EXACT
     (K8431/K8428/K8426/K8424/K8420/K8418/K8414/K8413/K8411/
     K8409/K8404; B13 = 0 for v <= band11, B13 >= 78 d_11 > 0 for
     v >= band11+1; the d_11 re-tie needs a >= 14 per K8431's
     a=12/a=13 exception rows, and the theorem's use needs only
     a >= 33).  PAIR-12-13 (12(13v-m) - 13(12v-m) = m >= 0)
     gives the product inequality
     W_13 * 12^(a-13) * (12v-a+13) >= 13^(a-13) * W_12, hence
     M13 >= W_12 G13_a(v) / (12^(a-13)(12v-a+13)),
     G13_a(v) := 13^(a-13) Q_13(v) - 13*12^(a-13)(12v-a+13) Q_12(v),
     using Q_13 > 0, Q_12 > 0, W_12 > 0, 12v-a+13 = s+1 >= 1
     (s := 12v-a+12 >= 0 iff v >= band12+1).  Lemma G13-POS (new,
     universal for a >= 33): with u = a-12+s = 12v,
     12^12 G13 = 13^(a-13) R13(a,s) - 13*12^(a-13) R12(a,s),
     R13 = 12^12 Q_13(a,u/12), R12 = 12^12 (s+1) Q_12(a,u/12),
     both degree 12 in s with integer coefficients P_i/S_i
     (deg_a <= 13 / <= 12).  For a >= 33, 13(12/13)^(a-13) <=
     13*12^20/13^20 (equality exactly at a=33) and S_i(a) > 0
     give c_i = 13^(a-13)P_i - 13*12^(a-13)S_i >=
     13^(a-13) E33_i/13^20, E33_i = 13^20 P_i - 13*12^20 S_i;
     S_i and E33_i have all-positive Taylor certificates at
     a = 33.

(iv) a in {16..32} (below the a0(13)=33 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {16..26}; a in {27..32} have band13 = 1, zero set
     {0,1}, and need shift 2 - the structural K8431 a=25
     precedent repeating on SIX slices (non-exception slices with
     nontrivial band below the base; the count grew 1 (K8428,
     a=21) -> 3 (K8431, a=23..25) -> 4 (K8433, a=25..28) ->
     6 (here, a=27..32)).

(v) a = 15 (exception row 2): p(w+2) all positive ->
     d_13(15,v) > 0 for v >= 2;  d_13(15,1) = -359192892093235200.

(vi) a = 14 (exception row 1): p(w+3) all positive ->
     d_13(14,v) > 0 for v >= 3;  d_13(14,1) = -23007272646758400,
     d_13(14,2) = -1760473418422118400.

Census (finite observation, corroborating): d_13 zero set matches
band13 exactly on a in [14,51) x v in [0,100) except the two
exception rows (derivation); the kit G5/G5X re-checks
a in [14,31) x v in [0,51] and a in [14,61) x v in [0,150].

## BANDWIDTH (new finite observation, k=14..45 probe)

The near-diagonal exception band width w(k) := max offset such
that row a = k+w has some negative d_k at v in {1,2}:

    k      : 10-13 14-17 18-22 23-26 27-31 32-35 36-39 40-44 45-
    w(k)   :  2     3     4     5     6     7     8     9     10

Widening points k = 14, 18, 23, 27, 32, 36, 40, 45; intervals
4,5,4,5,4,4,5 (average 4.5, i.e. w(k) ~ k/4.5).  This REFUTES
the naive generalization "a=k+3 is always clean" extrapolated
from k=10..13: at k=14 the a=k+3 row (a=17) has
d_14(17,1) = -63667145764660838400 < 0 (while d_14(17,2) > 0 and
the a=k+4 row a=18 is clean: d_14(18,1) = 7505958544232782233600
> 0).  Consequence: T14-EXACT needs THREE exception rows
(a=15 {1,2}, a=16 {1}, a=17 {1}) and the G13-POS-style certificate
program must eventually account for a widening band.  Probed to
k=45, offsets <= 11, v in {1,2} (finite observation; NOT a
universal claim).

## Verification

`scripts/verify_t13exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~10.7 s, 84,198 checks), byte-identical re-run (output md5
b55df27fb6a502db94424bcc871c9f79):

- G1-REG: engine regression; T-FACTOR t in {2..13} per-a complete
  (t=13 new, a >= 13); Q13 closed form vs K8406 Q_poly(a,13)
  bivariate complete grid (deg_a 13, deg_v 12 -> 14x13); Q12
  re-tie (K8433 table vs Q_poly(a,12)); K8423 Qstar(t=13) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T13 - s-substitution complete grid,
  Taylor certificates at a=15, exception (14,13) at s_min=12,
  full engine sign census a in [14,52) x v in [0,86), W13 > 0.
- G4-OUT: regime (iii) - PAIR-12-13, product inequality,
  s-decomposition (complete bivariate grids 14x13), P/S/E33
  identities, Taylor certificates at 33, exponential bound
  (equality pinned at a=33), main chain, B13 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 14: d_11
  has the K8431 a=12 AND a=13 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [14,31) x v in [0,51] +
  sparse; a=14/a=15 exception values; a=16 v=1 clean pin;
  k=14 census peek pins (T14 candidate incl. the a=k+3 negative
  anomaly).
- G5X-EXT: a in [14,61) x v in [0,150].
- G6-SMALL: a=14..32 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=27..32 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..13} + EXACT converse
  cross-tie k in {2..13} (k=13 skips a in {14,15}; k=12 skips
  a=14, the K8433 exception row inside the range).

Tamper 10/10 fail-closed: band, q13lead, p0lead, tay-e33, tay-s,
engine-t13, d1413, e33id, b13coeff (572 -> 573), c13tt.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
