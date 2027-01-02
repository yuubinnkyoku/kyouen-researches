# Theorem T34-EXACT: complete zero set of d_34(0)|(a,v)

Fast lane, caps m4 row. Kit `caps-m4row-t34exact-20270102`.
This closes the t=0 column at k = 34: with K8409 (k=2), K8411
(k=3), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424 (k=8),
K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12), K8437
(k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455
(k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), K8473
(k=21), K8474 (k=22), K8475 (k=23), K8476 (k=24), K8477
(k=25), K8478 (k=26), K8481 (k=27), K8483 (k=28), K8484
(k=29), K8485 (k=30), K8486 (k=31), K8487 (k=32), K8488
(k=33), the column is now exactly resolved for all k <= 34.

## Theorem T34-EXACT (universal, hand proof)

For all integers a >= 35, v >= 0:

    d_34(0)|(a,v) = 0  <=>  0 <= v <= (a-35)//34   (band_34 = floor((a-35)/34))

and d_34(0)|(a,v) > 0 everywhere outside that band for a >= 42,
with EXACTLY SEVEN exception rows below, fully characterized:

    a = 35 (row 1, a=k+1, 30th consecutive a=k+1 instance, THREE
        negative points - the FOURTH EVER three-negative row of
        the t=0 column, after k=31's first, k=32's second and
        k=33's third; the depth-3 layer is a CONFIRMED repeating
        structure, depth3(34) = max(0, floor((2*34-29)/33)) = 1):
        d_34(35,1) = -137699161433602010089278089084985679555225190400000000 < 0;
        d_34(35,2) = -105428983020185238136397629646099360645317471858851840000000 < 0;
        d_34(35,3) = -135568650634136151715395915840510298261485192976080568320000000 < 0;
        d_34(35,v) > 0 for v >= 4.
    a = 36 (row 2, a=k+2, 26th two-negative a=k+2 row):
        d_34(36,1) = -23869032211898063690391820756491822637505776189440000000 < 0;
        d_34(36,2) = -31536507238524504059955104872369211101579047247219261440000000 < 0;
        d_34(36,v) > 0 for v >= 3.
    a = 37 (row 3, a=k+3, ELEVENTH EVER two-negative a=k+3 row):
        d_34(37,1) = -2994343573741196848071449103668182407826109827645440000000 < 0;
        d_34(37,2) = -6089020525049609140841674788857193509813576697775883550720000000 < 0;
        d_34(37,v) > 0 for v >= 3.
    a = 38 (row 4, a=k+4, FOURTH EVER a=k+4 two-negative row - the
        depth-2 block reaches a=k+4 for the fourth time, making
        a=35..38 the FOURTH EVER four-row depth-2 block, exactly the
        {1,2} wave law depth2(34) = floor((7*34-25)/47) =
        floor(213/47) = 4):
        d_34(38,1) = -285109819714795879042459525357434939843135441563811840000000 < 0;
        d_34(38,2) = -559338776732364564569840451451686953641718894581542341836800000000 < 0;
        d_34(38,v) > 0 for v >= 3.
    a = 39 (row 5, a=k+5, THIRTEENTH EVER single-negative a=k+5 row):
        d_34(39,1) = -20793607482483842742124870366478912738064363325646438400000000 < 0;
        d_34(39,v) > 0 for v >= 2.
    a = 40 (row 6, a=k+6, NINTH EVER single-negative a=k+6 row):
        d_34(40,1) = -1108420831031565144429795883753561399696868076996997939200000000 < 0;
        d_34(40,v) > 0 for v >= 2.
    a = 41 (row 7, a=k+7, THIRD EVER a=k+7 exception row - the
        seven-row band REPEATS at k=34 (w(34) = 7, bandwidth law
        floor(3*33/13) = floor(99/13) = 7, the THIRD seven-row
        band and THIRD CONSECUTIVE, after k=32's first and
        k=33's second); the interior shape repeats the
        k=31/32/33 shape a FOURTH time (depth-3 head + three-row
        depth-2 block + THREE consecutive single-negative rows
        a=k+5..k+7), confirming it as the STABLE w=7 shape):
        d_34(41,1) = -32992729313044252211183369072910274864274042139695697100800000000 < 0;
        d_34(41,v) > 0 for v >= 2.

The a=k+8 row is CLEAN: d_34(42,1) =
1007522627346872428271406123869332707582996783198723322675200000000 > 0
(pinned in G5).

So w(34) = 7, the THIRD seven-row exception band (third
consecutive), exactly as the k=34 census peek (39f5f3b2, finite
observation) forecast, and the band's internal shape repeats
k=31/32/33 for the fourth time.  All twelve exception values
v in {1,2} were pinned in advance by the k=34 peek; the depth-3
value d_34(35,3) is the FOURTH EVER depth-3 value of the t=0
column and is pinned here as a NEW pin (repo-wide search
confirms it was not previously published), two-path verified
in G5 (engine NumL sums vs independent W*Q polynomial
evaluation), with its sign independently re-derived by the G6
shift certificate at off=4 (the FOURTH EVER off=4 slice).

## THRESHOLD: a0(34) = 119, N = 85 exactly minimal

The out-regime certificate base is a >= 119 = a0(34), exactly
the K8422 THRESH-FLIP value (TWENTY-SEVENTH predictive
consumption; published bases 8/10/13/16/19/22/26/29/33/36/40/43/
47/51/55/59/63/67/71/75/79/84/88/92/96/101/105/110/114/119 =
a0(5..34); machine-confirmed by the exact integer check
34^(A-2) <= 33^(A-1) and 33^A < 34^(A-1), first holding at
A = 119, and A = 118 fails cond2; matches the K8488 outlook and
the 5c54cac8 long-term lane watch item).

N = 85 = a0(34) - 34 is machine-confirmed MINIMAL for the E_N
G-certificate: the G4 scan (E_N = 34^N P_i - 34 33^N S_i,
Newton certificate at base 117, all 34 rows) shows N = 85 is
the first all-nonneg pass, CONTINUING the k <= 33 pattern
N = a0(k) - k.  Failure table (finite observation, full dump in
output/t34_verification.json): the DEGENERATE SAME-ROW PAIR
RETURNS at k = 34 - both N = 84 and N = 83 fail ONLY on row
i = 33 (3 negative entries each), exactly as at k = 32 (both
N=77 and N=76 failed only on row 31) and unlike k = 33 (where
N = 80 failed alone on {32: 3} and the staircase resumed at
N = 79); N = 82 on {32: 4, 33: 3}; N = 81 on {31: 5, 32: 4,
33: 3}; N = 55 on rows 14..33 (250 negative entries over 20
rows).  The per-row counts follow the exact staircase
count(i) = 36 - i on the failing band of rows (N = 55: rows
14..33 carry 22, 21, ..., 3 negatives) - the same staircase law
shifted one row deeper and one count up from k=33's 35 - i
over rows 15..32, now spanning 20 rows.

## Proof structure

Same shape as the t20..t33 kits (TT-POS substitution ->
BRACKET-DECOMP -> PAIR inequality -> G-POS certificates ->
small-a polynomial closure), with every object recomputed at
run time (see the design note below):

    d_34 = NumL(34) - 34 NumL(33) + b_1 d_1 + ... + b_32 d_32
    (alternating binomial; NumL(0) = 0 identically).
    band_34 = (a-35)//34.

    (i) v <= band_34: DK-ZEROS k=34 + BOARD-ZEROS (NumL(t) = 0 for
        1 <= t <= 33; the six summands of NumL(34) each vanish with
        the vanishing factor index inside the product range - the
        summand-level mechanism is checked in G2).
    (ii) band_34 < v <= band_33: NumL(1..33) = 0 so d_34 =
        NumL(34) > 0 by TT-POS-T34.  The regime is first nonempty
        at a = 67 (band_33(67) = 1 > band_34(67) = 0).
    (iii) v >= band_33+1, a >= 119: d_34 = M_34 + B_34.
        B_34 (K8419 BRACKET-DECOMP, TWENTY-EIGHTH consumption) =
        561 d_32 + 11968 d_31 + 139128 d_30 + ... + 1088 d_1
        with the closed coefficient formula b_j = (k-j-1) C(k, k-j)
        verified against the B33 list (closed formula published in
        K8488; the explicit 31-value list is published HERE for the
        first time, machine-generated from the formula).  B_34 is
        the FIRST bracket containing d_32 (head coefficient
        bcoeff(34,32) = 561); the d_32 re-tie needs a >= 40 per
        K8487's a=33..39 exception rows (usage here is a >= 119,
        verified on-grid in G4).  PAIR-33-34:
        33(34v-m) - 34(33v-m) = m >= 0 gives 33^(a-34) (33v-a+34)
        W_34 >= 34^(a-34) W_33, hence M_34 >= W_33 G_34 /
        (34^(a-34)(s+1)) with s = 33v-a+33.  G34-POS: 33^33 G_34 =
        34^(a-34) R_34 - 34 33^(a-34) R_33' where R_34(a,s) =
        33^33 Q_34(a,(a-33+s)/33) and R_33'(a,s) = 33^33 (s+1)
        Q_33(a,(a-33+s)/33) have integer coefficient polynomials
        P_i (deg_a <= 34) and S_i (deg_a <= 33), both of s-degree
        33 (34 coefficients each side - the SIXTH consecutive
        k with both sides aligned, mult power 33 = divisor 33 =
        deg(Q_34)); at a >= 119, c_i = 34^(a-34) P_i -
        34 33^(a-34) S_i >= 34^(a-119) E119_i > 0 where
        E119_i = 34^85 P_i - 34 33^85 S_i, since the P-terms
        cancel exactly and 33^85 34^(a-119) <= 34^(a-34) with
        equality at a = 119.  S_i and E119_i carry all-nonneg
        Newton AND Taylor certificates at a = 119 (const > 0).
        So G_34 > 0 and M_34 >= 0 with equality exactly on the
        band, and d_34 > 0.
    (iv) a in {42..118} (below the base): per-a complete
        polynomial identities on v = 0..a+1 (a+2 points, complete
        for degree a) plus shift certificates: p(off+w) const>0
        and all-nonneg Newton AND Taylor for off = 1 (a=42..68,
        band_34 = 0), off = 2 (a=69..102, band_34 = 1, structural
        zeros {0,1}), off = 3 (a=103..118, band_34 = 2, structural
        zeros {0,1,2} - SIXTEEN band-2 slices below the base,
        vs FOURTEEN at k=33; slice counts 80 -> 84, matching the
        K8488 T34 outlook).
    (v) a = 36, 37, 38 (exception rows 2..4, two negative points
        each): p(off+3+w) all-positive beyond v = 2.
    (vi) a = 39, 40, 41 (exception rows 5..7, single negative):
        p(off+2+w) all-positive beyond v = 1.
    (vii) a = 35 (exception row 1, THREE negative points - the
        fourth off=4 slice): p(off+4+w) all-positive beyond
        v = 3, closing the fourth three-negative row by shift
        certificate.

TT-POS-T34: with s = 34v-(a-34), P_34(a,s) = 33^33 Q_34(a,
(a-34+s)/34) has integer coefficient polynomials C34_i with
deg_a <= 34 carrying all-nonneg Newton AND Taylor certificates
at base 36 = k+2 (const > 0), and the single a=35 exception row
is closed by the s_min = 33 all-positive certificate P_34(35,
33+w) (v=1 gives s=33).  T-FACTOR t=34 holds for all a >= 34
(exact division, deg 33, lead 3*34^34*(a-5)); the Q34
coefficient family does NOT extend below a = t (32/32 mismatch
rows for a in {2..33}, the t27-style finite observation).

S-SIDE CONVENTION (recorded at k=29, SIXTH consumption): the
(k-1)-side object of the G-decomposition is R_{k-1}'(s) =
(k-1)^(k-1) (s+1) Q_{k-1}(a, (a-(k-1)+s)/(k-1)) - the subst
mult power is the divisor k-1 itself (= 33 here), NOT
deg(Q_{k-1}) = 32.  At k=34 the mult power 33 also equals
deg(Q_34) = 33 (both sides s-degree 33, 34 integer coefficients
each); the bivariate identity grid (35 x 34 complete) re-derived
the convention with zero mismatches on the first run.

## M34 qualitative facts (finite observation)

M34 = NumL(34) - 34 NumL(33) has first-negative drift over
a in [35,118]: 1 (x22, a=35..56), 2 (x13, 57..69), 3 (x9,
70..78), 4 (x6, 79..84), 5 (x5, 85..89), 6 (x3, 90..92),
7 (x3, 93..95), 8 (x2, 96..97), 9 (x2, 98..99), 10 (x2,
100..101), then single rows 11, 12, 13, 14, 16, 17, 19, 21,
24, 28, 33, 40, 50, 66, 99, 190, 1737 (a=102..118).  The top
slice a=118 opens at v = 1737 - the drift series k=26..34 is
1986, 452, 251, 173, 542, 254, 1214, 326, 1737: the THIRD
reversal, and the SECOND-LARGEST opening of the whole series
after k=26's 1986; the opening jumps back OUTSIDE the
[200,700] probe window.  The window is negative at EVERY
point for a = 35..117 (501/501 over 83 rows, fully dirty -
vs 79 rows at k=33) while a=118 is CLEAN in the window
(0/501) - the clean-top-slice feature RETURNS at k=34 (it
was a k=32 one-off; k=33 was partial 375/501), so the
clean/partial/dirty top-slice pattern ALTERNATES rather than
persisting.  a >= 119 is clean by the G34-POS chain with
M34 = 0 exactly on the band (spot-gated).

Watch items for T35 (finite outlook, from the k=35 census
peeks of 39f5f3b2 and exact checks run in this session):
a0(35) = 123 (exact integer check: A=122 fails cond2; matches
the 5c54cac8 long-term lane watch item), NEXP expected
88 = a0(35)-35, band-2 slices below base 123 will be a=106..122
(SEVENTEEN slices, band_35 = (a-36)//35 - endpoint evaluated
directly per the c6440a81 lesson), w(35) = 7 with the SAME
interior shape (finite scan: 3-neg at a=36, 2-neg at 37..39,
single at 40..42, clean at 43 - the fourth consecutive
seven-row band), regime (ii) first nonempty at a = 69, B35 the
first bracket containing d_33 (head bcoeff(35,33) = 595,
re-tie a >= 41 per K8488's a=34..40 exception rows), S-side
mult power 34 = divisor, E_N scan base 121, and a0(36) = 128
as a continuing watch item (5c54cac8, exact check confirmed
in this session).

## Verification

`scripts/verify_t34exact.py`: stdlib only, deterministic,
fail-closed, byte-identical rerun.  8 gates ALL PASS:
67,016 checks in ~65 s; output md5 e018ef036d51e3b62978a557f59c93ea
(rerun-identical).

    G1-REG     1,787   engine regression (NumL(0), T1 form),
                        T-FACTOR t=34 per-a complete (deg 33,
                        lead 3*34^34*(a-5)), Q34 family deg_a <= 34
                        with 32/32 below-band mismatch rows,
                        THRESH-FLIP bases a0(5..33) + a0(34)=119
                        minimality
    G2-BAND      228   band_34 zeros, BOARD-ZEROS t in [1,33]
                        (1,482 board-zero checks), six-summand
                        vanishing mechanism
    G3-TTPOS   3,810   C34_i family + certificates (base 36),
                        exception (35,34) s_min=33, NumL(34) sign
                        census a in [35,70) x v in [0,100)
    G4-OUT     3,795   P/S families, 35x34 bivariate s-decomp
                        grid, S33/E119 certs at 119, E_N scan
                        (N=85 first pass, degenerate pair at
                        N=84/83, table in output json), exp
                        bound, PAIR + main chain, B34 two
                        paths, B33 list reproduction, d32 re-tie
    G5-CENSUS  1,089   zero set a in [35,50) x v in [0,52),
                        127 published peek pins + the NEW depth-3
                        pin d_34(35,3) (two-path + pinned
                        literal), sparse tall rows
    G5X-EXT   13,137   zero set a in [35,119) x v in [0,150] +
                        sparse (119, 123, 164)
    G6-SMALL   6,846   84 per-a complete identities (v=0..a+1)
                        + 84 shift certificates (Newton AND
                        Taylor), incl. the fourth off=4 slice
    G7-DKX    36,324   DK-ZEROS k in {1..34}, exact converse
                        cross-tie k in {14..34} with published
                        exception-row skips (k=34: a=35..41)

Tamper battery 10/10 detected: band, q34lead, engine (NumL
coefficient 4t1 -> 5t1), a0 (base 119 -> 118), nexp (E_N=85 ->
84 failure shape), excpin1 (new depth-3 pin d34(35,3) digit),
excpin2 (peek pin d34(37,2) digit), r33p (mult power 33 -> 32,
the S-side convention), bcoeff ((k-j-1) -> (k-j-2)), pair
(PAIR identity == m -> == m+1).

## Design note (same as the T28..T33 kits)

This verifier is a fresh from-first-principles implementation,
NOT a verbatim extension of verify_t33exact.py.  It contains
NO literal object tables: every object (Q34 family, C34, P34/S33,
E119, the 84 slice certificates, the B34 bracket coefficients) is
RECOMPUTED at run time from the engine by exact integer/Fraction
arithmetic, so there is no transcription surface between builder
and verifier.  The engine definition is byte-compatible with the
K8400..K8406 kit engine used by the t2..t33 kits.  Engine
equivalence to the published lineage is pinned in G5 against 127
published exact values (the 111 pins machine-spliced from the
published T33 kit source, PLUS the 16 k=34 census peek pins
machine-extracted from the published peek log 39f5f3b2,
including this theorem's own twelve peeked exception values and
the a=42 clean pin) PLUS the new depth-3 pin d_34(35,3) (not
previously published anywhere in the repo, repo-wide search;
two-path verified inside G5: engine NumL sums vs independent
W*Q polynomial evaluation).  The B33 bracket coefficient list
(closed formula published in K8488; the explicit list was not
previously published) is reproduced in G4 from literals
machine-generated from the closed formula, and is published
here for the first time.  Transcription-slip lesson APPLIED:
NO pin table was hand-typed - the 111 lineage pins were
machine-spliced from the published T33 kit source and the 16
k=34 pins machine-extracted from the published peek log; the
new pin literal is machine-generated by the builder from the
engine and cross-checked against the probe measurement.
Deterministic, fail-closed, stdlib only; byte-identical rerun.
