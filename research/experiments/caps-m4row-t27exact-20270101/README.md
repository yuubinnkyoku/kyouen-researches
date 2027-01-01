# caps-m4row-t27exact-20270101 (K8481)

Theorem T27-EXACT: complete zero set of d_27(0)|(a,v). Fast lane,
2027-01-01 (2130z session, first deliverable; the T26-EXACT kit
K8478 was the 1830z session's sixth deliverable, commit 7822c867).
FIRST kit requiring a SIX-row near-diagonal exception band -
w(27) = 6, exactly as pinned in advance as a finite observation
by the K8478 k=27 census peeks, with the row shape: the depth-2
block a=k+1..a=k+3 all with TWO negative points, then three
single-negative rows a=k+4, a=k+5, a=k+6.  The a=k+6 row (a=33)
is the FIRST EVER a=k+6 negative exception row PROVED
universally (a=k+6 was clean for every k <= 26; the k=27 peek in
K8478 pinned it in advance as a finite observation).  The
a=k+3 two-negative row (a=30) is the FOURTH EVER.  Includes the
TENTH EVER a=k+4 negative point and the SIXTH EVER a=k+5
negative point.  NEW in this kit: the k=29, k=30, k=31 and k=32
census peeks (16 exact values each, finite observations) pin
w(29) = w(30) = w(31) = 6 (the six-row run k=27..31 is FIVE
consecutive), the FIRST EVER FOUR-row depth-2 block at k=31
(a=32..35 all with TWO negative points), and the FIRST EVER
SEVEN-row band w(32) = 7 - all four exactly as the bandlaws
laws predict.

## Theorem T27-EXACT (universal, hand proof)
    (1) For all integers a >= 28, v >= 0:
        d_27(0)|(a,v) = 0  <=>  0 <= v <= (a-28)//27.
        For a >= 34 the value is strictly positive outside that band.
    (2) a = 28 exception (exception row 1, a=k+1 shape, 23rd
        consecutive proven instance with TWO negative points):
        d_27(0)|(28,0) = 0;
        d_27(0)|(28,1) = -15177280041444467201891870999052288000000;
        d_27(0)|(28,2) = -632974875038324024042993960251067203584000000;
        d_27(0)|(28,v) > 0 for v >= 3.
    (3) a = 29 exception (exception row 2, a=k+2 shape, 19th
        consecutive proven instance with TWO negative points):
        d_27(0)|(29,0) = 0;
        d_27(0)|(29,1) = -1588920314664151737754905066917068800000000;
        d_27(0)|(29,2) = -102216068306153480278063219787096128487424000000;
        d_27(0)|(29,v) > 0 for v >= 3.
    (4) a = 30 exception (exception row 3, a=k+3 shape with TWO
        negative points - the FOURTH EVER a=k+3 two-negative row:
        k=24 a=27 (K8476), k=25 a=28 (K8477), k=26 a=29 (K8478),
        this one; all four were pinned in advance as finite
        observations by the predecessor kits' census peeks):
        d_27(0)|(30,0) = 0;
        d_27(0)|(30,1) = -116489303076889780157897774382396211200000000;
        d_27(0)|(30,2) = -7167192283267284751427607343228271298871296000000;
        d_27(0)|(30,v) > 0 for v >= 3.
    (5) a = 31 exception (exception row 4, a=k+4 shape, the TENTH
        EVER a=k+4 negative point):
        d_27(0)|(31,0) = 0;
        d_27(0)|(31,1) = -6055231804199603953932443539826383257600000000 < 0;
        d_27(0)|(31,v) > 0 for all v >= 2.
    (6) a = 32 exception (exception row 5, a=k+5 shape, the SIXTH
        EVER a=k+5 negative point):
        d_27(0)|(32,0) = 0;
        d_27(0)|(32,1) = -199196576009021041042578242972688580608000000000 < 0;
        d_27(0)|(32,v) > 0 for all v >= 2.
    (7) a = 33 exception (exception row 6, a=k+6 shape - the
        FIRST EVER a=k+6 negative point PROVED universally; the
        k=27 peek in the K8478 kit pinned it in advance as a
        finite observation, the FIRST time any a=k+6 row was
        negative, since a=k+6 was clean for every k <= 26):
        d_27(0)|(33,0) = 0;
        d_27(0)|(33,1) = -776798316398030860995546795275597119488000000000 < 0;
        d_27(0)|(33,v) > 0 for all v >= 2.  The a=k+7 row is CLEAN
        (d_27(34,1) = 419487762996862536824119021248085116321792000000000
        > 0, pinned in G5).  At k=27 the near-diagonal exception
        band is exactly the SIX rows a=k+1..a=k+6 - w(27) = 6,
        the FIRST EVER SIX-row band, exactly as the K8478 k=27
        peek pinned in advance.  THIS IS THE FIRST KIT REQUIRING
        A SIX-ROW EXCEPTION BAND; the a=k+6 exception row's
        p(w+2) all-positive certificate is the new component.

This extends the t=0 column to k = 27: with K8409 (k=2), K8411
(k=3), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424 (k=8),
K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12), K8437
(k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455
(k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), K8473
(k=21), K8474 (k=22), K8475 (k=23), K8476 (k=24), K8477
(k=25), K8478 (k=26), the column is now exactly resolved for
all k <= 27.

THRESHOLD: the out-regime certificate base is a >= 88 = a0(27),
exactly the K8422 THRESH-FLIP value (TWENTIETH predictive
consumption; published bases 8/10/13/16/19/22/26/29/33/36/40/43/
47/51/55/59/63/67/71/75/79/84/88 = a0(5..27); machine-confirmed
by the exact rational check (27/26)^(A-1) <= 27 < (27/26)^A,
first holding at A = 88); N = 61 confirmed minimal: N = 60 fails
the Taylor certificate, machine-checked (at base 87 the E87_i
Taylor certificate has 2 negative entries, both on row i = 26).
The certificate constant 27*(26/27)^61 is exact at a = 88
(equality pinned there; exponent 61 = a0-k), and the M27 sign
scan shows negatives for a in [27,87] and none from a = 88
(first-negative drift 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,
2,2,2,2,2,2,2,3,3,3,3,3,3,4,4,4,4,4,5,5,5,6,6,7,7,8,8,9,10,11,
12,14,16,18,21,26,32,43,62,110,452; a >= 88 clean by the
G27-POS chain, M27 = 0 exactly on v <= band27).  UNLIKE M26
(whose top slice a=83 opened LATE at v=1986 with a clean
[200,700] window), M27 returns to the t20..t25 qualitative
behavior: the top slice a=87 opens at v=452 and the [200,700]
probe window is DIRTY for every a in [80,87] - the explicit
small-a closure remains essential.  TWENTY-FIRST consumption of
K8419 BRACKET-DECOMP:
B27 = 351 d_25 + 5850 d_24 + 52650 d_23 + 322920 d_22
    + 1480050 d_21 + 5328180 d_20 + 15540525 d_19
    + 37494600 d_18 + 75926565 d_17 + 130378950 d_16
    + 191222460 d_15 + 240699600 d_14 + 260757900 d_13
    + 243374040 d_12 + 195568425 d_11 + 134980560 d_10
    + 79676025 d_9 + 39961350 d_8 + 16872570 d_7
    + 5920200 d_6 + 1695330 d_5 + 386100 d_4 + 67275 d_3
    + 8424 d_2 + 675 d_1
(first bracket instance containing d_25; the d_j >= 0 re-tie
starts at a = 31 because of K8477's FIVE exception rows for
d_25, a=26 {1,2}, a=27 {1,2}, a=28 {1,2}, a=29 {1} and a=30
{1} - the skip structure moved one k up again, d_24 -> d_25;
the theorem's use needs only a >= 88).

Component lemma TT-POS-T27 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451/K8452/K8455/K8461/K8471/K8472/K8473/
K8474/K8475/K8476/K8477/K8478 TT-POSITIVITY to t = 27, same
threshold-substitution method): for all integers a >= 28,
v >= 0, NumL(27)|(a,v) = 0 iff v <= (a-28)//27 and NumL(27) > 0
beyond.  Proof: s := 27v-(a-27); P_27(a,s) := 27^26 Q_27(a,
(a-27+s)/27) has degree 26 in s with integer coefficients
C27_i(a) (deg_a <= 27); every C27_i has an all-nonnegative
Taylor certificate at a = 29 (positive constant term;
per-coefficient minimal bases range over {6,13,20,22,24,25,26,
27,28,29}, the uniform base 29 = k+2 dominates), so P_27 > 0
for all integers a >= 29, s >= 0; the single exception (a,t) =
(28,27) is closed by an all-positive Taylor certificate of
P_27(28, 26+w) at s_min = 26 (v = 1 gives s = 26).  W_27 > 0
beyond the threshold.

T-FACTOR t=27 (K8423 tie-in): for t=27 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(27) = W_27 Q_27 holds for all a >= 27 (machine-complete in
G1, including the t=a borderline a=27, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..26} (finite
observation, 25/25 rows, also outside the K8423 scope).  Q27
lead 3*27^27*(a-5) is the K8417 Q-LEAD t=27 instance.

## Proof (hand, universal; d_27 = NumL(27) - 27NumL(26)
          + 351NumL(25) - 2925NumL(24) + 17550NumL(23)
          - 80730NumL(22) + 296010NumL(21) - 888030NumL(20)
          + 2220075NumL(19) - 4686825NumL(18) + 8436285NumL(17)
          - 13037895NumL(16) + 17383860NumL(15) - 20058300NumL(14)
          + 20058300NumL(13) - 17383860NumL(12) + 13037895NumL(11)
          - 8436285NumL(10) + 4686825NumL(9) - 2220075NumL(8)
          + 888030NumL(7) - 296010NumL(6) + 80730NumL(5)
          - 17550NumL(4) + 2925NumL(3) - 351NumL(2)
          + 27NumL(1), NumL(0) = 0;
          band27 = (a-28)//27, band26 = (a-27)//26,
          band25 = (a-26)//25)

(i) v <= band27 (a >= 28): DK-ZEROS k=27 (K8406) - all six
    summands of NumL(27) vanish; NumL(t) = 0 for t <= 26 by
    BOARD-ZEROS (band27 <= band_t for t <= 26).  ->  d_27 = 0.

(ii) band27 < v <= band26: NumL(1..26) = 0 (BOARD-ZEROS), so
     d_27 = NumL(27) > 0 by TT-POS-T27 (above).  (Nonemptiness
     is not used: (ii)/(iii) always partition {v > band27}; the
     regime is first nonempty at a = 53.)

(iii) v >= band26+1, a >= 88: K8419 BRACKET-DECOMP gives
     d_27 = M27 + B27 with M27 := NumL(27) - 27NumL(26) and
     B27 = 351 d_25 + ... + 675 d_1 >= 0
     by T25/T24/.../T1-EXACT (K8477/K8476/.../K8404; B27 = 0
     for v <= band25, B27 >= 351 d_25 > 0 for v >= band25+1;
     the d_25 re-tie needs a >= 31 per K8477's a=26..30
     exception rows, and the theorem's use needs only a >= 88).
     PAIR-26-27 (26(27v-m) - 27(26v-m) = m >= 0) gives the
     product inequality
     W_27 * 26^(a-27) * (26v-a+27) >= 27^(a-27) * W_26,
     hence M27 >= W_26 G27_a(v) / (26^(a-27)(26v-a+27)),
     G27_a(v) := 27^(a-27) Q_27(v)
              - 27*26^(a-27)(26v-a+27) Q_26(v),
     using Q_27 > 0, Q_26 > 0, W_26 > 0, 26v-a+27 = s+1 >= 1
     (s := 26v-a+26 >= 0 iff v >= band26+1).  Lemma G27-POS
     (new, universal for a >= 88): with u = a-26+s = 26v,
     26^26 G27 = 27^(a-27) R27(a,s) - 27*26^(a-27) R26p(a,s),
     R27 = 26^26 Q_27(a,u/26), R26p = 26^26 (s+1) Q_26(a,u/26),
     both degree 26 in s with integer coefficients P27_i/S27_i
     (deg_a <= 27 / <= 26).  For a >= 88, 27(26/27)^(a-27) <=
     27*26^61/27^61 (equality exactly at a=88) and S27_i(a) > 0
     give c_i = 27^(a-27)P27_i - 27*26^(a-27)S27_i >=
     27^(a-88) E88_i, E88_i = 27^61 P27_i - 27*26^61 S27_i;
     S27_i and E88_i have all-positive Taylor certificates at
     a = 88.

(iv) a in {34..87} (below the a0(27)=88 base): per-a complete
     polynomial identities (all-positive shift at v=1 for
     a in {34..54}; a in {55..81} have band27 = 1, zero set
     {0,1}, and need shift 2; a = 82..87 have band27 = 2, zero
     set {0,1,2}, and need shift 3 - the FIRST EVER SIX band-2
     slices below the base (k=23 had one, a=70; k=24 had two,
     a=73,74; k=25 had three, a=76..78; k=26 had five,
     a=79..83) - the structural precedent repeating on
     THIRTY-THREE slices (non-exception slices with nontrivial
     band below the base, a=55..87; the count grew 1 (K8428,
     a=21) -> 3 -> 4 -> 6 -> 7 -> 9 -> 10 -> 12 -> 14 -> 16 ->
     18 -> 20 (K8473) -> 22 (K8474) -> 24 (K8475) -> 26 (K8476)
     -> 28 (K8477) -> 31 (K8478) -> 33 (here)).  SIXTY small-a
     slices in total (a=28..87).  STRENGTHENING inherited from
     the T21..T26 kits: the per-slice identity check runs
     on v = 0..a+1 (a+2 points), COMPLETE for the degree-a
     polynomial d_27(a,v).

(v) a = 33 (exception row 6, FIRST EVER a=k+6):
    p(w+2) all positive -> d_27(33,v) > 0 for v >= 2;
    d_27(33,1) = -776798316398030860995546795275597119488000000000.

(vi) a = 32 (exception row 5, SIXTH EVER a=k+5): p(w+2)
    all positive -> d_27(32,v) > 0 for v >= 2; d_27(32,1) =
    -199196576009021041042578242972688580608000000000.

(vii) a = 31 (exception row 4, TENTH EVER a=k+4): p(w+2)
    all positive -> d_27(31,v) > 0 for v >= 2;  d_27(31,1) =
    -6055231804199603953932443539826383257600000000.

(viii) a = 30 (exception row 3, FOURTH EVER a=k+3 TWO-negative
     row, fourth PROVED): p(w+3) all positive ->
     d_27(30,v) > 0 for v >= 3;  d_27(30,1) =
     -116489303076889780157897774382396211200000000,
     d_27(30,2) = -7167192283267284751427607343228271298871296000000.

(ix) a = 29 (exception row 2, 19th a=k+2 TWO-negative row):
     p(w+3) all positive -> d_27(29,v) > 0 for v >= 3;
     d_27(29,1) = -1588920314664151737754905066917068800000000,
     d_27(29,2) = -102216068306153480278063219787096128487424000000.

(x) a = 28 (exception row 1, 23rd a=k+1 TWO-negative row):
    p(w+3) all positive -> d_27(28,v) > 0 for v >= 3;
    d_27(28,1) = -15177280041444467201891870999052288000000,
    d_27(28,2) = -632974875038324024042993960251067203584000000.

Census (finite observation, corroborating): d_27 zero set
matches band27 exactly on a in [28,88) x v in [0,150] except the
six exception rows (derivation); the kit G5/G5X re-checks
a in [28,43) x v in [0,51] and a in [28,88) x v in [0,150].

## BANDWIDTH consumption and the k=28..k=32 peeks (finite observation)

The K8478 k=27/k=28 peeks (finite observation) pinned w(27) = 6
(the FIRST EVER SIX-row band, with the a=k+6 row negative for
the first time) and w(28) = 6, and this kit PROVES the k=27
shape: the exception band is exactly {a=28,29,30,31,32,33} and
a=34 (k+7) is clean.  The k=28 peek pins are re-pinned here
from the engine (16 exact values, first computed in K8478).
NEW in this kit: the k=29, k=30, k=31 and k=32 census peeks
(16 exact values each, finite observations - T28..T32
candidates).  They pin:

  w(29) = 6 (THIRD EVER SIX-row band, rows a=30 {1,2},
      a=31 {1,2}, a=32 {1,2}, a=33 {1}, a=34 {1}, a=35 {1},
      a=36 clean - a=k+6 negative for the THIRD time),
  w(30) = 6 (FOURTH, same shape, a=k+6 negative for the
      FOURTH time, a=37 clean),
  w(31) = 6 (FIFTH, and the depth-2 block grows to FOUR rows
      for the FIRST TIME: a=32 {1,2}, a=33 {1,2}, a=34 {1,2},
      a=35 {1,2}, then a=36 {1}, a=37 {1}, a=38 clean),
  w(32) = 7 (THE FIRST EVER SEVEN-row band: a=33 {1,2},
      a=34 {1,2}, a=35 {1,2}, a=36 {1,2}, a=37 {1}, a=38 {1},
      a=39 {1}, a=40 clean) - the SIX-row run k=27..31 (five
      consecutive) ends exactly as the bandwidth law predicts.

All four match the bandlaws laws (K8437/K8456/bandlaws kit,
census continuous k <= 723): the bandwidth law w(k) = floor(
3(k-1)/13) + [k in {9,18}] gives w(29) = floor(84/13) = 6,
w(30) = floor(87/13) = 6, w(31) = floor(90/13) = 6, w(32) =
floor(93/13) = 7, and the {1,2} wave law depth2(k) = floor(
(7k-25)/47) (valid k in [11,110], phase transition at k=111)
gives depth2(29) = floor(178/47) = 3, depth2(30) = floor(185/
47) = 3, depth2(31) = floor(192/47) = 4 (the depth-2 row count
grows to FOUR for the first time, exactly as observed),
depth2(32) = floor(199/47) = 4.  Finite observation, NOT a
universal claim.  T28-EXACT will need SIX exception rows
(a=29..34, same shape as here); T31-EXACT will be the first
kit needing a FOUR-row depth-2 block; T32-EXACT will be the
first kit needing a SEVEN-row exception band.

The k=29 peek (G5 pins, finite observation):

    d_29(30,1) =  -66471814936585234253389397351272022016000000 < 0 (a=k+1)
    d_29(30,2) =  -6396904327942207521654172629132212098301952000000 < 0
    d_29(31,1) =   -8152744426003545975014340202748838936576000000 < 0 (a=k+2)
    d_29(31,2) = -1265438612788481923547698655986914163660161024000000 < 0
    d_29(32,1) = -709411572016303257369025213150695109165056000000 < 0 (a=k+3)
    d_29(32,2) = -133234608367292114085153353731650869751208476672000000 < 0
    d_29(33,1) = -45069457008370072789396498610257528017125376000000 < 0 (a=k+4)
    d_29(33,2) = 5758851290327346130064339496753183828595357777920000000 > 0
    d_29(34,1) = -1994050077257728700387147518215057979106918400000000 < 0 (a=k+5)
    d_29(34,2) = 5969118596085572206473726440069441748993127093370880000000 > 0
    d_29(35,1) = -42976439839212829380266790943470080264188723200000000 < 0
                                            (a=k+6 NEG, third time)
    d_29(35,2) = 1547342167439485934482063615644289267280444007729070080000000 > 0
    d_29(36,1) = 1990187449783565163688207291458369283268227891200000000 > 0
                                                          (a=k+7 clean)
    d_29(36,2) = 281241042587400944435870474693583381213009394660446044160000000 > 0
    d_29(37,1) = 291740615614443519831861307344745669540040618803200000000 > 0
                                                          (a=k+8 clean)
    d_29(37,2) = 41471438859329302130433529675233464905143230436420102389760000000 > 0

The k=30 peek (G5 pins, finite observation):

    d_30(31,1) = -4594426752121262208735135527803331543040000000 < 0 (a=k+1)
    d_30(31,2) = -670522653597322464899799174224526374778961920000000 < 0
    d_30(32,1) = -607040223316546240864823356234168553963520000000 < 0 (a=k+2)
    d_30(32,2) = -145413148479628703013093300850640740953819709440000000 < 0
    d_30(33,1) = -57195946594373908212767228266138118620446720000000 < 0 (a=k+3)
    d_30(33,2) = -17832602213345186994939274038883486842492656025600000000 < 0
    d_30(34,1) = -3976973939406394857639128487217610604989644800000000 < 0 (a=k+4)
    d_30(34,2) = 140374665701392198142700901868079743212696318771200000000 > 0
    d_30(35,1) = -198339279497934630458132921835456459106261401600000000 < 0
                                                          (a=k+5)
    d_30(35,2) = 673016426985483093867718683914705014367463975105331200000000 > 0
    d_30(36,1) = -5684189810643983684490835258111749140766523392000000000 < 0
                                            (a=k+6 NEG, fourth time)
    d_30(36,2) = 197969817022547354370769456755208486057760797389697843200000000 > 0
    d_30(37,1) = 100516132076954789516605518222247751305861791744000000000 > 0
                                                          (a=k+7 clean)
    d_30(37,2) = 39200289456714548925957655935565217650450681335286805299200000000 > 0
    d_30(38,1) = 26236135164428854512517567418316419665153253965824000000000 > 0
                                                          (a=k+8 clean)
    d_30(38,2) = 6228076470825934536295525592182347282466970282713480691712000000000 > 0

The k=31 peek (G5 pins, finite observation - the depth-2 block
grows to FOUR rows for the FIRST TIME):

    d_31(32,1) = -326560315753767135523901850027483872624640000000 < 0 (a=k+1)
    d_31(32,2) = -72209686643106734076273815431683423992304107520000000 < 0
    d_31(33,1) = -46349430017071113438599768701990449960714240000000 < 0 (a=k+2)
    d_31(33,2) = -17078329207855172666905306377541862875939649617920000000 < 0
    d_31(34,1) = -4712165646892042356042164103692346114598502400000000 < 0 (a=k+3)
    d_31(34,2) = -2391044982437132257234360919838120111771328551321600000000 < 0
    d_31(35,1) = -356693749580533892391378886818049863348702412800000000 < 0
                                            (a=k+4, depth-2 row FOUR)
    d_31(35,2) = -51400594696500451724454968274583371514301901491404800000000 < 0
    d_31(36,1) = -19806933253754176077132701156622795757096167014400000000 < 0
                                                          (a=k+5)
    d_31(36,2) = 75950888364524079863349686200101076003182426079415500800000000 > 0
    d_31(37,1) = -697379895535195313625807292450549246476479889408000000000 < 0
                                            (a=k+6 NEG, fifth time)
    d_31(37,2) = 25689317800798540326055767153733293014068600590779704934400000000 > 0
    d_31(38,1) = 334583547264402693468001778754436236106266574848000000000 > 0
                                                          (a=k+7 clean)
    d_31(38,2) = 5546802942426712513409085827416342404309343411033722794803200000000 > 0
    d_31(39,1) = 2309589609021010326588214277299694687703759857909760000000000 > 0
                                                          (a=k+8 clean)
    d_31(39,2) = 948603765395075136565466923712655090758621589994142221467648000000000 > 0

The k=32 peek (G5 pins, finite observation - THE FIRST EVER
SEVEN-row band):

    d_32(33,1) = -23851781550001329823304908318032433407590400000000 < 0 (a=k+1)
    d_32(33,2) = -7984562161802558380956789873178757742503626014720000000 < 0
    d_32(34,1) = -3627151805706439005484397033176897610475110400000000 < 0 (a=k+2)
    d_32(34,2) = -2050146876088805372773823735708253424644909202145280000000 < 0
    d_32(35,1) = -396635190472373087019295722451903071139764633600000000 < 0 (a=k+3)
    d_32(35,2) = -322880806419092070698667858484437717563892616900116480000000 < 0
    d_32(36,1) = -32535406051314630028490347508507702206972664217600000000 < 0
                                            (a=k+4, depth-2 row FOUR)
    d_32(36,2) = -15215210947741587264469519743094313823051294860818513920000000 < 0
    d_32(37,1) = -1992630161119302957933251966450577138012211956940800000000 < 0
                                                          (a=k+5)
    d_32(37,2) = 8512057139312617276122950060498886224378945812230989414400000000 > 0
    d_32(38,1) = -82529905588784007057266480278117702334545774038220800000000 < 0
                                            (a=k+6 NEG, sixth time)
    d_32(38,2) = 3377369341192881494846014224936932952934019996532395212800000000000 > 0
    d_32(39,1) = -972502056515653246872065560080533868972634565246976000000000 < 0
                                            (a=k+7 NEG - SEVENTH row)
    d_32(39,2) = 796508619996343639963517761019332274029004097607550979224371200000000 > 0
    d_32(40,1) = 195492567424941402494526000577057267827146922959831040000000000 > 0
                                                          (a=k+8 clean)
    d_32(40,2) = 146524827129815985255244318911501831431586800799541658168328192000000000 > 0

## Verification

`scripts/verify_t27exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~77 s, 220,363 checks, md5-identical re-run, output md5
3894ece249f4295a00954bc31c77541b):

- G1-REG: engine regression; T-FACTOR t in {2..27} per-a complete
  (t=27 new, a >= 27); Q27 closed form vs K8417 Q_poly(a,27)
  bivariate complete grid (deg_a 27, deg_v 26 -> 28x27); Q26
  re-tie (K8478 table vs Q_poly(a,26)); K8423 Qstar(t=27) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T27 - s-substitution complete grid
  (28x27), Taylor certificates at a=29, exception (28,27) at
  s_min=26, full engine sign census a in [28,64) x v in [0,100),
  W27 > 0.
- G4-OUT: regime (iii) - PAIR-26-27, product inequality,
  s-decomposition (complete bivariate grids 28x27, recomputed
  from the new degrees per the K8474 G4-fix lesson), P/S/E88
  identities, Taylor certificates at 88, exponential bound
  (equality pinned at a=88), main chain, B27 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 31: d_25
  has the K8477 a=26..30 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [28,43) x v in [0,51] +
  sparse; a=28..33 exception values; a=34 v=1 clean pin; k=28
  census peek re-pins (16 exact values, first computed in
  K8478) + the NEW k=29/k=30/k=31/k=32 census peek pins (16
  exact values each, first computed in this kit: w(29)=6 THIRD
  EVER six-row band, w(30)=6 FOURTH, w(31)=6 FIFTH with the
  FIRST EVER FOUR-row depth-2 block, w(32)=7 THE FIRST EVER
  SEVEN-row band; all four bandlaws law matches).
- G5X-EXT: a in [28,88) x v in [0,150].
- G6-SMALL: a=28..87 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=55..81 zero set {0,1} structural pins, a=82..87 zero set
  {0,1,2} - the FIRST EVER SIX band-2 slices below the
  base).
- G7-DKX: DK-ZEROS cross-tie k in {1..27} + EXACT converse
  cross-tie k in {2..27} (k=27 skips a in {28,29,30,31,32,33};
  k=26 skips a in {27..31}; k=25 skips a in {26..30}; k=24
  skips a in {25..29}; k=23 skips a in {24..28}; k=22 skips
  a in {23..26}; k=21 skips a in {22..25}; k=20 skips a in
  {21..24}; k=19 skips a in {20..23}; k=18 skips a in
  {19..22}; k=17 skips a in {18..20}; k=16 skips a in
  {17..19}; k=15 skips a in {16..18}; k=14 skips a in
  {15,16,17}, the K8450/K8451/K8452/K8455/K8461/K8471/K8472/
  K8473/K8474/K8475/K8476/K8477/K8478 exception rows inside
  the range).

Tamper 10/10 fail-closed: band, q27lead, p0lead, tay-e, tay-s,
engine-t27, d2728, e88id, b27coeff, c27tt.

## Provenance and honest limitations

The engine block and the Q2..Q26 sections are reused verbatim
from the published K8478 verifier (verify_t26exact.py, blob
SHA cbcee4b939a566ca825c54ca12ead4a34db1b79e), with the engine
tamper hook extended to t == 27 (the K8478 hook only covered
t == 26; the extension was caught by the kit's own tamper
battery - the pre-extension assembly left engine-t27
undetected and was fixed before publication).  All T27 objects
were generated by an independent builder (builder_t27) that
first reproduces the ENTIRE K8478 published table set from
first principles (VALIDATE_T26_ALL_MATCH: Q5C..Q26C, C26,
C26_TAY28, EXC2626, P, S, E84, S_TAY84, E_TAY84, D26_27..83
+ shifts, B26_COEFF, k=27/k=28 peek pins) before generating the
T27 objects.  Gate grids were re-parameterized from the new
polynomial degrees (deg_a <= 27 -> 28 points) per the K8474
G4-fix lesson, NOT copied from the predecessor kit's numeric
ranges.

ERRATUM NOTE (verification gap, no mathematical impact, same
kind as the K8474 G4 fix commit 70516780): the published K8478
kit's G4(4) grid uses range(84,110) = 26 points for the s^0 row
while the true deg_a of that row is 26 (27 coefficients), so
its "27x26 complete" claim is one point short of complete; the
T27 kit's corresponding grid uses 28 points (range(88,116)).
A repair commit for the K8478 kit is queued as a separate
deliverable.

11x11 empty board remains UNKNOWN; verdicts NOT consumed;
WIN/LOSS adjudication is the chain owner's exclusive right.
check.py/build.py not run (PC unreachable, scheduled task).
