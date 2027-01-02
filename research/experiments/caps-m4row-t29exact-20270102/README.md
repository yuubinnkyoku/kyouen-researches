# Theorem T29-EXACT: complete zero set of d_29(0)|(a,v)

Fast lane, caps m4 row. Kit `caps-m4row-t29exact-20270102`.
This closes the t=0 column at k = 29: with K8409 (k=2), K8411
(k=3), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424 (k=8), K8426
(k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12), K8437 (k=13),
K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455 (k=17), K8461
(k=18), K8471 (k=19), K8472 (k=20), K8473 (k=21), K8474 (k=22),
K8475 (k=23), K8476 (k=24), K8477 (k=25), K8478 (k=26), K8481
(k=27), K8483 (k=28), the column is now exactly resolved for all
k <= 29.

## Theorem T29-EXACT (universal, hand proof)

For all integers a >= 30, v >= 0:

    d_29(0)|(a,v) = 0  <=>  0 <= v <= (a-30)//29   (band_29 = floor((a-30)/29))

and d_29(0)|(a,v) > 0 everywhere outside that band for a >= 36,
with EXACTLY SIX exception rows below, fully characterized:

    a = 30 (row 1, a=k+1, 25th consecutive a=k+1 instance, TWO
        negative points):
        d_29(30,1) = -66471814936585234253389397351272022016000000;
        d_29(30,2) = -6396904327942207521654172629132212098301952000000;
        d_29(30,v) > 0 for v >= 3.
    a = 31 (row 2, a=k+2, 21st ever a=k+2 two-negative row):
        d_29(31,1) = -8152744426003545975014340202748838936576000000;
        d_29(31,2) = -1265438612788481923547698655986914163660161024000000;
        d_29(31,v) > 0 for v >= 3.
    a = 32 (row 3, a=k+3, SIXTH EVER a=k+3 two-negative row, the
        K8481 k=29 peek pinned it in advance as a finite
        observation, now proven universally):
        d_29(32,1) = -709411572016303257369025213150695109165056000000;
        d_29(32,2) = -133234608367292114085153353731650869751208476672000000;
        d_29(32,v) > 0 for v >= 3.
    a = 33 (row 4, a=k+4, TWELFTH EVER a=k+4 negative row):
        d_29(33,1) = -45069457008370072789396498610257528017125376000000 < 0;
        d_29(33,v) > 0 for v >= 2.
    a = 34 (row 5, a=k+5, EIGHTH EVER):
        d_29(34,1) = -1994050077257728700387147518215057979106918400000000 < 0;
        d_29(34,v) > 0 for v >= 2.
    a = 35 (row 6, a=k+6, FOURTH EVER a=k+6 negative row - the
        third was k=28's a=34, proven in K8483; the K8481 k=29
        peek pinned this in advance):
        d_29(35,1) = -42976439839212829380266790943470080264188723200000000 < 0;
        d_29(35,v) > 0 for v >= 2.

The a=k+7 row is CLEAN: d_29(36,1) =
1990187449783565163688207291458369283268227891200000000 > 0
(pinned in G5).

So w(29) = 6, the THIRD EVER six-row exception band (k=27, k=28,
k=29 consecutive), exactly as the K8481 k=29 peek forecast (finite
observation), with the same row shape as k=27 and k=28: a depth-2
block a=k+1..a=k+3 (all three rows two-negative) followed by
single-negative rows a=k+4, a=k+5, a=k+6.  depth2(29) = 3 matches
the {1,2} wave law depth2(k) = floor((7k-25)/47): floor(178/47) =
3, and w(29) = 6 matches the bandwidth law w(k) =
floor(3(k-1)/13) + [k in {9,18}]: floor(84/13) = 6.  The
T28-EXACT README's forward prediction ("T29-EXACT will need the
same six-row shape a=30..35") is confirmed universally.

## THRESHOLD: a0(29) = 96, N = 67 exactly minimal

The out-regime certificate base is a >= 96 = a0(29), exactly the
K8422 THRESH-FLIP value (TWENTY-SECOND predictive consumption;
published bases 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/
63/67/71/75/79/84/88/92/96 = a0(5..29); machine-confirmed by the
exact rational check 29^(A-2) <= 28^(A-1) and 28^A < 29^(A-1),
first holding at A = 96, and A = 95 fails cond2).

N = 67 = a0(29) - 29 is machine-confirmed MINIMAL for the E_N
G-certificate: the G4 scan (E_N = 29^N P_i - 29 28^N S_i, Newton
certificate at base 94, all 29 rows) shows N = 67 is the first
all-nonneg pass, CONTINUING the k <= 28 pattern N = a0(k) - k.
Failure table (finite observation, full dump in
output/t29_verification.json): N = 66 fails only on row i = 28
with 3 negative entries; N = 65 on rows {27: 4, 28: 3}; N = 64
on {26: 5, 27: 4, 28: 3}; N = 55 on rows 19..28 (73 negative
entries over 10 rows).

## Proof structure

Same shape as the t20..t28 kits (TT-POS substitution ->
BRACKET-DECOMP -> PAIR inequality -> G-POS certificates ->
small-a polynomial closure), with every object recomputed at
run time (see the design note below):

    d_29 = NumL(29) - 29 NumL(28) + 406 NumL(27) - ... (alternating
    binomial; NumL(0) = 0 identically).  band_29 = (a-30)//29.

    (i) v <= band_29: DK-ZEROS k=29 + BOARD-ZEROS (NumL(t) = 0 for
        1 <= t <= 28; the six summands of NumL(29) each vanish with
        the vanishing factor index inside the product range - the
        summand-level mechanism is checked in G2).
    (ii) band_29 < v <= band_28: NumL(1..28) = 0 so d_29 =
        NumL(29) > 0 by TT-POS-T29.  The regime is first nonempty
        at a = 57 (band_28(57) = 1 > band_29(57) = 0).
    (iii) v >= band_28+1, a >= 96: d_29 = M_29 + B_29.
        B_29 (K8419 BRACKET-DECOMP, TWENTY-THIRD consumption) =
        406 d_27 + 7308 d_26 + 71253 d_25 + 475020 d_24
        + 2375100 d_23 + 9364680 d_22 + 30045015 d_21
        + 80120040 d_20 + 180270090 d_19 + 345972900 d_18
        + 570855285 d_17 + 814366980 d_16 + 1008263880 d_15
        + 1085822640 d_14 + 1017958725 d_13 + 830334960 d_12
        + 588153930 d_11 + 360540180 d_10 + 190285095 d_9
        + 85842900 d_8 + 32776380 d_7 + 10450440 d_6
        + 2731365 d_5 + 570024 d_4 + 91350 d_3 + 10556 d_2
        + 783 d_1, with the closed coefficient formula
        b_j = (k-j-1) C(k, k-j) verified against the K8483-published
        B28 list.  B_29 is the FIRST bracket containing d_27; the
        d_27 re-tie needs a >= 34 per K8481's a=28..33 exception
        rows (usage here is a >= 96, verified on-grid in G4).
        PAIR-28-29: 28(29v-m) - 29(28v-m) = m >= 0 gives
        28^(a-29) (28v-a+29) W_29 >= 29^(a-29) W_28, hence
        M_29 >= W_28 G_29 / (28^(a-29)(s+1)) with s = 28v-a+28.
        G29-POS: 28^28 G_29 = 29^(a-29) R_29 - 29 28^(a-29) R_28'
        where R_29(a,s) = 28^28 Q_29(a,(a-28+s)/28) and
        R_28'(a,s) = 28^28 (s+1) Q_28(a,(a-28+s)/28) have integer
        coefficient polynomials P_i (deg_a <= 29) and S_i
        (deg_a <= 28); at a >= 96, c_i = 29^(a-29) P_i -
        29 28^(a-29) S_i >= 29^(a-96) E96_i > 0 where
        E96_i = 29^67 P_i - 29 28^67 S_i, since the P-terms cancel
        exactly and 29^(a-96) 28^67 >= 28^(a-29) with equality at
        a = 96.  S_i and E96_i carry all-nonneg Newton AND Taylor
        certificates at a = 96 (const > 0).
        So G_29 > 0 and M_29 >= 0 with equality exactly on the
        band, and d_29 > 0.
    (iv) a in {36..95} (below the base): per-a complete
        polynomial identities on v = 0..a+1 (a+2 points, complete
        for degree a) plus shift certificates: p(off+w) const>0
        and all-nonneg Newton AND Taylor for off = 1 (a=36..58,
        band_29 = 0), off = 2 (a=59..87, band_29 = 1, structural
        zeros {0,1}), off = 3 (a=88..95, band_29 = 2, structural
        zeros {0,1,2} - EIGHT band-2 slices below the base, vs
        SEVEN at k=28, SIX at k=27; slice counts 63 -> 66).
    (v) a = 30, 31, 32 (exception rows 1..3, two negative points
        each): p(off+3+w) all-positive beyond v = 2.
    (vi) a = 33, 34, 35 (exception rows 4..6, single negative):
        p(off+2+w) all-positive beyond v = 1.

TT-POS-T29: with s = 29v-(a-29), P_29(a,s) = 29^28 Q_29(a,
(a-29+s)/29) has integer coefficient polynomials C29_i with
deg_a <= 29 carrying all-nonneg Newton AND Taylor certificates
at base 31 = k+2 (const > 0), and the single a=30 exception row
is closed by the s_min = 28 all-positive certificate
P_29(30, 28+w) (v=1 gives s=28).  T-FACTOR t=29 holds for all
a >= 29 (exact division, deg 28, lead 3*29^29*(a-5)); the Q29
coefficient family does NOT extend below a = t (27/27 mismatch
rows for a in {2..28}, the t27-style finite observation).

S-SIDE CONVENTION (lesson recorded): the (k-1)-side object of
the G-decomposition is R_{k-1}'(s) = (k-1)^(k-1) (s+1)
Q_{k-1}(a, (a-(k-1)+s)/(k-1)) - the subst divisor power is the
divisor k-1 itself (= 28 here), NOT deg(Q_{k-1}).  An early
builder draft used 27^28-style powers (deg-based) and produced
a fully-mismatched bivariate grid; the corrected form is
re-derived at run time by the G4 grid (30 x 29 complete).

## M29 qualitative facts (finite observation)

M29 = NumL(29) - 29 NumL(28) has first-negative drift over
a in [30,95]: 1 (x17, a=30..46), 2 (x12, 47..58), 3 (x7,
59..65), 4 (x5, 66..70), 5 (x3, 71..73), 6 (x3, 74..76),
7 (x2, 77,78), 8 (x2, 79,80), 9, 10, 11, 12, 13, 15, 16, 19,
22, 26, 31, 40, 54, 83, 173 (a=81..95).  The top slice a=95
opens at v = 173 - the opening CONTINUES TO SHRINK across kits
(1986 at k=26, 452 at k=27, 251 at k=28, 173 at k=29) while a0
grows (84 -> 88 -> 92 -> 96).  The [200,700] probe window is
negative at EVERY point for a = 60..95 (501/501 over 36 rows,
fully dirty, the t20..t25 qualitative type).  a >= 96 is clean
by the G29-POS chain with M29 = 0 exactly on the band
(spot-gated).
Watch item for T30: a0(30) = 101 (exact integer check run in
the K8483 session; to be machine-confirmed by the T30 kit), so
if the opening shrink trend continues the M30 window probe will
matter even more; band-2 slices below base 101 will be a=91..100,
TEN slices.  (ERRATUM 0145z, same session: this line
originally read "a=88..100, THIRTEEN" - band_30(88..90)
= 1, not 2; the band-2 rows below 101 are exactly
a=91..100.)

## Verification

`scripts/verify_t29exact.py`: stdlib only, deterministic,
fail-closed, byte-identical rerun.  8 gates ALL PASS:
56,426 checks in ~49 s; output md5 e638745d827973dc66ce5baecb6b4eff
(rerun-identical).

    G1-REG     1,740   engine regression (NumL(0), T1 form),
                       T-FACTOR t=29 per-a complete (deg 28,
                       lead 3*29^29*(a-5)), Q29 family deg_a <= 29
                       with 27/27 below-band mismatch rows,
                       THRESH-FLIP bases a0(5..28) + a0(29)=96
                       minimality
    G2-BAND      234   band_29 zeros, BOARD-ZEROS t in [1,28],
                       six-summand vanishing mechanism
    G3-TTPOS   3,765   C29_i family + certificates (base 31),
                       exception (30,29) s_min=28, NumL(29) sign
                       census a in [30,65) x v in [0,100)
    G4-OUT     3,803   P/S families, 30x29 bivariate s-decomp
                       grid, S28/E96 certs at 96, E_N scan
                       (N=67 first pass, table in output json),
                       exp bound, PAIR + main chain, B29 two
                       paths, B28 list reproduction, d27 re-tie
    G5-CENSUS  1,055   zero set a in [30,45) x v in [0,51],
                       95 published peek pins, sparse tall rows
    G5X-EXT   10,419   zero set a in [30,96) x v in [0,150] +
                       sparse (96, 104, 150)
    G6-SMALL   4,455   66 per-a complete identities (v=0..a+1)
                       + 66 shift certificates (Newton AND
                       Taylor)
    G7-DKX    30,955   DK-ZEROS k in {1..29}, exact converse
                       cross-tie k in {14..29} with published
                       exception-row skips (k=29: a=30..35)

Tamper battery 10/10 detected: band, q29lead, engine (NumL
coefficient 4t1 -> 5t1), a0 (96 -> 97), nexp (67 -> 66),
excpin1 (d29(30,1) digit), excpin2 (d29(30,2) digit), r28p
((s+1) -> (s+2) shift), bcoeff ((k-j-1) -> (k-j-2)), pair
(PAIR identity == m -> == m+1).

## Design note (same as the T28 kit)

This verifier is a fresh from-first-principles implementation,
NOT a verbatim extension of verify_t28exact.py.  It contains
NO literal object tables: every object (Q29 family, C29, P29/S28,
E96, the 66 slice certificates, the B29 bracket coefficients) is
RECOMPUTED at run time from the engine by exact integer/Fraction
arithmetic, so there is no transcription surface between builder
and verifier.  The engine definition is byte-compatible with the
K8400..K8406 kit engine used by the t2..t28 kits.  Engine
equivalence to the published lineage is pinned in G5 against 95
published exact values (the K8478 k=27/k=28 peek pins and the
K8481 k=29..32 peek pins), which include this theorem's own ten
exception values and the a=36/37 clean pins; the B28 bracket
coefficient list published in the K8483 README is reproduced from
the closed formula in G4.  Transcription lesson (G5 pins earn
their keep): the hand-copied PEEK_PINS table initially carried
FOUR single-digit slips (k=27 a=31 v=2; k=27 a=32 v=1; k=30
a=32 v=1; k=31 a=33 v=1), all caught by the first G5 run; the
table was then machine-spliced from the published T28 kit and
re-verified.  Deterministic, fail-closed, stdlib only;
byte-identical rerun.
