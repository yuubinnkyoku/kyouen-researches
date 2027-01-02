# Theorem T33-EXACT: complete zero set of d_33(0)|(a,v)

Fast lane, caps m4 row. Kit `caps-m4row-t33exact-20270102`.
This closes the t=0 column at k = 33: with K8409 (k=2), K8411
(k=3), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424 (k=8),
K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12), K8437
(k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455
(k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), K8473
(k=21), K8474 (k=22), K8475 (k=23), K8476 (k=24), K8477
(k=25), K8478 (k=26), K8481 (k=27), K8483 (k=28), K8484
(k=29), K8485 (k=30), K8486 (k=31), K8487 (k=32), the column
is now exactly resolved for all k <= 33.

## Theorem T33-EXACT (universal, hand proof)

For all integers a >= 34, v >= 0:

    d_33(0)|(a,v) = 0  <=>  0 <= v <= (a-34)//33   (band_33 = floor((a-34)/33))

and d_33(0)|(a,v) > 0 everywhere outside that band for a >= 41,
with EXACTLY SEVEN exception rows below, fully characterized:

    a = 34 (row 1, a=k+1, 29th consecutive a=k+1 instance, THREE
        negative points - the THIRD EVER three-negative row of
        the t=0 column, after k=31's first and k=32's second; the
        depth-3 layer is a CONFIRMED repeating structure, depth3(33)
        = max(0, floor((2*33-29)/33)) = 1):
        d_33(34,1) = -1788978335959246529113607692511465125749719040000000 < 0;
        d_33(34,2) = -905988477289383086644359120785596563192266191011840000000 < 0;
        d_33(34,3) = -655760850402115976331106139849389352567709121527152640000000 < 0;
        d_33(34,v) > 0 for v >= 4.
    a = 35 (row 2, a=k+2, 25th two-negative a=k+2 row):
        d_33(35,1) = -290781095626420259853613406708287997673492971520000000 < 0;
        d_33(35,2) = -251532826518858104870441080443614564182764540615720960000000 < 0;
        d_33(35,v) > 0 for v >= 3.
    a = 36 (row 3, a=k+3, TENTH EVER two-negative a=k+3 row):
        d_33(36,1) = -34102505699682716919326305748349181149206355640320000000 < 0;
        d_33(36,2) = -44059708691743906085464087089339014784612661850894499840000000 < 0;
        d_33(36,v) > 0 for v >= 3.
    a = 37 (row 4, a=k+4, THIRD EVER a=k+4 two-negative row - the
        depth-2 block reaches a=k+4 for the third time, making
        a=34..37 the THIRD EVER four-row depth-2 block, exactly the
        {1,2} wave law depth2(33) = floor((7*33-25)/47) =
        floor(206/47) = 4):
        d_33(37,1) = -3019225691894327374942121786638106540633262076723200000000 < 0;
        d_33(37,2) = -3097764515453849225880448602129920303723848292615847936000000000 < 0;
        d_33(37,v) > 0 for v >= 3.
    a = 38 (row 5, a=k+5, TWELFTH EVER single-negative a=k+5 row):
        d_33(38,1) = -202410407809991736557029220182841908993926277103616000000000 < 0;
        d_33(38,v) > 0 for v >= 2.
    a = 39 (row 6, a=k+6, EIGHTH EVER single-negative a=k+6 row):
        d_33(39,1) = -9598338949657097608246694194673826072724724427993907200000000 < 0;
        d_33(39,v) > 0 for v >= 2.
    a = 40 (row 7, a=k+7, SECOND EVER a=k+7 exception row - the
        seven-row band REPEATS at k=33 (w(33) = 7, bandwidth law
        floor(3*32/13) = floor(96/13) = 7, the second seven-row
        band after k=32's first); the interior shape repeats the
        k=31/32 shape a THIRD time (depth-3 head + three-row
        depth-2 block + THREE consecutive single-negative rows
        a=k+5..k+7), confirming it as the STABLE w=7 shape):
        d_33(40,1) = -206381977591274126886210741485391611327186368660399718400000000 < 0;
        d_33(40,v) > 0 for v >= 2.

The a=k+8 row is CLEAN: d_33(41,1) =
15328925421732234261646408411509388109323665515619129753600000000 > 0
(pinned in G5).

So w(33) = 7, the SECOND seven-row exception band, exactly as the
k=33 census peek (39f5f3b2, finite observation) forecast, and the
band's internal shape repeats k=31/k=32 for the third time.  All
twelve exception values v in {1,2} were pinned in advance by the
k=33 peek; the depth-3 value d_33(34,3) is the THIRD EVER depth-3
value of the t=0 column and is pinned here as a NEW pin (repo-wide
search confirms it was not previously published), two-path
verified in G5 (engine NumL sums vs independent W*Q polynomial
evaluation), with its sign independently re-derived by the G6
shift certificate at off=4 (the THIRD EVER off=4 slice).

## THRESHOLD: a0(33) = 114, N = 81 exactly minimal

The out-regime certificate base is a >= 114 = a0(33), exactly
the K8422 THRESH-FLIP value (TWENTY-SIXTH predictive
consumption; published bases 8/10/13/16/19/22/26/29/33/36/40/43/
47/51/55/59/63/67/71/75/79/84/88/92/96/101/105/110/114 =
a0(5..33); machine-confirmed by the exact integer check
33^(A-2) <= 32^(A-1) and 32^A < 33^(A-1), first holding at
A = 114, and A = 113 fails cond2; matches the K8487 outlook and
the 5c54cac8 long-term lane watch item).

N = 81 = a0(33) - 33 is machine-confirmed MINIMAL for the E_N
G-certificate: the G4 scan (E_N = 33^N P_i - 33 32^N S_i,
Newton certificate at base 112, all 33 rows) shows N = 81 is
the first all-nonneg pass, CONTINUING the k <= 32 pattern
N = a0(k) - k.  Failure table (finite observation, full dump in
output/t33_verification.json): N = 80 fails only on row i = 32
(3 negative entries) - the k=32 DEGENERATE SAME-ROW PAIR does
NOT repeat (at k=32 both N=77 and N=76 failed only on row 31;
here N = 79 already fails on {31: 4, 32: 3}, a strict staircase
again); N = 79 on {31: 4, 32: 3}; N = 78 on {30: 5, 31: 4,
32: 3}; N = 55 on rows 15..32 (207 negative entries over 18
rows).  The per-row counts follow the exact staircase
count(i) = 35 - i on the failing band of rows (N = 55: rows
15..32 carry 20, 19, ..., 3 negatives) - the same staircase law
shifted one row deeper and one count up from k=32's 34 - i over
rows 16..31, now spanning 18 rows.

## Proof structure

Same shape as the t20..t32 kits (TT-POS substitution ->
BRACKET-DECOMP -> PAIR inequality -> G-POS certificates ->
small-a polynomial closure), with every object recomputed at
run time (see the design note below):

    d_33 = NumL(33) - 33 NumL(32) + b_1 d_1 + ... + b_31 d_31
    (alternating binomial; NumL(0) = 0 identically).
    band_33 = (a-34)//33.

    (i) v <= band_33: DK-ZEROS k=33 + BOARD-ZEROS (NumL(t) = 0 for
        1 <= t <= 32; the six summands of NumL(33) each vanish with
        the vanishing factor index inside the product range - the
        summand-level mechanism is checked in G2).
    (ii) band_33 < v <= band_32: NumL(1..32) = 0 so d_33 =
        NumL(33) > 0 by TT-POS-T33.  The regime is first nonempty
        at a = 65 (band_32(65) = 1 > band_33(65) = 0).
    (iii) v >= band_32+1, a >= 114: d_33 = M_33 + B_33.
        B_33 (K8419 BRACKET-DECOMP, TWENTY-SEVENTH consumption) =
        528 d_31 + 10912 d_30 + 122760 d_29 + ... + 1023 d_1
        with the closed coefficient formula b_j = (k-j-1) C(k, k-j)
        verified against the B32 list (closed formula published in
        K8487; the explicit 30-value list is published HERE for the
        first time, machine-generated from the formula).  B_33 is
        the FIRST bracket containing d_31; the d_31 re-tie needs
        a >= 38 per K8486's a=32..37 exception rows (usage here is
        a >= 114, verified on-grid in G4).  PAIR-32-33:
        32(33v-m) - 33(32v-m) = m >= 0 gives 32^(a-33) (32v-a+33)
        W_33 >= 33^(a-33) W_32, hence M_33 >= W_32 G_33 /
        (33^(a-33)(s+1)) with s = 32v-a+32.  G33-POS: 32^32 G_33 =
        33^(a-33) R_33 - 33 32^(a-33) R_32' where R_33(a,s) =
        32^32 Q_33(a,(a-32+s)/32) and R_32'(a,s) = 32^32 (s+1)
        Q_32(a,(a-32+s)/32) have integer coefficient polynomials
        P_i (deg_a <= 33) and S_i (deg_a <= 32), both of s-degree
        32 (33 coefficients each side - the FIFTH consecutive
        k with both sides aligned, mult power 32 = divisor 32 =
        deg(Q_33)); at a >= 114, c_i = 33^(a-33) P_i -
        33 32^(a-33) S_i >= 33^(a-114) E114_i > 0 where
        E114_i = 33^81 P_i - 33 32^81 S_i, since the P-terms
        cancel exactly and 32^81 33^(a-114) <= 33^(a-33) with
        equality at a = 114.  S_i and E114_i carry all-nonneg
        Newton AND Taylor certificates at a = 114 (const > 0).
        So G_33 > 0 and M_33 >= 0 with equality exactly on the
        band, and d_33 > 0.
    (iv) a in {41..113} (below the base): per-a complete
        polynomial identities on v = 0..a+1 (a+2 points, complete
        for degree a) plus shift certificates: p(off+w) const>0
        and all-nonneg Newton AND Taylor for off = 1 (a=41..66,
        band_33 = 0), off = 2 (a=67..99, band_33 = 1, structural
        zeros {0,1}), off = 3 (a=100..113, band_33 = 2, structural
        zeros {0,1,2} - FOURTEEN band-2 slices below the base,
        vs THIRTEEN at k=32; slice counts 77 -> 80, matching the
        K8487 T33 outlook).
    (v) a = 35, 36, 37 (exception rows 2..4, two negative points
        each): p(off+3+w) all-positive beyond v = 2.
    (vi) a = 38, 39, 40 (exception rows 5..7, single negative):
        p(off+2+w) all-positive beyond v = 1.
    (vii) a = 34 (exception row 1, THREE negative points - the
        third off=4 slice): p(off+4+w) all-positive beyond
        v = 3, closing the third three-negative row by shift
        certificate.

TT-POS-T33: with s = 33v-(a-33), P_33(a,s) = 32^32 Q_33(a,
(a-33+s)/33) has integer coefficient polynomials C33_i with
deg_a <= 33 carrying all-nonneg Newton AND Taylor certificates
at base 35 = k+2 (const > 0), and the single a=34 exception row
is closed by the s_min = 32 all-positive certificate P_33(34,
32+w) (v=1 gives s=32).  T-FACTOR t=33 holds for all a >= 33
(exact division, deg 32, lead 3*33^33*(a-5)); the Q33
coefficient family does NOT extend below a = t (31/31 mismatch
rows for a in {2..32}, the t27-style finite observation).

S-SIDE CONVENTION (recorded at k=29, FIFTH consumption): the
(k-1)-side object of the G-decomposition is R_{k-1}'(s) =
(k-1)^(k-1) (s+1) Q_{k-1}(a, (a-(k-1)+s)/(k-1)) - the subst
mult power is the divisor k-1 itself (= 32 here), NOT
deg(Q_{k-1}) = 31.  At k=33 the mult power 32 also equals
deg(Q_33) = 32 (both sides s-degree 32, 33 integer coefficients
each); the bivariate identity grid (34 x 33 complete) re-derived
the convention with zero mismatches on the first run.

## M33 qualitative facts (finite observation)

M33 = NumL(33) - 33 NumL(32) has first-negative drift over
a in [34,113]: 1 (x21, a=34..54), 2 (x13, 55..67), 3 (x9,
68..76), 4 (x5, 77..81), 5 (x5, 82..86), 6 (x3, 87..89),
7 (x3, 90..92), 8 (x2, 93..94), then single rows 9, 10 (x2,
96..97), 11, 12, 13, 14, 15, 17, 19, 21, 25, 29, 34, 42, 54,
76, 124, 326 (a=95..113).  The top slice a=113 opens at
v = 326 - the drift series k=26..33 is 1986, 452, 251, 173,
542, 254, 1214, 326: after the k=32 second reversal (1214) the
opening FALLS BACK INSIDE the [200,700] probe window, so the
k=32 clean-top-slice feature was a ONE-OFF.  The window is
negative at EVERY point for a = 34..112 (501/501 over 79 rows,
fully dirty - vs 76 rows at k=32) while a=113 is PARTIAL
(375/501 - the opening at v=326 lies inside it).  a >= 114 is
clean by the G33-POS chain with M33 = 0 exactly on the band
(spot-gated).

Watch items for T34 (finite outlook scan run in this session):
a0(34) = 119 (exact integer check: A=118 fails cond2; matches
the 5c54cac8 long-term lane watch item), NEXP expected
85 = a0(34)-34, band-2 slices below base 119 will be a=103..118
(SIXTEEN slices, band_34 = (a-35)//34 - endpoint evaluated
directly per the c6440a81 lesson), w(34) = 7 with the SAME
interior shape (finite scan: 3-neg at a=35, 2-neg at 36..38,
single at 39..41, clean at 42 - the third consecutive
seven-row band), regime (ii) first nonempty at a = 67, B34 the
first bracket containing d_32 (re-tie a >= 40 per K8487's
a=33..39 exception rows), S-side mult power 33 = divisor,
E_N scan base 117, and a0(35) = 123 / a0(36) = 128 as
continuing watch items (5c54cac8).

## Verification

`scripts/verify_t33exact.py`: stdlib only, deterministic,
fail-closed, byte-identical rerun.  8 gates ALL PASS:
65,053 checks in ~61 s; output md5 58b5f23bae9119ae1f898d5d03aa77d3
(rerun-identical).

    G1-REG     1,771   engine regression (NumL(0), T1 form),
                       T-FACTOR t=33 per-a complete (deg 32,
                       lead 3*33^33*(a-5)), Q33 family deg_a <= 33
                       with 31/31 below-band mismatch rows,
                       THRESH-FLIP bases a0(5..32) + a0(33)=114
                       minimality
    G2-BAND      234   band_33 zeros, BOARD-ZEROS t in [1,32],
                       six-summand vanishing mechanism
    G3-TTPOS   3,801   C33_i family + certificates (base 35),
                       exception (34,33) s_min=32, NumL(33) sign
                       census a in [34,69) x v in [0,100)
    G4-OUT     3,984   P/S families, 34x33 bivariate s-decomp
                       grid, S32/E114 certs at 114, E_N scan
                       (N=81 first pass, table in output json),
                       exp bound, PAIR + main chain, B33 two
                       paths, B32 list reproduction, d31 re-tie
    G5-CENSUS  1,073   zero set a in [34,49) x v in [0,52),
                       111 published peek pins + the NEW depth-3
                       pin d_33(34,3) (two-path + pinned
                       literal), sparse tall rows
    G5X-EXT   12,533   zero set a in [34,114) x v in [0,150] +
                       sparse (114, 118, 159)
    G6-SMALL   6,280   80 per-a complete identities (v=0..a+1)
                       + 80 shift certificates (Newton AND
                       Taylor), incl. the third off=4 slice
    G7-DKX    35,377   DK-ZEROS k in {1..33}, exact converse
                       cross-tie k in {14..33} with published
                       exception-row skips (k=33: a=34..40)

Tamper battery 10/10 detected: band, q33lead, engine (NumL
coefficient 4t1 -> 5t1), a0 (base 114 -> 113), nexp (E_N=81 ->
80 failure shape), excpin1 (new depth-3 pin d33(34,3) digit),
excpin2 (peek pin d33(37,2) digit), r32p (mult power 32 -> 31,
the S-side convention), bcoeff ((k-j-1) -> (k-j-2)), pair
(PAIR identity == m -> == m+1).

## Design note (same as the T28..T32 kits)

This verifier is a fresh from-first-principles implementation,
NOT a verbatim extension of verify_t32exact.py.  It contains
NO literal object tables: every object (Q33 family, C33, P33/S32,
E114, the 80 slice certificates, the B33 bracket coefficients) is
RECOMPUTED at run time from the engine by exact integer/Fraction
arithmetic, so there is no transcription surface between builder
and verifier.  The engine definition is byte-compatible with the
K8400..K8406 kit engine used by the t2..t32 kits.  Engine
equivalence to the published lineage is pinned in G5 against 111
published exact values (the K8478 k=27/k=28 peek pins and the
K8481 k=29..32 peek pins machine-spliced from the published T32
kit source, PLUS the k=33 census peek pins machine-extracted from
the published peek log 39f5f3b2, including this theorem's own
twelve peeked exception values and the a=41 clean pin) PLUS the
new depth-3 pin d_33(34,3) (not previously published anywhere in
the repo, repo-wide search; two-path verified inside G5: engine
NumL sums vs independent W*Q polynomial evaluation).  The B32
bracket coefficient list (closed formula published in K8487; the
explicit list was not previously published) is reproduced in G4
from literals machine-generated from the closed formula, and is
published here for the first time.  Transcription-slip lesson
APPLIED: NO pin table was hand-typed - the 95 lineage pins were
machine-spliced from the published T32 kit source and the 16
k=33 pins machine-extracted from the published peek log; the
only newly typed literal is the v=3 value of a=34 (externally
cross-checked by the two-path G5 check).  Deterministic,
fail-closed, stdlib only; byte-identical rerun.
