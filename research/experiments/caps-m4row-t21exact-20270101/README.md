# caps-m4row-t21exact-20270101 (K8473)

Theorem T21-EXACT: complete zero set of d_21(0)|(a,v). Fast lane,
2027-01-01 (1750z session, third deliverable).  Fourth k with a
FOUR-row near-diagonal exception band - w(21) = 4, the FOURTH
CONSECUTIVE four-row band, pinned in advance as a finite
observation by the K8471/K8472 k=21 census peeks and now PROVED.
Includes the FOURTH EVER PROVED a=k+4 negative exception row
(d_21(25,1) < 0).  The k=22 peek pins w(22) = 4, the FIFTH
consecutive four-row band (finite observation, T22 candidate).

## Theorem T21-EXACT (universal, hand proof)

    (1) For all integers a >= 22, v >= 0:
        d_21(0)|(a,v) = 0  <=>  0 <= v <= (a-22)//21.
        For a >= 26 the value is strictly positive outside that band.
    (2) a = 22 exception (exception row 1, a=k+1 shape, 17th
        consecutive proven instance):
        d_21(0)|(22,0) = 0;  d_21(0)|(22,1) = -385362103097915139786670080000;
        d_21(0)|(22,2) = -1252474143511191516073133015040000;
        d_21(0)|(22,v) > 0 for v >= 3.
    (3) a = 23 exception (exception row 2, a=k+2 shape, 13th
        consecutive proven instance with TWO negative points):
        d_21(0)|(23,0) = 0;  d_21(0)|(23,1) = -22630570056764572157482106880000;
        d_21(0)|(23,2) = -81433575849263476570909749411840000;
        d_21(0)|(23,v) > 0 for v >= 3.
    (4) a = 24 exception (exception row 3, a=k+3 shape, EIGHTH
        ever after k=14,15,16,17,18,19,20): d_21(0)|(24,0) = 0;
        d_21(0)|(24,1) = -852337471657900193808069427200000 < 0;
        d_21(0)|(24,v) > 0 for all v >= 2.
    (5) a = 25 exception (exception row 4, a=k+4 shape, the FOURTH
        EVER a=k+4 negative point - pinned in advance as a finite
        observation by the K8471/K8472 k=21 census peeks, now
        PROVED): d_21(0)|(25,0) = 0;
        d_21(0)|(25,1) = -16699519353390806534368473907200000 < 0;
        d_21(0)|(25,v) > 0 for all v >= 2.  The a=k+5 row is CLEAN
        (d_21(26,1) = 255017801182619410476750707097600000 > 0,
        pinned in G5).  At k=21 the near-diagonal exception band is
        exactly the FOUR rows a=k+1..a=k+4 - w(21) = 4, the FOURTH
        consecutive four-row band, exactly as the K8471/K8472
        k=21 peeks pinned in advance.

This extends the t=0 column to k = 21: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7),
K8424 (k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433
(k=12), K8437 (k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16),
K8455 (k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), the
column is now exactly resolved for all k <= 21.  The a=k+1 row
keeps its two-negative-point shape (17th consecutive proven
instance); the a=k+2 row carries TWO negative points for the
fifth time; the a=k+3 row is negative for the eighth time; the
a=k+4 row is negative for the FOURTH time - a proved instance of
the four-row band at k=21, exactly as the K8471/K8472 peeks
forecast.

THRESHOLD: the out-regime certificate base is a >= 63 = a0(21),
exactly the K8422 THRESH-FLIP value (N=42 confirmed minimal:
N=41 fails the Taylor certificate, machine-checked - at base
a0=62 the E62_i Taylor certificate fails on row i=20);
FOURTEENTH predictive consumption of K8422 THRESH-FLIP
(published bases 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/
63 = a0(5..21)).  The certificate constant 21*20^42/21^42 =
21(20/21)^42 is exact at a = 63 (equality pinned there;
exponent 42 = a0-k), and the M21 sign scan shows negatives for
a in [21,62] and none from a = 63 (first-negative drift
1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,4,4,4,5,5,5,6,7,
8,9,10,11,13,16,20,27,39,68,245; a >= 63 clean by the G21-POS
chain, M21 = 0 exactly on v <= band21).  QUALITATIVE FACT
(repeat of t20, vs t19): the M21 negative region does NOT close
within the scan window for upper a (a=62: negative from v=245
through 59999, machine-checked), unlike the t19 windows which
closed by v=180 - the bracket B21 dominates M21 below the base,
so the explicit small-a closure is essential.  Fifteenth
consumption of K8419 BRACKET-DECOMP:
B21 = 210 d_19 + 2660 d_18 + 17955 d_17 + 81396 d_16
    + 271320 d_15 + 697680 d_14 + 1424430 d_13 + 2351440 d_12
    + 3174444 d_11 + 3527160 d_10 + 3233230 d_9 + 2441880 d_8
    + 1511640 d_7 + 759696 d_6 + 305235 d_5 + 95760 d_4
    + 22610 d_3 + 3780 d_2 + 399 d_1
(first bracket instance containing d_19; the d_j >= 0 re-tie
starts at a = 24 because of K8471's FOUR exception rows for
d_19, a=20 {1,2}, a=21 {1,2}, a=22 {1} and a=23 {1} - the
skip structure moved one k up again, d_14 -> d_15 -> d_16 ->
d_17 -> d_18 -> d_19).

Component lemma TT-POS-T21 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451/K8452/K8455/K8461/K8471/K8472
TT-POSITIVITY to t = 21, same threshold-substitution method):
for all integers a >= 22, v >= 0, NumL(21)|(a,v) = 0 iff
v <= (a-22)//21 and NumL(21) > 0 beyond.  Proof: s := 21v-(a-21);
P_21(a,s) := 21^20 Q_21(a,(a-21+s)/21) has degree 20 in s with
integer coefficients C21_i(a) (deg_a <= 21); every C21_i has an
all-nonnegative Taylor certificate at a = 23 (positive constant
term; per-coefficient minimal bases range over
{6,11,16,19,20,21,22,23}, the uniform base 23 = k+2 dominates),
so P_21 > 0 for all integers a >= 23, s >= 0; the single
exception (a,t) = (22,21) is closed by an all-positive Taylor
certificate of P_21(22, 20+w) at s_min = 20 (v = 1 gives s = 20).
W_21 > 0 beyond the threshold.

T-FACTOR t=21 (K8423 tie-in): for t=21 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(21) = W_21 Q_21 holds for all a >= 21 (machine-complete in
G1, including the t=a borderline a=21, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..20} (finite
observation, 19/19 rows, also outside the K8423 scope).
Q21 lead 3*21^21*(a-5) is the K8417 Q-LEAD t=21 instance.

## Proof (hand, universal; d_21 = NumL(21) - 21NumL(20)
          + 210NumL(19) - 1330NumL(18) + 5985NumL(17)
          - 20349NumL(16) + 54264NumL(15) - 116280NumL(14)
          + 203490NumL(13) - 293930NumL(12) + 352716NumL(11)
          - 352716NumL(10) + 293930NumL(9) - 203490NumL(8)
          + 116280NumL(7) - 54264NumL(6) + 20349NumL(5)
          - 5985NumL(4) + 1330NumL(3) - 210NumL(2)
          + 21NumL(1), NumL(0) = 0;
          band21 = (a-22)//21, band20 = (a-21)//20,
          band19 = (a-20)//19)

(i) v <= band21 (a >= 22): DK-ZEROS k=21 (K8406) - all six
    summands of NumL(21) vanish; NumL(t) = 0 for t <= 20 by
    BOARD-ZEROS (band21 <= band_t for t <= 20).  ->  d_21 = 0.

(ii) band21 < v <= band20: NumL(1..20) = 0 (BOARD-ZEROS), so
     d_21 = NumL(21) > 0 by TT-POS-T21 (above).  (Nonemptiness
     is not used: (ii)/(iii) always partition {v > band21}; the
     regime is first nonempty at a = 41.)

(iii) v >= band20+1, a >= 63: K8419 BRACKET-DECOMP gives
     d_21 = M21 + B21 with M21 := NumL(21) - 21NumL(20) and
     B21 = 210 d_19 + 2660 d_18 + 17955 d_17 + 81396 d_16
        + 271320 d_15 + 697680 d_14 + 1424430 d_13
        + 2351440 d_12 + 3174444 d_11 + 3527160 d_10
        + 3233230 d_9 + 2441880 d_8 + 1511640 d_7
        + 759696 d_6 + 305235 d_5 + 95760 d_4 + 22610 d_3
        + 3780 d_2 + 399 d_1 >= 0
     by T19/T18/T17/T16/T15/T14/T13/T12/T11/T10/T9/T8/T7/T6/T5/
     T4/T3/T2/T1-EXACT (K8471/K8461/K8455/K8452/K8451/K8450/
     K8437/K8433/K8431/K8428/K8426/K8424/K8420/K8418/K8414/
     K8413/K8411/K8409/K8404; B21 = 0 for v <= band19,
     B21 >= 210 d_19 > 0 for v >= band19+1; the d_19 re-tie
     needs a >= 24 per K8471's a=20..23 exception rows, and the
     theorem's use needs only a >= 63).
     PAIR-20-21 (20(21v-m) - 21(20v-m) = m >= 0) gives the
     product inequality
     W_21 * 20^(a-21) * (20v-a+21) >= 21^(a-21) * W_20,
     hence M21 >= W_20 G21_a(v) / (20^(a-21)(20v-a+21)),
     G21_a(v) := 21^(a-21) Q_21(v)
              - 21*20^(a-21)(20v-a+21) Q_20(v),
     using Q_21 > 0, Q_20 > 0, W_20 > 0, 20v-a+21 = s+1 >= 1
     (s := 20v-a+20 >= 0 iff v >= band20+1).  Lemma G21-POS
     (new, universal for a >= 63): with u = a-20+s = 20v,
     20^20 G21 = 21^(a-21) R21(a,s) - 21*20^(a-21) R20p(a,s),
     R21 = 20^20 Q_21(a,u/20), R20p = 20^20 (s+1) Q_20(a,u/20),
     both degree 20 in s with integer coefficients P_i/S_i
     (deg_a <= 21 / <= 20).  For a >= 63, 21(20/21)^(a-21) <=
     21*20^42/21^42 (equality exactly at a=63) and S_i(a) > 0
     give c_i = 21^(a-21)P_i - 21*20^(a-21)S_i >=
     21^(a-63) E63_i, E63_i = 21^42 P_i - 21*20^42 S_i;
     S_i and E63_i have all-positive Taylor certificates at
     a = 63.

(iv) a in {26..62} (below the a0(21)=63 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {26..42}; a in {43..62} have band21 = 1, zero set
     {0,1}, and need shift 2 - the structural K8431 a=25 /
     K8437 a=27..32 / K8450 a=29..35 / K8451 a=31..39 / K8452
     a=33..42 / K8455 a=35..46 / K8461 a=37..50 / K8471
     a=39..54 / K8472 a=41..56 precedent repeating on TWENTY
     slices (non-exception slices with nontrivial band below
     the base; the count grew 1 (K8428, a=21) -> 3 (K8431,
     a=23..25) -> 4 (K8433, a=25..28) -> 6 (K8437, a=27..32)
     -> 7 (K8450, a=29..35) -> 9 (K8451, a=31..39) -> 10
     (K8452, a=33..42) -> 12 (K8455, a=35..46) -> 14 (K8461,
     a=37..50) -> 16 (K8471, a=39..54) -> 18 (K8472, a=41..58)
     -> 20 (here, a=43..62)).  41 small-a slices in total.

(v) a = 25 (exception row 4, FOURTH EVER a=k+4): p(w+2) all
     positive -> d_21(25,v) > 0 for v >= 2;  d_21(25,1) =
     -16699519353390806534368473907200000.

(vi) a = 24 (exception row 3, eighth a=k+3 instance): p(w+2)
     all positive -> d_21(24,v) > 0 for v >= 2;  d_21(24,1) =
     -852337471657900193808069427200000.

(vii) a = 23 (exception row 2, 13th a=k+2 TWO-negative row):
     p(w+3) all positive -> d_21(23,v) > 0 for v >= 3;
     d_21(23,1) = -22630570056764572157482106880000,
     d_21(23,2) = -81433575849263476570909749411840000.

(viii) a = 22 (exception row 1): p(w+3) all positive ->
     d_21(22,v) > 0 for v >= 3;  d_21(22,1) =
     -385362103097915139786670080000, d_21(22,2) =
     -1252474143511191516073133015040000.

Census (finite observation, corroborating): d_21 zero set
matches band21 exactly on a in [22,79) x v in [0,150] except the
four exception rows (derivation); the kit G5/G5X re-checks
a in [22,37) x v in [0,51] and a in [22,79) x v in [0,150].

## BANDWIDTH consumption and the k=22 peek (finite observation)

The K8471/K8472 k=21 peeks (finite observation) pinned w(21) = 4
in advance, and this kit PROVES it: the exception band is exactly
{a=22, 23, 24, 25}, and a=26 (k+5) is clean.  The k=22 peek
(G5 pins, finite observation - T22 candidate) pins w(22) = 4,
the FIFTH consecutive four-row band, with the same shape as
k=18..k=21:

    d_22(23,1) =     -20657325999118172954137067520000 < 0  (a=k+1)
    d_22(23,2) =  -103409073923589938848213063434240000 < 0 (a=k+1)
    d_22(24,1) =    -1354406084043399002416427827200000 < 0 (a=k+2)
    d_22(24,2) =  -8271227088335975004657268540047360000 < 0 (a=k+2)
    d_22(25,1) =   -58329067639593193271607479500800000 < 0 (a=k+3)
    d_22(25,2) =  310200311784328246725378820527882240000 > 0
    d_22(26,1) = -1456358639158233249633703821312000000 < 0 (a=k+4)
    d_22(26,2) = 201648249294154984483688290784913653760000 > 0
    d_22(27,1) =  3798611127788174995468247787110400000 > 0 (a=k+5 clean)
    d_22(27,2) = 35545679331409037474655972986945588428800000 > 0

T22-EXACT will need FOUR exception rows a=23 {1,2}, a=24 {1,2},
a=25 {1}, a=26 {1} - the same shape as k=18..k=21.
Finite observation, NOT a universal claim.

## Verification

`scripts/verify_t21exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~46.2 s, 137,633 checks, md5-identical re-run, output md5
1fad2af5d178ac2cd0ef0609c70c75d7):

- G1-REG: engine regression; T-FACTOR t in {2..21} per-a complete
  (t=21 new, a >= 21); Q21 closed form vs K8417 Q_poly(a,21)
  bivariate complete grid (deg_a 21, deg_v 20 -> 22x21); Q20
  re-tie (K8472 table vs Q_poly(a,20)); K8423 Qstar(t=21) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T21 - s-substitution complete grid,
  Taylor certificates at a=23, exception (22,21) at s_min=20,
  full engine sign census a in [22,64) x v in [0,100), W21 > 0.
- G4-OUT: regime (iii) - PAIR-20-21, product inequality,
  s-decomposition (complete bivariate grids 22x21), P/S/E63
  identities, Taylor certificates at 63, exponential bound
  (equality pinned at a=63), main chain, B21 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 24: d_19
  has the K8471 a=20,21,22,23 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [22,37) x v in [0,51] +
  sparse; a=22/a=23/a=24/a=25 exception values; a=26 v=1 clean
  pin; k=22 census peek pins (T22 candidate, w(22)=4 fifth
  consecutive).
- G5X-EXT: a in [22,79) x v in [0,150].
- G6-SMALL: a=22..62 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=43..62 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..21} + EXACT converse
  cross-tie k in {2..21} (k=21 skips a in {22,23,24,25}; k=20
  skips a in {21,22,23,24}; k=19 skips a in {20,21,22,23};
  k=18 skips a in {19,20,21,22}; k=17 skips a in {18,19,20};
  k=16 skips a in {17,18,19}; k=15 skips a in {16,17,18};
  k=14 skips a in {15,16,17}, the K8450/K8451/K8452/K8455/
  K8461/K8471/K8472 exception rows inside the range).

Tamper 10/10 fail-closed: band, q21lead, p0lead, tay-e, tay-s,
engine-t21, d2122, e63id, b21coeff (2660 -> 2661), c21tt.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
