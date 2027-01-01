# caps-m4row-t26exact-20270101 (K8478)

Theorem T26-EXACT: complete zero set of d_26(0)|(a,v). Fast lane,
2027-01-01 (1830z session, sixth deliverable; the earlier ones
were the T21-EXACT independent-assembly xcheck, commit 3e4a503d,
the T22-EXACT kit + G4 grid fix, commits 59fc260d / 70516780,
the T23-EXACT kit, commit 248b6885, the T24-EXACT kit, commit
4d578c41, and the T25-EXACT kit, commit 57c249bd).  FOURTH k
with a FIVE-row near-diagonal exception band - w(26) = 5,
exactly as pinned in advance as a finite observation by the
K8477 k=26 census peeks, with the row shape identical to k=24
and k=25 (the depth-2 block a=k+1..a=k+3 all with TWO negative
points).  The a=k+3 two-negative row (a=29) is the THIRD EVER.
Includes the FIFTH EVER a=k+5 negative exception row
(d_26(31,1) < 0).  THRESHOLD CORRECTION over the session
hand-off: the pre-build estimate a0(26) = 83 was WRONG - the
machine confirmation in the builder gives a0(26) = 84 = floor(
ln 26 / ln(26/25)) + 1 (exact rational check), N = 58.  The
k=27 peek pins the FIRST EVER SIX-row band - w(27) = 6 with
the a=k+6 row NEGATIVE for the FIRST TIME EVER (a=k+6 was
clean for every k <= 26), exactly as the bandlaws bandwidth
law w(27) = floor(78/13) = 6 predicts; the k=28 peek (computed
in this kit for the first time with exact values) pins the
SECOND EVER SIX-row band, w(28) = floor(81/13) = 6 (finite
observation, T27 candidate - the first kit needing a six-row
exception band).

## Theorem T26-EXACT (universal, hand proof)
Theorem T26-EXACT (universal, hand proof):
    (1) For all integers a >= 27, v >= 0:
        d_26(0)|(a,v) = 0  <=>  0 <= v <= (a-27)//26.
        For a >= 32 the value is strictly positive outside that band.
    (2) a = 27 exception (exception row 1, a=k+1 shape, 22nd
        consecutive proven instance):
        d_26(0)|(27,0) = 0;
        d_26(0)|(27,1) = -239910964577892906962636410454016000000;
        d_26(0)|(27,2) = -6573566245609696260601501707430526976000000;
        d_26(0)|(27,v) > 0 for v >= 3.
    (3) a = 28 exception (exception row 2, a=k+2 shape, 18th
        consecutive proven instance with TWO negative points):
        d_26(0)|(28,0) = 0;
        d_26(0)|(28,1) = -23081081976156951239919802490290176000000;
        d_26(0)|(28,2) = -947681222238070067731895005821677862912000000;
        d_26(0)|(28,v) > 0 for v >= 3.
    (4) a = 29 exception (exception row 3, a=k+3 shape with TWO
        negative points - the THIRD EVER a=k+3 two-negative row:
        the FIRST was k=24's a=27 (T24-EXACT, K8476), the SECOND
        was k=25's a=28 (T25-EXACT, K8477); this one was pinned in
        advance as a finite observation by the K8477 k=26 census
        peeks and is PROVED here):
        d_26(0)|(29,0) = 0;
        d_26(0)|(29,1) = -1542124431966259317021107249007820800000000;
        d_26(0)|(29,2) = -49163018573414829386310892295107195699200000000;
        d_26(0)|(29,v) > 0 for v >= 3.
    (5) a = 30 exception (exception row 4, a=k+4 shape, the
        NINTH EVER a=k+4 negative point):
        d_26(0)|(30,0) = 0;
        d_26(0)|(30,1) = -71569851354300125107751089299731251200000000 < 0;
        d_26(0)|(30,v) > 0 for all v >= 2.
    (6) a = 31 exception (exception row 5, a=k+5 shape, the
        FIFTH EVER a=k+5 negative point - the fourth was PROVED in
        T25-EXACT (K8477), this one was pinned in advance as a
        finite observation by the K8477 k=26 census peeks):
        d_26(0)|(31,0) = 0;
        d_26(0)|(31,1) = -1934724183349774518367791759395861299200000000 < 0;
        d_26(0)|(31,v) > 0 for all v >= 2.  The a=k+6 row is CLEAN
        (d_26(32,1) = 16857782255532273548381247895491103948800000000 > 0,
        pinned in G5).  At k=26 the near-diagonal exception band is
        exactly the FIVE rows a=k+1..a=k+5 - w(26) = 5, the FOURTH
        EVER FIVE-row band, exactly as the K8477 k=26 peeks pinned
        in advance (the row shape is identical to k=24's and
        k=25's: the depth-2 block a=k+1..a=k+3 all with TWO
        negative points).

This extends the t=0 column to k = 26: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12),
K8437 (k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455
(k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), K8473 (k=21),
K8474 (k=22), K8475 (k=23), K8476 (k=24), K8477 (k=25), the
column is now exactly resolved for all k <= 26.

THRESHOLD: the out-regime certificate base is a >= 84 = a0(26),
exactly the K8422 THRESH-FLIP value floor(ln 26 / ln(26/25)) + 1
(NINETEENTH predictive consumption; published bases 8/10/13/16/19/
22/26/29/33/36/40/43/47/51/55/59/63/67/71/75/79/84 = a0(5..26);
NOTE: the pre-build hand-off estimate was 83, the machine
confirmation in the builder corrected it to 84 - the exact
rational check (26/25)^(A-1) <= 26 < (26/25)^A first holds at
A = 84); N = 58 confirmed minimal: N = 57 fails the Taylor
certificate, machine-checked (at base 83 the E83_i Taylor
certificate has 2 negative entries, both on row i = 25).  The
certificate constant 26*(25/26)^58 is exact at a = 84 (equality
pinned there; exponent 58 = a0-k), and the M26 sign scan shows
negatives for a in [26,83] and none from a = 84 (first-negative
drift 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,3,3,3,
3,3,3,4,4,4,4,5,5,5,6,6,7,7,8,9,10,11,12,13,15,18,21,25,32,43,
66,129,1986; a >= 84 clean by the G26-POS chain, M26 = 0 exactly
on v <= band26).  UNLIKE t20..t25, the M26 negative region at the
top slice below the base opens LATE: at a = 83 the first negative
sits at v = 1986 and the v in [200,700] probe window is entirely
clean (k=25's a=78 was negative from v=200 through 700) - the
bracket B26 dominates M26 below the base, so the explicit small-a
closure remains essential.  TWENTIETH consumption of K8419
BRACKET-DECOMP:
B26 = 325 d_24 + 5200 d_23 + 44850 d_22 + 263120 d_21
    + 1151150 d_20 + 3946800 d_19 + 10935925 d_18 + 24996400 d_17
    + 47805615 d_16 + 77261600 d_15 + 106234700 d_14 + 124807200 d_13
    + 125550100 d_12 + 108166240 d_11 + 79676025 d_10 + 49992800 d_9
    + 26558675 d_8 + 11840400 d_7 + 4374370 d_6 + 1315600 d_5
    + 313950 d_4 + 57200 d_3 + 7475 d_2 + 624 d_1
(first bracket instance containing d_24; the d_j >= 0 re-tie
starts at a = 30 because of K8476's FIVE exception rows for
d_24, a=25 {1,2}, a=26 {1,2}, a=27 {1}, a=28 {1} and a=29 {1} -
the skip structure moved one k up again, d_23 -> d_24).

Component lemma TT-POS-T26 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451/K8452/K8455/K8461/K8471/K8472/K8473/
K8474/K8475/K8476/K8477 TT-POSITIVITY to t = 26, same
threshold-substitution method): for all integers a >= 27, v >= 0,
NumL(26)|(a,v) = 0 iff v <= (a-27)//26 and NumL(26) > 0 beyond.
Proof: s := 26v-(a-26); P_26(a,s) := 26^25 Q_26(a,(a-26+s)/26) has
degree 25 in s with integer coefficients C26_i(a) (deg_a <= 26);
every C26_i has an all-nonnegative Taylor certificate at a = 28
(positive constant term; per-coefficient minimal bases range over
{6,13,19,22,23,24,25,26,27,28}, the uniform base 28 = k+2
dominates), so P_26 > 0 for all integers a >= 28, s >= 0; the
single exception (a,t) = (27,26) is closed by an all-positive
Taylor certificate of P_26(27, 25+w) at s_min = 25 (v = 1 gives
s = 25).  W_26 > 0 beyond the threshold.

T-FACTOR t=26 (K8423 tie-in): for t=26 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(26) = W_26 Q_26 holds for all a >= 26 (machine-complete in
G1, including the t=a borderline a=26, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..25} (finite
observation, 24/24 rows, also outside the K8423 scope).  Q26
lead 3*26^26*(a-5) is the K8417 Q-LEAD t=26 instance.

## Proof (hand, universal; d_26 = NumL(26) - 26NumL(25)
          + 325NumL(24) - 2600NumL(23) + 14950NumL(22)
          - 65780NumL(21) + 230230NumL(20) - 657800NumL(19)
          + 1562275NumL(18) - 3124550NumL(17) + 5311735NumL(16)
          - 7726160NumL(15) + 9657700NumL(14) - 10400600NumL(13)
          + 9657700NumL(12) - 7726160NumL(11) + 5311735NumL(10)
          - 3124550NumL(9) + 1562275NumL(8) - 657800NumL(7)
          + 230230NumL(6) - 65780NumL(5) + 14950NumL(4)
          - 2600NumL(3) + 325NumL(2) - 26NumL(1), NumL(0) = 0;
          band26 = (a-27)//26, band25 = (a-26)//25,
          band24 = (a-25)//24)

(i) v <= band26 (a >= 27): DK-ZEROS k=26 (K8406) - all six
    summands of NumL(26) vanish; NumL(t) = 0 for t <= 25 by
    BOARD-ZEROS (band26 <= band_t for t <= 25).  ->  d_26 = 0.

(ii) band26 < v <= band25: NumL(1..25) = 0 (BOARD-ZEROS), so
     d_26 = NumL(26) > 0 by TT-POS-T26 (above).  (Nonemptiness
     is not used: (ii)/(iii) always partition {v > band26}; the
     regime is first nonempty at a = 51.)

(iii) v >= band25+1, a >= 84: K8419 BRACKET-DECOMP gives
     d_26 = M26 + B26 with M26 := NumL(26) - 26NumL(25) and
     B26 = 325 d_24 + 5200 d_23 + 44850 d_22 + 263120 d_21
        + 1151150 d_20 + 3946800 d_19 + 10935925 d_18
        + 24996400 d_17 + 47805615 d_16 + 77261600 d_15
        + 106234700 d_14 + 124807200 d_13 + 125550100 d_12
        + 108166240 d_11 + 79676025 d_10 + 49992800 d_9
        + 26558675 d_8 + 11840400 d_7 + 4374370 d_6 + 1315600 d_5
        + 313950 d_4 + 57200 d_3 + 7475 d_2 + 624 d_1 >= 0
     by T24/T23/T22/T21/T20/T19/T18/T17/T16/T15/T14/T13/T12/T11/
     T10/T9/T8/T7/T6/T5/T4/T3/T2/T1-EXACT (K8476/K8475/K8474/
     K8473/K8472/K8471/K8461/K8455/K8452/K8451/K8450/K8437/
     K8433/K8431/K8428/K8426/K8424/K8420/K8418/K8414/K8413/
     K8411/K8409/K8404; B26 = 0 for v <= band24, B26 >=
     325 d_24 > 0 for v >= band24+1; the d_24 re-tie needs
     a >= 30 per K8476's a=25..29 exception rows, and the
     theorem's use needs only a >= 84).
     PAIR-25-26 (25(26v-m) - 26(25v-m) = m >= 0) gives the
     product inequality
     W_26 * 25^(a-26) * (25v-a+26) >= 26^(a-26) * W_25,
     hence M26 >= W_25 G26_a(v) / (25^(a-26)(25v-a+26)),
     G26_a(v) := 26^(a-26) Q_26(v)
              - 26*25^(a-26)(25v-a+26) Q_25(v),
     using Q_26 > 0, Q_25 > 0, W_25 > 0, 25v-a+26 = s+1 >= 1
     (s := 25v-a+25 >= 0 iff v >= band25+1).  Lemma G26-POS
     (new, universal for a >= 84): with u = a-25+s = 25v,
     25^25 G26 = 26^(a-26) R26(a,s) - 26*25^(a-26) R25p(a,s),
     R26 = 25^25 Q_26(a,u/25), R25p = 25^25 (s+1) Q_25(a,u/25),
     both degree 25 in s with integer coefficients P_i/S_i
     (deg_a <= 26 / <= 25).  For a >= 84, 26(25/26)^(a-26) <=
     26*25^58/26^58 (equality exactly at a=84) and S_i(a) > 0
     give c_i = 26^(a-26)P_i - 26*25^(a-26)S_i >=
     26^(a-84) E84_i, E84_i = 26^58 P_i - 26*25^58 S_i;
     S_i and E84_i have all-positive Taylor certificates at
     a = 84.

(iv) a in {32..83} (below the a0(26)=84 base): per-a complete
     polynomial identities (all-positive shift at v=1 for
     a in {32..52}; a in {53..78} have band26 = 1, zero set
     {0,1}, and need shift 2; a = 79..83 have band26 = 2, zero
     set {0,1,2}, and need shift 3 - the FIRST EVER FIVE band-2
     slices below the base (k=23 had one, a=70; k=24 had two,
     a=73,74; k=25 had three, a=76,77,78) - the structural
     K8431 a=25 / K8437 a=27..32 / K8450 a=29..35 / K8451
     a=31..39 / K8452 a=33..42 / K8455 a=35..46 / K8461
     a=37..50 / K8471 a=39..54 / K8472 a=41..58 / K8473
     a=43..62 / K8474 a=45..66 / K8475 a=47..70 / K8476
     a=49..74 / K8477 a=51..78 precedent repeating on
     THIRTY-ONE slices (non-exception slices with nontrivial
     band below the base; the count grew 1 (K8428, a=21) -> 3
     -> 4 -> 6 -> 7 -> 9 -> 10 -> 12 -> 14 -> 16 -> 18 -> 20
     (K8473) -> 22 (K8474) -> 24 (K8475) -> 26 (K8476) -> 28
     (K8477) -> 31 (here, a=53..83)).  FIFTY-SEVEN small-a
     slices in total.  STRENGTHENING inherited from the
     T21..T25 kits: the per-slice identity check runs
     on v = 0..a+1 (a+2 points), COMPLETE for the degree-a
     polynomial d_26(a,v).

(v) a = 31 (exception row 5, FIFTH EVER a=k+5):
    p(w+2) all positive -> d_26(31,v) > 0 for v >= 2;
    d_26(31,1) = -1934724183349774518367791759395861299200000000.

(vi) a = 30 (exception row 4, ninth a=k+4 instance): p(w+2)
    all positive -> d_26(30,v) > 0 for v >= 2;  d_26(30,1) =
    -71569851354300125107751089299731251200000000.

(vii) a = 29 (exception row 3, THIRD EVER a=k+3 TWO-negative
     row, third PROVED): p(w+3) all positive ->
     d_26(29,v) > 0 for v >= 3;  d_26(29,1) =
     -1542124431966259317021107249007820800000000, d_26(29,2) =
     -49163018573414829386310892295107195699200000000.

(viii) a = 28 (exception row 2, 18th a=k+2 TWO-negative row):
     p(w+3) all positive -> d_26(28,v) > 0 for v >= 3;
     d_26(28,1) = -23081081976156951239919802490290176000000,
     d_26(28,2) = -947681222238070067731895005821677862912000000.

(ix) a = 27 (exception row 1): p(w+3) all positive ->
     d_26(27,v) > 0 for v >= 3;  d_26(27,1) =
     -239910964577892906962636410454016000000, d_26(27,2) =
     -6573566245609696260601501707430526976000000.

Census (finite observation, corroborating): d_26 zero set
matches band26 exactly on a in [27,87) x v in [0,150] except the
five exception rows (derivation); the kit G5/G5X re-checks
a in [27,43) x v in [0,51] and a in [27,87) x v in [0,150].

## BANDWIDTH consumption and the k=27/k=28 peeks (finite observation)

The K8477 k=26 peeks (finite observation) pinned w(26) = 5 and
the identical-to-k=24/k=25 row shape in advance, and this kit
PROVES both: the exception band is exactly {a=27, 28, 29, 30,
31}, and a=32 (k+6) is clean - the FOURTH EVER FIVE-row band.
The k=27 peek (G5 pins, finite observation - T27 candidate;
discovered in the 2027-01-01 1830z fast-lane session right
after the T25 publication, pinned here) is the FIRST EVER
SIX-row band: w(27) = 6, with the depth-2 block a=k+1..a=k+3
all with TWO negative points, the a=k+4 and a=k+5 rows single
negative, and - FOR THE FIRST TIME EVER - the a=k+6 row
NEGATIVE (a=k+6 was clean for every k <= 26):

    d_27(28,1) =  -15177280041444467201891870999052288000000 < 0 (a=k+1)
    d_27(28,2) =  -632974875038324024042993960251067203584000000 < 0
    d_27(29,1) =  -1588920314664151737754905066917068800000000 < 0 (a=k+2)
    d_27(29,2) = -102216068306153480278063219787096128487424000000 < 0
    d_27(30,1) =  -116489303076889780157897774382396211200000000 < 0 (a=k+3)
    d_27(30,2) =  -7167192283267284751427607343228271298871296000000 < 0
    d_27(31,1) =  -6055231804199603953932443539826383257600000000 < 0
                                                          (a=k+4)
    d_27(31,2) =  1099866983112839343423891460565034209491550208000000 > 0
    d_27(32,1) =  -199196576009021041042578242972688580608000000000 < 0
                                                          (a=k+5)
    d_27(32,2) =  479919377026890565872536560303064768158944460800000000 > 0
    d_27(33,1) =  -776798316398030860995546795275597119488000000000 < 0
                                            (a=k+6 NEG, FIRST TIME EVER)
    d_27(33,2) =  98963207479950846897102985598284000931676055142400000000 > 0
    d_27(34,1) =  419487762996862536824119021248085116321792000000000 > 0
                                                          (a=k+7 clean)
    d_27(34,2) = 15161634170423117724575851155270642729216481689600000000000 > 0
    d_27(35,1) =  35058678353520965152975826737768663930109952000000000 > 0
                                                          (a=k+8 clean)

And the k=28 peek (G5 pins, finite observation - computed in
this kit for the first time with exact values) is the SECOND
EVER SIX-row band: w(28) = 6, same shape, the a=k+6 row negative
for the SECOND time:

    d_28(29,1) =   -989715255943223900667146872635260928000000 < 0 (a=k+1)
    d_28(29,2) =  -62738712745994630493734100411591400882176000000 < 0
    d_28(30,1) =  -112337494905528904031121776302387888128000000 < 0 (a=k+2)
    d_28(30,2) = -11253115461010153832064732390612583235715072000000 < 0
    d_28(31,1) =  -8992230869242037574480280688182268264448000000 < 0 (a=k+3)
    d_28(31,2) =  -988468260957146014580226478845499979253940224000000 < 0
    d_28(32,1) =  -518704255705474598865107769325433703628800000000 < 0
                                                          (a=k+4)
    d_28(32,2) =   87743700280894758802714773920824576364186173440000000 > 0
    d_28(33,1) =  -20024506226224839047311374050416452540825600000000 < 0
                                                          (a=k+5)
    d_28(33,2) =   53263732471818473882788876018538224223563095736320000000 > 0
    d_28(34,1) =  -270806510691496645817292680067174165066547200000000 < 0
                                            (a=k+6 NEG, second time)
    d_28(34,2) = 12277307954758377263085766035815182666323553041776640000000 > 0
    d_28(35,1) =    30362752595259416780934301127946007396063641600000000 > 0
                                                          (a=k+7 clean)
    d_28(35,2) =  2048956623955313949314317219088542911903144265069363200000000 > 0
    d_28(36,1) =    3207082599397741734755869160004754511666715033600000000 > 0
                                                          (a=k+8 clean)

T27-EXACT will need SIX exception rows a=28 {1,2}, a=29 {1,2},
a=30 {1,2}, a=31 {1}, a=32 {1}, a=33 {1} - the FIRST kit needing
a six-row exception band (the a=k+6 exception row's p(w+2)
all-positive certificate is the new component).  All three
facts match the bandlaws laws (K8437/K8456/bandlaws kit, census
continuous k <= 723): the bandwidth law w(k) = floor(3(k-1)/13)
+ [k in {9,18}] gives w(27) = floor(78/13) = 6 and w(28) =
floor(81/13) = 6, and the {1,2} wave law depth2(k) = floor((7k
-25)/47) (valid k in [11,110], phase transition at k=111) gives
depth2(27) = floor(164/47) = 3 and depth2(28) = floor(171/47)
= 3 - the depth-2 row count stays at THREE, exactly as
observed.  Finite observation, NOT a universal claim.

## Verification

`scripts/verify_t26exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~94 s, 199,988 checks, md5-identical re-run, output md5
2a7f9215fa85a01c806694aa5a372c4b):

- G1-REG: engine regression; T-FACTOR t in {2..26} per-a complete
  (t=26 new, a >= 26); Q26 closed form vs K8417 Q_poly(a,26)
  bivariate complete grid (deg_a 26, deg_v 25 -> 27x26); Q25
  re-tie (K8477 table vs Q_poly(a,25)); K8423 Qstar(t=26) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T26 - s-substitution complete grid
  (27x26), Taylor certificates at a=28, exception (27,26) at
  s_min=25, full engine sign census a in [27,63) x v in [0,100),
  W26 > 0.
- G4-OUT: regime (iii) - PAIR-25-26, product inequality,
  s-decomposition (complete bivariate grids 27x26, recomputed
  from the new degrees per the K8474 G4-fix lesson), P/S/E84
  identities, Taylor certificates at 84, exponential bound
  (equality pinned at a=84), main chain, B26 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 30: d_24
  has the K8476 a=25..29 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [27,43) x v in [0,51] +
  sparse; a=27..31 exception values; a=32 v=1 clean pin; k=27
  census peek pins (T27 candidate, w(27)=6 FIRST EVER six-row
  band, a=k+6 NEG first time ever, depth2(27)=3 bandlaws law
  match) + k=28 census peek pins (w(28)=6 SECOND EVER six-row
  band, a=k+6 NEG second time, depth2(28)=3 law match).
- G5X-EXT: a in [27,87) x v in [0,150].
- G6-SMALL: a=27..83 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=53..78 zero set {0,1} structural pins, a=79..83 zero set
  {0,1,2} - the FIRST EVER FIVE band-2 slices below the
  base).
- G7-DKX: DK-ZEROS cross-tie k in {1..26} + EXACT converse
  cross-tie k in {2..26} (k=26 skips a in {27,28,29,30,31};
  k=25 skips a in {26,27,28,29,30}; k=24 skips a in
  {25,26,27,28,29}; k=23 skips a in {24,25,26,27,28}; k=22
  skips a in {23,24,25,26}; k=21 skips a in {22,23,24,25};
  k=20 skips a in {21,22,23,24}; k=19 skips a in
  {20,21,22,23}; k=18 skips a in {19,20,21,22}; k=17 skips
  a in {18,19,20}; k=16 skips a in {17,18,19}; k=15 skips
  a in {16,17,18}; k=14 skips a in {15,16,17}, the
  K8450/K8451/K8452/K8455/K8461/K8471/K8472/K8473/K8474/
  K8475/K8476/K8477 exception rows inside the range).

Tamper 10/10 fail-closed: band, q26lead, p0lead, tay-e, tay-s,
engine-t26, d2627, e84id, b26coeff (5200 -> 5201), c26tt.

## Post-publication fix (2027-01-01, 2130z lane)

The G4(4) s-decomposition grid was one a-point short of the
completeness its comment claimed (a in [84,110) = 26 points
for deg_a <= 26; now [84,111) = 27x26 complete as claimed;
support [110,113) unchanged).  Post-publication self-review
catch during the T27-EXACT build (the T27 kit's corresponding
grid was recomputed from the new degrees and exposed the
off-by-one), same kind as the K8474 G4 fix (commit 70516780),
no mathematical content affected (the a=110 identity was
already covered by the [110,113) support checks at 5 s-points
each, and the identity is algebraic).  Kit re-run ALL PASS
199,988 checks (+52), md5 2a7f9215fa85a01c806694aa5a372c4b,
tamper 10/10 fail-closed re-confirmed.  11x11 empty board
UNKNOWN. Verdicts NOT consumed.
