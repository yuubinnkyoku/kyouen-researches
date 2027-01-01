# caps-m4row-t23exact-20270101 (K8475)

Theorem T23-EXACT: complete zero set of d_23(0)|(a,v). Fast lane,
2027-01-01 (1830z session, third deliverable; the first was the
T21-EXACT independent-assembly xcheck, commit 3e4a503d, the
second the T22-EXACT kit + the G4 grid fix, commits 59fc260d /
70516780).  First k with a FIVE-row near-diagonal exception
band - w(23) = 5, the FIRST EVER FIVE-row band, pinned in
advance as a finite observation by the K8474 k=23 census peeks
and now PROVED, ending the four-row streak k=18..22.  Includes
the SECOND EVER a=k+5 negative exception row (d_23(28,1) < 0),
the first PROVED instance of the a=k+5 row shape.  The k=24 peek
pins w(24) = 5 again AND a NEW depth-2 shape: the a=k+3 row has
TWO negative points for the first time (d_24(27,2) < 0), the
depth-2 row count reaching THREE for the first time, exactly as
the bandlaws {1,2} wave law depth2(24) = floor(143/47) = 3
predicts (finite observation, T24 candidate).

## Theorem T23-EXACT (universal, hand proof)

    (1) For all integers a >= 24, v >= 0:
        d_23(0)|(a,v) = 0  <=>  0 <= v <= (a-24)//23.
        For a >= 29 the value is strictly positive outside that band.
    (2) a = 24 exception (exception row 1, a=k+1 shape, 19th
        consecutive proven instance):
        d_23(0)|(24,0) = 0;  d_23(0)|(24,1) = -1146944767085218550055777730560000;
        d_23(0)|(24,2) = -8814201840797563358954798768455680000;
        d_23(0)|(24,v) > 0 for v >= 3.
    (3) a = 25 exception (exception row 2, a=k+2 shape, 15th
        consecutive proven instance with TWO negative points):
        d_23(0)|(25,0) = 0;  d_23(0)|(25,1) = -83420499760740366389448057815040000;
        d_23(0)|(25,2) = -840287580794811008974031959826104320000;
        d_23(0)|(25,v) > 0 for v >= 3.
    (4) a = 26 exception (exception row 3, a=k+3 shape, TENTH
        ever after k=14..23): d_23(0)|(26,0) = 0;
        d_23(0)|(26,1) = -4060505819302335345476640587120640000 < 0;
        d_23(0)|(26,v) > 0 for all v >= 2.
    (5) a = 27 exception (exception row 4, a=k+4 shape, the SIXTH
        EVER a=k+4 negative point - pinned in advance as a finite
        observation by the K8474 k=23 census peeks, now PROVED):
        d_23(0)|(27,0) = 0;
        d_23(0)|(27,1) = -122926443158446737746972581350604800000 < 0;
        d_23(0)|(27,v) > 0 for all v >= 2.
    (6) a = 28 exception (exception row 5, a=k+5 shape, the SECOND
        EVER a=k+5 negative point - the a=k+5 row shape is PROVED
        here for the first time): d_23(0)|(28,0) = 0;
        d_23(0)|(28,1) = -816174030675885199449135399095500800000 < 0;
        d_23(0)|(28,v) > 0 for all v >= 2.  The a=k+6 row is CLEAN
        (d_23(29,1) = 155866089479225777014897046282305536000000 > 0,
        pinned in G5).  At k=23 the near-diagonal exception band is
        exactly the FIVE rows a=k+1..a=k+5 - w(23) = 5, the FIRST
        EVER FIVE-row band, ending the four-row streak k=18..22,
        exactly as the K8474 k=23 peeks pinned in advance.

This extends the t=0 column to k = 23: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12),
K8437 (k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455
(k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), K8473 (k=21),
K8474 (k=22), the column is now exactly resolved for all k <= 23.
The a=k+1 row keeps its two-negative-point shape (19th
consecutive proven instance); the a=k+2 row carries TWO negative
points for the seventh time; the a=k+3 row is negative for the
tenth time; the a=k+4 row is negative for the sixth time; the
a=k+5 row is negative for the SECOND time and PROVED for the
first time - a proved instance of the five-row band at k=23,
exactly as the K8474 peek forecast.

THRESHOLD: the out-regime certificate base is a >= 71 = a0(23),
exactly the K8422 THRESH-FLIP value (N=48 confirmed minimal:
N=47 fails the Taylor certificate, machine-checked - at base
a0=70 the E70_i Taylor certificate fails on row i=22);
SIXTEENTH predictive consumption of K8422 THRESH-FLIP
(published bases 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/
63/67/71 = a0(5..23)).  The certificate constant 23*22^48/23^48 =
23(22/23)^48 is exact at a = 71 (equality pinned there;
exponent 48 = a0-k), and the M23 sign scan shows negatives for
a in [23,70] and none from a = 71 (first-negative drift
1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,3,3,3,3,3,4,4,4,5,5,
5,6,7,7,8,9,10,11,13,15,19,23,30,43,73,212; a >= 71 clean by the
G23-POS chain, M23 = 0 exactly on v <= band23).  QUALITATIVE FACT
(repeat of t20/t21/t22, vs t19): the M23 negative region does NOT
close within the scan window for upper a (a=70: negative from
v=212 through 700, machine-checked), unlike the t19 windows which
closed by v=180 - the bracket B23 dominates M23 below the base,
so the explicit small-a closure is essential.  SEVENTEENTH
consumption of K8419 BRACKET-DECOMP:
B23 = 253 d_21 + 3542 d_20 + 26565 d_19 + 134596 d_18
    + 504735 d_17 + 1470942 d_16 + 3432198 d_15 + 6537520 d_14
    + 10296594 d_13 + 13520780 d_12 + 14872858 d_11 + 13728792 d_10
    + 10623470 d_9 + 6864396 d_8 + 3677355 d_7 + 1615152 d_6
    + 572033 d_5 + 159390 d_4 + 33649 d_3 + 5060 d_2 + 483 d_1
(first bracket instance containing d_21; the d_j >= 0 re-tie
starts at a = 26 because of K8473's FOUR exception rows for
d_21, a=22 {1,2}, a=23 {1,2}, a=24 {1} and a=25 {1} - the
skip structure moved one k up again, d_20 -> d_21).

Component lemma TT-POS-T23 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451/K8452/K8455/K8461/K8471/K8472/K8473/
K8474 TT-POSITIVITY to t = 23, same threshold-substitution
method): for all integers a >= 24, v >= 0, NumL(23)|(a,v) = 0 iff
v <= (a-24)//23 and NumL(23) > 0 beyond.  Proof: s := 23v-(a-23);
P_23(a,s) := 23^22 Q_23(a,(a-23+s)/23) has degree 22 in s with
integer coefficients C23_i(a) (deg_a <= 23); every C23_i has an
all-nonnegative Taylor certificate at a = 25 (positive constant
term; per-coefficient minimal bases range over
{6,12,18,20,21,22,23,24,25}, the uniform base 25 = k+2 dominates),
so P_23 > 0 for all integers a >= 25, s >= 0; the single
exception (a,t) = (24,23) is closed by an all-positive Taylor
certificate of P_23(24, 22+w) at s_min = 22 (v = 1 gives s = 22).
W_23 > 0 beyond the threshold.

T-FACTOR t=23 (K8423 tie-in): for t=23 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(23) = W_23 Q_23 holds for all a >= 23 (machine-complete in
G1, including the t=a borderline a=23, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..22} (finite
observation, 21/21 rows, also outside the K8423 scope).
Q23 lead 3*23^23*(a-5) is the K8417 Q-LEAD t=23 instance.

## Proof (hand, universal; d_23 = NumL(23) - 23NumL(22)
          + 253NumL(21) - 1771NumL(20) + 8855NumL(19)
          - 33649NumL(18) + 100947NumL(17) - 245157NumL(16)
          + 490314NumL(15) - 817190NumL(14) + 1144066NumL(13)
          - 1352078NumL(12) + 1352078NumL(11) - 1144066NumL(10)
          + 817190NumL(9) - 490314NumL(8) + 245157NumL(7)
          - 100947NumL(6) + 33649NumL(5) - 8855NumL(4)
          + 1771NumL(3) - 253NumL(2) + 23NumL(1), NumL(0) = 0;
          band23 = (a-24)//23, band22 = (a-23)//22,
          band21 = (a-22)//21)

(i) v <= band23 (a >= 24): DK-ZEROS k=23 (K8406) - all six
    summands of NumL(23) vanish; NumL(t) = 0 for t <= 22 by
    BOARD-ZEROS (band23 <= band_t for t <= 22).  ->  d_23 = 0.

(ii) band23 < v <= band22: NumL(1..22) = 0 (BOARD-ZEROS), so
     d_23 = NumL(23) > 0 by TT-POS-T23 (above).  (Nonemptiness
     is not used: (ii)/(iii) always partition {v > band23}; the
     regime is first nonempty at a = 45.)

(iii) v >= band22+1, a >= 71: K8419 BRACKET-DECOMP gives
     d_23 = M23 + B23 with M23 := NumL(23) - 23NumL(22) and
     B23 = 253 d_21 + 3542 d_20 + 26565 d_19 + 134596 d_18
        + 504735 d_17 + 1470942 d_16 + 3432198 d_15
        + 6537520 d_14 + 10296594 d_13 + 13520780 d_12
        + 14872858 d_11 + 13728792 d_10 + 10623470 d_9
        + 6864396 d_8 + 3677355 d_7 + 1615152 d_6 + 572033 d_5
        + 159390 d_4 + 33649 d_3 + 5060 d_2 + 483 d_1 >= 0
     by T21/T20/T19/T18/T17/T16/T15/T14/T13/T12/T11/T10/T9/T8/T7/
     T6/T5/T4/T3/T2/T1-EXACT (K8473/K8472/K8471/K8461/K8455/
     K8452/K8451/K8450/K8437/K8433/K8431/K8428/K8426/K8424/K8420/
     K8418/K8414/K8413/K8411/K8409/K8404; B23 = 0 for v <= band21,
     B23 >= 253 d_21 > 0 for v >= band21+1; the d_21 re-tie
     needs a >= 26 per K8473's a=22..25 exception rows, and the
     theorem's use needs only a >= 71).
     PAIR-22-23 (22(23v-m) - 23(22v-m) = m >= 0) gives the
     product inequality
     W_23 * 22^(a-23) * (22v-a+23) >= 23^(a-23) * W_22,
     hence M23 >= W_22 G23_a(v) / (22^(a-23)(22v-a+23)),
     G23_a(v) := 23^(a-23) Q_23(v)
              - 23*22^(a-23)(22v-a+23) Q_22(v),
     using Q_23 > 0, Q_22 > 0, W_22 > 0, 22v-a+23 = s+1 >= 1
     (s := 22v-a+22 >= 0 iff v >= band22+1).  Lemma G23-POS
     (new, universal for a >= 71): with u = a-22+s = 22v,
     22^22 G23 = 23^(a-23) R23(a,s) - 23*22^(a-23) R22p(a,s),
     R23 = 22^22 Q_23(a,u/22), R22p = 22^22 (s+1) Q_22(a,u/22),
     both degree 22 in s with integer coefficients P_i/S_i
     (deg_a <= 23 / <= 22).  For a >= 71, 23(22/23)^(a-23) <=
     23*22^48/23^48 (equality exactly at a=71) and S_i(a) > 0
     give c_i = 23^(a-23)P_i - 23*22^(a-23)S_i >=
     23^(a-71) E71_i, E71_i = 23^48 P_i - 23*22^48 S_i;
     S_i and E71_i have all-positive Taylor certificates at
     a = 71.

(iv) a in {29..70} (below the a0(23)=71 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {29..46}; a in {47..69} have band23 = 1, zero set
     {0,1}, and need shift 2; a = 70 has band23 = 2, zero set
     {0,1,2}, and needs shift 3 - the FIRST EVER band-2 slice
     below the base - the structural K8431 a=25 / K8437
     a=27..32 / K8450 a=29..35 / K8451 a=31..39 / K8452
     a=33..42 / K8455 a=35..46 / K8461 a=37..50 / K8471
     a=39..54 / K8472 a=41..58 / K8473 a=43..62 / K8474
     a=45..66 precedent repeating on TWENTY-FOUR slices
     (non-exception slices with nontrivial band below the
     base; the count grew 1 (K8428, a=21) -> 3 (K8431,
     a=23..25) -> 4 (K8433, a=25..28) -> 6 (K8437, a=27..32)
     -> 7 (K8450, a=29..35) -> 9 (K8451, a=31..39) -> 10
     (K8452, a=33..42) -> 12 (K8455, a=35..46) -> 14 (K8461,
     a=37..50) -> 16 (K8471, a=39..54) -> 18 (K8472, a=41..58)
     -> 20 (K8473, a=43..62) -> 22 (K8474, a=45..66) -> 24
     (here, a=47..70)).  47 small-a slices in total.
     STRENGTHENING inherited from the T21/T22 kits: the
     per-slice identity check runs on v = 0..a+1 (a+2 points),
     COMPLETE for the degree-a polynomial d_23(a,v).

(v) a = 28 (exception row 5, SECOND EVER a=k+5, first PROVED):
    p(w+2) all positive -> d_23(28,v) > 0 for v >= 2;
    d_23(28,1) = -816174030675885199449135399095500800000.

(vi) a = 27 (exception row 4, sixth a=k+4 instance): p(w+2)
    all positive -> d_23(27,v) > 0 for v >= 2;  d_23(27,1) =
    -122926443158446737746972581350604800000.

(vii) a = 26 (exception row 3, tenth a=k+3 instance): p(w+2)
     all positive -> d_23(26,v) > 0 for v >= 2;  d_23(26,1) =
     -4060505819302335345476640587120640000.

(viii) a = 25 (exception row 2, 15th a=k+2 TWO-negative row):
     p(w+3) all positive -> d_23(25,v) > 0 for v >= 3;
     d_23(25,1) = -83420499760740366389448057815040000,
     d_23(25,2) = -840287580794811008974031959826104320000.

(ix) a = 24 (exception row 1): p(w+3) all positive ->
     d_23(24,v) > 0 for v >= 3;  d_23(24,1) =
     -1146944767085218550055777730560000, d_23(24,2) =
     -8814201840797563358954798768455680000.

Census (finite observation, corroborating): d_23 zero set
matches band23 exactly on a in [24,78) x v in [0,150] except the
five exception rows (derivation); the kit G5/G5X re-checks
a in [24,39) x v in [0,51] and a in [24,78) x v in [0,150].

## BANDWIDTH consumption and the k=24 peek (finite observation)

The K8474 k=23 peeks (finite observation) pinned w(23) = 5 in
advance, and this kit PROVES it: the exception band is exactly
{a=24, 25, 26, 27, 28}, and a=29 (k+6) is clean - the FIRST EVER
FIVE-row band, ending the four-row streak k=18..22.  The k=24
peek (G5 pins, finite observation - T24 candidate) pins w(24) = 5
again, and a NEW depth-2 shape: the a=k+3 row has TWO negative
points for the first time -

    d_24(25,1) =  -65889530658379624689857137213440000 < 0 (a=k+1)
    d_24(25,2) =  -775230087312852101947184049322721280000 < 0
    d_24(26,1) =  -5286212461358511065877166140948480000 < 0 (a=k+2)
    d_24(26,2) =  -86142743190825071200112021526470983680000 < 0
    d_24(27,1) =  -288091311758567386984669563353825280000 < 0 (a=k+3)
    d_24(27,2) = -1050481181935116028318766301335456317440000 < 0
                                                          (TWO neg,
                                                           FIRST EVER
                                                     at a=k+3)
    d_24(28,1) = -10251828152274709989540992000490209280000 < 0
                                                          (a=k+4)
    d_24(28,2) =  1608609090691079184588929294624152879104000000 > 0
    d_24(29,1) = -145696513874819073522856680549777408000000 < 0
                                                          (a=k+5 NEG,
                                             second ever a=k+5)
    d_24(29,2) =  381090100654155708200162428991983520317440000000 > 0
    d_24(30,1) =    9392867656929361652253060075393908736000000 > 0
                                                          (a=k+6 clean)
    d_24(30,2) = 57303366495557925434337113938975763610992640000000 > 0
    d_24(31,1) =  899819855250695608107810845449449897984000000 > 0

T24-EXACT will need FIVE exception rows a=25 {1,2}, a=26 {1,2},
a=27 {1,2}, a=28 {1}, a=29 {1} - a NEW exception row shape
(a=k+3 with TWO negative points, first ever).  Both facts match
the bandlaws laws (K8437/K8456/bandlaws kit, census continuous
k <= 723): the bandwidth law w(k) = floor(3(k-1)/13) + [k in
{9,18}] gives w(24) = floor(69/13) = 5, and the {1,2} wave law
depth2(k) = floor((7k-25)/47) (valid k in [11,110], phase
transition at k=111) gives depth2(24) = floor(143/47) = 3 - the
depth-2 row count reaches THREE for the first time, exactly as
observed.  Finite observation, NOT a universal claim.

## Verification

`scripts/verify_t23exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~60 s, 154,115 checks, md5-identical re-run, output md5
2cbb705e18ae1d02861fe4a0e3b8725b):

- G1-REG: engine regression; T-FACTOR t in {2..23} per-a complete
  (t=23 new, a >= 23); Q23 closed form vs K8417 Q_poly(a,23)
  bivariate complete grid (deg_a 23, deg_v 22 -> 24x23); Q22
  re-tie (K8474 table vs Q_poly(a,22)); K8423 Qstar(t=23) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T23 - s-substitution complete grid
  (24x23), Taylor certificates at a=25, exception (24,23) at
  s_min=22, full engine sign census a in [24,61) x v in [0,100),
  W23 > 0.
- G4-OUT: regime (iii) - PAIR-22-23, product inequality,
  s-decomposition (complete bivariate grids 24x23, recomputed
  from the new degrees per the K8474 G4-fix lesson), P/S/E71
  identities, Taylor certificates at 71, exponential bound
  (equality pinned at a=71), main chain, B23 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 26: d_21
  has the K8473 a=22..25 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [24,39) x v in [0,51] +
  sparse; a=24..28 exception values; a=29 v=1 clean pin; k=24
  census peek pins (T24 candidate, w(24)=5, a=k+3 TWO-negative
  FIRST EVER, depth2(24)=3 bandlaws law match, a=k+5 NEG second
  ever).
- G5X-EXT: a in [24,78) x v in [0,150].
- G6-SMALL: a=24..70 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=47..69 zero set {0,1} structural pins, a=70 zero set
  {0,1,2} - the FIRST EVER band-2 slice below the base).
- G7-DKX: DK-ZEROS cross-tie k in {1..23} + EXACT converse
  cross-tie k in {2..23} (k=23 skips a in {24,25,26,27,28};
  k=22 skips a in {23,24,25,26}; k=21 skips a in {22,23,24,25};
  k=20 skips a in {21,22,23,24}; k=19 skips a in {20,21,22,23};
  k=18 skips a in {19,20,21,22}; k=17 skips a in {18,19,20};
  k=16 skips a in {17,18,19}; k=15 skips a in {16,17,18};
  k=14 skips a in {15,16,17}, the K8450/K8451/K8452/K8455/
  K8461/K8471/K8472/K8473/K8474 exception rows inside the
  range).

Tamper 10/10 fail-closed: band, q23lead, p0lead, tay-e, tay-s,
engine-t23, d2324, e71id, b23coeff (3542 -> 3543), c23tt.

Kit lineage: the engine block and Q22 section are reused
verbatim from the published K8474 verifier (verify_t22exact.py,
commit 70516780, fetched from main and blob-SHA-verified
ab781b02); every T23 object (Q23C, C23, C23_TAY25, EXC2323,
P, S, E71, S_TAY71, E_TAY71, D23_a x 47, B23_COEFF) was
regenerated from first principles by an independent generator
(builder_t23) that first re-derived ALL published T22 tables
exactly (VALIDATE_T22_ALL_MATCH) before being trusted.  All
gate grids were recomputed from the new degrees (deg_a <= 23 ->
24 a-points) instead of copying the T22 numeric ranges, per the
K8474 G4-fix lesson.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
