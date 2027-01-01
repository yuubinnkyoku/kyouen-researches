# caps-m4row-t16exact-20270101 (K8452)

Theorem T16-EXACT: complete zero set of d_16(0)|(a,v). Fast lane,
2027-01-01 (1445z session, third publication).  Third k with a
THREE-row near-diagonal exception band - the second k whose band
width was known in advance (K8451 k=16 peek forecast, w(16)=3).

## Theorem T16-EXACT (universal, hand proof)

    (1) For all integers a >= 17, v >= 0:
        d_16(0)|(a,v) = 0  <=>  0 <= v <= (a-17)//16.
        For a >= 20 the value is strictly positive outside that band.
    (2) a = 17 exception (exception row 1, a=k+1 shape, 12th
        consecutive proven instance):
        d_16(0)|(17,0) = 0;  d_16(0)|(17,1) = -1534973196815106048000;
        d_16(0)|(17,2) = -528505508433545330688000;  d_16(0)|(17,v) > 0
        for v >= 3.
    (3) a = 18 exception (exception row 2, a=k+2 shape, 8th
        consecutive proven instance after k=10..15):
        d_16(0)|(18,0) = 0;  d_16(0)|(18,1) =
        -45120145698500640768000 < 0;  d_16(0)|(18,v) > 0 for v >= 2.
    (4) a = 19 exception (exception row 3, a=k+3 shape, THIRD
        ever after k=14,15): d_16(0)|(19,0) = 0;  d_16(0)|(19,1) =
        -591928583661016842240000 < 0;  d_16(0)|(19,v) > 0 for
        v >= 2.  The a=k+4 row is CLEAN: d_16(20,1) =
        11148676708836657070080000 > 0 (pinned in G5).  At k=16
        the near-diagonal exception band is exactly the THREE rows
        a=k+1, a=k+2, a=k+3 - the THIRD k with a three-row band,
        exactly as the K8451 k=16 census peek forecast (w(16)=3;
        the second k whose band width was known in advance to
        equal its predecessor's).

This extends the t=0 column to k = 16: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12),
K8437 (k=13), K8450 (k=14), K8451 (k=15), the column is now
exactly resolved for all k <= 16.  The a=k+1 row keeps its
two-negative-point shape (12th consecutive proven instance) and
the a=k+2 row its single negative point at v=1 (8th consecutive
instance).  The a=k+3 row is negative for the third time
(d_16(19,1) < 0), confirming the K8437 BANDWIDTH census w=3 for
k in [14,17] as a third proved instance.

THRESHOLD: the out-regime certificate base is a >= 43 = a0(16),
exactly the K8422 THRESH-FLIP value floor(ln 16/ln(16/15))+1 = 43;
NINTH predictive consumption of K8422 THRESH-FLIP (published
bases 8/10/13/16/19/22/26/29/33/36/40/43 = a0(5..16)).  The
certificate constant 16*15^27/16^27 = 16(15/16)^27 is exact at
a = 43 (equality pinned there; exponent 27 = a0-k), and the M16
sign scan shows negatives for a in [16,42] and none from a = 43
(probed to v < 500; first-negative drift
1,1,1,1,1,1,1,1,2,2,2,2,2,3,3,3,4,4,5,6,7,8,11,14,19,30,63).
Tenth consumption of K8419 BRACKET-DECOMP:
B16 = 120 d_14 + 1120 d_13 + 5460 d_12 + 17472 d_11
    + 40040 d_10 + 68640 d_9 + 90090 d_8 + 91520 d_7
    + 72072 d_6 + 43680 d_5 + 20020 d_4 + 6720 d_3
    + 1560 d_2 + 224 d_1
(first bracket instance containing d_14; the d_j >= 0 re-tie
starts at a = 18 because of K8450's THREE exception rows for
d_14, a=15 {1,2}, a=16 {1} and a=17 {1} - the skip structure
moved one k up again, d_11 -> d_12 -> d_13 -> d_14).

Component lemma TT-POS-T16 (extends K8407/K8426/K8428/K8431/
K8433/K8437/K8450/K8451 TT-POSITIVITY to t = 16, same
threshold-substitution method): for all integers a >= 17, v >= 0,
NumL(16)|(a,v) = 0 iff v <= (a-17)//16 and NumL(16) > 0 beyond.
Proof: s := 16v-(a-16); P_16(a,s) := 16^15 Q_16(a,(a-16+s)/16)
has degree 15 in s with integer coefficients C16_i(a)
(deg_a <= 16); every C16_i has an all-nonnegative Taylor
certificate at a = 18 (positive constant term; per-coefficient
minimal bases range over {6,10,14,15,16,17,18}, the uniform base
18 dominates), so P_16 > 0 for all integers a >= 18, s >= 0;
the single exception (a,t) = (17,16) is closed by an all-positive
Taylor certificate of P_16(17, 15+w) at s_min = 15 (v = 1 gives
s = 15).  W_16 > 0 beyond the threshold.

T-FACTOR t=16 (K8423 tie-in): for t=16 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(16) = W_16 Q_16 holds for all a >= 16 (machine-complete in
G1, including the t=a borderline a=16, outside the K8423 UNIV
scope t <= a-1), and fails for all a in {2..15} (finite
observation, also outside the K8423 scope).  Q16 lead
55340232221128654848(a-5) = 3*16^16*(a-5) is the K8417 Q-LEAD
t=16 instance.

## Proof (hand, universal; d_16 = NumL(16) - 16NumL(15)
          + 120NumL(14) - 560NumL(13) + 1820NumL(12)
          - 4368NumL(11) + 8008NumL(10) - 11440NumL(9)
          + 12870NumL(8) - 11440NumL(7) + 8008NumL(6)
          - 4368NumL(5) + 1820NumL(4) - 560NumL(3)
          + 120NumL(2) - 16NumL(1), NumL(0) = 0;
          band16 = (a-17)//16, band15 = (a-16)//15,
          band14 = (a-15)//14)

(i) v <= band16 (a >= 17): DK-ZEROS k=16 (K8406) - all six
    summands of NumL(16) vanish; NumL(t) = 0 for t <= 15 by
    BOARD-ZEROS (band16 <= band_t for t <= 15).  ->  d_16 = 0.

(ii) band16 < v <= band15: NumL(1..15) = 0 (BOARD-ZEROS), so
     d_16 = NumL(16) > 0 by TT-POS-T16 (above).  (Nonemptiness is
     not used: (ii)/(iii) always partition {v > band16}; the
     regime is first nonempty at a = 33.)

(iii) v >= band15+1, a >= 43: K8419 BRACKET-DECOMP gives
     d_16 = M16 + B16 with M16 := NumL(16) - 16NumL(15) and
     B16 = 120 d_14 + 1120 d_13 + 5460 d_12 + 17472 d_11
        + 40040 d_10 + 68640 d_9 + 90090 d_8 + 91520 d_7
        + 72072 d_6 + 43680 d_5 + 20020 d_4 + 6720 d_3
        + 1560 d_2 + 224 d_1 >= 0
     by T14/T13/T12/T11/T10/T9/T8/T7/T6/T5/T4/T3/T2/T1-EXACT
     (K8450/K8437/K8433/K8431/K8428/K8426/K8424/K8420/K8418/
     K8414/K8413/K8411/K8409/K8404; B16 = 0 for v <= band14,
     B16 >= 120 d_14 > 0 for v >= band14+1; the d_14 re-tie needs
     a >= 18 per K8450's a=15/a=16/a=17 exception rows, and the
     theorem's use needs only a >= 43).  PAIR-15-16
     (15(16v-m) - 16(15v-m) = m >= 0) gives the product
     inequality W_16 * 15^(a-16) * (15v-a+16) >= 16^(a-16) * W_15,
     hence M16 >= W_15 G16_a(v) / (15^(a-16)(15v-a+16)),
     G16_a(v) := 16^(a-16) Q_16(v)
              - 16*15^(a-16)(15v-a+16) Q_15(v),
     using Q_16 > 0, Q_15 > 0, W_15 > 0, 15v-a+16 = s+1 >= 1
     (s := 15v-a+15 >= 0 iff v >= band15+1).  Lemma G16-POS (new,
     universal for a >= 43): with u = a-15+s = 15v,
     15^15 G16 = 16^(a-16) R16(a,s) - 16*15^(a-16) R15(a,s),
     R16 = 15^15 Q_16(a,u/15), R15 = 15^15 (s+1) Q_15(a,u/15),
     both degree 15 in s with integer coefficients P_i/S_i
     (deg_a <= 16 / <= 15).  For a >= 43, 16(15/16)^(a-16) <=
     16*15^27/16^27 (equality exactly at a=43) and S_i(a) > 0
     give c_i = 16^(a-16)P_i - 16*15^(a-16)S_i >=
     16^(a-16) E43_i/16^27, E43_i = 16^27 P_i - 16*15^27 S_i;
     S_i and E43_i have all-positive Taylor certificates at
     a = 43.

(iv) a in {20..42} (below the a0(16)=43 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {20..32}; a in {33..42} have band16 = 1, zero set
     {0,1}, and need shift 2 - the structural K8431 a=25 /
     K8437 a=27..32 / K8450 a=29..35 / K8451 a=31..39 precedent
     repeating on TEN slices (non-exception slices with nontrivial
     band below the base; the count grew 1 (K8428, a=21) -> 3
     (K8431, a=23..25) -> 4 (K8433, a=25..28) -> 6 (K8437,
     a=27..32) -> 7 (K8450, a=29..35) -> 9 (K8451, a=31..39) ->
     10 (here, a=33..42)).  26 small-a slices in total.

(v) a = 19 (exception row 3, third a=k+3 instance): p(w+2) all
     positive -> d_16(19,v) > 0 for v >= 2;  d_16(19,1) =
     -591928583661016842240000.

(vi) a = 18 (exception row 2): p(w+2) all positive ->
     d_16(18,v) > 0 for v >= 2;  d_16(18,1) =
     -45120145698500640768000.

(vii) a = 17 (exception row 1): p(w+3) all positive ->
     d_16(17,v) > 0 for v >= 3;  d_16(17,1) =
     -1534973196815106048000, d_16(17,2) =
     -528505508433545330688000.

Census (finite observation, corroborating): d_16 zero set matches
band16 exactly on a in [17,65) x v in [0,150] except the three
exception rows (derivation); the kit G5/G5X re-checks
a in [17,32) x v in [0,51] and a in [17,65) x v in [0,150].

## BANDWIDTH consumption and the k=17 peek (finite observation)

The K8437 BANDWIDTH census predicted w=3 for k in [14,17];
K8450 (T14-EXACT) proved the k=14 instance, K8451 (T15-EXACT)
the k=15 instance and this kit proves the k=16 instance: the
exception band is exactly {a=17, 18, 19}, and a=20 (k+4) is
clean.  The k=17 peek (G5 pins, finite observation - T17
candidate) shows w(17) = 3 as well, BUT with a NEW row shape:

    d_17(18,1) =  -67841902168418746368000 < 0    (a=k+1, v=1)
    d_17(18,2) =  -37210599001745649672192000 < 0 (a=k+1, v=2)
    d_17(19,1) =  -2348501308278665379840000 < 0  (a=k+2, v=1)
    d_17(19,2) =  -255190634416747329011712000 < 0 (a=k+2, v=2 NEG)
    d_17(20,1) =  -41800464857986089615360000 < 0 (a=k+3 NEG 4th)
    d_17(20,2) =   315532495188421944062902272000 > 0
    d_17(21,1) =   291907528030707127418880000 > 0 (a=k+4 clean)

The a=k+2 row has TWO negative points {1,2} at k=17 - the FIRST
break of the single-negative-point pattern that held for
k=10..16 (8 consecutive proven instances).  T17-EXACT will need
THREE exception rows (a=18,19,20) with the a=k+2 row carrying
{1,2}.  Finite observation, NOT a universal claim.

## Verification

`scripts/verify_t16exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~15.2 s, 92,773 checks, byte-identical re-run, output md5
ee6e38d0b1d823b60daf1fdff017db9d):

- G1-REG: engine regression; T-FACTOR t in {2..16} per-a complete
  (t=16 new, a >= 16); Q16 closed form vs K8406 Q_poly(a,16)
  bivariate complete grid (deg_a 16, deg_v 15 -> 17x16); Q15
  re-tie (K8451 table vs Q_poly(a,15)); K8423 Qstar(t=16) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T16 - s-substitution complete grid,
  Taylor certificates at a=18, exception (17,16) at s_min=15,
  full engine sign census a in [17,52) x v in [0,100), W16 > 0.
- G4-OUT: regime (iii) - PAIR-15-16, product inequality,
  s-decomposition (complete bivariate grids 17x16), P/S/E43
  identities, Taylor certificates at 43, exponential bound
  (equality pinned at a=43), main chain, B16 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 18: d_14
  has the K8450 a=15,16,17 exception rows), sub-ranges.
- G5-CENSUS: zero set exact match a in [17,32) x v in [0,51] +
  sparse; a=17/a=18/a=19 exception values; a=20 v=1 clean pin;
  k=17 census peek pins (T17 candidate incl. the a=k+2
  TWO-negative-point first break, w(17)=3).
- G5X-EXT: a in [17,65) x v in [0,150].
- G6-SMALL: a=17..42 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=33..42 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..16} + EXACT converse
  cross-tie k in {2..16} (k=16 skips a in {17,18,19}; k=15
  skips a in {16,17,18}; k=14 skips a in {15,16,17}, the K8450
  exception rows inside the range).

Tamper 10/10 fail-closed: band, q16lead, p0lead, tay-e43, tay-s,
engine-t16, d1716, e43id, b16coeff (1120 -> 1121), c16tt.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
