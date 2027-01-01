# caps-m4row-t17exact-20270101 (K8455)

Theorem T17-EXACT: complete zero set of d_17(0)|(a,v). Fast lane,
2027-01-01 (1445z session, fourth publication).  Third k with a
THREE-row near-diagonal exception band - the third k whose band
width was known in advance (K8452 k=17 peek forecast, w(17)=3) -
and the FIRST k with a TWO-negative-point a=k+2 exception row.

## Theorem T17-EXACT (universal, hand proof)

    (1) For all integers a >= 18, v >= 0:
        d_17(0)|(a,v) = 0  <=>  0 <= v <= (a-18)//17.
        For a >= 21 the value is strictly positive outside that band.
    (2) a = 18 exception (exception row 1, a=k+1 shape, 13th
        consecutive proven instance):
        d_17(0)|(18,0) = 0;  d_17(0)|(18,1) = -67841902168418746368000;
        d_17(0)|(18,2) = -37210599001745649672192000;  d_17(0)|(18,v) > 0
        for v >= 3.
    (3) a = 19 exception (exception row 2, a=k+2 shape, 9th
        consecutive proven instance after k=9..16) and the FIRST
        EVER a=k+2 row with TWO negative points, breaking the
        single-negative-point pattern that held for k=9..16
        (8 consecutive proven instances, pinned in advance by the
        K8452 k=17 census peek):
        d_17(0)|(19,0) = 0;  d_17(0)|(19,1) =
        -2348501308278665379840000;  d_17(0)|(19,2) =
        -255190634416747329011712000;  d_17(0)|(19,v) > 0 for
        v >= 3.
    (4) a = 20 exception (exception row 3, a=k+3 shape, FOURTH
        ever after k=14,15,16): d_17(0)|(20,0) = 0;
        d_17(0)|(20,1) = -41800464857986089615360000 < 0;
        d_17(0)|(20,v) > 0 for v >= 2.  The a=k+4 row is CLEAN:
        d_17(21,1) = 291907528030707127418880000 > 0 (pinned in
        G5).  At k=17 the near-diagonal exception band is exactly
        the THREE rows a=k+1, a=k+2, a=k+3 - the THIRD k with a
        three-row band, exactly as the K8452 k=17 census peek
        forecast (w(17)=3; the third k whose band width was known
        in advance to equal its predecessor's).

This extends the t=0 column to k = 17: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12),
K8437 (k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), the
column is now exactly resolved for all k <= 17.  The a=k+1 row
keeps its two-negative-point shape (13th consecutive proven
instance); the a=k+2 row carries TWO negative points for the
first time; the a=k+3 row is negative for the fourth time
(d_17(20,1) < 0), a third proved instance of the K8437 BANDWIDTH
census w=3 for k in [14,17].

THRESHOLD: the out-regime certificate base is a >= 47 = a0(17),
exactly the K8422 THRESH-FLIP value (N=30 confirmed minimal:
N=29 fails the Taylor certificate, machine-checked); TENTH
predictive consumption of K8422 THRESH-FLIP (published bases
8/10/13/16/19/22/26/29/33/36/40/43/47 = a0(5..17)).  The
certificate constant 17*16^30/17^30 = 17(16/17)^30 is exact at
a = 47 (equality pinned there; exponent 30 = a0-k), and the M17
sign scan shows negatives for a in [17,46] and none from a = 47
(first-negative drift
1,1,1,1,1,1,1,1,1,2,2,2,2,2,3,3,3,4,4,5,5,6,7,8,10,13,16,23,38,
92; a >= 47 clean by the G17-POS chain, M17 = 0 exactly on
v <= band17).  Eleventh consumption of K8419 BRACKET-DECOMP:
B17 = 136 d_15 + 1360 d_14 + 7140 d_13 + 24752 d_12
    + 61880 d_11 + 116688 d_10 + 170170 d_9 + 194480 d_8
    + 175032 d_7 + 123760 d_6 + 68068 d_5 + 28560 d_4
    + 8840 d_3 + 1904 d_2 + 255 d_1
(first bracket instance containing d_15; the d_j >= 0 re-tie
starts at a = 19 because of K8451's THREE exception rows for
d_15, a=16 {1,2}, a=17 {1} and a=18 {1} - the skip structure
moved one k up again, d_12 -> d_13 -> d_14 -> d_15).

Component lemma TT-POS-T17 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451/K8452 TT-POSITIVITY to t = 17, same
threshold-substitution method): for all integers a >= 18, v >= 0,
NumL(17)|(a,v) = 0 iff v <= (a-18)//17 and NumL(17) > 0 beyond.
Proof: s := 17v-(a-17); P_17(a,s) := 17^16 Q_17(a,(a-17+s)/17)
has degree 16 in s with integer coefficients C17_i(a)
(deg_a <= 17); every C17_i has an all-nonnegative Taylor
certificate at a = 19 (positive constant term; per-coefficient
minimal bases range over {6,10,14,16,17,18,19}, the uniform base
19 = k+2 dominates), so P_17 > 0 for all integers a >= 19,
s >= 0; the single exception (a,t) = (18,17) is closed by an
all-positive Taylor certificate of P_17(18, 16+w) at s_min = 16
(v = 1 gives s = 16).  W_17 > 0 beyond the threshold.

T-FACTOR t=17 (K8423 tie-in): for t=17 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(17) = W_17 Q_17 holds for all a >= 17 (machine-complete in
G1, including the t=a borderline a=17, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..16} (finite
observation, 45/45 grid points, also outside the K8423 scope).
Q17 lead 2481720785659010292531(a-5) = 3*17^17*(a-5) is the
K8417 Q-LEAD t=17 instance.

## Proof (hand, universal; d_17 = NumL(17) - 17NumL(16)
          + 136NumL(15) - 680NumL(14) + 2380NumL(13)
          - 6188NumL(12) + 12376NumL(11) - 19448NumL(10)
          + 24310NumL(9) - 24310NumL(8) + 19448NumL(7)
          - 12376NumL(6) + 6188NumL(5) - 2380NumL(4)
          + 680NumL(3) - 136NumL(2) + 17NumL(1), NumL(0) = 0;
          band17 = (a-18)//17, band16 = (a-17)//16,
          band15 = (a-16)//15)

(i) v <= band17 (a >= 18): DK-ZEROS k=17 (K8406) - all six
    summands of NumL(17) vanish; NumL(t) = 0 for t <= 16 by
    BOARD-ZEROS (band17 <= band_t for t <= 16).  ->  d_17 = 0.

(ii) band17 < v <= band16: NumL(1..16) = 0 (BOARD-ZEROS), so
     d_17 = NumL(17) > 0 by TT-POS-T17 (above).  (Nonemptiness is
     not used: (ii)/(iii) always partition {v > band17}; the
     regime is first nonempty at a = 35.)

(iii) v >= band16+1, a >= 47: K8419 BRACKET-DECOMP gives
     d_17 = M17 + B17 with M17 := NumL(17) - 17NumL(16) and
     B17 = 136 d_15 + 1360 d_14 + 7140 d_13 + 24752 d_12
        + 61880 d_11 + 116688 d_10 + 170170 d_9 + 194480 d_8
        + 175032 d_7 + 123760 d_6 + 68068 d_5 + 28560 d_4
        + 8840 d_3 + 1904 d_2 + 255 d_1 >= 0
     by T15/T14/T13/T12/T11/T10/T9/T8/T7/T6/T5/T4/T3/T2/T1-EXACT
     (K8451/K8450/K8437/K8433/K8431/K8428/K8426/K8424/K8420/
     K8418/K8414/K8413/K8411/K8409/K8404; B17 = 0 for
     v <= band15, B17 >= 136 d_15 > 0 for v >= band15+1; the
     d_15 re-tie needs a >= 19 per K8451's a=16/a=17/a=18
     exception rows, and the theorem's use needs only a >= 47).
     PAIR-16-17 (16(17v-m) - 17(16v-m) = m >= 0) gives the
     product inequality
     W_17 * 16^(a-17) * (16v-a+17) >= 17^(a-17) * W_16,
     hence M17 >= W_16 G17_a(v) / (16^(a-17)(16v-a+17)),
     G17_a(v) := 17^(a-17) Q_17(v)
              - 17*16^(a-17)(16v-a+17) Q_16(v),
     using Q_17 > 0, Q_16 > 0, W_16 > 0, 16v-a+17 = s+1 >= 1
     (s := 16v-a+16 >= 0 iff v >= band16+1).  Lemma G17-POS (new,
     universal for a >= 47): with u = a-16+s = 16v,
     16^16 G17 = 17^(a-17) R17(a,s) - 17*16^(a-17) R16(a,s),
     R17 = 16^16 Q_17(a,u/16), R16 = 16^16 (s+1) Q_16(a,u/16),
     both degree 16 in s with integer coefficients P_i/S_i
     (deg_a <= 17 / <= 16).  For a >= 47, 17(16/17)^(a-17) <=
     17*16^30/17^30 (equality exactly at a=47) and S_i(a) > 0
     give c_i = 17^(a-17)P_i - 17*16^(a-17)S_i >=
     17^(a-47) E47_i, E47_i = 17^30 P_i - 17*16^30 S_i;
     S_i and E47_i have all-positive Taylor certificates at
     a = 47.

(iv) a in {21..46} (below the a0(17)=47 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {21..34}; a in {35..46} have band17 = 1, zero set
     {0,1}, and need shift 2 - the structural K8431 a=25 /
     K8437 a=27..32 / K8450 a=29..35 / K8451 a=31..39 / K8452
     a=33..42 precedent repeating on TWELVE slices (non-exception
     slices with nontrivial band below the base; the count grew
     1 (K8428, a=21) -> 3 (K8431, a=23..25) -> 4 (K8433,
     a=25..28) -> 6 (K8437, a=27..32) -> 7 (K8450, a=29..35) ->
     9 (K8451, a=31..39) -> 10 (K8452, a=33..42) -> 12 (here,
     a=35..46)).  29 small-a slices in total.

(v) a = 20 (exception row 3, fourth a=k+3 instance): p(w+2) all
     positive -> d_17(20,v) > 0 for v >= 2;  d_17(20,1) =
     -41800464857986089615360000.

(vi) a = 19 (exception row 2, FIRST a=k+2 TWO-negative row):
     p(w+3) all positive -> d_17(19,v) > 0 for v >= 3;
     d_17(19,1) = -2348501308278665379840000,
     d_17(19,2) = -255190634416747329011712000.

(vii) a = 18 (exception row 1): p(w+3) all positive ->
     d_17(18,v) > 0 for v >= 3;  d_17(18,1) =
     -67841902168418746368000, d_17(18,2) =
     -37210599001745649672192000.

Census (finite observation, corroborating): d_17 zero set matches
band17 exactly on a in [18,67) x v in [0,150] except the three
exception rows (derivation); the kit G5/G5X re-checks
a in [18,33) x v in [0,51] and a in [18,67) x v in [0,150].

## BANDWIDTH consumption and the k=18 peek (finite observation)

The K8437 BANDWIDTH census predicted w=3 for k in [14,17] and the
w=4 stage starting at k=18; K8450 (T14-EXACT) proved the k=14
instance, K8451 (T15-EXACT) the k=15, K8452 (T16-EXACT) the
k=16 and this kit proves the k=17 instance: the exception band
is exactly {a=18, 19, 20}, and a=21 (k+4) is clean.  The k=18
peek (G5 pins, finite observation - T18 candidate) shows the
FIRST EVER band-width jump, w(18) = 4:

    d_18(19,1) =  -3123924351481752698880000 < 0        (a=k+1)
    d_18(19,2) =  -2701213888416698835468288000 < 0      (a=k+1)
    d_18(20,1) =  -125455363818472115011584000 < 0       (a=k+2)
    d_18(20,2) =  -57972437978722801874436096000 < 0     (a=k+2)
    d_18(21,1) =  -2829050174805362494930944000 < 0     (a=k+3)
    d_18(21,2) =   21146230751588381152008142848000 > 0
    d_18(22,1) =  -3751170889395244766330880000 < 0     (a=k+4 NEG)
    d_18(22,2) =   3757427911788067441929517793280000 > 0
    d_18(23,1) =   2548254980304845493617295360000 > 0  (a=k+5 clean)
    d_18(23,2) =   390889328867847994036496750346240000 > 0

d_18(22,1) < 0 is the FIRST EVER a=k+4 negative point, so the
k=18 exception band is FOUR rows {a=19,20,21,22} (both the
a=k+1 and a=k+2 rows carrying TWO negative points {1,2}, the
a=k+3 and a=k+4 rows single-negative), exactly matching the
K8437 census schedule (w=4 stage starts at k=18).  T18-EXACT
will need FOUR exception rows a=19 {1,2}, a=20 {1,2}, a=21 {1},
a=22 {1}.  Finite observation, NOT a universal claim.

## Verification

`scripts/verify_t17exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~19.0 s, 100,485 checks, byte-identical re-run, output md5
dd29336968802220113d771fe74881db):

- G1-REG: engine regression; T-FACTOR t in {2..17} per-a complete
  (t=17 new, a >= 17); Q17 closed form vs K8406 Q_poly(a,17)
  bivariate complete grid (deg_a 17, deg_v 16 -> 18x17); Q16
  re-tie (K8452 table vs Q_poly(a,16)); K8423 Qstar(t=17) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T17 - s-substitution complete grid,
  Taylor certificates at a=19, exception (18,17) at s_min=16,
  full engine sign census a in [18,53) x v in [0,100), W17 > 0.
- G4-OUT: regime (iii) - PAIR-16-17, product inequality,
  s-decomposition (complete bivariate grids 18x17), P/S/E47
  identities, Taylor certificates at 47, exponential bound
  (equality pinned at a=47), main chain, B17 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 19: d_15
  has the K8451 a=16,17,18 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [18,33) x v in [0,51] +
  sparse; a=18/a=19/a=20 exception values; a=21 v=1 clean pin;
  k=18 census peek pins (T18 candidate incl. the FIRST EVER
  a=k+4 negative point and the w(18)=4 band-width jump).
- G5X-EXT: a in [18,67) x v in [0,150].
- G6-SMALL: a=18..46 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=35..46 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..17} + EXACT converse
  cross-tie k in {2..17} (k=17 skips a in {18,19,20}; k=16
  skips a in {17,18,19}; k=15 skips a in {16,17,18}; k=14
  skips a in {15,16,17}, the K8450/K8451/K8452 exception rows
  inside the range).

Tamper 10/10 fail-closed: band, q17lead, p0lead, tay-e47, tay-s,
engine-t17, d1817, e47id, b17coeff (1360 -> 1361), c17tt.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
