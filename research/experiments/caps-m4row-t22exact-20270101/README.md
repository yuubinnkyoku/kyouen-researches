# caps-m4row-t22exact-20270101 (K8474)

Theorem T22-EXACT: complete zero set of d_22(0)|(a,v). Fast lane,
2027-01-01 (1830z session, second deliverable; the first was the
T21-EXACT independent-assembly xcheck, commit 3e4a503d).  Fifth k
with a FOUR-row near-diagonal exception band - w(22) = 4, the
FIFTH CONSECUTIVE four-row band, pinned in advance as a finite
observation by the K8471/K8472/K8473 k=22 census peeks and now
PROVED.  Includes the FIFTH EVER PROVED a=k+4 negative exception
row (d_22(26,1) < 0).  The k=23 peek pins w(23) = 5, the FIRST
EVER FIVE-row band - the a=k+5 row is NEGATIVE for the first time
(d_23(28,1) < 0), ending the four-row streak k=18..22, exactly as
the bandlaws bandwidth law w(k) = floor(3(k-1)/13) + [k in {9,18}]
predicts (w(23) = floor(66/13) = 5; finite observation, T23
candidate).

## Theorem T22-EXACT (universal, hand proof)

    (1) For all integers a >= 23, v >= 0:
        d_22(0)|(a,v) = 0  <=>  0 <= v <= (a-23)//22.
        For a >= 27 the value is strictly positive outside that band.
    (2) a = 23 exception (exception row 1, a=k+1 shape, 18th
        consecutive proven instance):
        d_22(0)|(23,0) = 0;  d_22(0)|(23,1) = -20657325999118172954137067520000;
        d_22(0)|(23,2) = -103409073923589938848213063434240000;
        d_22(0)|(23,v) > 0 for v >= 3.
    (3) a = 24 exception (exception row 2, a=k+2 shape, 14th
        consecutive proven instance with TWO negative points):
        d_22(0)|(24,0) = 0;  d_22(0)|(24,1) = -1354406084043399002416427827200000;
        d_22(0)|(24,2) = -8271227088335975004657268540047360000;
        d_22(0)|(24,v) > 0 for v >= 3.
    (4) a = 25 exception (exception row 3, a=k+3 shape, NINTH
        ever after k=14..22): d_22(0)|(25,0) = 0;
        d_22(0)|(25,1) = -58329067639593193271607479500800000 < 0;
        d_22(0)|(25,v) > 0 for all v >= 2.
    (5) a = 26 exception (exception row 4, a=k+4 shape, the FIFTH
        EVER a=k+4 negative point - pinned in advance as a finite
        observation by the K8472/K8473 k=22 census peeks, now
        PROVED): d_22(0)|(26,0) = 0;
        d_22(0)|(26,1) = -1456358639158233249633703821312000000 < 0;
        d_22(0)|(26,v) > 0 for all v >= 2.  The a=k+5 row is CLEAN
        (d_22(27,1) = 3798611127788174995468247787110400000 > 0,
        pinned in G5).  At k=22 the near-diagonal exception band is
        exactly the FOUR rows a=k+1..a=k+4 - w(22) = 4, the FIFTH
        consecutive four-row band, exactly as the K8471/K8472/K8473
        k=22 peeks pinned in advance.

This extends the t=0 column to k = 22: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12),
K8437 (k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455
(k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), K8473 (k=21),
the column is now exactly resolved for all k <= 22.  The a=k+1
row keeps its two-negative-point shape (18th consecutive proven
instance); the a=k+2 row carries TWO negative points for the sixth
time; the a=k+3 row is negative for the ninth time; the a=k+4 row
is negative for the FIFTH time - a proved instance of the
four-row band at k=22, exactly as the K8472/K8473 peeks forecast.

THRESHOLD: the out-regime certificate base is a >= 67 = a0(22),
exactly the K8422 THRESH-FLIP value (N=45 confirmed minimal:
N=44 fails the Taylor certificate, machine-checked - at base
a0=66 the E66_i Taylor certificate fails on row i=21);
FIFTEENTH predictive consumption of K8422 THRESH-FLIP
(published bases 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/
63/67 = a0(5..22)).  The certificate constant 22*21^45/22^45 =
22(21/22)^45 is exact at a = 67 (equality pinned there;
exponent 45 = a0-k), and the M22 sign scan shows negatives for
a in [22,66] and none from a = 67 (first-negative drift
1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,4,4,4,5,5,5,6,
7,7,8,9,11,12,14,17,22,29,41,72,238; a >= 67 clean by the
G22-POS chain, M22 = 0 exactly on v <= band22).  QUALITATIVE FACT
(repeat of t20/t21, vs t19): the M22 negative region does NOT
close within the scan window for upper a (a=66: negative from
v=238 through 700, machine-checked), unlike the t19 windows which
closed by v=180 - the bracket B22 dominates M22 below the base,
so the explicit small-a closure is essential.  SIXTEENTH
consumption of K8419 BRACKET-DECOMP:
B22 = 231 d_20 + 3080 d_19 + 21945 d_18 + 105336 d_17
    + 373065 d_16 + 1023264 d_15 + 2238390 d_14 + 3979360 d_13
    + 5819814 d_12 + 7054320 d_11 + 7113106 d_10 + 5969040 d_9
    + 4157010 d_8 + 2387616 d_7 + 1119195 d_6 + 421344 d_5
    + 124355 d_4 + 27720 d_3 + 4389 d_2 + 440 d_1
(first bracket instance containing d_20; the d_j >= 0 re-tie
starts at a = 25 because of K8472's FOUR exception rows for
d_20, a=21 {1,2}, a=22 {1,2}, a=23 {1} and a=24 {1} - the
skip structure moved one k up again, d_13 -> d_14 -> ... ->
d_19 -> d_20).

Component lemma TT-POS-T22 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451/K8452/K8455/K8461/K8471/K8472/K8473
TT-POSITIVITY to t = 22, same threshold-substitution method):
for all integers a >= 23, v >= 0, NumL(22)|(a,v) = 0 iff
v <= (a-23)//22 and NumL(22) > 0 beyond.  Proof: s := 22v-(a-22);
P_22(a,s) := 22^21 Q_22(a,(a-22+s)/22) has degree 21 in s with
integer coefficients C22_i(a) (deg_a <= 22); every C22_i has an
all-nonnegative Taylor certificate at a = 24 (positive constant
term; per-coefficient minimal bases range over
{6,12,17,19,21,22,23,24}, the uniform base 24 = k+2 dominates),
so P_22 > 0 for all integers a >= 24, s >= 0; the single
exception (a,t) = (23,22) is closed by an all-positive Taylor
certificate of P_22(23, 21+w) at s_min = 21 (v = 1 gives s = 21).
W_22 > 0 beyond the threshold.

T-FACTOR t=22 (K8423 tie-in): for t=22 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(22) = W_22 Q_22 holds for all a >= 22 (machine-complete in
G1, including the t=a borderline a=22, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..21} (finite
observation, 20/20 rows, also outside the K8423 scope).
Q22 lead 3*22^22*(a-5) is the K8417 Q-LEAD t=22 instance.

## Proof (hand, universal; d_22 = NumL(22) - 22NumL(21)
          + 231NumL(20) - 1540NumL(19) + 7315NumL(18)
          - 26334NumL(17) + 74613NumL(16) - 170544NumL(15)
          + 319770NumL(14) - 497420NumL(13) + 646646NumL(12)
          - 705432NumL(11) + 646646NumL(10) - 497420NumL(9)
          + 319770NumL(8) - 170544NumL(7) + 74613NumL(6)
          - 26334NumL(5) + 7315NumL(4) - 1540NumL(3)
          + 231NumL(2) - 22NumL(1), NumL(0) = 0;
          band22 = (a-23)//22, band21 = (a-22)//21,
          band20 = (a-21)//20)

(i) v <= band22 (a >= 23): DK-ZEROS k=22 (K8406) - all six
    summands of NumL(22) vanish; NumL(t) = 0 for t <= 21 by
    BOARD-ZEROS (band22 <= band_t for t <= 21).  ->  d_22 = 0.

(ii) band22 < v <= band21: NumL(1..21) = 0 (BOARD-ZEROS), so
     d_22 = NumL(22) > 0 by TT-POS-T22 (above).  (Nonemptiness
     is not used: (ii)/(iii) always partition {v > band22}; the
     regime is first nonempty at a = 43.)

(iii) v >= band21+1, a >= 67: K8419 BRACKET-DECOMP gives
     d_22 = M22 + B22 with M22 := NumL(22) - 22NumL(21) and
     B22 = 231 d_20 + 3080 d_19 + 21945 d_18 + 105336 d_17
        + 373065 d_16 + 1023264 d_15 + 2238390 d_14
        + 3979360 d_13 + 5819814 d_12 + 7054320 d_11
        + 7113106 d_10 + 5969040 d_9 + 4157010 d_8
        + 2387616 d_7 + 1119195 d_6 + 421344 d_5 + 124355 d_4
        + 27720 d_3 + 4389 d_2 + 440 d_1 >= 0
     by T20/T19/T18/T17/T16/T15/T14/T13/T12/T11/T10/T9/T8/T7/T6/
     T5/T4/T3/T2/T1-EXACT (K8472/K8471/K8461/K8455/K8452/K8451/
     K8450/K8437/K8433/K8431/K8428/K8426/K8424/K8420/K8418/
     K8414/K8413/K8411/K8409/K8404; B22 = 0 for v <= band20,
     B22 >= 231 d_20 > 0 for v >= band20+1; the d_20 re-tie
     needs a >= 25 per K8472's a=21..24 exception rows, and the
     theorem's use needs only a >= 67).
     PAIR-21-22 (21(22v-m) - 22(21v-m) = m >= 0) gives the
     product inequality
     W_22 * 21^(a-22) * (21v-a+22) >= 22^(a-22) * W_21,
     hence M22 >= W_21 G22_a(v) / (21^(a-22)(21v-a+22)),
     G22_a(v) := 22^(a-22) Q_22(v)
              - 22*21^(a-22)(21v-a+22) Q_21(v),
     using Q_22 > 0, Q_21 > 0, W_21 > 0, 21v-a+22 = s+1 >= 1
     (s := 21v-a+21 >= 0 iff v >= band21+1).  Lemma G22-POS
     (new, universal for a >= 67): with u = a-21+s = 21v,
     21^21 G22 = 22^(a-22) R22(a,s) - 22*21^(a-22) R21p(a,s),
     R22 = 21^21 Q_22(a,u/21), R21p = 21^21 (s+1) Q_21(a,u/21),
     both degree 21 in s with integer coefficients P_i/S_i
     (deg_a <= 22 / <= 21).  For a >= 67, 22(21/22)^(a-22) <=
     22*21^45/22^45 (equality exactly at a=67) and S_i(a) > 0
     give c_i = 22^(a-22)P_i - 22*21^(a-22)S_i >=
     22^(a-67) E67_i, E67_i = 22^45 P_i - 22*21^45 S_i;
     S_i and E67_i have all-positive Taylor certificates at
     a = 67.

(iv) a in {27..66} (below the a0(22)=67 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {27..44}; a in {45..66} have band22 = 1, zero set
     {0,1}, and need shift 2 - the structural K8431 a=25 /
     K8437 a=27..32 / K8450 a=29..35 / K8451 a=31..39 / K8452
     a=33..42 / K8455 a=35..46 / K8461 a=37..50 / K8471
     a=39..54 / K8472 a=41..58 / K8473 a=43..62 precedent
     repeating on TWENTY-TWO slices (non-exception slices with
     nontrivial band below the base; the count grew 1 (K8428,
     a=21) -> 3 (K8431, a=23..25) -> 4 (K8433, a=25..28) ->
     6 (K8437, a=27..32) -> 7 (K8450, a=29..35) -> 9 (K8451,
     a=31..39) -> 10 (K8452, a=33..42) -> 12 (K8455, a=35..46)
     -> 14 (K8461, a=37..50) -> 16 (K8471, a=39..54) -> 18
     (K8472, a=41..58) -> 20 (K8473, a=43..62) -> 22 (here,
     a=45..66)).  44 small-a slices in total.  STRENGTHENING
     inherited from the T21 kit: the per-slice identity check
     runs on v = 0..a+1 (a+2 points), COMPLETE for the degree-a
     polynomial d_22(a,v).

(v) a = 26 (exception row 4, FIFTH EVER a=k+4): p(w+2) all
    positive -> d_22(26,v) > 0 for v >= 2;  d_22(26,1) =
    -1456358639158233249633703821312000000.

(vi) a = 25 (exception row 3, ninth a=k+3 instance): p(w+2)
    all positive -> d_22(25,v) > 0 for v >= 2;  d_22(25,1) =
    -58329067639593193271607479500800000.

(vii) a = 24 (exception row 2, 14th a=k+2 TWO-negative row):
     p(w+3) all positive -> d_22(24,v) > 0 for v >= 3;
     d_22(24,1) = -1354406084043399002416427827200000,
     d_22(24,2) = -8271227088335975004657268540047360000.

(viii) a = 23 (exception row 1): p(w+3) all positive ->
     d_22(23,v) > 0 for v >= 3;  d_22(23,1) =
     -20657325999118172954137067520000, d_22(23,2) =
     -103409073923589938848213063434240000.

Census (finite observation, corroborating): d_22 zero set
matches band22 exactly on a in [23,77) x v in [0,150] except the
four exception rows (derivation); the kit G5/G5X re-checks
a in [23,38) x v in [0,51] and a in [23,77) x v in [0,150].

## BANDWIDTH consumption and the k=23 peek (finite observation)

The K8471/K8472/K8473 k=22 peeks (finite observation) pinned
w(22) = 4 in advance, and this kit PROVES it: the exception band
is exactly {a=23, 24, 25, 26}, and a=27 (k+5) is clean.  The
k=23 peek (G5 pins, finite observation - T23 candidate) pins
w(23) = 5, the FIRST EVER FIVE-row band - the a=k+5 row is
NEGATIVE for the first time (the four-row streak k=18..22 ends):

    d_23(24,1) =   -1146944767085218550055777730560000 < 0 (a=k+1)
    d_23(24,2) =  -8814201840797563358954798768455680000 < 0
    d_23(25,1) =  -83420499760740366389448057815040000 < 0 (a=k+2)
    d_23(25,2) = -840287580794811008974031959826104320000 < 0
    d_23(26,1) = -4060505819302335345476640587120640000 < 0 (a=k+3)
    d_23(26,2) =   8994695910753604116896987607041310720000 > 0
    d_23(27,1) = -122926443158446737746972581350604800000 < 0 (a=k+4)
    d_23(27,2) = 17942107624799741034671157441559422566400000 > 0
    d_23(28,1) = -816174030675885199449135399095500800000 < 0
                                                          (a=k+5 NEG,
                                                           FIRST EVER)
    d_23(28,2) = 3646833562749007198327033484414786469888000000 > 0
    d_23(29,1) =  155866089479225777014897046282305536000000 > 0
                                                          (a=k+6 clean)
    d_23(29,2) = 494547265379032958031113280525783728652288000000 > 0
    d_23(30,1) = 11338241178434087751878049309017505792000000 > 0

T23-EXACT will need FIVE exception rows a=24 {1,2}, a=25 {1,2},
a=26 {1}, a=27 {1}, a=28 {1} - a NEW exception row shape (a=k+5,
single negative point, first ever).  This matches the bandlaws
bandwidth law w(k) = floor(3(k-1)/13) + [k in {9,18}]
(K8437/K8456/bandlaws kit, census continuous k <= 723):
w(23) = floor(66/13) = 5.  Finite observation, NOT a universal
claim.

## Verification

`scripts/verify_t22exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~50.8 s, 142,857 checks, md5-identical re-run, output md5
72f4813c0584ca58a212a5768c1b53c5):

- G1-REG: engine regression; T-FACTOR t in {2..22} per-a complete
  (t=22 new, a >= 22); Q22 closed form vs K8417 Q_poly(a,22)
  bivariate complete grid (deg_a 22, deg_v 21 -> 23x22); Q21
  re-tie (K8473 table vs Q_poly(a,21)); K8423 Qstar(t=22) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T22 - s-substitution complete grid,
  Taylor certificates at a=24, exception (23,22) at s_min=21,
  full engine sign census a in [23,61) x v in [0,100), W22 > 0.
- G4-OUT: regime (iii) - PAIR-21-22, product inequality,
  s-decomposition (complete bivariate grids 23x22), P/S/E67
  identities, Taylor certificates at 67, exponential bound
  (equality pinned at a=67), main chain, B22 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 25: d_20
  has the K8472 a=21,22,23,24 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [23,38) x v in [0,51] +
  sparse; a=23/a=24/a=25/a=26 exception values; a=27 v=1 clean
  pin; k=23 census peek pins (T23 candidate, w(23)=5 FIRST EVER
  five-row band, a=k+5 NEG first ever, bandlaws law match).
- G5X-EXT: a in [23,77) x v in [0,150].
- G6-SMALL: a=23..66 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=45..66 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..22} + EXACT converse
  cross-tie k in {2..22} (k=22 skips a in {23,24,25,26}; k=21
  skips a in {22,23,24,25}; k=20 skips a in {21,22,23,24};
  k=19 skips a in {20,21,22,23}; k=18 skips a in {19,20,21,22};
  k=17 skips a in {18,19,20}; k=16 skips a in {17,18,19};
  k=15 skips a in {16,17,18}; k=14 skips a in {15,16,17}, the
  K8450/K8451/K8452/K8455/K8461/K8471/K8472/K8473 exception
  rows inside the range).

Tamper 10/10 fail-closed: band, q22lead, p0lead, tay-e, tay-s,
engine-t22, d2223, e67id, b22coeff (3080 -> 3081), c22tt.

Kit lineage: the engine block and Q21 section are reused
verbatim from the published K8473 verifier (verify_t21exact.py,
commit 3fff5c72); every T22 object (Q22C, C22, C22_TAY24,
EXC2222, P, S, E67, S_TAY67, E_TAY67, D22_a x 44, B22_COEFF)
was regenerated from first principles by an independent
generator (builder_t22) that first re-derived ALL published T21
tables exactly (VALIDATE_T21_ALL_MATCH) before being trusted -
one transcription bug in the generator's interpolation helper
(interp_poly denominator xs[i+] vs xs[i+j]) was caught
immediately by the published-table cross-check.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
