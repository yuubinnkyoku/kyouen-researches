# caps-m4row-t14exact-20270101 (K8450)

Theorem T14-EXACT: complete zero set of d_14(0)|(a,v). Fast lane,
2027-01-01 (1445z session).  First k with a THREE-row near-diagonal
exception band - the K8437 BANDWIDTH prediction, now proved.

## Theorem T14-EXACT (universal, hand proof)

    (1) For all integers a >= 15, v >= 0:
        d_14(0)|(a,v) = 0  <=>  0 <= v <= (a-15)//14.
        For a >= 18 the value is strictly positive outside that band.
    (2) a = 15 exception (exception row 1, a=k+1 shape, 10th
        consecutive proven instance):
        d_14(0)|(15,0) = 0;  d_14(0)|(15,1) = -892900109477376000;
        d_14(0)|(15,2) = -115591824498524774400;  d_14(0)|(15,v) > 0
        for v >= 3.
    (3) a = 16 exception (exception row 2, a=k+2 shape, 6th
        consecutive proven instance after k=10,11,12,13):
        d_14(0)|(16,0) = 0;  d_14(0)|(16,1) =
        -17765557632132710400 < 0;  d_14(0)|(16,v) > 0 for v >= 2.
    (4) a = 17 exception (exception row 3, a=k+3 shape, FIRST EVER
        negative a=k+3 row - the K8437 BANDWIDTH discovery
        promoted from finite observation to theorem):
        d_14(0)|(17,0) = 0;  d_14(0)|(17,1) =
        -63667145764660838400 < 0;  d_14(0)|(17,v) > 0 for v >= 2.
        The a=k+4 row is CLEAN: d_14(18,1) =
        7505958544232782233600 > 0 (pinned in G5).  At k=14 the
        near-diagonal exception band is exactly the THREE rows
        a=k+1, a=k+2, a=k+3 - the first k with a three-row band,
        exactly as the K8437 k=14 census peek forecast.

This extends the t=0 column to k = 14: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12),
K8437 (k=13), the column is now exactly resolved for all k <= 14.
The a=k+1 row keeps its two-negative-point shape (10th consecutive
proven instance) and the a=k+2 row its single negative point at
v=1 (6th consecutive instance).  The a=k+3 row goes NEGATIVE for
the first time (d_14(17,1) < 0), refuting the naive "a=k+3 is
always clean" extrapolation and confirming the K8437 BANDWIDTH
law w(14) = 3 (finite census w=3 for k in [14,17]) as a proved
instance.

THRESHOLD: the out-regime certificate base is a >= 36 = a0(14),
exactly the K8422 THRESH-FLIP value floor(ln 14/ln(14/13))+1 = 36;
SEVENTH predictive consumption of K8422 THRESH-FLIP (published
bases 8/10/13/16/19/22/26/29/33/36 = a0(5..14)).  The certificate
constant 14*13^22/14^22 = 14(13/14)^22 is exact at a = 36
(equality pinned there; exponent 22 = a0-k), and the M14 sign
scan shows negatives for a in [14,35] and none from a = 36
(probed to v < 500; first-negative drift
1,1,1,1,1,1,1,2,2,2,2,3,3,4,5,6,7,9,12,17,28,78).  The old
note "a0(14)=38" is a typo, now corrected.  Eighth consumption
of K8419 BRACKET-DECOMP:
B14 = 91 d_12 + 728 d_11 + 3003 d_10 + 8008 d_9 + 15015 d_8
    + 20592 d_7 + 21021 d_6 + 16016 d_5 + 9009 d_4
    + 3640 d_3 + 1001 d_2 + 168 d_1
(first bracket instance containing d_12; the d_j >= 0 re-tie
starts at a = 15 because of K8433's TWO exception rows for d_12,
a=13 {1,2} and a=14 {1} - the two-row skip structure moved one k
up again, d_10 -> d_11 -> d_12).

Component lemma TT-POS-T14 (extends K8407/K8426/K8428/K8431/K8433/
K8437 TT-POSITIVITY to t = 14, same threshold-substitution method):
for all integers a >= 15, v >= 0, NumL(14)|(a,v) = 0 iff
v <= (a-15)//14 and NumL(14) > 0 beyond.  Proof: s := 14v-(a-14);
P_14(a,s) := 14^13 Q_14(a,(a-14+s)/14) has degree 13 in s with
integer coefficients C14_i(a) (deg_a <= 14); every C14_i has an
all-nonnegative Taylor certificate at a = 16 (positive constant
term; per-coefficient minimal bases range over
{6,9,12,14,15,16}, the uniform base 16 dominates), so P_14 > 0
for all integers a >= 16, s >= 0; the single exception
(a,t) = (15,14) is closed by an all-positive Taylor certificate
of P_14(15, 13+w) at s_min = 13 (v = 1 gives s = 13).  W_14 > 0
beyond the threshold.

T-FACTOR t=14 (K8423 tie-in): for t=14 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(14) = W_14 Q_14 holds for all a >= 14 (machine-complete in
G1, including the t=a borderline a=14, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..13} (finite
observation, also outside the K8423 scope).  Q14 lead
33336020476674048(a-5) = 3*14^14*(a-5) is the K8417 Q-LEAD t=14
instance.

## Proof (hand, universal; d_14 = NumL(14) - 14NumL(13)
          + 91NumL(12) - 364NumL(11) + 1001NumL(10)
          - 2002NumL(9) + 3003NumL(8) - 3432NumL(7)
          + 3003NumL(6) - 2002NumL(5) + 1001NumL(4)
          - 364NumL(3) + 91NumL(2) - 14NumL(1), NumL(0) = 0;
          band14 = (a-15)//14, band13 = (a-14)//13,
          band12 = (a-13)//12)

(i) v <= band14 (a >= 15): DK-ZEROS k=14 (K8406) - all six
    summands of NumL(14) vanish; NumL(t) = 0 for t <= 13 by
    BOARD-ZEROS (band14 <= band_t for t <= 13).  ->  d_14 = 0.

(ii) band14 < v <= band13: NumL(1..13) = 0 (BOARD-ZEROS), so
     d_14 = NumL(14) > 0 by TT-POS-T14 (above).  (Nonemptiness is
     not used: (ii)/(iii) always partition {v > band14}; the
     regime is first nonempty at a = 27.)

(iii) v >= band13+1, a >= 36: K8419 BRACKET-DECOMP gives
     d_14 = M14 + B14 with M14 := NumL(14) - 14NumL(13) and
     B14 = 91 d_12 + 728 d_11 + 3003 d_10 + 8008 d_9
        + 15015 d_8 + 20592 d_7 + 21021 d_6 + 16016 d_5
        + 9009 d_4 + 3640 d_3 + 1001 d_2 + 168 d_1 >= 0
     by T12/T11/T10/T9/T8/T7/T6/T5/T4/T3/T2/T1-EXACT
     (K8433/K8431/K8428/K8426/K8424/K8420/K8418/K8414/K8413/
     K8411/K8409/K8404; B14 = 0 for v <= band12, B14 >= 91 d_12
     > 0 for v >= band12+1; the d_12 re-tie needs a >= 15 per
     K8433's a=13/a=14 exception rows, and the theorem's use
     needs only a >= 36).  PAIR-13-14 (13(14v-m) - 14(13v-m) =
     m >= 0) gives the product inequality
     W_14 * 13^(a-14) * (13v-a+14) >= 14^(a-14) * W_13, hence
     M14 >= W_13 G14_a(v) / (13^(a-14)(13v-a+14)),
     G14_a(v) := 14^(a-14) Q_14(v) - 14*13^(a-14)(13v-a+14) Q_13(v),
     using Q_14 > 0, Q_13 > 0, W_13 > 0, 13v-a+14 = s+1 >= 1
     (s := 13v-a+13 >= 0 iff v >= band13+1).  Lemma G14-POS (new,
     universal for a >= 36): with u = a-13+s = 13v,
     13^13 G14 = 14^(a-14) R14(a,s) - 14*13^(a-14) R13(a,s),
     R14 = 13^13 Q_14(a,u/13), R13 = 13^13 (s+1) Q_13(a,u/13),
     both degree 13 in s with integer coefficients P_i/S_i
     (deg_a <= 14 / <= 13).  For a >= 36, 14(13/14)^(a-14) <=
     14*13^22/14^22 (equality exactly at a=36) and S_i(a) > 0
     give c_i = 14^(a-14)P_i - 14*13^(a-14)S_i >=
     14^(a-14) E36_i/14^22, E36_i = 14^22 P_i - 14*13^22 S_i;
     S_i and E36_i have all-positive Taylor certificates at
     a = 36.

(iv) a in {18..35} (below the a0(14)=36 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {18..28}; a in {29..35} have band14 = 1, zero set
     {0,1}, and need shift 2 - the structural K8431 a=25 /
     K8437 a=27..32 precedent repeating on SEVEN slices
     (non-exception slices with nontrivial band below the base;
     the count grew 1 (K8428, a=21) -> 3 (K8431, a=23..25) ->
     4 (K8433, a=25..28) -> 6 (K8437, a=27..32) -> 7 (here,
     a=29..35)).  21 small-a slices in total.

(v) a = 17 (exception row 3, first ever): p(w+2) all positive ->
     d_14(17,v) > 0 for v >= 2;  d_14(17,1) =
     -63667145764660838400.

(vi) a = 16 (exception row 2): p(w+2) all positive ->
     d_14(16,v) > 0 for v >= 2;  d_14(16,1) =
     -17765557632132710400.

(vii) a = 15 (exception row 1): p(w+3) all positive ->
     d_14(15,v) > 0 for v >= 3;  d_14(15,1) =
     -892900109477376000, d_14(15,2) = -115591824498524774400.

Census (finite observation, corroborating): d_14 zero set matches
band14 exactly on a in [15,62) x v in [0,150] except the three
exception rows (derivation); the kit G5/G5X re-checks
a in [15,31) x v in [0,51] and a in [15,62) x v in [0,150].

## BANDWIDTH consumption and the k=15 peek (finite observation)

The K8437 BANDWIDTH census predicted w(14) = 3 (w=3 for k in
[14,17]); T14-EXACT proves the k=14 instance: the exception band
is exactly {a=15, 16, 17}, and a=18 (k+4) is clean.  The k=15
peek (G5 pins, finite observation - T15 candidate) shows the
pattern REPEATING at k=15:

    d_15(16,1) = -36227164699934208000 < 0   (a=k+1, v=1)
    d_15(16,2) = -7721807769630130176000 < 0  (a=k+1, v=2)
    d_15(17,1) = -887169141124890624000 < 0   (a=k+2, v=1)
    d_15(18,1) = -7477225293617823744000 < 0  (a=k+3 NEGATIVE again)
    d_15(18,2) = 72927409011247298027520000 > 0
    d_15(19,1) = 305482708351018598400000 > 0 (a=k+4 clean)

so w(15) = 3, matching the census w=3 for k in [14,17].
T15-EXACT will need THREE exception rows (a=16,17,18) - the
first k whose exception band is known in advance to have the
same width as its predecessor.  Finite observation, NOT a
universal claim.

## Verification

`scripts/verify_t14exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~11.8 s, 85,902 checks, byte-identical re-run, output md5
4ea68cdf2f6c660a225a605b4eb3a174):

- G1-REG: engine regression; T-FACTOR t in {2..14} per-a complete
  (t=14 new, a >= 14); Q14 closed form vs K8406 Q_poly(a,14)
  bivariate complete grid (deg_a 14, deg_v 13 -> 15x14); Q13
  re-tie (K8437 table vs Q_poly(a,13)); K8423 Qstar(t=14) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T14 - s-substitution complete grid,
  Taylor certificates at a=16, exception (15,14) at s_min=13,
  full engine sign census a in [15,52) x v in [0,93), W14 > 0.
- G4-OUT: regime (iii) - PAIR-13-14, product inequality,
  s-decomposition (complete bivariate grids 15x14), P/S/E36
  identities, Taylor certificates at 36, exponential bound
  (equality pinned at a=36), main chain, B14 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 15: d_12
  has the K8433 a=13 AND a=14 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [15,31) x v in [0,51] +
  sparse; a=15/a=16/a=17 exception values; a=18 v=1 clean pin;
  k=15 census peek pins (T15 candidate incl. the a=k+3 negative
  again, w(15)=3).
- G5X-EXT: a in [15,62) x v in [0,150].
- G6-SMALL: a=15..35 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=29..35 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..14} + EXACT converse
  cross-tie k in {2..14} (k=14 skips a in {15,16,17}; k=13
  skips a=15, the K8437 exception row inside the range).

Tamper 10/10 fail-closed: band, q14lead, p0lead, tay-e36, tay-s,
engine-t14, d1514, e36id, b14coeff (728 -> 729), c14tt.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
