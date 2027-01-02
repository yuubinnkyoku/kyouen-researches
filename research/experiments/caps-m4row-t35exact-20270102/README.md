# Theorem T35-EXACT: complete zero set of d_35(0)|(a,v)

Fast lane, caps m4 row. Kit `caps-m4row-t35exact-20270102`.
This closes the t=0 column at k = 35: with K8409 (k=2), K8411
(k=3), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424 (k=8),
K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12), K8437
(k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455
(k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), K8473
(k=21), K8474 (k=22), K8475 (k=23), K8476 (k=24), K8477
(k=25), K8478 (k=26), K8481 (k=27), K8483 (k=28), K8484
(k=29), K8485 (k=30), K8486 (k=31), K8487 (k=32), K8488
(k=33), K8489 (k=34), the column is now exactly resolved for
all k <= 35.

## Theorem T35-EXACT (universal, hand proof)

For all integers a >= 36, v >= 0:

    d_35(0)|(a,v) = 0  <=>  0 <= v <= (a-36)//35   (band_35 = floor((a-36)/35))

and d_35(0)|(a,v) > 0 everywhere outside that band for a >= 43,
with EXACTLY SEVEN exception rows below, fully characterized:

    a = 36 (row 1, a=k+1, 31st consecutive a=k+1 instance, THREE
        negative points - the FIFTH EVER three-negative row of
        the t=0 column, after k=31's first, k=32's second,
        k=33's third and k=34's fourth; the depth-3 layer is a
        CONFIRMED repeating structure, depth3(35) = max(0,
        floor((2*35-29)/33)) = floor(41/33) = 1):
        d_35(36,1) = -10869946322788912944702696841119958953880662835200000000 < 0;
        d_35(36,2) = -12575371997431358665317054236814168524403494623798886400000000 < 0;
        d_35(36,3) = -26512260514416275867568952351013613167146834278473111961600000000 < 0;
        d_35(36,v) > 0 for v >= 4.
    a = 37 (row 2, a=k+2, 27th two-negative a=k+2 row):
        d_35(37,1) = -2005237082516032965658613613265521101171460774297600000000 < 0;
        d_35(37,2) = -4039776360131532283323575874930473789039984933438541004800000000 < 0;
        d_35(37,v) > 0 for v >= 3.
    a = 38 (row 3, a=k+3, TWELFTH EVER two-negative a=k+3 row):
        d_35(38,1) = -268425644301044448424740706782140632875376982989209600000000 < 0;
        d_35(38,2) = -853502425642213226036227876297953408720870436635974565888000000000 < 0;
        d_35(38,v) > 0 for v >= 3.
    a = 39 (row 4, a=k+4, FIFTH EVER a=k+4 two-negative row - the
        depth-2 block reaches a=k+4 for the fifth time, making
        a=36..39 the FIFTH EVER four-row depth-2 block, exactly the
        {1,2} wave law depth2(35) = floor((7*35-25)/47) =
        floor(220/47) = 4):
        d_35(39,1) = -27400516182585660548672652556915430247298554327465984000000000 < 0;
        d_35(39,2) = -95854411966117875740966415703926630960860028280487811219456000000000 < 0;
        d_35(39,v) > 0 for v >= 3.
    a = 40 (row 5, a=k+5, FOURTEENTH EVER single-negative a=k+5 row):
        d_35(40,1) = -2162766340363673775555082267361346270907869852277407744000000000 < 0;
        d_35(40,v) > 0 for v >= 2.
    a = 41 (row 6, a=k+6, TENTH EVER single-negative a=k+6 row):
        d_35(41,1) = -127896724413408827302980813909042700367670557579510022144000000000 < 0;
        d_35(41,v) > 0 for v >= 2.
    a = 42 (row 7, a=k+7, FOURTH EVER a=k+7 exception row - the
        seven-row band REPEATS at k=35 (w(35) = 7, bandwidth law
        floor(3*34/13) = floor(102/13) = 7, the FOURTH seven-row
        band and FOURTH CONSECUTIVE, after k=32's first, k=33's
        second and k=34's third); the interior shape repeats the
        k=32..34 shape a FIFTH time (depth-3 head + three-row
        depth-2 block + THREE consecutive single-negative rows
        a=k+5..k+7), confirming it as the STABLE w=7 shape):
        d_35(42,1) = -4750408074537101338152388598680369791925500725646109704192000000000 < 0;
        d_35(42,v) > 0 for v >= 2.

The a=k+8 row is CLEAN: d_35(43,1) =
32938778725947368719102583601668414239414416149682635931648000000000 > 0
(pinned in G5).

So w(35) = 7, the FOURTH seven-row exception band (fourth
consecutive), exactly as the k=35 census peek (39f5f3b2, finite
observation) forecast, and the band's internal shape repeats
k=32..34 for the fifth time.  All eleven exception values
v in {1,2} were pinned in advance by the k=35 peek; the depth-3
value d_35(36,3) is the FIFTH EVER depth-3 value of the t=0
column and is pinned here as a NEW pin (repo-wide search
confirms it was not previously published), two-path verified
in G5 (engine NumL sums vs independent W*Q polynomial
evaluation), with its sign independently re-derived by the G6
shift certificate at off=4 (the FIFTH EVER off=4 slice).

## THRESHOLD: a0(35) = 123, N = 88 exactly minimal

The out-regime certificate base is a >= 123 = a0(35), exactly
the K8422 THRESH-FLIP value (TWENTY-EIGHTH predictive
consumption; published bases 8/10/13/16/19/22/26/29/33/36/40/43/
47/51/55/59/63/67/71/75/79/84/88/92/96/101/105/110/114/119/123 =
a0(5..35); machine-confirmed by the exact integer check
35^(A-2) <= 34^(A-1) and 34^A < 35^(A-1), first holding at
A = 123, and A = 122 fails cond2; matches the K8489 outlook and
the 5c54cac8 long-term lane watch item).

N = 88 = a0(35) - 35 is machine-confirmed MINIMAL for the E_N
G-certificate: the G4 scan (E_N = 35^N P_i - 35 34^N S_i,
Newton certificate at base 121, all 35 rows) shows N = 88 is
the first all-nonneg pass, CONTINUING the k <= 34 pattern
N = a0(k) - k.  Failure table (finite observation, full dump in
output/t35_verification.json): the SOLO failure type RETURNS at
k = 35 - N = 87 fails ONLY on row i = 34 (3 negative entries),
exactly as at k = 33 (N = 80 failed alone on {32: 3}) and unlike
k = 34 (where the degenerate same-row pair N = 84 and N = 83
both failed only on row 33): the failure type alternates solo
(k=33) -> pair (k=34) -> solo (k=35); N = 86 on {33: 4, 34: 3};
N = 85 on {32: 5, 33: 4, 34: 3}; N = 55 on rows 14..34 (21 rows,
273 negative entries, counts 23, 22, ..., 3 - the staircase
count(i) = 37 - i, one row deeper and one count up from k=34's
36 - i over rows 14..33).  This table is consistent with the
single-scalar threshold mechanism published the same day as
K8490/K8491 (the failure table is determined by the scalar
r(N) = k^(N-1)/(k-1)^N; the k=32/k=34 degenerate pairs are the
usual final stall; the k=35 staircase count(i) = (k+2) - i =
37 - i matches their law exactly).

## Proof structure

Same shape as the t20..t34 kits (TT-POS substitution ->
BRACKET-DECOMP -> PAIR inequality -> G-POS certificates ->
small-a polynomial closure), with every object recomputed at
run time (see the design note below):

    d_35 = NumL(35) - 35 NumL(34) + b_1 d_1 + ... + b_33 d_33
    (alternating binomial; NumL(0) = 0 identically).
    band_35 = (a-36)//35.

    (i) v <= band_35: DK-ZEROS k=35 + BOARD-ZEROS (NumL(t) = 0 for
        1 <= t <= 34; the six summands of NumL(35) each vanish with
        the vanishing factor index inside the product range - the
        summand-level mechanism is checked in G2).
    (ii) band_35 < v <= band_34: NumL(1..34) = 0 so d_35 =
        NumL(35) > 0 by TT-POS-T35.  The regime is first nonempty
        at a = 69 (band_34(69) = 1 > band_35(69) = 0).
    (iii) v >= band_34+1, a >= 123: d_35 = M_35 + B_35.
        B_35 (K8419 BRACKET-DECOMP, TWENTY-NINTH consumption) =
        595 d_33 + ... + 1155 d_1 with the closed coefficient
        formula b_j = (k-j-1) C(k, k-j).  B_35 is the FIRST
        bracket containing d_33 (head coefficient
        bcoeff(35,33) = 595); the d_33 re-tie needs a >= 41 per
        K8488's a=34..40 exception rows (usage here is a >= 123,
        verified on-grid in G4).  PAIR-34-35:
        34(35v-m) - 35(34v-m) = m >= 0 gives 34^(a-35) (34v-a+35)
        W_35 >= 35^(a-35) W_34, hence M_35 >= W_34 G_35 /
        (35^(a-35)(s+1)) with s = 34v-a+34.  G35-POS: 34^34 G_35 =
        35^(a-35) R_35 - 35 34^(a-35) R_34' where R_35(a,s) =
        34^34 Q_35(a,(a-34+s)/34) and R_34'(a,s) = 34^34 (s+1)
        Q_34(a,(a-34+s)/34) have integer coefficient polynomials
        P_i (deg_a <= 35) and S_i (deg_a <= 34), both of s-degree
        34 (35 coefficients each side - the SEVENTH consecutive
        k with both sides aligned, mult power 34 = divisor 34 =
        deg(Q_35)); at a >= 123, c_i = 35^(a-35) P_i -
        35 34^(a-35) S_i >= 35^(a-123) E123_i > 0 where
        E123_i = 35^88 P_i - 35 34^88 S_i, since the P-terms
        cancel exactly and 34^88 35^(a-123) <= 35^(a-35) with
        equality at a = 123.  S_i and E123_i carry all-nonneg
        Newton AND Taylor certificates at a = 123 (const > 0).
        So G_35 > 0 and M_35 >= 0 with equality exactly on the
        band, and d_35 > 0.
    (iv) a in {43..122} (below the base): per-a complete
        polynomial identities on v = 0..a+1 (a+2 points, complete
        for degree a) plus shift certificates: p(off+w) const>0
        and all-nonneg Newton AND Taylor for off = 1 (a=43..70,
        band_35 = 0), off = 2 (a=71..105, band_35 = 1, structural
        zeros {0,1}), off = 3 (a=106..122, band_35 = 2, structural
        zeros {0,1,2} - SEVENTEEN band-2 slices below the base,
        vs SIXTEEN at k=34; slice counts 84 -> 87, matching the
        K8489 T35 outlook).
    (v) a = 37, 38, 39 (exception rows 2..4, two negative points
        each): p(off+3+w) all-positive beyond v = 2.
    (vi) a = 40, 41, 42 (exception rows 5..7, single negative):
        p(off+2+w) all-positive beyond v = 1.
    (vii) a = 36 (exception row 1, THREE negative points - the
        fifth off=4 slice): p(off+4+w) all-positive beyond
        v = 3, closing the fifth three-negative row by shift
        certificate.

TT-POS-T35: with s = 35v-(a-35), P_35(a,s) = 35^34 Q_35(a,
(a-35+s)/35) has integer coefficient polynomials C35_i with
deg_a <= 35 carrying all-nonneg Newton AND Taylor certificates
at base 37 = k+2 (const > 0), and the single a=36 exception row
is closed by the s_min = 34 all-positive certificate P_35(36,
34+w) (v=1 gives s=34).  T-FACTOR t=35 holds for all a >= 35
(exact division, deg 34, lead 3*35^35*(a-5)); the Q35
coefficient family does NOT extend below a = t (33/33 mismatch
rows for a in {2..34}, the t27-style finite observation).

S-SIDE CONVENTION (recorded at k=29, SEVENTH consumption): the
(k-1)-side object of the G-decomposition is R_{k-1}'(s) =
(k-1)^(k-1) (s+1) Q_{k-1}(a, (a-(k-1)+s)/(k-1)) - the subst
mult power is the divisor k-1 itself (= 34 here), NOT
deg(Q_{k-1}) = 33.  At k=35 the mult power 34 also equals
deg(Q_35) = 34 (both sides s-degree 34, 35 integer coefficients
each); the bivariate identity grid (36 x 35 complete) re-derived
the convention with zero mismatches on the first run.

## M35 qualitative facts (finite observation)

M35 = NumL(35) - 35 NumL(34) has first-negative drift over
a in [36,122]: the top slice a=122 opens at v = 345 - the drift
series k=26..35 is 1986, 452, 251, 173, 542, 254, 1214, 326,
1737, 345: the FOURTH reversal, and the opening returns INSIDE
the [200,700] probe window after k=34's window escape at
1737.  The window is negative at EVERY point for a = 36..121
(86 rows, 501/501, fully dirty - vs 83 rows at k=34) while
a=122 is PARTIAL in the window (356/501, the opening v=345
lies inside the window) - the k=32..35 run continues the
observed clean/partial/clean/partial sequence (finite
observation only; the 0315z m-opening series d755d411/f7bdecf4
shows this alternation is NOT a law beyond k=35, so no T36
prediction is made from it).  a >= 123
is clean by the G35-POS chain with M35 = 0 exactly on the band
(spot-gated).

Watch items for T36 (finite outlook, from the k=36..38 census
peeks of 39f5f3b2 and exact checks run in this session):
a0(36) = 128 (exact integer check: A=127 fails cond2; matches
the 5c54cac8 long-term lane watch item), NEXP expected
92 = a0(36)-36, band-2 slices below base 128 will be a=109..127
(NINETEEN slices, band_36 = (a-37)//36 - endpoint evaluated
directly per the c6440a81 lesson), w(36) = 8 - the FIRST EVER
eight-row band (bandwidth law floor(3*35/13) = floor(105/13) =
8), breaking the four-band w=7 run: finite scan rows a=37..44
negative, a=45 clean, with the w=8 shape = the stable w=7 shape
(depth-3 head + three-row depth-2 block) plus a FOURTH
consecutive single-negative row (a=41..44); the depth-3 value
d_36(37,3) is NOT yet pinned (needs measurement; it would be
the SIXTH EVER depth-3 value); the k=37/k=38 peeks also show
w=8 (k=38 with a FIVE-row depth-2 block, depth2(38) =
floor((7*38-25)/47) = 5 - the first depth2=5 of the wave law),
regime (ii) first nonempty at a = 71, B36 the first bracket
containing d_34 (head bcoeff(36,34) = 630, re-tie a >= 42 per
K8489's a=35..41 exception rows), S-side mult power 35 =
divisor, E_N scan base 126, and slice count 91 (a in [37,128)).

## Verification

`scripts/verify_t35exact.py`: stdlib only, deterministic,
fail-closed, byte-identical rerun.  8 gates ALL PASS:
68,934 checks in ~71 s; output md5 7e8aa061d73d424146c87d9244f4ba37
(rerun-identical).

    G1-REG     1,794   engine regression (NumL(0), T1 form),
                        T-FACTOR t=35 per-a complete (deg 34,
                        lead 3*35^35*(a-5)), Q35 family deg_a <= 35
                        with 33/33 below-band mismatch rows,
                        THRESH-FLIP bases a0(5..34) + a0(35)=123
                        minimality
    G2-BAND      222   band_35 zeros, BOARD-ZEROS t in [1,34]
                        (1,480 board-zero checks), six-summand
                        vanishing mechanism
    G3-TTPOS   3,819   C35_i family + certificates (base 37),
                        exception (36,35) s_min=34, NumL(35) sign
                        census a in [36,71) x v in [0,100)
    G4-OUT     3,876   P/S families, 36x35 bivariate s-decomp
                        grid, S34/E123 certs at 123, E_N scan
                        (N=88 first pass, SOLO at N=87, table in
                        output json), exp bound, PAIR + main
                        chain, B35 two paths, B34 list
                        reproduction, d33 re-tie
    G5-CENSUS  1,107   zero set a in [36,51) x v in [0,52),
                        145 published peek pins + the NEW depth-3
                        pin d_35(36,3) (two-path + pinned
                        literal), sparse tall rows (120, 200, 500)
    G5X-EXT   13,590   zero set a in [36,123) x v in [0,151] +
                        sparse (123, 127, 168)
    G6-SMALL   7,308   87 per-a complete identities (v=0..a+1)
                        + 87 shift certificates (Newton AND
                        Taylor), incl. the fifth off=4 slice
    G7-DKX    37,218   DK-ZEROS k in {1..35}, exact converse
                        cross-tie k in {14..35} with published
                        exception-row skips (k=35: a=36..42)

Tamper battery 10/10 detected: band, q35lead, engine (NumL
coefficient 4t1 -> 5t1), a0 (base 123 -> 122), nexp (E_N=88 ->
87 failure shape), excpin1 (new depth-3 pin d35(36,3) digit),
excpin2 (peek pin d35(38,2) digit), r34p (mult power 34 -> 33,
the S-side convention), bcoeff ((k-j-1) -> (k-j-2)), pair
(PAIR identity == m -> == m+1).

## Design note (same as the T28..T34 kits)

This verifier is a fresh from-first-principles implementation,
NOT a verbatim extension of verify_t34exact.py.  It contains
NO literal object tables: every object (Q35 family, C35, P35/S34,
E123, the 87 slice certificates, the B35 bracket coefficients) is
RECOMPUTED at run time from the engine by exact integer/Fraction
arithmetic, so there is no transcription surface between builder
and verifier.  The engine definition is byte-compatible with the
K8400..K8406 kit engine used by the t2..t34 kits.  Engine
equivalence to the published lineage is pinned in G5 against 145
published exact values (the 127 pins machine-spliced from the
published T34 kit source - the k=27..34 peek pins re-pinned by
the T28..T34 kits - PLUS the 18 k=35 census peek pins
machine-spliced from the published peek data of 39f5f3b2
(a=36..44, v in {1,2}), including this theorem's own eleven
peeked exception values and the a=43/a=44 clean pins) PLUS the
new depth-3 pin d_35(36,3) (not previously published anywhere in
the repo, repo-wide search; two-path verified inside G5: engine
NumL sums vs independent W*Q polynomial evaluation).  The B34
bracket coefficient list (closed formula published in K8489; the
explicit list was not previously published - 32 values, j=32..1,
head 561, tail 1088; the bcoeff(34,33) = 0 slot is the
structural reason B34's head is d_32) is reproduced in G4 from
literals machine-generated from the closed formula, and is
published here for the first time.  Transcription-slip lesson
APPLIED: NO pin table was hand-typed - the 127 lineage pins were
machine-spliced from the published T34 kit source and the 18
k=35 pins machine-spliced from the published peek data; the new
pin literal is machine-generated by the builder from the engine
and cross-checked against the probe measurement.
Deterministic, fail-closed, stdlib only; byte-identical rerun.
