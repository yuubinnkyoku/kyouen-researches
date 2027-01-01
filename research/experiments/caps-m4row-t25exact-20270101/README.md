# caps-m4row-t25exact-20270101 (K8477)

Theorem T25-EXACT: complete zero set of d_25(0)|(a,v). Fast lane,
2027-01-01 (1830z session, fifth deliverable; the earlier ones
were the T21-EXACT independent-assembly xcheck, commit 3e4a503d,
the T22-EXACT kit + G4 grid fix, commits 59fc260d / 70516780,
the T23-EXACT kit, commit 248b6885, and the T24-EXACT kit,
commit 4d578c41).  Third k with a FIVE-row near-diagonal
exception band - w(25) = 5, exactly as pinned in advance as a
finite observation by the K8476 k=25 census peeks, with the
row shape identical to k=24 (the depth-2 block a=k+1..a=k+3
all with TWO negative points).  The a=k+3 two-negative row
(a=28) is the SECOND EVER - the FIRST was k=24's a=27, PROVED
in T24-EXACT (K8476).  Includes the FOURTH EVER a=k+5 negative
exception row (d_25(30,1) < 0).  COUNTING ERRATUM: the
published T24 docstring's sections (4)/(vii) label k=24's a=27
as "the SECOND EVER a=k+3 two-negative row" - a=27 is in fact
the FIRST EVER (the K8475 kit log correctly says "for the
FIRST time"); the SECOND EVER is k=25's a=28, PROVED here.  No
mathematical content of T24-EXACT is affected - only that
ordinal label.  The k=26 peek pins w(26) = 5 again (the FOURTH
five-row band, same row shape) with the a=k+3 two-negative
shape repeating (3rd ever) and the a=k+5 row negative for the
FOURTH time, exactly as the bandlaws {1,2} wave law
depth2(26) = floor(157/47) = 3 predicts (finite observation,
T26 candidate).

## Theorem T25-EXACT (universal, hand proof)

    Theorem T25-EXACT (universal, hand proof):
    (1) For all integers a >= 26, v >= 0:
        d_25(0)|(a,v) = 0  <=>  0 <= v <= (a-26)//25.
        For a >= 31 the value is strictly positive outside that band.
    (2) a = 26 exception (exception row 1, a=k+1 shape, 21st
        consecutive proven instance):
        d_25(0)|(26,0) = 0;
        d_25(0)|(26,1) = -3912534463232372987102073716736000000;
        d_25(0)|(26,2) = -70316583175140387736521267046121472000000;
        d_25(0)|(26,v) > 0 for v >= 3.
    (3) a = 27 exception (exception row 2, a=k+2 shape, 17th
        consecutive proven instance with TWO negative points):
        d_25(0)|(27,0) = 0;
        d_25(0)|(27,1) = -344510081354730831517946518437888000000;
        d_25(0)|(27,2) = -8957298176675002997321670555045986304000000;
        d_25(0)|(27,v) > 0 for v >= 3.
    (4) a = 28 exception (exception row 3, a=k+3 shape with TWO
        negative points - the SECOND EVER a=k+3 two-negative row:
        the FIRST was k=24's a=27, PROVED in T24-EXACT (K8476);
        this one was pinned in advance as a finite observation by
        the K8476 k=25 census peeks and is PROVED here; the a=k+3
        row shape is negative for the 12th ever k, after k=14..25.
        COUNTING ERRATUM for the published T24 docstring: its
        sections (4)/(vii) label k=24's a=27 as "the SECOND EVER
        a=k+3 two-negative row" - a=27 is in fact the FIRST EVER
        (the K8475 kit log correctly says "for the FIRST time");
        the SECOND EVER is k=25's a=28, proved HERE.  No
        mathematical content of T24-EXACT is affected - only that
        ordinal label):
        d_25(0)|(28,0) = 0;
        d_25(0)|(28,1) = -20857683895225145098395812823564288000000;
        d_25(0)|(28,2) = -293394584359004501317528102864394649600000000;
        d_25(0)|(28,v) > 0 for v >= 3.
    (5) a = 29 exception (exception row 4, a=k+4 shape, the
        EIGHTH EVER a=k+4 negative point):
        d_25(0)|(29,0) = 0;
        d_25(0)|(29,1) = -854179021590691529925660269504102400000000 < 0;
        d_25(0)|(29,v) > 0 for all v >= 2.
    (6) a = 30 exception (exception row 5, a=k+5 shape, the
        FOURTH EVER a=k+5 negative point - the third was PROVED in
        T24-EXACT (K8476), this one was pinned in advance as a
        finite observation by the K8476 k=25 census peeks):
        d_25(0)|(30,0) = 0;
        d_25(0)|(30,1) = -17833854948911654616467575290829209600000000 < 0;
        d_25(0)|(30,v) > 0 for all v >= 2.  The a=k+6 row is CLEAN
        (d_25(31,1) = 494717344110315751669197925092478156800000000 > 0,
        pinned in G5).  At k=25 the near-diagonal exception band is
        exactly the FIVE rows a=k+1..a=k+5 - w(25) = 5, the THIRD
        EVER FIVE-row band, exactly as the K8476 k=25 peeks pinned
        in advance (the row shape is identical to k=24's: the
        depth-2 block a=k+1..a=k+3 all with TWO negative points).

This extends the t=0 column to k = 25: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12),
K8437 (k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455
(k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), K8473 (k=21),
K8474 (k=22), K8475 (k=23), K8476 (k=24), the column is now exactly
resolved for all k <= 25.

THRESHOLD: the out-regime certificate base is a >= 79 = a0(25),
exactly the K8422 THRESH-FLIP value floor(ln 25 / ln(25/24)) + 1
(EIGHTEENTH predictive consumption; published bases 8/10/13/16/19/
22/26/29/33/36/40/43/47/51/55/59/63/67/71/75/79 = a0(5..25)); N = 54
confirmed minimal: N = 53 fails the Taylor certificate,
machine-checked (at base 78 the E78_i Taylor certificate has 2
negative entries, both on row i = 24).  The certificate constant
25*(24/25)^54 is exact at a = 79 (equality pinned there;
exponent 54 = a0-k), and the M25 sign scan shows negatives for
a in [25,78] and none from a = 79 (first-negative drift
1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,4,4,4,
4,5,5,5,6,6,7,7,8,9,10,11,13,15,17,20,25,32,44,69,153; a >= 79
clean by the G25-POS chain, M25 = 0 exactly on v <= band25).  Like
t20/t21/t22/t23/t24, the M25 negative region does NOT close within
the scan window for upper a (a=78: negative from v=200 through
700, machine-checked - the entire probed window) - the bracket B25
dominates M25 below the base, so the explicit small-a closure is
essential.  NINETEENTH consumption of K8419 BRACKET-DECOMP:
B25 = 300 d_23 + 4600 d_22 + 37950 d_21 + 212520 d_20
    + 885500 d_19 + 2884200 d_18 + 7571025 d_17 + 16343800 d_16
    + 29418840 d_15 + 44574000 d_14 + 57203300 d_13 + 62403600 d_12
    + 57946200 d_11 + 45762640 d_10 + 30644625 d_9 + 17305200 d_8
    + 8171900 d_7 + 3187800 d_6 + 1009470 d_5 + 253000 d_4
    + 48300 d_3 + 6600 d_2 + 575 d_1
(first bracket instance containing d_23; the d_j >= 0 re-tie
starts at a = 29 because of K8475's FIVE exception rows for
d_23, a=24 {1,2}, a=25 {1,2}, a=26 {1}, a=27 {1} and a=28 {1} -
the skip structure moved one k up again, d_22 -> d_23).

Component lemma TT-POS-T25 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451/K8452/K8455/K8461/K8471/K8472/K8473/
K8474/K8475/K8476 TT-POSITIVITY to t = 25, same
threshold-substitution method): for all integers a >= 26, v >= 0,
NumL(25)|(a,v) = 0 iff v <= (a-26)//25 and NumL(25) > 0 beyond.
Proof: s := 25v-(a-25); P_25(a,s) := 25^24 Q_25(a,(a-25+s)/25) has
degree 24 in s with integer coefficients C25_i(a) (deg_a <= 25);
every C25_i has an all-nonnegative Taylor certificate at a = 27
(positive constant term; per-coefficient minimal bases range over
{6,12,19,21,23,24,25,26,27}, the uniform base 27 = k+2 dominates),
so P_25 > 0 for all integers a >= 27, s >= 0; the single exception
(a,t) = (26,25) is closed by an all-positive Taylor certificate of
P_25(26, 24+w) at s_min = 24 (v = 1 gives s = 24).  W_25 > 0
beyond the threshold.

T-FACTOR t=25 (K8423 tie-in): for t=25 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(25) = W_25 Q_25 holds for all a >= 25 (machine-complete in
G1, including the t=a borderline a=25, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..24} (finite
observation, 23/23 rows, also outside the K8423 scope).  Q25
lead 3*25^25*(a-5) is the K8417 Q-LEAD t=25 instance.

## Proof (hand, universal; d_25 = NumL(25) - 25NumL(24)
          + 300NumL(23) - 2300NumL(22) + 12650NumL(21)
          - 53130NumL(20) + 177100NumL(19) - 480700NumL(18)
          + 1081575NumL(17) - 2042975NumL(16) + 3268760NumL(15)
          - 4457400NumL(14) + 5200300NumL(13) - 5200300NumL(12)
          + 4457400NumL(11) - 3268760NumL(10) + 2042975NumL(9)
          - 1081575NumL(8) + 480700NumL(7) - 177100NumL(6)
          + 53130NumL(5) - 12650NumL(4) + 2300NumL(3)
          - 300NumL(2) + 25NumL(1), NumL(0) = 0;
          band25 = (a-26)//25, band24 = (a-25)//24,
          band23 = (a-24)//23)

(i) v <= band25 (a >= 26): DK-ZEROS k=25 (K8406) - all six
    summands of NumL(25) vanish; NumL(t) = 0 for t <= 24 by
    BOARD-ZEROS (band25 <= band_t for t <= 24).  ->  d_25 = 0.

(ii) band25 < v <= band24: NumL(1..24) = 0 (BOARD-ZEROS), so
     d_25 = NumL(25) > 0 by TT-POS-T25 (above).  (Nonemptiness
     is not used: (ii)/(iii) always partition {v > band25}; the
     regime is first nonempty at a = 49.)

(iii) v >= band24+1, a >= 79: K8419 BRACKET-DECOMP gives
     d_25 = M25 + B25 with M25 := NumL(25) - 25NumL(24) and
     B25 = 300 d_23 + 4600 d_22 + 37950 d_21 + 212520 d_20
        + 885500 d_19 + 2884200 d_18 + 7571025 d_17
        + 16343800 d_16 + 29418840 d_15 + 44574000 d_14
        + 57203300 d_13 + 62403600 d_12 + 57946200 d_11
        + 45762640 d_10 + 30644625 d_9 + 17305200 d_8
        + 8171900 d_7 + 3187800 d_6 + 1009470 d_5 + 253000 d_4
        + 48300 d_3 + 6600 d_2 + 575 d_1 >= 0
     by T23/T22/T21/T20/T19/T18/T17/T16/T15/T14/T13/T12/T11/T10/T9/
     T8/T7/T6/T5/T4/T3/T2/T1-EXACT (K8475/K8474/K8473/K8472/
     K8471/K8461/K8455/K8452/K8451/K8450/K8437/K8433/K8431/K8428/
     K8426/K8424/K8420/K8418/K8414/K8413/K8411/K8409/K8404;
     B25 = 0 for v <= band23, B25 >= 300 d_23 > 0 for
     v >= band23+1; the d_23 re-tie needs a >= 29 per K8475's
     a=24..28 exception rows, and the theorem's use needs only
     a >= 79).
     PAIR-24-25 (24(25v-m) - 25(24v-m) = m >= 0) gives the
     product inequality
     W_25 * 24^(a-25) * (24v-a+25) >= 25^(a-25) * W_24,
     hence M25 >= W_24 G25_a(v) / (24^(a-25)(24v-a+25)),
     G25_a(v) := 25^(a-25) Q_25(v)
              - 25*24^(a-25)(24v-a+25) Q_24(v),
     using Q_25 > 0, Q_24 > 0, W_24 > 0, 24v-a+25 = s+1 >= 1
     (s := 24v-a+24 >= 0 iff v >= band24+1).  Lemma G25-POS
     (new, universal for a >= 79): with u = a-24+s = 24v,
     24^24 G25 = 25^(a-25) R25(a,s) - 25*24^(a-25) R24p(a,s),
     R25 = 24^24 Q_25(a,u/24), R24p = 24^24 (s+1) Q_24(a,u/24),
     both degree 24 in s with integer coefficients P_i/S_i
     (deg_a <= 25 / <= 24).  For a >= 79, 25(24/25)^(a-25) <=
     25*24^54/25^54 (equality exactly at a=79) and S_i(a) > 0
     give c_i = 25^(a-25)P_i - 25*24^(a-25)S_i >=
     25^(a-79) E79_i, E79_i = 25^54 P_i - 25*24^54 S_i;
     S_i and E79_i have all-positive Taylor certificates at
     a = 79.

(iv) a in {31..78} (below the a0(25)=79 base): per-a complete
     polynomial identities (all-positive shift at v=1 for
     a in {31..50}; a in {51..75} have band25 = 1, zero set
     {0,1}, and need shift 2; a = 76, 77 and 78 have band25 = 2,
     zero set {0,1,2}, and need shift 3 - the FIRST EVER THREE
     band-2 slices below the base (k=23 had one, a=70; k=24
     had two, a=73,74) - the structural K8431 a=25 / K8437
     a=27..32 / K8450 a=29..35 / K8451 a=31..39 / K8452
     a=33..42 / K8455 a=35..46 / K8461 a=37..50 / K8471
     a=39..54 / K8472 a=41..58 / K8473 a=43..62 / K8474
     a=45..66 / K8475 a=47..70 / K8476 a=49..74 precedent
     repeating on TWENTY-EIGHT slices (non-exception slices
     with nontrivial band below the base; the count grew
     1 (K8428, a=21) -> 3 -> 4 -> 6 -> 7 -> 9 -> 10 -> 12 -> 14
     -> 16 -> 18 -> 20 (K8473) -> 22 (K8474) -> 24 (K8475) ->
     26 (K8476) -> 28 (here, a=51..78)).  FIFTY-THREE small-a
     slices in total.  STRENGTHENING inherited from the
     T21..T24 kits: the per-slice identity check runs
     on v = 0..a+1 (a+2 points), COMPLETE for the degree-a
     polynomial d_25(a,v).

(v) a = 30 (exception row 5, FOURTH EVER a=k+5):
    p(w+2) all positive -> d_25(30,v) > 0 for v >= 2;
    d_25(30,1) = -17833854948911654616467575290829209600000000.

(vi) a = 29 (exception row 4, eighth a=k+4 instance): p(w+2)
    all positive -> d_25(29,v) > 0 for v >= 2;  d_25(29,1) =
    -854179021590691529925660269504102400000000.

(vii) a = 28 (exception row 3, SECOND EVER a=k+3 TWO-negative
     row, second PROVED): p(w+3) all positive ->
     d_25(28,v) > 0 for v >= 3;  d_25(28,1) =
     -20857683895225145098395812823564288000000, d_25(28,2) =
     -293394584359004501317528102864394649600000000.

(viii) a = 27 (exception row 2, 17th a=k+2 TWO-negative row):
     p(w+3) all positive -> d_25(27,v) > 0 for v >= 3;
     d_25(27,1) = -344510081354730831517946518437888000000,
     d_25(27,2) = -8957298176675002997321670555045986304000000.

(ix) a = 26 (exception row 1): p(w+3) all positive ->
     d_25(26,v) > 0 for v >= 3;  d_25(26,1) =
     -3912534463232372987102073716736000000, d_25(26,2) =
     -70316583175140387736521267046121472000000.

Census (finite observation, corroborating): d_25 zero set
matches band25 exactly on a in [26,84) x v in [0,150] except the
five exception rows (derivation); the kit G5/G5X re-checks
a in [26,41) x v in [0,51] and a in [26,84) x v in [0,150].

## BANDWIDTH consumption and the k=26 peek (finite observation)

The K8476 k=25 peeks (finite observation) pinned w(25) = 5 and
the identical-to-k=24 row shape in advance, and this kit PROVES
both: the exception band is exactly {a=26, 27, 28, 29, 30}, and
a=31 (k+6) is clean - the THIRD EVER FIVE-row band.  The k=26
peek (G5 pins, finite observation - T26 candidate) pins w(26) = 5
again (the FOURTH five-row band), the depth-2 block a=k+1..a=k+3
all with TWO negative points (a=k+3 two-negative for the THIRD
time), the a=k+4 row single negative, and the a=k+5 row negative
for the FOURTH time:

    d_26(27,1) =  -239910964577892906962636410454016000000 < 0 (a=k+1)
    d_26(27,2) =  -6573566245609696260601501707430526976000000 < 0
    d_26(28,1) =  -23081081976156951239919802490290176000000 < 0 (a=k+2)
    d_26(28,2) =  -947681222238070067731895005821677862912000000 < 0
    d_26(29,1) =  -1542124431966259317021107249007820800000000 < 0 (a=k+3)
    d_26(29,2) = -49163018573414829386310892295107195699200000000 < 0
                                                          (TWO neg,
                                                           3rd ever
                                                     at a=k+3)
    d_26(30,1) =  -71569851354300125107751089299731251200000000 < 0
                                                          (a=k+4)
    d_26(30,2) =  12797451168337169424877732815540447608832000000000 > 0
    d_26(31,1) =  -1934724183349774518367791759395861299200000000 < 0
                                                          (a=k+5 NEG,
                                             fourth ever a=k+5)
    d_26(31,2) =  4378086897610778723808113562287806609568563200000000 > 0
    d_26(32,1) =    16857782255532273548381247895491103948800000000 > 0
                                                          (a=k+6 clean)
    d_26(32,2) =  810902977273792892878208410438858464809503948800000000 > 0
    d_26(33,1) =  5524907700502500594782732566606555958476800000000 > 0

T26-EXACT will need FIVE exception rows a=27 {1,2}, a=28 {1,2},
a=29 {1,2}, a=30 {1}, a=31 {1} - the same row shape as k=24 and
k=25.  Both facts match the bandlaws laws (K8437/K8456/bandlaws
kit, census continuous k <= 723): the bandwidth law w(k) = floor(3(k
-1)/13) + [k in {9,18}] gives w(26) = floor(75/13) = 5, and the
{1,2} wave law depth2(k) = floor((7k-25)/47) (valid k in [11,110],
phase transition at k=111) gives depth2(26) = floor(157/47) = 3 -
the depth-2 row count stays at THREE, exactly as observed.
Finite observation, NOT a universal claim.

## Verification

`scripts/verify_t25exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~79 s, 177,225 checks, md5-identical re-run, output md5
1af4992899e797153947bad94decd0b3):

- G1-REG: engine regression; T-FACTOR t in {2..25} per-a complete
  (t=25 new, a >= 25); Q25 closed form vs K8417 Q_poly(a,25)
  bivariate complete grid (deg_a 25, deg_v 24 -> 26x25); Q24
  re-tie (K8476 table vs Q_poly(a,24)); K8423 Qstar(t=25) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T25 - s-substitution complete grid
  (26x25), Taylor certificates at a=27, exception (26,25) at
  s_min=24, full engine sign census a in [26,62) x v in [0,100),
  W25 > 0.
- G4-OUT: regime (iii) - PAIR-24-25, product inequality,
  s-decomposition (complete bivariate grids 26x25, recomputed
  from the new degrees per the K8474 G4-fix lesson), P/S/E79
  identities, Taylor certificates at 79, exponential bound
  (equality pinned at a=79), main chain, B25 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 29: d_23
  has the K8475 a=24..28 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [26,41) x v in [0,51] +
  sparse; a=26..30 exception values; a=31 v=1 clean pin; k=26
  census peek pins (T26 candidate, w(26)=5 FOURTH five-row
  band, a=k+3 TWO-negative 3rd ever, depth2(26)=3 bandlaws law
  match, a=k+5 NEG fourth ever).
- G5X-EXT: a in [26,83) x v in [0,150].
- G6-SMALL: a=26..78 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=51..75 zero set {0,1} structural pins, a=76,77,78 zero set
  {0,1,2} - the FIRST EVER THREE band-2 slices below the
  base).
- G7-DKX: DK-ZEROS cross-tie k in {1..25} + EXACT converse
  cross-tie k in {2..25} (k=25 skips a in {26,27,28,29,30};
  k=24 skips a in {25,26,27,28,29}; k=23 skips a in
  {24,25,26,27,28}; k=22 skips a in {23,24,25,26}; k=21 skips
  a in {22,23,24,25}; k=20 skips a in {21,22,23,24}; k=19
  skips a in {20,21,22,23}; k=18 skips a in {19,20,21,22};
  k=17 skips a in {18,19,20}; k=16 skips a in {17,18,19}; k=15
  skips a in {16,17,18}; k=14 skips a in {15,16,17}, the
  K8450/K8451/K8452/K8455/K8461/K8471/K8472/K8473/K8474/
  K8475/K8476 exception rows inside the range).

Tamper 10/10 fail-closed: band, q25lead, p0lead, tay-e, tay-s,
engine-t25, d2526, e79id, b25coeff (4600 -> 4601), c25tt.

Kit lineage: the engine block and Q23/Q24 sections are reused
verbatim from the published K8476 verifier (verify_t24exact.py,
commit 4d578c41); every T25 object (Q25C, C25, C25_TAY27,
EXC2525, P, S, E79, S_TAY79, E_TAY79, D25_a x 53, B25_COEFF) was
regenerated from first principles by an independent generator
(builder_t25) that first re-derived ALL published T24 tables
exactly (VALIDATE_T24_ALL_MATCH) before being trusted.  All
gate grids were recomputed from the new degrees (deg_a <= 25 ->
26 a-points) instead of copying the T24 numeric ranges, per the
K8474 G4-fix lesson.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
