# caps-m4row-t20exact-20270101 (K8472)

Theorem T20-EXACT: complete zero set of d_20(0)|(a,v). Fast lane,
2027-01-01 (1750z session, second deliverable).  Third k with a
FOUR-row near-diagonal exception band - w(20) = 4, the THIRD
CONSECUTIVE four-row band, pinned in advance as a finite
observation by the K8461/K8471 k=20 census peeks and now PROVED.
Includes the THIRD EVER PROVED a=k+4 negative exception row
(d_20(24,1) < 0).  The k=21 peek pins w(21) = 4, the FOURTH
consecutive four-row band (finite observation, T21 candidate).

## Theorem T20-EXACT (universal, hand proof)

    (1) For all integers a >= 21, v >= 0:
        d_20(0)|(a,v) = 0  <=>  0 <= v <= (a-21)//20.
        For a >= 25 the value is strictly positive outside that band.
    (2) a = 21 exception (exception row 1, a=k+1 shape, 16th
        consecutive proven instance):
        d_20(0)|(21,0) = 0;  d_20(0)|(21,1) = -7454264445702433880801280000;
        d_20(0)|(21,2) = -15666532379867486249686794240000;
        d_20(0)|(21,v) > 0 for v >= 3.
    (3) a = 22 exception (exception row 2, a=k+2 shape, 12th
        consecutive proven instance with TWO negative points):
        d_20(0)|(22,0) = 0;  d_20(0)|(22,1) = -389202098807852830965104640000;
        d_20(0)|(22,2) = -788872498466491801857286471680000;
        d_20(0)|(22,v) > 0 for v >= 3.
    (4) a = 23 exception (exception row 3, a=k+3 shape, SEVENTH
        ever after k=14,15,16,17,18,19): d_20(0)|(23,0) = 0;
        d_20(0)|(23,1) = -12631351898864419174864650240000 < 0;
        d_20(0)|(23,v) > 0 for all v >= 2.
    (5) a = 24 exception (exception row 4, a=k+4 shape, the THIRD
        EVER a=k+4 negative point - pinned in advance as a finite
        observation by the K8461/K8471 k=20 census peeks, now
        PROVED): d_20(0)|(24,0) = 0;
        d_20(0)|(24,1) = -177177445048239141382048972800000 < 0;
        d_20(0)|(24,v) > 0 for all v >= 2.  The a=k+5 row is CLEAN
        (d_20(25,1) = 6428487718370481764875370496000000 > 0,
        pinned in G5).  At k=20 the near-diagonal exception band is
        exactly the FOUR rows a=k+1..a=k+4 - w(20) = 4, the THIRD
        consecutive four-row band, exactly as the K8461/K8471
        k=20 peeks pinned in advance.

This extends the t=0 column to k = 20: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7),
K8424 (k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433
(k=12), K8437 (k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16),
K8455 (k=17), K8461 (k=18), K8471 (k=19), the column is now
exactly resolved for all k <= 20.  The a=k+1 row keeps its
two-negative-point shape (16th consecutive proven instance); the
a=k+2 row carries TWO negative points for the fourth time; the
a=k+3 row is negative for the seventh time; the a=k+4 row is
negative for the THIRD time - a proved instance of the four-row
band at k=20, exactly as the K8461/K8471 peeks forecast.

THRESHOLD: the out-regime certificate base is a >= 59 = a0(20),
exactly the K8422 THRESH-FLIP value (N=39 confirmed minimal:
N=38 fails the Taylor certificate, machine-checked - at base
a0=58 the E58_i Taylor certificate fails on row i=19);
THIRTEENTH predictive consumption of K8422 THRESH-FLIP
(published bases 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59
= a0(5..20)).  The certificate constant 20*19^39/20^39 =
20(19/20)^39 is exact at a = 59 (equality pinned there;
exponent 39 = a0-k), and the M20 sign scan shows negatives for
a in [20,58] and none from a = 59 (first-negative drift
1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,4,4,4,5,5,6,7,8,9,
10,12,15,19,25,36,63,223; a >= 59 clean by the G20-POS chain,
M20 = 0 exactly on v <= band20).  NEW QUALITATIVE FACT vs t19:
the M20 negative region does NOT close within the scan window
for upper a (a=58: negative from v=223 through 59999,
machine-checked), unlike the t19 windows which closed by
v=180 - the bracket B20 dominates M20 below the base, so the
explicit small-a closure is essential.  Fourteenth consumption
of K8419 BRACKET-DECOMP:
B20 = 190 d_18 + 2280 d_17 + 14535 d_16 + 62016 d_15
    + 193800 d_14 + 465120 d_13 + 881790 d_12 + 1343680 d_11
    + 1662804 d_10 + 1679600 d_9 + 1385670 d_8 + 930240 d_7
    + 503880 d_6 + 217056 d_5 + 72675 d_4 + 18240 d_3
    + 3230 d_2 + 360 d_1
(first bracket instance containing d_18; the d_j >= 0 re-tie
starts at a = 23 because of K8461's FOUR exception rows for
d_18, a=19 {1,2}, a=20 {1,2}, a=21 {1,2} and a=22 {1} - the
skip structure moved one k up again, d_13 -> d_14 -> d_15 ->
d_16 -> d_17 -> d_18).

Component lemma TT-POS-T20 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451/K8452/K8455/K8461/K8471 TT-POSITIVITY
to t = 20, same threshold-substitution method): for all integers
a >= 21, v >= 0, NumL(20)|(a,v) = 0 iff v <= (a-21)//20 and
NumL(20) > 0 beyond.  Proof: s := 20v-(a-20); P_20(a,s) :=
20^19 Q_20(a,(a-20+s)/20) has degree 19 in s with integer
coefficients C20_i(a) (deg_a <= 20); every C20_i has an
all-nonnegative Taylor certificate at a = 22 (positive constant
term; per-coefficient minimal bases range over
{6,11,16,18,19,20,21,22}, the uniform base 22 = k+2 dominates),
so P_20 > 0 for all integers a >= 22, s >= 0; the single
exception (a,t) = (21,20) is closed by an all-positive Taylor
certificate of P_20(21, 19+w) at s_min = 19 (v = 1 gives s = 19).
W_20 > 0 beyond the threshold.

T-FACTOR t=20 (K8423 tie-in): for t=20 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(20) = W_20 Q_20 holds for all a >= 20 (machine-complete in
G1, including the t=a borderline a=20, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..19} (finite
observation, 18/18 rows, also outside the K8423 scope).
Q20 lead 3*20^20*(a-5) is the K8417 Q-LEAD t=20 instance.

## Proof (hand, universal; d_20 = NumL(20) - 20NumL(19)
          + 190NumL(18) - 1140NumL(17) + 4845NumL(16)
          - 15504NumL(15) + 38760NumL(14) - 77520NumL(13)
          + 125970NumL(12) - 167960NumL(11) + 184756NumL(10)
          - 167960NumL(9) + 125970NumL(8) - 77520NumL(7)
          + 38760NumL(6) - 15504NumL(5) + 4845NumL(4)
          - 1140NumL(3) + 190NumL(2) - 20NumL(1), NumL(0) = 0;
          band20 = (a-21)//20, band19 = (a-20)//19,
          band18 = (a-19)//18)

(i) v <= band20 (a >= 21): DK-ZEROS k=20 (K8406) - all six
    summands of NumL(20) vanish; NumL(t) = 0 for t <= 19 by
    BOARD-ZEROS (band20 <= band_t for t <= 19).  ->  d_20 = 0.

(ii) band20 < v <= band19: NumL(1..19) = 0 (BOARD-ZEROS), so
     d_20 = NumL(20) > 0 by TT-POS-T20 (above).  (Nonemptiness
     is not used: (ii)/(iii) always partition {v > band20}; the
     regime is first nonempty at a = 39.)

(iii) v >= band19+1, a >= 59: K8419 BRACKET-DECOMP gives
     d_20 = M20 + B20 with M20 := NumL(20) - 20NumL(19) and
     B20 = 190 d_18 + 2280 d_17 + 14535 d_16 + 62016 d_15
        + 193800 d_14 + 465120 d_13 + 881790 d_12
        + 1343680 d_11 + 1662804 d_10 + 1679600 d_9
        + 1385670 d_8 + 930240 d_7 + 503880 d_6
        + 217056 d_5 + 72675 d_4 + 18240 d_3 + 3230 d_2
        + 360 d_1 >= 0
     by T18/T17/T16/T15/T14/T13/T12/T11/T10/T9/T8/T7/T6/T5/T4/
     T3/T2/T1-EXACT (K8461/K8455/K8452/K8451/K8450/K8437/K8433/
     K8431/K8428/K8426/K8424/K8420/K8418/K8414/K8413/K8411/
     K8409/K8404; B20 = 0 for v <= band18, B20 >= 190 d_18 > 0
     for v >= band18+1; the d_18 re-tie needs a >= 23 per
     K8461's a=19..22 exception rows, and the theorem's use
     needs only a >= 59).
     PAIR-19-20 (19(20v-m) - 20(19v-m) = m >= 0) gives the
     product inequality
     W_20 * 19^(a-20) * (19v-a+20) >= 20^(a-20) * W_19,
     hence M20 >= W_19 G20_a(v) / (19^(a-20)(19v-a+20)),
     G20_a(v) := 20^(a-20) Q_20(v)
              - 20*19^(a-20)(19v-a+20) Q_19(v),
     using Q_20 > 0, Q_19 > 0, W_19 > 0, 19v-a+20 = s+1 >= 1
     (s := 19v-a+19 >= 0 iff v >= band19+1).  Lemma G20-POS
     (new, universal for a >= 59): with u = a-19+s = 19v,
     19^19 G20 = 20^(a-20) R20(a,s) - 20*19^(a-20) R19p(a,s),
     R20 = 19^19 Q_20(a,u/19), R19p = 19^19 (s+1) Q_19(a,u/19),
     both degree 19 in s with integer coefficients P_i/S_i
     (deg_a <= 20 / <= 19).  For a >= 59, 20(19/20)^(a-20) <=
     20*19^39/20^39 (equality exactly at a=59) and S_i(a) > 0
     give c_i = 20^(a-20)P_i - 20*19^(a-20)S_i >=
     20^(a-59) E59_i, E59_i = 20^39 P_i - 20*19^39 S_i;
     S_i and E59_i have all-positive Taylor certificates at
     a = 59.

(iv) a in {25..58} (below the a0(20)=59 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {25..40}; a in {41..58} have band20 = 1, zero set
     {0,1}, and need shift 2 - the structural K8431 a=25 /
     K8437 a=27..32 / K8450 a=29..35 / K8451 a=31..39 / K8452
     a=33..42 / K8455 a=35..46 / K8461 a=37..50 / K8471
     a=39..54 precedent repeating on EIGHTEEN slices
     (non-exception slices with nontrivial band below the base;
     the count grew 1 (K8428, a=21) -> 3 (K8431, a=23..25) ->
     4 (K8433, a=25..28) -> 6 (K8437, a=27..32) -> 7 (K8450,
     a=29..35) -> 9 (K8451, a=31..39) -> 10 (K8452, a=33..42)
     -> 12 (K8455, a=35..46) -> 14 (K8461, a=37..50) -> 16
     (K8471, a=39..54) -> 18 (here, a=41..58)).  38 small-a
     slices in total.

(v) a = 24 (exception row 4, THIRD EVER a=k+4): p(w+2) all
     positive -> d_20(24,v) > 0 for v >= 2;  d_20(24,1) =
     -177177445048239141382048972800000.

(vi) a = 23 (exception row 3, seventh a=k+3 instance): p(w+2)
     all positive -> d_20(23,v) > 0 for v >= 2;  d_20(23,1) =
     -12631351898864419174864650240000.

(vii) a = 22 (exception row 2, 12th a=k+2 TWO-negative row):
     p(w+3) all positive -> d_20(22,v) > 0 for v >= 3;
     d_20(22,1) = -389202098807852830965104640000,
     d_20(22,2) = -788872498466491801857286471680000.

(viii) a = 21 (exception row 1): p(w+3) all positive ->
     d_20(21,v) > 0 for v >= 3;  d_20(21,1) =
     -7454264445702433880801280000, d_20(21,2) =
     -15666532379867486249686794240000.

Census (finite observation, corroborating): d_20 zero set
matches band20 exactly on a in [21,74) x v in [0,150] except the
four exception rows (derivation); the kit G5/G5X re-checks
a in [21,36) x v in [0,51] and a in [21,74) x v in [0,150].

## BANDWIDTH consumption and the k=21 peek (finite observation)

The K8461/K8471 k=20 peeks (finite observation) pinned w(20) = 4
in advance, and this kit PROVES it: the exception band is exactly
{a=21, 22, 23, 24}, and a=25 (k+5) is clean.  The k=21 peek
(G5 pins, finite observation - T21 candidate) pins w(21) = 4,
the FOURTH consecutive four-row band, with the same shape as
k=18, k=19 and k=20:

    d_21(22,1) =      -385362103097915139786670080000 < 0  (a=k+1)
    d_21(22,2) =  -1252474143511191516073133015040000 < 0  (a=k+1)
    d_21(23,1) =     -22630570056764572157482106880000 < 0  (a=k+2)
    d_21(23,2) =    -81433575849263476570909749411840000 < 0 (a=k+2)
    d_21(24,1) =      -852337471657900193808069427200000 < 0 (a=k+3)
    d_21(24,2) =  5795261826611500215941564871475200000 > 0
    d_21(25,1) =    -16699519353390806534368473907200000 < 0 (a=k+4)
    d_21(25,2) = 2294711022852418895098946848397721600000 > 0
    d_21(26,1) =   255017801182619410476750707097600000 > 0 (a=k+5 clean)
    d_21(26,2) = 353183329736867622746609629340132966400000 > 0

T21-EXACT will need FOUR exception rows a=22 {1,2}, a=23 {1,2},
a=24 {1}, a=25 {1} - the same shape as k=18, k=19 and k=20.
Finite observation, NOT a universal claim.

## Verification

`scripts/verify_t20exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~37.2 s, 125,784 checks, byte-identical re-run, output md5
4156b817645fe13e31c458b1f566e59e):

- G1-REG: engine regression; T-FACTOR t in {2..20} per-a complete
  (t=20 new, a >= 20); Q20 closed form vs K8406 Q_poly(a,20)
  bivariate complete grid (deg_a 20, deg_v 19 -> 21x20); Q19
  re-tie (K8471 table vs Q_poly(a,19)); K8423 Qstar(t=20) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T20 - s-substitution complete grid,
  Taylor certificates at a=22, exception (21,20) at s_min=19,
  full engine sign census a in [21,60) x v in [0,100), W20 > 0.
- G4-OUT: regime (iii) - PAIR-19-20, product inequality,
  s-decomposition (complete bivariate grids 21x20), P/S/E59
  identities, Taylor certificates at 59, exponential bound
  (equality pinned at a=59), main chain, B20 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 23: d_18
  has the K8461 a=19,20,21,22 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [21,36) x v in [0,51] +
  sparse; a=21/a=22/a=23/a=24 exception values; a=25 v=1 clean
  pin; k=21 census peek pins (T21 candidate, w(21)=4 fourth
  consecutive).
- G5X-EXT: a in [21,74) x v in [0,150].
- G6-SMALL: a=21..58 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=41..58 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..20} + EXACT converse
  cross-tie k in {2..20} (k=20 skips a in {21,22,23,24}; k=19
  skips a in {20,21,22,23}; k=18 skips a in {19,20,21,22};
  k=17 skips a in {18,19,20}; k=16 skips a in {17,18,19};
  k=15 skips a in {16,17,18}; k=14 skips a in {15,16,17}, the
  K8450/K8451/K8452/K8455/K8461/K8471 exception rows inside the
  range).

Tamper 10/10 fail-closed: band, q20lead, p0lead, tay-e, tay-s,
engine-t20, d2021, e59id, b20coeff (2280 -> 2281), c20tt.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
