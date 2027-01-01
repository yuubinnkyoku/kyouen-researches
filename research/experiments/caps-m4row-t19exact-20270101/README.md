# caps-m4row-t19exact-20270101 (K8471)

Theorem T19-EXACT: complete zero set of d_19(0)|(a,v). Fast lane,
2027-01-01 (1750z session).  Second k with a FOUR-row near-diagonal
exception band - w(19) = 4, the FIRST REPEAT of the w=4 stage,
pinned in advance as a finite observation by the K8461 k=19 census
peek and now PROVED.  Includes the SECOND EVER PROVED a=k+4
negative exception row (d_19(23,1) < 0).  The k=20 peek pins
w(20) = 4, the third consecutive four-row band (finite
observation, T20 candidate).

## Theorem T19-EXACT (universal, hand proof)

    (1) For all integers a >= 20, v >= 0:
        d_19(0)|(a,v) = 0  <=>  0 <= v <= (a-20)//19.
        For a >= 24 the value is strictly positive outside that band.
    (2) a = 20 exception (exception row 1, a=k+1 shape, 15th
        consecutive proven instance):
        d_19(0)|(20,0) = 0;  d_19(0)|(20,1) = -149684816450807324983296000;
        d_19(0)|(20,2) = -202418685598694911285395456000;  d_19(0)|(20,v)
        > 0 for v >= 3.
    (3) a = 21 exception (exception row 2, a=k+2 shape, 11th
        consecutive proven instance with TWO negative points):
        d_19(0)|(21,0) = 0;  d_19(0)|(21,1) = -6889071158734993477337088000;
        d_19(0)|(21,2) = -7263973987851702960254287872000;  d_19(0)|(21,v)
        > 0 for v >= 3.
    (4) a = 22 exception (exception row 3, a=k+3 shape, SIXTH ever
        after k=14,15,16,17,18): d_19(0)|(22,0) = 0;
        d_19(0)|(22,1) = -188928629424564331566071808000 < 0;
        d_19(0)|(22,v) > 0 for all v >= 2.
    (5) a = 23 exception (exception row 4, a=k+4 shape, the SECOND
        EVER a=k+4 negative point - pinned in advance as a finite
        observation by the K8461 k=19 census peek, now PROVED):
        d_19(0)|(23,0) = 0;
        d_19(0)|(23,1) = -1523686166429469317800132608000 < 0;
        d_19(0)|(23,v) > 0 for all v >= 2.  The a=k+5 row is CLEAN
        (d_19(24,1) = 133080187088922943372048465920000 > 0, pinned
        in G5).  At k=19 the near-diagonal exception band is exactly
        the FOUR rows a=k+1..a=k+4 - w(19) = 4, the SECOND four-row
        band (first repeat), exactly as the K8461 k=19 peek pinned
        in advance.

This extends the t=0 column to k = 19: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7),
K8424 (k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433
(k=12), K8437 (k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16),
K8455 (k=17), K8461 (k=18), the column is now exactly resolved
for all k <= 19.  The a=k+1 row keeps its two-negative-point shape
(15th consecutive proven instance); the a=k+2 row carries TWO
negative points for the third time; the a=k+3 row is negative for
the sixth time; the a=k+4 row is negative for the SECOND time -
a proved instance of the four-row band at k=19, exactly as the
K8461 peek forecast.

THRESHOLD: the out-regime certificate base is a >= 55 = a0(19),
exactly the K8422 THRESH-FLIP value (N=36 confirmed minimal:
N=35 fails the Taylor certificate, machine-checked - at base
a0=54 an E54_i Taylor coefficient goes negative, 1/19 rows);
TWELFTH predictive consumption of K8422 THRESH-FLIP (published
bases 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55 = a0(5..19)).
The certificate constant 19*18^36/19^36 = 19(18/19)^36 is exact
at a = 55 (equality pinned there; exponent 36 = a0-k), and the
M19 sign scan shows negatives for a in [19,54] and none from
a = 55 (first-negative drift
1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,3,3,3,4,4,4,5,5,6,7,8,9,11,13,
17,22,32,55,180; a >= 55 clean by the G19-POS chain, M19 = 0
exactly on v <= band19).  Thirteenth consumption of K8419
BRACKET-DECOMP:
B19 = 171 d_17 + 1938 d_16 + 11628 d_15 + 46512 d_14
    + 135660 d_13 + 302328 d_12 + 529074 d_11 + 739024 d_10
    + 831402 d_9 + 755820 d_8 + 554268 d_7 + 325584 d_6
    + 151164 d_5 + 54264 d_4 + 14535 d_3 + 2736 d_2 + 323 d_1
(first bracket instance containing d_17; the d_j >= 0 re-tie
starts at a = 21 because of K8455's THREE exception rows for
d_17, a=18 {1,2}, a=19 {1,2} and a=20 {1,2} - the skip structure
moved one k up again, d_13 -> d_14 -> d_15 -> d_16 -> d_17).

Component lemma TT-POS-T19 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451/K8452/K8455/K8461 TT-POSITIVITY to
t = 19, same threshold-substitution method): for all integers
a >= 20, v >= 0, NumL(19)|(a,v) = 0 iff v <= (a-20)//19 and
NumL(19) > 0 beyond.  Proof: s := 19v-(a-19); P_19(a,s) :=
19^18 Q_19(a,(a-19+s)/19) has degree 18 in s with integer
coefficients C19_i(a) (deg_a <= 19); every C19_i has an
all-nonnegative Taylor certificate at a = 21 (positive constant
term; per-coefficient minimal bases range over
{6,11,15,17,18,19,20,21}, the uniform base 21 = k+2 dominates),
so P_19 > 0 for all integers a >= 21, s >= 0; the single
exception (a,t) = (20,19) is closed by an all-positive Taylor
certificate of P_19(20, 18+w) at s_min = 18 (v = 1 gives s = 18).
W_19 > 0 beyond the threshold.

T-FACTOR t=19 (K8423 tie-in): for t=19 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(19) = W_19 Q_19 holds for all a >= 19 (machine-complete in
G1, including the t=a borderline a=19, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..18} (finite
observation, 17/17 rows, also outside the K8423 scope).
Q19 lead 3*19^19*(a-5) is the K8417 Q-LEAD t=19 instance.

## Proof (hand, universal; d_19 = NumL(19) - 19NumL(18)
          + 171NumL(17) - 969NumL(16) + 3876NumL(15)
          - 11628NumL(14) + 27132NumL(13) - 50388NumL(12)
          + 75582NumL(11) - 92378NumL(10) + 92378NumL(9)
          - 75582NumL(8) + 50388NumL(7) - 27132NumL(6)
          + 11628NumL(5) - 3876NumL(4) + 969NumL(3)
          - 171NumL(2) + 19NumL(1), NumL(0) = 0;
          band19 = (a-20)//19, band18 = (a-19)//18,
          band17 = (a-18)//17)

(i) v <= band19 (a >= 20): DK-ZEROS k=19 (K8406) - all six
    summands of NumL(19) vanish; NumL(t) = 0 for t <= 18 by
    BOARD-ZEROS (band19 <= band_t for t <= 18).  ->  d_19 = 0.

(ii) band19 < v <= band18: NumL(1..18) = 0 (BOARD-ZEROS), so
     d_19 = NumL(19) > 0 by TT-POS-T19 (above).  (Nonemptiness
     is not used: (ii)/(iii) always partition {v > band19}; the
     regime is first nonempty at a = 37.)

(iii) v >= band18+1, a >= 55: K8419 BRACKET-DECOMP gives
     d_19 = M19 + B19 with M19 := NumL(19) - 19NumL(18) and
     B19 = 171 d_17 + 1938 d_16 + 11628 d_15 + 46512 d_14
        + 135660 d_13 + 302328 d_12 + 529074 d_11
        + 739024 d_10 + 831402 d_9 + 755820 d_8
        + 554268 d_7 + 325584 d_6 + 151164 d_5
        + 54264 d_4 + 14535 d_3 + 2736 d_2 + 323 d_1 >= 0
     by T17/T16/T15/T14/T13/T12/T11/T10/T9/T8/T7/T6/T5/T4/T3/T2/
     T1-EXACT (K8455/K8452/K8451/K8450/K8437/K8433/K8431/K8428/
     K8426/K8424/K8420/K8418/K8414/K8413/K8411/K8409/K8404;
     B19 = 0 for v <= band17, B19 >= 171 d_17 > 0 for
     v >= band17+1; the d_17 re-tie needs a >= 21 per K8455's
     a=18/a=19/a=20 exception rows, and the theorem's use needs
     only a >= 55).
     PAIR-18-19 (18(19v-m) - 19(18v-m) = m >= 0) gives the
     product inequality
     W_19 * 18^(a-19) * (18v-a+19) >= 19^(a-19) * W_18,
     hence M19 >= W_18 G19_a(v) / (18^(a-19)(18v-a+19)),
     G19_a(v) := 19^(a-19) Q_19(v)
              - 19*18^(a-19)(18v-a+19) Q_18(v),
     using Q_19 > 0, Q_18 > 0, W_18 > 0, 18v-a+19 = s+1 >= 1
     (s := 18v-a+18 >= 0 iff v >= band18+1).  Lemma G19-POS (new,
     universal for a >= 55): with u = a-18+s = 18v,
     18^18 G19 = 19^(a-19) R19(a,s) - 19*18^(a-19) R18p(a,s),
     R19 = 18^18 Q_19(a,u/18), R18p = 18^18 (s+1) Q_18(a,u/18),
     both degree 18 in s with integer coefficients P_i/S_i
     (deg_a <= 19 / <= 18).  For a >= 55, 19(18/19)^(a-19) <=
     19*18^36/19^36 (equality exactly at a=55) and S_i(a) > 0
     give c_i = 19^(a-19)P_i - 19*18^(a-19)S_i >=
     19^(a-55) E55_i, E55_i = 19^36 P_i - 19*18^36 S_i;
     S_i and E55_i have all-positive Taylor certificates at
     a = 55.

(iv) a in {24..54} (below the a0(19)=55 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {24..38}; a in {39..54} have band19 = 1, zero set
     {0,1}, and need shift 2 - the structural K8431 a=25 /
     K8437 a=27..32 / K8450 a=29..35 / K8451 a=31..39 / K8452
     a=33..42 / K8455 a=35..46 / K8461 a=37..50 precedent
     repeating on SIXTEEN slices (non-exception slices with
     nontrivial band below the base; the count grew 1 (K8428,
     a=21) -> 3 (K8431, a=23..25) -> 4 (K8433, a=25..28) ->
     6 (K8437, a=27..32) -> 7 (K8450, a=29..35) -> 9 (K8451,
     a=31..39) -> 10 (K8452, a=33..42) -> 12 (K8455, a=35..46)
     -> 14 (K8461, a=37..50) -> 16 (here, a=39..54)).  35
     small-a slices in total.

(v) a = 23 (exception row 4, SECOND EVER a=k+4): p(w+2) all
     positive -> d_19(23,v) > 0 for v >= 2;  d_19(23,1) =
     -1523686166429469317800132608000.

(vi) a = 22 (exception row 3, sixth a=k+3 instance): p(w+2) all
     positive -> d_19(22,v) > 0 for v >= 2;  d_19(22,1) =
     -188928629424564331566071808000.

(vii) a = 21 (exception row 2, 11th a=k+2 TWO-negative row):
     p(w+3) all positive -> d_19(21,v) > 0 for v >= 3;
     d_19(21,1) = -6889071158734993477337088000,
     d_19(21,2) = -7263973987851702960254287872000.

(viii) a = 20 (exception row 1): p(w+3) all positive ->
     d_19(20,v) > 0 for v >= 3;  d_19(20,1) =
     -149684816450807324983296000, d_19(20,2) =
     -202418685598694911285395456000.

Census (finite observation, corroborating): d_19 zero set matches
band19 exactly on a in [20,69) x v in [0,150] except the four
exception rows (derivation); the kit G5/G5X re-checks
a in [20,35) x v in [0,51] and a in [20,69) x v in [0,150].

## BANDWIDTH consumption and the k=20 peek (finite observation)

The K8461 k=19 peek (finite observation) pinned w(19) = 4 in
advance, and this kit PROVES it: the exception band is exactly
{a=20, 21, 22, 23}, and a=24 (k+5) is clean.  The k=20 peek
(G5 pins, finite observation - T20 candidate) pins w(20) = 4,
the THIRD consecutive four-row band, with the same shape as
k=18 and k=19:

    d_20(21,1) =    -7454264445702433880801280000 < 0     (a=k+1)
    d_20(21,2) =   -15666532379867486249686794240000 < 0  (a=k+1)
    d_20(22,1) =    -389202098807852830965104640000 < 0   (a=k+2)
    d_20(22,2) =    -788872498466491801857286471680000 < 0 (a=k+2)
    d_20(23,1) =    -12631351898864419174864650240000 < 0 (a=k+3)
    d_20(23,2) =     93148980956757307400490595123200000 > 0
    d_20(24,1) =    -177177445048239141382048972800000 < 0 (a=k+4)
    d_20(24,2) =     26532954559366128283992352830259200000 > 0
    d_20(25,1) =      6428487718370481764875370496000000 > 0 (a=k+5 clean)
    d_20(25,2) =  3579589457235090514870631621355110400000 > 0

T20-EXACT will need FOUR exception rows a=21 {1,2}, a=22 {1,2},
a=23 {1}, a=24 {1} - the same shape as k=18 and k=19.  Finite
observation, NOT a universal claim.

## Verification

`scripts/verify_t19exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~29.3 s, 114,329 checks, byte-identical re-run, output md5
35a04d1f2ed309be6528c3304b677ace):

- G1-REG: engine regression; T-FACTOR t in {2..19} per-a complete
  (t=19 new, a >= 19); Q19 closed form vs K8406 Q_poly(a,19)
  bivariate complete grid (deg_a 19, deg_v 18 -> 20x19); Q18
  re-tie (K8461 table vs Q_poly(a,18)); K8423 Qstar(t=19) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T19 - s-substitution complete grid,
  Taylor certificates at a=21, exception (20,19) at s_min=18,
  full engine sign census a in [20,55) x v in [0,100), W19 > 0.
- G4-OUT: regime (iii) - PAIR-18-19, product inequality,
  s-decomposition (complete bivariate grids 20x19), P/S/E55
  identities, Taylor certificates at 55, exponential bound
  (equality pinned at a=55), main chain, B19 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 21: d_17
  has the K8455 a=18,19,20 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [20,35) x v in [0,51] +
  sparse; a=20/a=21/a=22/a=23 exception values; a=24 v=1 clean
  pin; k=20 census peek pins (T20 candidate, w(20)=4 third
  consecutive).
- G5X-EXT: a in [20,69) x v in [0,150].
- G6-SMALL: a=20..54 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=39..54 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..19} + EXACT converse
  cross-tie k in {2..19} (k=19 skips a in {20,21,22,23}; k=18
  skips a in {19,20,21,22}; k=17 skips a in {18,19,20}; k=16
  skips a in {17,18,19}; k=15 skips a in {16,17,18}; k=14 skips
  a in {15,16,17}, the K8450/K8451/K8452/K8455/K8461 exception
  rows inside the range).

Tamper 10/10 fail-closed: band, q19lead, p0lead, tay-e, tay-s,
engine-t19, d1920, e55id, b19coeff (1938 -> 1939), c19tt.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
