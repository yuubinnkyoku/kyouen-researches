# Theorem T30-EXACT: complete zero set of d_30(0)|(a,v)

Fast lane, caps m4 row. Kit `caps-m4row-t30exact-20270102`.
This closes the t=0 column at k = 30: with K8409 (k=2), K8411
(k=3), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424 (k=8), K8426
(k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12), K8437 (k=13),
K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455 (k=17), K8461
(k=18), K8471 (k=19), K8472 (k=20), K8473 (k=21), K8474 (k=22),
K8475 (k=23), K8476 (k=24), K8477 (k=25), K8478 (k=26), K8481
(k=27), K8483 (k=28), K8484 (k=29), the column is now exactly
resolved for all k <= 30.

## Theorem T30-EXACT (universal, hand proof)

For all integers a >= 31, v >= 0:

    d_30(0)|(a,v) = 0  <=>  0 <= v <= (a-31)//30   (band_30 = floor((a-31)/30))

and d_30(0)|(a,v) > 0 everywhere outside that band for a >= 37,
with EXACTLY SIX exception rows below, fully characterized:

    a = 31 (row 1, a=k+1, 26th consecutive a=k+1 instance, TWO
        negative points):
        d_30(31,1) = -4594426752121262208735135527803331543040000000;
        d_30(31,2) = -670522653597322464899799174224526374778961920000000;
        d_30(31,v) > 0 for v >= 3.
    a = 32 (row 2, a=k+2, 22nd ever a=k+2 two-negative row):
        d_30(32,1) = -607040223316546240864823356234168553963520000000;
        d_30(32,2) = -145413148479628703013093300850640740953819709440000000;
        d_30(32,v) > 0 for v >= 3.
    a = 33 (row 3, a=k+3, SEVENTH EVER a=k+3 two-negative row, the
        K8481 k=30 peek pinned it in advance as a finite
        observation, now proven universally):
        d_30(33,1) = -57195946594373908212767228266138118620446720000000;
        d_30(33,2) = -17832602213345186994939274038883486842492656025600000000;
        d_30(33,v) > 0 for v >= 3.
    a = 34 (row 4, a=k+4, THIRTEENTH EVER a=k+4 negative row):
        d_30(34,1) = -3976973939406394857639128487217610604989644800000000 < 0;
        d_30(34,v) > 0 for v >= 2.
    a = 35 (row 5, a=k+5, NINTH EVER):
        d_30(35,1) = -198339279497934630458132921835456459106261401600000000 < 0;
        d_30(35,v) > 0 for v >= 2.
    a = 36 (row 6, a=k+6, FIFTH EVER a=k+6 negative row - the
        fourth was k=29's a=35, proven in K8484; the K8481 k=30
        peek pinned this in advance):
        d_30(36,1) = -5684189810643983684490835258111749140766523392000000000 < 0;
        d_30(36,v) > 0 for v >= 2.

The a=k+7 row is CLEAN: d_30(37,1) =
100516132076954789516605518222247751305861791744000000000 > 0
(pinned in G5).

So w(30) = 6, the FOURTH EVER six-row exception band (k=27, k=28,
k=29, k=30 consecutive), exactly as the K8481 k=30 peek forecast
(finite observation), with the same row shape as k=27..k=29: a
depth-2 block a=k+1..a=k+3 (all three rows two-negative) followed
by single-negative rows a=k+4, a=k+5, a=k+6.  depth2(30) = 3
matches the {1,2} wave law depth2(k) = floor((7k-25)/47):
floor(185/47) = 3, and w(30) = 6 matches the bandwidth law w(k) =
floor(3(k-1)/13) + [k in {9,18}]: floor(87/13) = 6.  The
T29-EXACT README's forward prediction ("the same six-row shape")
is confirmed universally.

## THRESHOLD: a0(30) = 101, N = 71 exactly minimal

The out-regime certificate base is a >= 101 = a0(30), exactly the
K8422 THRESH-FLIP value (TWENTY-THIRD predictive consumption;
published bases 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/
63/67/71/75/79/84/88/92/96/101 = a0(5..30); machine-confirmed by
the exact integer check 30^(A-2) <= 29^(A-1) and 29^A < 30^(A-1),
first holding at A = 101, and A = 100 fails cond2).

N = 71 = a0(30) - 30 is machine-confirmed MINIMAL for the E_N
G-certificate: the G4 scan (E_N = 30^N P_i - 30 29^N S_i, Newton
certificate at base 99, all 30 rows) shows N = 71 is the first
all-nonneg pass, CONTINUING the k <= 29 pattern N = a0(k) - k.
Failure table (finite observation, full dump in
output/t30_verification.json): N = 70 fails only on row i = 29
with 3 negative entries; N = 69 on {29: 3}; N = 68 on {28: 4,
29: 3}; N = 67 on {27: 5, 28: 4, 29: 3}; N = 55 on rows 18..29
(102 negative entries over 12 rows).  The per-row counts follow
the exact staircase count(i) = 32 - i on the failing band of rows
(N = 55: rows 18..29 carry 14, 13, 12, ..., 3 negatives), a
cleaner structure than any earlier kit showed.

## Proof structure

Same shape as the t20..t29 kits (TT-POS substitution ->
BRACKET-DECOMP -> PAIR inequality -> G-POS certificates ->
small-a polynomial closure), with every object recomputed at
run time (see the design note below):

    d_30 = NumL(30) - 30 NumL(29) + 435 NumL(28) - ... (alternating
    binomial; NumL(0) = 0 identically).  band_30 = (a-31)//30.

    (i) v <= band_30: DK-ZEROS k=30 + BOARD-ZEROS (NumL(t) = 0 for
        1 <= t <= 29; the six summands of NumL(30) each vanish with
        the vanishing factor index inside the product range - the
        summand-level mechanism is checked in G2).
    (ii) band_30 < v <= band_29: NumL(1..29) = 0 so d_30 =
        NumL(30) > 0 by TT-POS-T30.  The regime is first nonempty
        at a = 59 (band_29(59) = 1 > band_30(59) = 0).
    (iii) v >= band_29+1, a >= 101: d_30 = M_30 + B_30.
        B_30 (K8419 BRACKET-DECOMP, TWENTY-FOURTH consumption) =
        435 d_28 + 8120 d_27 + 82215 d_26 + 570024 d_25 + 2968875 d_24 +
        12214800 d_23 + 40970475 d_22 + 114457200 d_21 + 270405135 d_20 +
        546273000 d_19 + 951425475 d_18 + 1437118200 d_17 + 1890494775 d_16 +
        2171645280 d_15 + 2181340125 d_14 + 1916157600 d_13 + 1470384825 d_12 +
        983291400 d_11 + 570855285 d_10 + 286143000 d_9 + 122911425 d_8 +
        44787600 d_7 + 13656825 d_6 + 3420144 d_5 + 685125 d_4 + 105560 d_3 +
        11745 d_2 + 840 d_1
        with the closed coefficient formula
        b_j = (k-j-1) C(k, k-j) verified against the K8484-published
        B29 list.  B_30 is the FIRST bracket containing d_28; the
        d_28 re-tie needs a >= 35 per K8483's a=29..34 exception
        rows (usage here is a >= 101, verified on-grid in G4).
        PAIR-29-30: 29(30v-m) - 30(29v-m) = m >= 0 gives
        29^(a-30) (29v-a+30) W_30 >= 30^(a-30) W_29, hence
        M_30 >= W_29 G_30 / (29^(a-30)(s+1)) with s = 29v-a+29.
        G30-POS: 29^29 G_30 = 30^(a-30) R_30 - 30 29^(a-30) R_29'
        where R_30(a,s) = 29^29 Q_30(a,(a-29+s)/29) and
        R_29'(a,s) = 29^29 (s+1) Q_29(a,(a-29+s)/29) have integer
        coefficient polynomials P_i (deg_a <= 30) and S_i
        (deg_a <= 29); at a >= 101, c_i = 30^(a-30) P_i -
        30 29^(a-30) S_i >= 30^(a-101) E101_i > 0 where
        E101_i = 30^71 P_i - 30 29^71 S_i, since the P-terms cancel
        exactly and 30^(a-101) 29^71 <= 29^(a-30) with equality at
        a = 101.  S_i and E101_i carry all-nonneg Newton AND Taylor
        certificates at a = 101 (const > 0).
        So G_30 > 0 and M_30 >= 0 with equality exactly on the
        band, and d_30 > 0.
    (iv) a in {37..100} (below the base): per-a complete
        polynomial identities on v = 0..a+1 (a+2 points, complete
        for degree a) plus shift certificates: p(off+w) const>0
        and all-nonneg Newton AND Taylor for off = 1 (a=37..60,
        band_30 = 0), off = 2 (a=61..90, band_30 = 1, structural
        zeros {0,1}), off = 3 (a=91..100, band_30 = 2, structural
        zeros {0,1,2} - TEN band-2 slices below the base, vs
        EIGHT at k=29, SEVEN at k=28; slice counts 66 -> 70).
    (v) a = 31, 32, 33 (exception rows 1..3, two negative points
        each): p(off+3+w) all-positive beyond v = 2.
    (vi) a = 34, 35, 36 (exception rows 4..6, single negative):
        p(off+2+w) all-positive beyond v = 1.

TT-POS-T30: with s = 30v-(a-30), P_30(a,s) = 30^29 Q_30(a,
(a-30+s)/30) has integer coefficient polynomials C30_i with
deg_a <= 30 carrying all-nonneg Newton AND Taylor certificates
at base 32 = k+2 (const > 0), and the single a=31 exception row
is closed by the s_min = 29 all-positive certificate
P_30(31, 29+w) (v=1 gives s=29).  T-FACTOR t=30 holds for all
a >= 30 (exact division, deg 29, lead 3*30^30*(a-5)); the Q30
coefficient family does NOT extend below a = t (28/28 mismatch
rows for a in {2..29}, the t27-style finite observation).

S-SIDE CONVENTION (recorded at k=29, applied here unchanged):
the (k-1)-side object of the G-decomposition is R_{k-1}'(s) =
(k-1)^(k-1) (s+1) Q_{k-1}(a, (a-(k-1)+s)/(k-1)) - the subst
divisor power is the divisor k-1 itself (= 29 here), NOT
deg(Q_{k-1}).  The k=30 kit consumed the convention as-is and
the bivariate identity grid (31 x 30 complete) re-derived it with
zero mismatches on the first run.

## M30 qualitative facts (finite observation)

M30 = NumL(30) - 30 NumL(29) has first-negative drift over
a in [31,100]: 1 (x18, a=31..48), 2 (x12, 49..60), 3 (x7,
61..67), 4 (x6, 68..73), 5 (x3, 74..76), 6 (x3, 77..79),
7 (x2, 80,81), 8 (x2, 82,83), 9 (x2, 84,85), then single rows
10, 11, 12, 13, 15, 17, 19, 22, 26, 31, 38, 51, 74, 131, 542
(a=86..100).  The top slice a=100 opens at v = 542 - **the
opening SHRINK trend REVERSES at k = 30** (1986 at k=26, 452 at
k=27, 251 at k=28, 173 at k=29, 542 at k=30) while a0 keeps
growing (84 -> 88 -> 92 -> 96 -> 101); the k=26..29 monotone
shrink is broken by a jump of x3.1 over k=29.  The [200,700]
probe window is negative at EVERY point for a = 31..99 (501/501
over 69 rows, fully dirty - nearly DOUBLE k=29's 36 rows), and
a=100 is partial with 159/501 (the negatives start exactly at
v = 542, consistent with the drift).  a >= 101 is clean by the
G30-POS chain with M30 = 0 exactly on the band (spot-gated).
Watch items for T31: a0(31) = 105 (exact integer check run in
this session: A=104 fails cond2, A=105 holds both; to be
machine-confirmed by the T31 kit), band-2 slices below base 105
will be a=94..104, ELEVEN slices (band_31 = (a-32)//31), and the
M31 window probe matters if the reversal persists.

## Verification

`scripts/verify_t30exact.py`: stdlib only, deterministic,
fail-closed, byte-identical rerun.  8 gates ALL PASS:
58,767 checks in ~45 s; output md5 5bea502df769e9868fc7496a04d15c59
(rerun-identical).

    G1-REG     1,747   engine regression (NumL(0), T1 form),
                       T-FACTOR t=30 per-a complete (deg 29,
                       lead 3*30^30*(a-5)), Q30 family deg_a <= 30
                       with 28/28 below-band mismatch rows,
                       THRESH-FLIP bases a0(5..29) + a0(30)=101
                       minimality
    G2-BAND      252   band_30 zeros, BOARD-ZEROS t in [1,29],
                       six-summand vanishing mechanism
    G3-TTPOS   3,774   C30_i family + certificates (base 32),
                       exception (31,30) s_min=29, NumL(30) sign
                       census a in [31,66) x v in [0,100)
    G4-OUT     3,815   P/S families, 31x30 bivariate s-decomp
                       grid, S29/E101 certs at 101, E_N scan
                       (N=71 first pass, table in output json),
                       exp bound, PAIR + main chain, B30 two
                       paths, B29 list reproduction, d28 re-tie
    G5-CENSUS  1,055   zero set a in [31,46) x v in [0,51],
                       95 published peek pins, sparse tall rows
    G5X-EXT   11,023   zero set a in [31,101) x v in [0,150] +
                       sparse (101, 109, 155)
    G6-SMALL   4,935   70 per-a complete identities (v=0..a+1)
                       + 70 shift certificates (Newton AND
                       Taylor)
    G7-DKX    32,166   DK-ZEROS k in {1..30}, exact converse
                       cross-tie k in {14..30} with published
                       exception-row skips (k=30: a=31..36)

Tamper battery 10/10 detected: band, q30lead, engine (NumL
coefficient 4t1 -> 5t1), a0 (cond1 exponent slip), nexp (E_N=70
failure shape), excpin1 (d30(31,1) digit), excpin2 (d30(31,2)
digit), r29p ((s+1) -> (s+2) shift), bcoeff ((k-j-1) -> (k-j-2)),
pair (PAIR identity == m -> == m+1).

## Design note (same as the T28/T29 kits)

This verifier is a fresh from-first-principles implementation,
NOT a verbatim extension of verify_t29exact.py.  It contains
NO literal object tables: every object (Q30 family, C30, P30/S29,
E101, the 70 slice certificates, the B30 bracket coefficients) is
RECOMPUTED at run time from the engine by exact integer/Fraction
arithmetic, so there is no transcription surface between builder
and verifier.  The engine definition is byte-compatible with the
K8400..K8406 kit engine used by the t2..t29 kits.  Engine
equivalence to the published lineage is pinned in G5 against 95
published exact values (the K8478 k=27/k=28 peek pins and the
K8481 k=29..32 peek pins), which include this theorem's own ten
exception values and the a=37 clean pin; the PEEK_PINS table and
the docstring exception values were MACHINE-SPLICED from the
published T29 kit and the B29 bracket coefficient list published
in the K8484 README is reproduced from the closed formula in G4
( applying the T29 kit's transcription lesson: nothing
hand-copied, zero slips on first run).  Deterministic,
fail-closed, stdlib only; byte-identical rerun.
