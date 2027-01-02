# Theorem T31-EXACT: complete zero set of d_31(0)|(a,v)

Fast lane, caps m4 row. Kit `caps-m4row-t31exact-20270102`.
This closes the t=0 column at k = 31: with K8409 (k=2), K8411
(k=3), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424 (k=8),
K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12), K8437
(k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455
(k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), K8473
(k=21), K8474 (k=22), K8475 (k=23), K8476 (k=24), K8477
(k=25), K8478 (k=26), K8481 (k=27), K8483 (k=28), K8484
(k=29), K8485 (k=30), the column is now exactly resolved for
all k <= 31.

## Theorem T31-EXACT (universal, hand proof)

For all integers a >= 32, v >= 0:

    d_31(0)|(a,v) = 0  <=>  0 <= v <= (a-32)//31   (band_31 = floor((a-32)/31))

and d_31(0)|(a,v) > 0 everywhere outside that band for a >= 38,
with EXACTLY SIX exception rows below, fully characterized:

    a = 32 (row 1, a=k+1, 27th consecutive a=k+1 instance, THREE
        negative points - THE FIRST EVER three-negative row of the
        t=0 column; at k <= 30 every exception row of every k
        carried at most two negative points):
        d_31(32,1) = -326560315753767135523901850027483872624640000000;
        d_31(32,2) = -72209686643106734076273815431683423992304107520000000;
        d_31(32,3) = -7097906435645478145134348130006027499102609080320000000;
        d_31(32,v) > 0 for v >= 4.  The v=1/v=2 values were pinned
        in advance by the K8481 k=31 peek; the v=3 value was
        published in advance by the 0200z depth-3 wave census
        (commit 9a006ad3, finite observation) - this theorem
        UPGRADES that finite observation to a universal fact and
        the kit pins the published literal (independent engines,
        exact agreement).
    a = 33 (row 2, a=k+2, 23rd ever a=k+2 two-negative row):
        d_31(33,1) = -46349430017071113438599768701990449960714240000000;
        d_31(33,2) = -17078329207855172666905306377541862875939649617920000000;
        d_31(33,v) > 0 for v >= 3.
    a = 34 (row 3, a=k+3, EIGHTH EVER a=k+3 two-negative row):
        d_31(34,1) = -4712165646892042356042164103692346114598502400000000;
        d_31(34,2) = -2391044982437132257234360919838120111771328551321600000000;
        d_31(34,v) > 0 for v >= 3.
    a = 35 (row 4, a=k+4, FIRST EVER a=k+4 two-negative row - the
        depth-2 block reaches a=k+4 for the first time, making
        a=32..35 the FIRST EVER four-row depth-2 block; at k <= 30
        the a=k+4 row was always single-negative):
        d_31(35,1) = -356693749580533892391378886818049863348702412800000000;
        d_31(35,2) = -51400594696500451724454968274583371514301901491404800000000;
        d_31(35,v) > 0 for v >= 3.
    a = 36 (row 5, a=k+5, TENTH EVER single-negative a=k+5 row):
        d_31(36,1) = -19806933253754176077132701156622795757096167014400000000 < 0;
        d_31(36,v) > 0 for v >= 2.
    a = 37 (row 6, a=k+6, SIXTH EVER single-negative a=k+6 row):
        d_31(37,1) = -697379895535195313625807292450549246476479889408000000000 < 0;
        d_31(37,v) > 0 for v >= 2.

The a=k+7 row is CLEAN: d_31(38,1) =
334583547264402693468001778754436236106266574848000000000 > 0
(pinned in G5).

So w(31) = 6, the FIFTH consecutive six-row exception band
(k=27, 28, 29, 30, 31), exactly as the K8481 k=31 peek forecast
(finite observation), and - NEW STRUCTURE, not forecast by any
published peek - the band's internal shape changes at k=31:
a depth-3 leading row (a=k+1, three negative points) followed by
a THREE-row depth-2 block a=k+2..a=k+4 (all two-negative),
then single-negative rows a=k+5, a=k+6.  Counting rows with >= 2
negative points, the depth-2 block a=32..35 has FOUR rows - the
first ever four-row depth-2 block, exactly the {1,2} wave law
depth2(31) = floor((7*31-25)/47) = floor(192/47) = 4 (the wave
law's 3 -> 4 step lands at k=31 as forecast), and w(31) = 6
matches the bandwidth law w(k) = floor(3(k-1)/13) + [k in
{9,18}]: floor(90/13) = 6.  The 0200z depth-3 wave census
(commit 9a006ad3) observed depth3(31) = 1 finitely (count law
max(0, floor((2k-29)/33)), 86/86 hits k=5..90); this theorem
makes the k=31 instance universal.  k=31 is the simultaneous
onset of the four-row depth-2 block and the depth-3 layer -
both structural firsts proven universally in one theorem.

## THRESHOLD: a0(31) = 105, N = 74 exactly minimal

The out-regime certificate base is a >= 105 = a0(31), exactly
the K8422 THRESH-FLIP value (TWENTY-FOURTH predictive
consumption; published bases 8/10/13/16/19/22/26/29/33/36/40/43/
47/51/55/59/63/67/71/75/79/84/88/92/96/101/105 = a0(5..31);
machine-confirmed by the exact integer check 31^(A-2) <= 30^(A-1)
and 30^A < 31^(A-1), first holding at A = 105, and A = 104 fails
cond2).

N = 74 = a0(31) - 31 is machine-confirmed MINIMAL for the E_N
G-certificate: the G4 scan (E_N = 31^N P_i - 31 30^N S_i,
Newton certificate at base 103, all 31 rows) shows N = 74 is
the first all-nonneg pass, CONTINUING the k <= 30 pattern
N = a0(k) - k.  Failure table (finite observation, full dump in
output/t31_verification.json): N = 73 fails only on row i = 30
with 3 negative entries; N = 72 on {29: 4, 30: 3}; N = 71 on
{28: 5, 29: 4, 30: 3}; N = 70 on {27: 6, 28: 5, 29: 4, 30: 3};
N = 55 on rows 17..30 (133 negative entries over 14 rows).  The
per-row counts follow the exact staircase count(i) = 33 - i on
the failing band of rows (N = 55: rows 17..30 carry 16, 15, 14,
..., 3 negatives) - the same staircase law as k=30 (count(i) =
32 - i) shifted by one, now spanning 14 rows.

## Proof structure

Same shape as the t20..t30 kits (TT-POS substitution ->
BRACKET-DECOMP -> PAIR inequality -> G-POS certificates ->
small-a polynomial closure), with every object recomputed at
run time (see the design note below):

    d_31 = NumL(31) - 31 NumL(30) + 465 NumL(29) - ... (alternating
    binomial; NumL(0) = 0 identically).  band_31 = (a-32)//31.

    (i) v <= band_31: DK-ZEROS k=31 + BOARD-ZEROS (NumL(t) = 0 for
        1 <= t <= 30; the six summands of NumL(31) each vanish with
        the vanishing factor index inside the product range - the
        summand-level mechanism is checked in G2).
    (ii) band_31 < v <= band_30: NumL(1..30) = 0 so d_31 =
        NumL(31) > 0 by TT-POS-T31.  The regime is first nonempty
        at a = 61 (band_30(61) = 1 > band_31(61) = 0).
    (iii) v >= band_30+1, a >= 105: d_31 = M_31 + B_31.
        B_31 (K8419 BRACKET-DECOMP, TWENTY-FIFTH consumption) =
        465 d_29 + 8990 d_28 + 94395 d_27 + 679644 d_26 +
        3681405 d_25 + ... + 13020 d_2 + 899 d_1
        with the closed coefficient formula b_j = (k-j-1) C(k, k-j)
        verified against the K8485-published B30 list.  B_31 is
        the FIRST bracket containing d_29; the d_29 re-tie needs
        a >= 36 per K8484's a=30..35 exception rows (usage here is
        a >= 105, verified on-grid in G4).  PAIR-30-31:
        30(31v-m) - 31(30v-m) = m >= 0 gives 30^(a-31) (30v-a+31)
        W_31 >= 31^(a-31) W_30, hence M_31 >= W_30 G_31 /
        (31^(a-31)(s+1)) with s = 30v-a+30.  G31-POS: 30^30 G_31 =
        31^(a-31) R_31 - 31 30^(a-31) R_30' where R_31(a,s) =
        30^30 Q_31(a,(a-30+s)/30) and R_30'(a,s) = 30^30 (s+1)
        Q_30(a,(a-30+s)/30) have integer coefficient polynomials
        P_i (deg_a <= 31) and S_i (deg_a <= 30), both of s-degree
        30 (31 coefficients each - at k=30 both sides had
        s-degree 29; the (s+1) factor and deg(Q_31) = 30 keep the
        two sides aligned at k=31); at a >= 105, c_i =
        31^(a-31) P_i - 31 30^(a-31) S_i >= 31^(a-105) E105_i > 0
        where E105_i = 31^74 P_i - 31 30^74 S_i, since the
        P-terms cancel exactly and 31^74 30^(a-105) <= 31^(a-31)
        with equality at a = 105.  S_i and E105_i carry all-nonneg
        Newton AND Taylor certificates at a = 105 (const > 0).
        So G_31 > 0 and M_31 >= 0 with equality exactly on the
        band, and d_31 > 0.
    (iv) a in {38..104} (below the base): per-a complete
        polynomial identities on v = 0..a+1 (a+2 points, complete
        for degree a) plus shift certificates: p(off+w) const>0
        and all-nonneg Newton AND Taylor for off = 1 (a=38..62,
        band_31 = 0), off = 2 (a=63..93, band_31 = 1, structural
        zeros {0,1}), off = 3 (a=94..104, band_31 = 2, structural
        zeros {0,1,2} - ELEVEN band-2 slices below the base, vs
        TEN at k=30, EIGHT at k=29; slice counts 70 -> 73).
    (v) a = 33, 34, 35 (exception rows 2..4, two negative points
        each): p(off+3+w) all-positive beyond v = 2.
    (vi) a = 36, 37 (exception rows 5..6, single negative):
        p(off+2+w) all-positive beyond v = 1.
    (vii) a = 32 (exception row 1, THREE negative points - the
        first ever off=4 slice): p(off+4+w) all-positive beyond
        v = 3, closing the first three-negative row by shift
        certificate; the off=4 slice type is NEW to the kit
        family (k <= 30 kits used off in {1,2,3} only).

TT-POS-T31: with s = 31v-(a-31), P_31(a,s) = 31^30 Q_31(a,
(a-31+s)/31) has integer coefficient polynomials C31_i with
deg_a <= 31 carrying all-nonneg Newton AND Taylor certificates
at base 33 = k+2 (const > 0), and the single a=32 exception row
is closed by the s_min = 30 all-positive certificate P_31(32,
30+w) (v=1 gives s=30).  T-FACTOR t=31 holds for all a >= 31
(exact division, deg 30, lead 3*31^31*(a-5)); the Q31
coefficient family does NOT extend below a = t (29/29 mismatch
rows for a in {2..30}, the t27-style finite observation).

S-SIDE CONVENTION (recorded at k=29, THIRD consumption): the
(k-1)-side object of the G-decomposition is R_{k-1}'(s) =
(k-1)^(k-1) (s+1) Q_{k-1}(a, (a-(k-1)+s)/(k-1)) - the subst
mult power is the divisor k-1 itself (= 30 here), NOT
deg(Q_{k-1}) = 29.  At k=31 the mult power 30 also equals
deg(Q_31) = 30 (the P-side alignment noted above); the k=31 kit
consumed the convention as-is and the bivariate identity grid
(32 x 31 complete) re-derived it with zero mismatches on the
first run.

## M31 qualitative facts (finite observation)

M31 = NumL(31) - 31 NumL(30) has first-negative drift over
a in [32,104]: 1 (x19, a=32..50), 2 (x12, 51..62), 3 (x8,
63..70), 4 (x5, 71..75), 5 (x4, 76..79), 6 (x3, 80..82),
7 (x3, 83..85), 8 (x2, 86..87), then single rows 9, 10, 11
(x2, 90..91), 12, 14, 15, 17, 19, 22, 25, 30, 37, 48, 66,
105, 254 (a=88..104).  The top slice a=104 opens at v = 254 -
the k=30 opening REVERSAL (1986, 452, 251, 173, 542 for
k=26..30) was a ONE-OFF SPIKE: k=31 returns below k=30 (542 ->
254) but stays above k=29's 173, while a0 keeps growing
(84 -> 88 -> 92 -> 96 -> 101 -> 105).  The [200,700] probe
window is negative at EVERY point for a = 32..103 (501/501
over 72 rows, fully dirty - vs 69 rows at k=30) and a=104 is
partial with 447/501 (the negatives start exactly at v = 254,
consistent with the drift).  a >= 105 is clean by the G31-POS
chain with M31 = 0 exactly on the band (spot-gated).  Watch
items for T32: a0(32) = 110 (exact integer check run in this
session: A=109 fails cond2, A=110 holds both; concurrently
published as a dedicated confirmation kit by the 0130z
long-term lane, commit 5c54cac8), NEXP expected 78 =
a0(32)-32, band-2 slices below base 110 will be a=97..109
(band_32 = (a-33)//32, THIRTEEN slices; corrected 2027-01-02
from an erratum: the originally published forecast said
98..109/TWELVE, off by one), w(32) = 7 (bandwidth law
floor(93/13) = 7 - the six-row era ends, per this session's
outlook scan the shape is 3-neg at k+1, 2-neg at k+2..k+4,
single at k+5..k+7, clean at k+8), and a0(33) = 114 (A=113
fails cond2; also recorded as a watch item by the same
long-term lane kit).

## Verification

`scripts/verify_t31exact.py`: stdlib only, deterministic,
fail-closed, byte-identical rerun.  8 gates ALL PASS:
60,858 checks in ~48 s; output md5 d9e4b6a7b6ca7373f02228c221dc5b53
(rerun-identical).

    G1-REG     1,754   engine regression (NumL(0), T1 form),
                       T-FACTOR t=31 per-a complete (deg 30,
                       lead 3*31^31*(a-5)), Q31 family deg_a <= 31
                       with 29/29 below-band mismatch rows,
                       THRESH-FLIP bases a0(5..30) + a0(31)=105
                       minimality
    G2-BAND      246   band_31 zeros, BOARD-ZEROS t in [1,30],
                       six-summand vanishing mechanism
    G3-TTPOS   3,783   C31_i family + certificates (base 33),
                       exception (32,31) s_min=30, NumL(31) sign
                       census a in [32,67) x v in [0,100)
    G4-OUT     3,889   P/S families, 32x31 bivariate s-decomp
                       grid, S30/E105 certs at 105, E_N scan
                       (N=74 first pass, table in output json),
                       exp bound, PAIR + main chain, B31 two
                       paths, B30 list reproduction, d29 re-tie
    G5-CENSUS  1,057   zero set a in [32,47) x v in [0,52],
                       95 published peek pins + the depth-3
                       pin d_31(32,3) (two-path + published
                       literal), sparse tall rows
    G5X-EXT   11,476   zero set a in [32,105) x v in [0,150] +
                       sparse (105, 109, 155)
    G6-SMALL   5,329   73 per-a complete identities (v=0..a+1)
                       + 73 shift certificates (Newton AND
                       Taylor), incl. the first ever off=4 slice
    G7-DKX    33,324   DK-ZEROS k in {1..31}, exact converse
                       cross-tie k in {14..31} with published
                       exception-row skips (k=31: a=32..37)

Tamper battery 10/10 detected: band, q31lead, engine (NumL
coefficient 4t1 -> 5t1), a0 (cond2 exponent slip), nexp (E_N=73
failure shape), excpin1 (d31(32,1) digit), excpin2 (depth-3 pin
d31(32,3) digit), r30p (mult power 30 -> 29, the S-side
convention), bcoeff ((k-j-1) -> (k-j-2)), pair (PAIR identity
== m -> == m+1).

## Design note (same as the T28/T29/T30 kits)

This verifier is a fresh from-first-principles implementation,
NOT a verbatim extension of verify_t30exact.py.  It contains
NO literal object tables: every object (Q31 family, C31, P31/S30,
E105, the 73 slice certificates, the B31 bracket coefficients) is
RECOMPUTED at run time from the engine by exact integer/Fraction
arithmetic, so there is no transcription surface between builder
and verifier.  The engine definition is byte-compatible with the
K8400..K8406 kit engine used by the t2..t30 kits.  Engine
equivalence to the published lineage is pinned in G5 against 95
published exact values (the K8478 k=27/k=28 peek pins and the
K8481 k=29..32 peek pins, machine-spliced from the published T30
kit, including this theorem's own ten peeked exception values
and the a=38 clean pin) PLUS the depth-3 pin d_31(32,3) published
by the 0200z depth-3 wave census (commit 9a006ad3); the pin
literal is additionally two-path verified inside G5 (engine
NumL sums vs independent W*Q polynomial evaluation), and this
kit's engine and the census engine computed the value
independently with exact agreement.  The B30 bracket coefficient
list published in K8485 (T30-EXACT README) is reproduced from
the closed formula in G4.  Applying the machine-splice lesson:
the PEEK_PINS table and the docstring exception values were
MACHINE-SPLICED from the published T30 kit sources and the
published depth-3 census log; the only newly typed literals are
the v=3 value of a=32 (externally published, cross-checked
above) and the a=36/37 single-negative values (contained in the
K8481 k=31 peek pins).  First G5 run: zero slips, ALL PASS.
Deterministic, fail-closed, stdlib only; byte-identical rerun.
