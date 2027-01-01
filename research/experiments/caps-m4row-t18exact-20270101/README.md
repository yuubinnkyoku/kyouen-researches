# caps-m4row-t18exact-20270101 (K8461・旧 K8459)

Theorem T18-EXACT: complete zero set of d_18(0)|(a,v). Fast lane,
2027-01-01 (1615z session).  First k with a FOUR-row near-diagonal
exception band - w(18) = 4, the FIRST EVER band-width jump,
forecast in advance by the K8455 k=18 census peek (finite
observation) and by the K8437 census schedule (w=4 stage starts
at k=18).  Includes the FIRST EVER PROVED a=k+4 negative
exception row (d_18(22,1) < 0).  The k=19 peek pins w(19) = 4,
the first repeat (finite observation, T19 candidate).

## Theorem T18-EXACT (universal, hand proof)

    (1) For all integers a >= 19, v >= 0:
        d_18(0)|(a,v) = 0  <=>  0 <= v <= (a-19)//18.
        For a >= 23 the value is strictly positive outside that band.
    (2) a = 19 exception (exception row 1, a=k+1 shape, 14th
        consecutive proven instance):
        d_18(0)|(19,0) = 0;  d_18(0)|(19,1) = -3123924351481752698880000;
        d_18(0)|(19,2) = -2701213888416698835468288000;  d_18(0)|(19,v) > 0
        for v >= 3.
    (3) a = 20 exception (exception row 2, a=k+2 shape, 10th
        consecutive proven instance and SECOND a=k+2 row with TWO
        negative points, after k=17 broke the single-negative
        pattern that held for k=9..16):
        d_18(0)|(20,0) = 0;  d_18(0)|(20,1) =
        -125455363818472115011584000;  d_18(0)|(20,2) =
        -57972437978722801874436096000;  d_18(0)|(20,v) > 0 for
        v >= 3.
    (4) a = 21 exception (exception row 3, a=k+3 shape, FIFTH
        ever after k=14,15,16,17): d_18(0)|(21,0) = 0;
        d_18(0)|(21,1) = -2829050174805362494930944000 < 0;
        d_18(0)|(21,v) > 0 for all v >= 2.
    (5) a = 22 exception (exception row 4, a=k+4 shape, the FIRST
        EVER a=k+4 negative point - pinned in advance as a finite
        observation by the K8455 k=18 census peek, now PROVED):
        d_18(0)|(22,0) = 0;
        d_18(0)|(22,1) = -3751170889395244766330880000 < 0;
        d_18(0)|(22,v) > 0 for all v >= 2.  The a=k+5 row is CLEAN
        (d_18(23,1) = 2548254980304845493617295360000 > 0, pinned
        in G5).  At k=18 the near-diagonal exception band is exactly
        the FOUR rows a=k+1..a=k+4 - w(18) = 4, the FIRST EVER
        band-width jump, exactly as the K8437 census schedule
        forecast and as the K8455 k=18 peek pinned in advance (the
        first k whose band width was known in advance after the
        jump).

This extends the t=0 column to k = 18: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7),
K8424 (k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433
(k=12), K8437 (k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16),
K8455 (k=17), the column is now exactly resolved for all k <= 18.
The a=k+1 row keeps its two-negative-point shape (14th
consecutive proven instance); the a=k+2 row carries TWO negative
points for the second time; the a=k+3 row is negative for the
fifth time; the a=k+4 row is negative for the FIRST time - a
proved instance of the K8437 BANDWIDTH census w=4 for k=18, and
the K8456 shapewave census (1500z lane, off<=14) agrees with all
four rows.

THRESHOLD: the out-regime certificate base is a >= 51 = a0(18),
exactly the K8422 THRESH-FLIP value (N=33 confirmed minimal:
N=32 fails the Taylor certificate, machine-checked - at base
a0=50 an E50_i Taylor coefficient goes negative); ELEVENTH
predictive consumption of K8422 THRESH-FLIP (published bases
8/10/13/16/19/22/26/29/33/36/40/43/47/51 = a0(5..18)).  The
certificate constant 18*17^33/18^33 = 18(17/18)^33 is exact at
a = 51 (equality pinned there; exponent 33 = a0-k), and the M18
sign scan shows negatives for a in [18,50] and none from a = 51
(first-negative drift
1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,3,3,3,3,4,4,5,5,6,7,8,10,12,15,19,
28,46,132; a >= 51 clean by the G18-POS chain, M18 = 0 exactly on
v <= band18).  Twelfth consumption of K8419 BRACKET-DECOMP:
B18 = 153 d_16 + 1632 d_15 + 9180 d_14 + 34272 d_13
    + 92820 d_12 + 190944 d_11 + 306306 d_10 + 388960 d_9
    + 393822 d_8 + 318240 d_7 + 204204 d_6 + 102816 d_5
    + 39780 d_4 + 11424 d_3 + 2295 d_2 + 288 d_1
(first bracket instance containing d_16; the d_j >= 0 re-tie
starts at a = 20 because of K8452's THREE exception rows for
d_16, a=17 {1,2}, a=18 {1} and a=19 {1} - the skip structure
moved one k up again, d_13 -> d_14 -> d_15 -> d_16).

Component lemma TT-POS-T18 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451/K8452/K8455 TT-POSITIVITY to t = 18, same
threshold-substitution method): for all integers a >= 19, v >= 0,
NumL(18)|(a,v) = 0 iff v <= (a-19)//18 and NumL(18) > 0 beyond.
Proof: s := 18v-(a-18); P_18(a,s) := 18^17 Q_18(a,(a-18+s)/18)
has degree 17 in s with integer coefficients C18_i(a)
(deg_a <= 18); every C18_i has an all-nonnegative Taylor
certificate at a = 20 (positive constant term; per-coefficient
minimal bases range over {6,11,15,17,18,19,20}, the uniform base
20 = k+2 dominates), so P_18 > 0 for all integers a >= 20,
s >= 0; the single exception (a,t) = (19,18) is closed by an
all-positive Taylor certificate of P_18(19, 17+w) at s_min = 17
(v = 1 gives s = 17).  W_18 > 0 beyond the threshold.

T-FACTOR t=18 (K8423 tie-in): for t=18 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(18) = W_18 Q_18 holds for all a >= 18 (machine-complete in
G1, including the t=a borderline a=18, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..17} (finite
observation, 16/16 rows, also outside the K8423 scope).
Q18 lead 3*18^18*(a-5) is the K8417 Q-LEAD t=18 instance.

## Proof (hand, universal; d_18 = NumL(18) - 18NumL(17)
          + 153NumL(16) - 816NumL(15) + 24480NumL(14)
          - 18564NumL(13) + 18564NumL(12) - 31824NumL(11)
          + 43758NumL(10) - 48620NumL(9) + 43758NumL(8)
          - 31824NumL(7) + 18564NumL(6) - 8568NumL(5)
          + 3060NumL(4) - 816NumL(3) + 153NumL(2) - 18NumL(1),
          NumL(0) = 0; band18 = (a-19)//18, band17 = (a-18)//17,
          band16 = (a-17)//16)

(i) v <= band18 (a >= 19): DK-ZEROS k=18 (K8406) - all six
    summands of NumL(18) vanish; NumL(t) = 0 for t <= 17 by
    BOARD-ZEROS (band18 <= band_t for t <= 17).  ->  d_18 = 0.

(ii) band18 < v <= band17: NumL(1..17) = 0 (BOARD-ZEROS), so
     d_18 = NumL(18) > 0 by TT-POS-T18 (above).  (Nonemptiness is
     not used: (ii)/(iii) always partition {v > band18}; the
     regime is first nonempty at a = 37.)

(iii) v >= band17+1, a >= 51: K8419 BRACKET-DECOMP gives
     d_18 = M18 + B18 with M18 := NumL(18) - 18NumL(17) and
     B18 = 153 d_16 + 1632 d_15 + 9180 d_14 + 34272 d_13
        + 92820 d_12 + 190944 d_11 + 306306 d_10 + 388960 d_9
        + 393822 d_8 + 318240 d_7 + 204204 d_6 + 102816 d_5
        + 39780 d_4 + 11424 d_3 + 2295 d_2 + 288 d_1 >= 0
     by T16/T15/T14/T13/T12/T11/T10/T9/T8/T7/T6/T5/T4/T3/T2/
     T1-EXACT (K8452/K8451/K8450/K8437/K8433/K8431/K8428/
     K8426/K8424/K8420/K8418/K8414/K8413/K8411/K8409/K8404;
     B18 = 0 for v <= band16, B18 >= 153 d_16 > 0 for
     v >= band16+1; the d_16 re-tie needs a >= 20 per K8452's
     a=17/a=18/a=19 exception rows, and the theorem's use needs
     only a >= 51).
     PAIR-17-18 (17(18v-m) - 18(17v-m) = m >= 0) gives the
     product inequality
     W_18 * 17^(a-18) * (17v-a+18) >= 18^(a-18) * W_17,
     hence M18 >= W_17 G18_a(v) / (17^(a-18)(17v-a+18)),
     G18_a(v) := 18^(a-18) Q_18(v)
              - 18*17^(a-18)(17v-a+18) Q_17(v),
     using Q_18 > 0, Q_17 > 0, W_17 > 0, 17v-a+18 = s+1 >= 1
     (s := 17v-a+17 >= 0 iff v >= band17+1).  Lemma G18-POS (new,
     universal for a >= 51): with u = a-17+s = 17v,
     17^17 G18 = 18^(a-18) R18(a,s) - 18*17^(a-18) R17(a,s),
     R18 = 17^17 Q_18(a,u/17), R17 = 17^17 (s+1) Q_17(a,u/17),
     both degree 17 in s with integer coefficients P_i/S_i
     (deg_a <= 18 / <= 17).  For a >= 51, 18(17/18)^(a-18) <=
     18*17^33/18^33 (equality exactly at a=51) and S_i(a) > 0
     give c_i = 18^(a-18)P_i - 18*17^(a-18)S_i >=
     18^(a-51) E51_i, E51_i = 18^33 P_i - 18*17^33 S_i;
     S_i and E51_i have all-positive Taylor certificates at
     a = 51.

(iv) a in {23..50} (below the a0(18)=51 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {23..36}; a in {37..50} have band18 = 1, zero set
     {0,1}, and need shift 2 - the structural K8431 a=25 /
     K8437 a=27..32 / K8450 a=29..35 / K8451 a=31..39 / K8452
     a=33..42 / K8455 a=35..46 precedent repeating on FOURTEEN
     slices (non-exception slices with nontrivial band below the
     base; the count grew 1 (K8428, a=21) -> 3 (K8431, a=23..25)
     -> 4 (K8433, a=25..28) -> 6 (K8437, a=27..32) -> 7 (K8450,
     a=29..35) -> 9 (K8451, a=31..39) -> 10 (K8452, a=33..42) ->
     12 (K8455, a=35..46) -> 14 (here, a=37..50)).  32 small-a
     slices in total.

(v) a = 22 (exception row 4, FIRST EVER a=k+4): p(w+2) all
     positive -> d_18(22,v) > 0 for v >= 2;  d_18(22,1) =
     -3751170889395244766330880000.

(vi) a = 21 (exception row 3, fifth a=k+3 instance): p(w+2) all
     positive -> d_18(21,v) > 0 for v >= 2;  d_18(21,1) =
     -2829050174805362494930944000.

(vii) a = 20 (exception row 2, SECOND a=k+2 TWO-negative row):
     p(w+3) all positive -> d_18(20,v) > 0 for v >= 3;
     d_18(20,1) = -125455363818472115011584000,
     d_18(20,2) = -57972437978722801874436096000.

(viii) a = 19 (exception row 1): p(w+3) all positive ->
     d_18(19,v) > 0 for v >= 3;  d_18(19,1) =
     -3123924351481752698880000, d_18(19,2) =
     -2701213888416698835468288000.

Census (finite observation, corroborating): d_18 zero set matches
band18 exactly on a in [19,68) x v in [0,150] except the four
exception rows (derivation); the kit G5/G5X re-checks
a in [19,34) x v in [0,51] and a in [19,68) x v in [0,150].

## BANDWIDTH consumption and the k=19 peek (finite observation)

The K8437 BANDWIDTH census predicted the w=4 stage starting at
k=18; the K8455 k=18 peek (finite observation) pinned w(18) = 4
in advance, and this kit PROVES it: the exception band is exactly
{a=19, 20, 21, 22}, and a=23 (k+5) is clean.  The k=19 peek
(G5 pins, finite observation - T19 candidate) pins w(19) = 4,
the FIRST REPEAT of the w=4 stage, with the same shape as k=18:

    d_19(20,1) =  -149684816450807324983296000 < 0        (a=k+1)
    d_19(20,2) =  -202418685598694911285395456000 < 0     (a=k+1)
    d_19(21,1) =  -6889071158734993477337088000 < 0       (a=k+2)
    d_19(21,2) =  -7263973987851702960254287872000 < 0    (a=k+2)
    d_19(22,1) =  -188928629424564331566071808000 < 0     (a=k+3)
    d_19(22,2) =   1416635944048052473586517540864000 > 0
    d_19(23,1) =  -1523686166429469317800132608000 < 0   (a=k+4)
    d_19(23,2) =   312528569450042942179531531223040000 > 0
    d_19(24,1) =   133080187088922943372048465920000 > 0  (a=k+5 clean)
    d_19(24,2) =   37023847657842692181547462754304000000 > 0

T19-EXACT will need FOUR exception rows a=20 {1,2}, a=21 {1,2},
a=22 {1}, a=23 {1} - the same shape as k=18.  Finite observation,
NOT a universal claim.

## Verification

`scripts/verify_t18exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~23.5 s, 104,627 checks, byte-identical re-run, output md5
37a83af6435e4116714ad8e197903ee6):

- G1-REG: engine regression; T-FACTOR t in {2..18} per-a complete
  (t=18 new, a >= 18); Q18 closed form vs K8406 Q_poly(a,18)
  bivariate complete grid (deg_a 18, deg_v 17 -> 19x18); Q17
  re-tie (K8455 table vs Q_poly(a,17)); K8423 Qstar(t=18) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T18 - s-substitution complete grid,
  Taylor certificates at a=20, exception (19,18) at s_min=17,
  full engine sign census a in [19,54) x v in [0,100), W18 > 0.
- G4-OUT: regime (iii) - PAIR-17-18, product inequality,
  s-decomposition (complete bivariate grids 19x18), P/S/E51
  identities, Taylor certificates at 51, exponential bound
  (equality pinned at a=51), main chain, B18 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 20: d_16
  has the K8452 a=17,18,19 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [19,34) x v in [0,51] +
  sparse; a=19/a=20/a=21/a=22 exception values; a=23 v=1 clean
  pin; k=19 census peek pins (T19 candidate, w(19)=4 first
  repeat).
- G5X-EXT: a in [19,68) x v in [0,150].
- G6-SMALL: a=19..50 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=37..50 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..18} + EXACT converse
  cross-tie k in {2..18} (k=18 skips a in {19,20,21,22}; k=17
  skips a in {18,19,20}; k=16 skips a in {17,18,19}; k=15 skips
  a in {16,17,18}; k=14 skips a in {15,16,17}, the
  K8450/K8451/K8452/K8455 exception rows inside the range).

Tamper 10/10 fail-closed: band, q18lead, p0lead, tay-e51, tay-s,
engine-t18, d1819, e51id, b18coeff (1632 -> 1633), c18tt.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.

**番号変更**: 本キットの knowledge item は並走レーンとの K8459
重複 (先着63秒差) を解消するため K8461 に付け直した (2027-01-01)。
