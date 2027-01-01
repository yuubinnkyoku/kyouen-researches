# caps-m4row-t24exact-20270101 (K8476)

Theorem T24-EXACT: complete zero set of d_24(0)|(a,v). Fast lane,
2027-01-01 (1830z session, fourth deliverable; the earlier ones
were the T21-EXACT independent-assembly xcheck, commit 3e4a503d,
the T22-EXACT kit + G4 grid fix, commits 59fc260d / 70516780,
and the T23-EXACT kit, commit 248b6885).  Second k with a
FIVE-row near-diagonal exception band - w(24) = 5, exactly as
pinned in advance as a finite observation by the K8475 k=24
census peeks, and the NEW a=k+3 row shape with TWO negative
points (first observed in the K8475 peeks) is PROVED here for
the first time.  Includes the THIRD EVER a=k+5 negative exception
row (d_24(29,1) < 0).  The k=25 peek pins w(25) = 5 again (the
THIRD five-row band, same row shape as k=24) with the a=k+3
two-negative shape repeating (2nd ever) and the a=k+5 row
negative for the THIRD time, exactly as the bandlaws {1,2} wave
law depth2(25) = floor(150/47) = 3 predicts (finite observation,
T25 candidate).

## Theorem T24-EXACT (universal, hand proof)

    Theorem T24-EXACT (universal, hand proof):
    (1) For all integers a >= 25, v >= 0:
        d_24(0)|(a,v) = 0  <=>  0 <= v <= (a-25)//24.
        For a >= 30 the value is strictly positive outside that band.
    (2) a = 25 exception (exception row 1, a=k+1 shape, 20th
        consecutive proven instance):
        d_24(0)|(25,0) = 0;
        d_24(0)|(25,1) = -65889530658379624689857137213440000;
        d_24(0)|(25,2) = -775230087312852101947184049322721280000;
        d_24(0)|(25,v) > 0 for v >= 3.
    (3) a = 26 exception (exception row 2, a=k+2 shape, 16th
        consecutive proven instance with TWO negative points):
        d_24(0)|(26,0) = 0;
        d_24(0)|(26,1) = -5286212461358511065877166140948480000;
        d_24(0)|(26,2) = -86142743190825071200112021526470983680000;
        d_24(0)|(26,v) > 0 for v >= 3.
    (4) a = 27 exception (exception row 3, a=k+3 shape with TWO
        negative points - the SECOND EVER a=k+3 two-negative row,
        pinned in advance as a finite observation by the K8475
        k=24 census peeks, now PROVED here for the FIRST time;
        the a=k+3 row shape is negative for the 11th ever k,
        after k=14..23):
        d_24(0)|(27,0) = 0;
        d_24(0)|(27,1) = -288091311758567386984669563353825280000;
        d_24(0)|(27,2) = -1050481181935116028318766301335456317440000;
        d_24(0)|(27,v) > 0 for v >= 3.
    (5) a = 28 exception (exception row 4, a=k+4 shape, the
        SEVENTH EVER a=k+4 negative point):
        d_24(0)|(28,0) = 0;
        d_24(0)|(28,1) = -10251828152274709989540992000490209280000 < 0;
        d_24(0)|(28,v) > 0 for all v >= 2.
    (6) a = 29 exception (exception row 5, a=k+5 shape, the
        THIRD EVER a=k+5 negative point - the second was PROVED in
        T23-EXACT (K8475), this one was pinned in advance as a
        finite observation by the K8475 k=24 census peeks):
        d_24(0)|(29,0) = 0;
        d_24(0)|(29,1) = -145696513874819073522856680549777408000000 < 0;
        d_24(0)|(29,v) > 0 for all v >= 2.  The a=k+6 row is CLEAN
        (d_24(30,1) = 9392867656929361652253060075393908736000000 > 0,
        pinned in G5).  At k=24 the near-diagonal exception band is
        exactly the FIVE rows a=k+1..a=k+5 - w(24) = 5, the SECOND
        EVER FIVE-row band, exactly as the K8475 k=24 peeks pinned
        in advance (the a=k+3 row with TWO negative points is the
        NEW row shape first observed there and PROVED here).

This extends the t=0 column to k = 24: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12),
K8437 (k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455
(k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), K8473 (k=21),
K8474 (k=22), K8475 (k=23), the column is now exactly resolved
for all k <= 24.

THRESHOLD: the out-regime certificate base is a >= 75 = a0(24),
exactly the K8422 THRESH-FLIP value floor(ln 24 / ln(24/23)) + 1
(SEVENTEENTH predictive consumption; published bases 8/10/13/16/19/
22/26/29/33/36/40/43/47/51/55/59/63/67/71/75 = a0(5..24)); N = 51
confirmed minimal: N = 50 fails the Taylor certificate,
machine-checked (at base 74 the E74_i Taylor certificate has 2
negative entries, both on row i = 23).  The certificate constant
24*(23/24)^51 is exact at a = 75 (equality pinned there;
exponent 51 = a0-k), and the M24 sign scan shows negatives for
a in [24,74] and none from a = 75 (first-negative drift
1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,3,3,3,3,3,4,4,4,4,
5,5,5,6,6,7,8,9,9,11,12,14,16,20,24,31,44,71,181; a >= 75 clean
by the G24-POS chain, M24 = 0 exactly on v <= band24).  Like
t20/t21/t22/t23, the M24 negative region does NOT close within
the scan window for upper a (a=74: negative from v=181 through
700, machine-checked) - the bracket B24 dominates M24 below the
base, so the explicit small-a closure is essential.  EIGHTEENTH
consumption of K8419 BRACKET-DECOMP:
B24 = 276 d_22 + 4048 d_21 + 31878 d_20 + 170016 d_19
    + 672980 d_18 + 2076624 d_17 + 5148297 d_16 + 10460032 d_15
    + 17651304 d_14 + 24961440 d_13 + 29745716 d_12 + 29953728 d_11
    + 25496328 d_10 + 18305056 d_9 + 11032065 d_8 + 5537664 d_7
    + 2288132 d_6 + 765072 d_5 + 201894 d_4 + 40480 d_3
    + 5796 d_2 + 528 d_1
(first bracket instance containing d_22; the d_j >= 0 re-tie
starts at a = 27 because of K8474's FOUR exception rows for
d_22, a=23 {1,2}, a=24 {1,2}, a=25 {1} and a=26 {1} - the skip
structure moved one k up again, d_21 -> d_22).

Component lemma TT-POS-T24 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451/K8452/K8455/K8461/K8471/K8472/K8473/
K8474/K8475 TT-POSITIVITY to t = 24, same threshold-substitution
method): for all integers a >= 25, v >= 0, NumL(24)|(a,v) = 0 iff
v <= (a-25)//24 and NumL(24) > 0 beyond.  Proof: s := 24v-(a-24);
P_24(a,s) := 24^23 Q_24(a,(a-24+s)/24) has degree 23 in s with
integer coefficients C24_i(a) (deg_a <= 24); every C24_i has an
all-nonnegative Taylor certificate at a = 26 (positive constant
term; per-coefficient minimal bases range over
{6,12,18,20,22,23,24,25,26}, the uniform base 26 = k+2 dominates),
so P_24 > 0 for all integers a >= 26, s >= 0; the single
exception (a,t) = (25,24) is closed by an all-positive Taylor
certificate of P_24(25, 23+w) at s_min = 23 (v = 1 gives s = 23).
W_24 > 0 beyond the threshold.

T-FACTOR t=24 (K8423 tie-in): for t=24 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(24) = W_24 Q_24 holds for all a >= 24 (machine-complete in
G1, including the t=a borderline a=24, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..23} (finite
observation, 22/22 rows, also outside the K8423 scope).  Q24
lead 3*24^24*(a-5) is the K8417 Q-LEAD t=24 instance.

## Proof (hand, universal; d_24 = NumL(24) - 24NumL(23)
          + 276NumL(22) - 2024NumL(21) + 10626NumL(20)
          - 42504NumL(19) + 134596NumL(18) - 346104NumL(17)
          + 735471NumL(16) - 1307504NumL(15) + 1961256NumL(14)
          - 2496144NumL(13) + 2704156NumL(12) - 2496144NumL(11)
          + 1961256NumL(10) - 1307504NumL(9) + 735471NumL(8)
          - 346104NumL(7) + 134596NumL(6) - 42504NumL(5)
          + 10626NumL(4) - 2024NumL(3) + 276NumL(2)
          - 24NumL(1), NumL(0) = 0;
          band24 = (a-25)//24, band23 = (a-24)//23,
          band22 = (a-23)//22)

(i) v <= band24 (a >= 25): DK-ZEROS k=24 (K8406) - all six
    summands of NumL(24) vanish; NumL(t) = 0 for t <= 23 by
    BOARD-ZEROS (band24 <= band_t for t <= 23).  ->  d_24 = 0.

(ii) band24 < v <= band23: NumL(1..23) = 0 (BOARD-ZEROS), so
     d_24 = NumL(24) > 0 by TT-POS-T24 (above).  (Nonemptiness
     is not used: (ii)/(iii) always partition {v > band24}; the
     regime is first nonempty at a = 47.)

(iii) v >= band23+1, a >= 75: K8419 BRACKET-DECOMP gives
     d_24 = M24 + B24 with M24 := NumL(24) - 24NumL(23) and
     B24 = 276 d_22 + 4048 d_21 + 31878 d_20 + 170016 d_19
        + 672980 d_18 + 2076624 d_17 + 5148297 d_16 + 10460032 d_15
        + 17651304 d_14 + 24961440 d_13 + 29745716 d_12
        + 29953728 d_11 + 25496328 d_10 + 18305056 d_9
        + 11032065 d_8 + 5537664 d_7 + 2288132 d_6 + 765072 d_5
        + 201894 d_4 + 40480 d_3 + 5796 d_2 + 528 d_1 >= 0
     by T22/T21/T20/T19/T18/T17/T16/T15/T14/T13/T12/T11/T10/T9/T8/
     T7/T6/T5/T4/T3/T2/T1-EXACT (K8474/K8473/K8472/K8471/K8461/
     K8455/K8452/K8451/K8450/K8437/K8433/K8431/K8428/K8426/K8424/
     K8420/K8418/K8414/K8413/K8411/K8409/K8404; B24 = 0 for
     v <= band22, B24 >= 276 d_22 > 0 for v >= band22+1; the
     d_22 re-tie needs a >= 27 per K8474's a=23..26 exception
     rows, and the theorem's use needs only a >= 75).
     PAIR-23-24 (23(24v-m) - 24(23v-m) = m >= 0) gives the
     product inequality
     W_24 * 23^(a-24) * (23v-a+24) >= 24^(a-24) * W_23,
     hence M24 >= W_23 G24_a(v) / (23^(a-24)(23v-a+24)),
     G24_a(v) := 24^(a-24) Q_24(v)
              - 24*23^(a-24)(23v-a+24) Q_23(v),
     using Q_24 > 0, Q_23 > 0, W_23 > 0, 23v-a+24 = s+1 >= 1
     (s := 23v-a+23 >= 0 iff v >= band23+1).  Lemma G24-POS
     (new, universal for a >= 75): with u = a-23+s = 23v,
     23^23 G24 = 24^(a-24) R24(a,s) - 24*23^(a-24) R23p(a,s),
     R24 = 23^23 Q_24(a,u/23), R23p = 23^23 (s+1) Q_23(a,u/23),
     both degree 23 in s with integer coefficients P_i/S_i
     (deg_a <= 24 / <= 23).  For a >= 75, 24(23/24)^(a-24) <=
     24*23^51/24^51 (equality exactly at a=75) and S_i(a) > 0
     give c_i = 24^(a-24)P_i - 24*23^(a-24)S_i >=
     24^(a-75) E75_i, E75_i = 24^51 P_i - 24*23^51 S_i;
     S_i and E75_i have all-positive Taylor certificates at
     a = 75.

(iv) a in {30..74} (below the a0(24)=75 base): per-a complete
     polynomial identities (all-positive shift at v=1 for
     a in {30..48}; a in {49..72} have band24 = 1, zero set
     {0,1}, and need shift 2; a = 73 and a = 74 have band24 = 2,
     zero set {0,1,2}, and need shift 3 - the FIRST EVER TWO
     band-2 slices below the base (k=23 had exactly one, a=70)
     - the structural K8431 a=25 / K8437 a=27..32 / K8450
     a=29..35 / K8451 a=31..39 / K8452 a=33..42 / K8455
     a=35..46 / K8461 a=37..50 / K8471 a=39..54 / K8472
     a=41..58 / K8473 a=43..62 / K8474 a=45..66 / K8475
     a=47..70 precedent repeating on TWENTY-SIX slices
     (non-exception slices with nontrivial band below the
     base; the count grew 1 (K8428, a=21) -> 3 -> 4 -> 6 -> 7
     -> 9 -> 10 -> 12 -> 14 -> 16 -> 18 -> 20 (K8473) -> 22
     (K8474) -> 24 (K8475) -> 26 (here, a=49..74)).  50
     small-a slices in total.  STRENGTHENING inherited from
     the T21/T22/T23 kits: the per-slice identity check runs
     on v = 0..a+1 (a+2 points), COMPLETE for the degree-a
     polynomial d_24(a,v).

(v) a = 29 (exception row 5, THIRD EVER a=k+5):
    p(w+2) all positive -> d_24(29,v) > 0 for v >= 2;
    d_24(29,1) = -145696513874819073522856680549777408000000.

(vi) a = 28 (exception row 4, seventh a=k+4 instance): p(w+2)
    all positive -> d_24(28,v) > 0 for v >= 2;  d_24(28,1) =
    -10251828152274709989540992000490209280000.

(vii) a = 27 (exception row 3, SECOND EVER a=k+3 TWO-negative
     row, first PROVED): p(w+3) all positive ->
     d_24(27,v) > 0 for v >= 3;  d_24(27,1) =
     -288091311758567386984669563353825280000, d_24(27,2) =
     -1050481181935116028318766301335456317440000.

(viii) a = 26 (exception row 2, 16th a=k+2 TWO-negative row):
     p(w+3) all positive -> d_24(26,v) > 0 for v >= 3;
     d_24(26,1) = -5286212461358511065877166140948480000,
     d_24(26,2) = -86142743190825071200112021526470983680000.

(ix) a = 25 (exception row 1): p(w+3) all positive ->
     d_24(25,v) > 0 for v >= 3;  d_24(25,1) =
     -65889530658379624689857137213440000, d_24(25,2) =
     -775230087312852101947184049322721280000.

Census (finite observation, corroborating): d_24 zero set
matches band24 exactly on a in [25,79) x v in [0,150] except the
five exception rows (derivation); the kit G5/G5X re-checks
a in [25,40) x v in [0,51] and a in [25,79) x v in [0,150].

## BANDWIDTH consumption and the k=25 peek (finite observation)

The K8475 k=24 peeks (finite observation) pinned w(24) = 5 and
the NEW a=k+3 two-negative row shape in advance, and this kit
PROVES both: the exception band is exactly {a=25, 26, 27, 28,
29}, and a=30 (k+6) is clean - the SECOND EVER FIVE-row band.
The k=25 peek (G5 pins, finite observation - T25 candidate)
pins w(25) = 5 again (the THIRD five-row band), the depth-2
block a=k+1..a=k+3 all with TWO negative points (a=k+3
two-negative for the SECOND time), the a=k+4 row single
negative, and the a=k+5 row negative for the THIRD time:

    d_25(26,1) =  -3912534463232372987102073716736000000 < 0 (a=k+1)
    d_25(26,2) =  -70316583175140387736521267046121472000000 < 0
    d_25(27,1) =  -344510081354730831517946518437888000000 < 0 (a=k+2)
    d_25(27,2) =  -8957298176675002997321670555045986304000000 < 0
    d_25(28,1) =  -20857683895225145098395812823564288000000 < 0 (a=k+3)
    d_25(28,2) = -293394584359004501317528102864394649600000000 < 0
                                                          (TWO neg,
                                                           2nd ever
                                                     at a=k+3)
    d_25(29,1) =  -854179021590691529925660269504102400000000 < 0
                                                          (a=k+4)
    d_25(29,2) =  144277460204907398910639942651013811404800000000 > 0
    d_25(30,1) =  -17833854948911654616467575290829209600000000 < 0
                                                          (a=k+5 NEG,
                                              third ever a=k+5)
    d_25(30,2) =  40520115155956075649319063848948197805260800000000 > 0
    d_25(31,1) =    494717344110315751669197925092478156800000000 > 0
                                                          (a=k+6 clean)
    d_25(31,2) =  6757897673114300958233350120520300142841036800000000 > 0
    d_25(32,1) =  70969525488286858467292804827853514342400000000 > 0

T25-EXACT will need FIVE exception rows a=26 {1,2}, a=27 {1,2},
a=28 {1,2}, a=29 {1}, a=30 {1} - the same row shape as k=24.
Both facts match the bandlaws laws (K8437/K8456/bandlaws kit,
census continuous k <= 723): the bandwidth law w(k) = floor(3(k
-1)/13) + [k in {9,18}] gives w(25) = floor(72/13) = 5, and the
{1,2} wave law depth2(k) = floor((7k-25)/47) (valid k in [11,110],
phase transition at k=111) gives depth2(25) = floor(150/47) = 3 -
the depth-2 row count stays at THREE, exactly as observed.
Finite observation, NOT a universal claim.
## Verification

`scripts/verify_t24exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~68 s, 166,000 checks, md5-identical re-run, output md5
ae3249925c05e68b27da3dfbed648834):

- G1-REG: engine regression; T-FACTOR t in {2..24} per-a complete
  (t=24 new, a >= 24); Q24 closed form vs K8417 Q_poly(a,24)
  bivariate complete grid (deg_a 24, deg_v 23 -> 25x24); Q23
  re-tie (K8475 table vs Q_poly(a,23)); K8423 Qstar(t=24) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T24 - s-substitution complete grid
  (25x24), Taylor certificates at a=26, exception (25,24) at
  s_min=23, full engine sign census a in [25,61) x v in [0,100),
  W24 > 0.
- G4-OUT: regime (iii) - PAIR-23-24, product inequality,
  s-decomposition (complete bivariate grids 25x24, recomputed
  from the new degrees per the K8474 G4-fix lesson), P/S/E75
  identities, Taylor certificates at 75, exponential bound
  (equality pinned at a=75), main chain, B24 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 27: d_22
  has the K8474 a=23..26 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [25,40) x v in [0,51] +
  sparse; a=25..29 exception values; a=30 v=1 clean pin; k=25
  census peek pins (T25 candidate, w(25)=5 THIRD five-row band,
  a=k+3 TWO-negative 2nd ever, depth2(25)=3 bandlaws law match,
  a=k+5 NEG third ever).
- G5X-EXT: a in [25,79) x v in [0,150].
- G6-SMALL: a=25..74 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=49..72 zero set {0,1} structural pins, a=73,74 zero set
  {0,1,2} - the FIRST EVER TWO band-2 slices below the base).
- G7-DKX: DK-ZEROS cross-tie k in {1..24} + EXACT converse
  cross-tie k in {2..24} (k=24 skips a in {25,26,27,28,29};
  k=23 skips a in {24,25,26,27,28}; k=22 skips a in {23,24,25,26};
  k=21 skips a in {22,23,24,25}; k=20 skips a in {21,22,23,24};
  k=19 skips a in {20,21,22,23}; k=18 skips a in {19,20,21,22};
  k=17 skips a in {18,19,20}; k=16 skips a in {17,18,19}; k=15
  skips a in {16,17,18}; k=14 skips a in {15,16,17}, the
  K8450/K8451/K8452/K8455/K8461/K8471/K8472/K8473/K8474/K8475
  exception rows inside the range).

Tamper 10/10 fail-closed: band, q24lead, p0lead, tay-e, tay-s,
engine-t24, d2425, e75id, b24coeff (4048 -> 4049), c24tt.

Kit lineage: the engine block and Q22/Q23 sections are reused
verbatim from the published K8475 verifier (verify_t23exact.py,
commit 248b6885); every T24 object (Q24C, C24, C24_TAY26,
EXC2424, P, S, E75, S_TAY75, E_TAY75, D24_a x 50, B24_COEFF) was
regenerated from first principles by an independent generator
(builder_t24) that first re-derived ALL published T23 tables
exactly (VALIDATE_T23_ALL_MATCH) before being trusted - the
published-table validation immediately caught a fresh
transcription bug in interp_poly (xs[i+1] vs xs[i+j]), the same
bug class as the K8474-era lesson.  All gate grids were
recomputed from the new degrees (deg_a <= 24 -> 25 a-points)
instead of copying the T23 numeric ranges, per the K8474 G4-fix
lesson.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
