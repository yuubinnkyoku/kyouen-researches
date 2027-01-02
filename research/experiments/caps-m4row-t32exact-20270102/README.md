# Theorem T32-EXACT: complete zero set of d_32(0)|(a,v)

Fast lane, caps m4 row. Kit `caps-m4row-t32exact-20270102`.
This closes the t=0 column at k = 32: with K8409 (k=2), K8411
(k=3), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424 (k=8),
K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12), K8437
(k=13), K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455
(k=17), K8461 (k=18), K8471 (k=19), K8472 (k=20), K8473
(k=21), K8474 (k=22), K8475 (k=23), K8476 (k=24), K8477
(k=25), K8478 (k=26), K8481 (k=27), K8483 (k=28), K8484
(k=29), K8485 (k=30), K8486 (k=31), the column is now exactly
resolved for all k <= 32.

## Theorem T32-EXACT (universal, hand proof)

For all integers a >= 33, v >= 0:

    d_32(0)|(a,v) = 0  <=>  0 <= v <= (a-33)//32   (band_32 = floor((a-33)/32))

and d_32(0)|(a,v) > 0 everywhere outside that band for a >= 40,
with EXACTLY SEVEN exception rows below, fully characterized:

    a = 33 (row 1, a=k+1, 28th consecutive a=k+1 instance, THREE
        negative points - the SECOND EVER three-negative row of
        the t=0 column, after k=31's first; the depth-3 layer is
        now a CONFIRMED REPEATING STRUCTURE, not a one-off):
        d_32(33,1) = -23851781550001329823304908318032433407590400000000;
        d_32(33,2) = -7984562161802558380956789873178757742503626014720000000;
        d_32(33,3) = -2764126910985497578258609206432854302777866127933440000000;
        d_32(33,v) > 0 for v >= 4.  The v=1/v=2 values were
        pinned in advance by the K8481 k=32 peek; the v=3 value
        is the SECOND EVER depth-3 value and is NEW to this kit
        (repo-wide search confirms it was not previously
        published); it is two-path verified in G5 and its sign
        is independently re-derived by the G6 off=4 shift
        certificate, consistent with the depth-3 wave law
        depth3(32) = floor(35/33) = 1 published by the census
        commits 9a006ad3/cb5036e7 (finite observation there,
        universal here).
    a = 34 (row 2, a=k+2, 24th ever a=k+2 two-negative row):
        d_32(34,1) = -3627151805706439005484397033176897610475110400000000;
        d_32(34,2) = -2050146876088805372773823735708253424644909202145280000000;
        d_32(34,v) > 0 for v >= 3.
    a = 35 (row 3, a=k+3, NINTH EVER a=k+3 two-negative row):
        d_32(35,1) = -396635190472373087019295722451903071139764633600000000;
        d_32(35,2) = -322880806419092070698667858484437717563892616900116480000000;
        d_32(35,v) > 0 for v >= 3.
    a = 36 (row 4, a=k+4, SECOND EVER a=k+4 two-negative row -
        the depth-2 block reaches a=k+4 for the second time,
        making a=33..36 the SECOND EVER four-row depth-2 block;
        exactly the {1,2} wave law depth2(32) = floor((7*32-25)/47)
        = floor(199/47) = 4):
        d_32(36,1) = -32535406051314630028490347508507702206972664217600000000;
        d_32(36,2) = -15215210947741587264469519743094313823051294860818513920000000;
        d_32(36,v) > 0 for v >= 3.
    a = 37 (row 5, a=k+5, ELEVENTH EVER single-negative a=k+5 row):
        d_32(37,1) = -1992630161119302957933251966450577138012211956940800000000 < 0;
        d_32(37,v) > 0 for v >= 2.
    a = 38 (row 6, a=k+6, SEVENTH EVER single-negative a=k+6 row):
        d_32(38,1) = -82529905588784007057266480278117702334545774038220800000000 < 0;
        d_32(38,v) > 0 for v >= 2.
    a = 39 (row 7, a=k+7, THE FIRST EVER a=k+7 exception row - at
        k <= 31 the a=k+7 row was always clean; w(32) = 7 is the
        FIRST EVER seven-row exception band, bandwidth law
        w(k) = floor(3(k-1)/13) + [k in {9,18}]: floor(93/13) = 7,
        ending the five-band six-row era k=27..31):
        d_32(39,1) = -972502056515653246872065560080533868972634565246976000000000 < 0;
        d_32(39,v) > 0 for v >= 2.

The a=k+8 row is CLEAN: d_32(40,1) =
195492567424941402494526000577057267827146922959831040000000000 > 0
(pinned in G5).

So w(32) = 7, the FIRST EVER seven-row exception band, exactly as
the K8481 k=32 peek forecast (finite observation), and the band's
internal shape REPEATS k=31's new shape (a depth-3 leading row
a=k+1, then a three-row depth-2 block a=k+2..k+4, then
single-negative rows) with ONE NEW FEATURE: the single-negative
tail now has THREE consecutive rows a=k+5..k+7 (k=31 had two),
which is what pushes the band from six to seven rows.  Both the
k=31 and k=32 shapes have depth2 = 4 and depth3 = 1 (wave laws
floor((7k-25)/47) and max(0, floor((2k-29)/33))), so the k=31
shape change is now confirmed as the STABLE shape at w=7, not a
transition.  This session's finite outlook scan (below) shows
k=33 repeats it too.

## THRESHOLD: a0(32) = 110, N = 78 exactly minimal

The out-regime certificate base is a >= 110 = a0(32), exactly
the K8422 THRESH-FLIP value (TWENTY-FIFTH predictive
consumption; published bases 8/10/13/16/19/22/26/29/33/36/40/43/
47/51/55/59/63/67/71/75/79/84/88/92/96/101/105/110 = a0(5..32);
machine-confirmed by the exact integer check 32^(A-2) <= 31^(A-1)
and 31^A < 32^(A-1), first holding at A = 110, and A = 109 fails
cond2; concurrently confirmed by the 0130z long-term lane kit,
commit 5c54cac8).

N = 78 = a0(32) - 32 is machine-confirmed MINIMAL for the E_N
G-certificate: the G4 scan (E_N = 32^N P_i - 32 31^N S_i,
Newton certificate at base 108, all 32 rows) shows N = 78 is
the first all-nonneg pass, CONTINUING the k <= 31 pattern
N = a0(k) - k.  Failure table (finite observation, full dump in
output/t32_verification.json): N = 77 fails only on row i = 31
(3 negative entries); N = 76 ALSO only {31: 3} - a NEW feature,
two consecutive N values failing on the same single top row
(k=31 had a strict staircase immediately); N = 75 on
{30: 4, 31: 3}; N = 74 on {29: 5, 30: 4, 31: 3}; N = 55 on
rows 16..31 (168 negative entries over 16 rows).  The per-row
counts follow the exact staircase count(i) = 34 - i on the
failing band of rows (N = 55: rows 16..31 carry 18, 17, ..., 3
negatives) - the same staircase law shifted one row deeper and
one count up from k=31's 33 - i over rows 17..30, now spanning
16 rows.

## Proof structure

Same shape as the t20..t31 kits (TT-POS substitution ->
BRACKET-DECOMP -> PAIR inequality -> G-POS certificates ->
small-a polynomial closure), with every object recomputed at
run time (see the design note below):

    d_32 = NumL(32) - 32 NumL(31) + b_1 d_1 + ... + b_30 d_30
    (alternating binomial; NumL(0) = 0 identically).
    band_32 = (a-33)//32.

    (i) v <= band_32: DK-ZEROS k=32 + BOARD-ZEROS (NumL(t) = 0 for
        1 <= t <= 31; the six summands of NumL(32) each vanish with
        the vanishing factor index inside the product range - the
        summand-level mechanism is checked in G2).
    (ii) band_32 < v <= band_31: NumL(1..31) = 0 so d_32 =
        NumL(32) > 0 by TT-POS-T32.  The regime is first nonempty
        at a = 63 (band_31(63) = 1 > band_32(63) = 0).
    (iii) v >= band_31+1, a >= 110: d_32 = M_32 + B_32.
        B_32 (K8419 BRACKET-DECOMP, TWENTY-SIXTH consumption) =
        b_30 d_30 + b_29 d_29 + ... + b_1 d_1 with the closed
        coefficient formula b_j = (k-j-1) C(k, k-j) verified
        against the K8486-published B31 list.  B_32 is the FIRST
        bracket containing d_30; the d_30 re-tie needs a >= 37
        per K8485's a=31..36 exception rows (usage here is
        a >= 110, verified on-grid in G4).  PAIR-31-32:
        31(32v-m) - 32(31v-m) = m >= 0 gives 31^(a-32) (31v-a+32)
        W_32 >= 32^(a-32) W_31, hence M_32 >= W_31 G_32 /
        (32^(a-32)(s+1)) with s = 31v-a+31.  G32-POS: 31^31 G_32 =
        32^(a-32) R_32 - 32 31^(a-32) R_31' where R_32(a,s) =
        31^31 Q_32(a,(a-31+s)/31) and R_31'(a,s) = 31^31 (s+1)
        Q_31(a,(a-31+s)/31) have integer coefficient polynomials
        P_i (deg_a <= 32) and S_i (deg_a <= 31), both of s-degree
        31 (32 coefficients each side - the fourth consecutive
        k with both sides aligned, mult power 31 = divisor 31 =
        deg(Q_32)); at a >= 110, c_i = 32^(a-32) P_i -
        32 31^(a-32) S_i >= 32^(a-110) E110_i > 0 where
        E110_i = 32^78 P_i - 32 31^78 S_i, since the P-terms
        cancel exactly and 31^78 32^(a-110) <= 32^(a-32) with
        equality at a = 110.  S_i and E110_i carry all-nonneg
        Newton AND Taylor certificates at a = 110 (const > 0).
        So G_32 > 0 and M_32 >= 0 with equality exactly on the
        band, and d_32 > 0.
    (iv) a in {40..109} (below the base): per-a complete
        polynomial identities on v = 0..a+1 (a+2 points, complete
        for degree a) plus shift certificates: p(off+w) const>0
        and all-nonneg Newton AND Taylor for off = 1 (a=40..64,
        band_32 = 0), off = 2 (a=65..96, band_32 = 1, structural
        zeros {0,1}), off = 3 (a=97..109, band_32 = 2, structural
        zeros {0,1,2} - THIRTEEN band-2 slices below the base,
        vs ELEVEN at k=31; slice counts 73 -> 77).  The
        thirteen-slice count matches the erratum c6440a81
        correction of the T31 kit's T32 outlook (originally
        published as TWELVE, a=98..109, off by one).
    (v) a = 34, 35, 36 (exception rows 2..4, two negative points
        each): p(off+3+w) all-positive beyond v = 2.
    (vi) a = 37, 38, 39 (exception rows 5..7, single negative):
        p(off+2+w) all-positive beyond v = 1.
    (vii) a = 33 (exception row 1, THREE negative points - the
        second off=4 slice): p(off+4+w) all-positive beyond
        v = 3, closing the second three-negative row by shift
        certificate.

TT-POS-T32: with s = 32v-(a-32), P_32(a,s) = 31^31 Q_32(a,
(a-32+s)/32) has integer coefficient polynomials C32_i with
deg_a <= 32 carrying all-nonneg Newton AND Taylor certificates
at base 34 = k+2 (const > 0), and the single a=33 exception row
is closed by the s_min = 31 all-positive certificate P_32(33,
31+w) (v=1 gives s=31).  T-FACTOR t=32 holds for all a >= 32
(exact division, deg 31, lead 3*32^32*(a-5)); the Q32
coefficient family does NOT extend below a = t (30/30 mismatch
rows for a in {2..31}, the t27-style finite observation).

S-SIDE CONVENTION (recorded at k=29, FOURTH consumption): the
(k-1)-side object of the G-decomposition is R_{k-1}'(s) =
(k-1)^(k-1) (s+1) Q_{k-1}(a, (a-(k-1)+s)/(k-1)) - the subst
mult power is the divisor k-1 itself (= 31 here), NOT
deg(Q_{k-1}) = 30.  At k=32 the mult power 31 also equals
deg(Q_32) = 31 (both sides s-degree 31, 32 integer coefficients
each); the bivariate identity grid (33 x 32 complete) re-derived
the convention with zero mismatches on the first run.

## M32 qualitative facts (finite observation)

M32 = NumL(32) - 32 NumL(31) has first-negative drift over
a in [33,109]: 1 (x20, a=33..52), 2 (x13, 53..65), 3 (x8,
66..73), 4 (x5, 74..78), 5 (x5, 79..83), 6 (x3, 84..86),
7 (x2, 87..88), 8 (x2, 89..90), 9 (x2, 91..92), then single
rows 10, 11, 12, 13, 14, 15, 17, 19, 22, 25, 29, 36, 45, 60,
88, 166, 1214 (a=93..109).  The top slice a=109 opens at
v = 1214 - the drift series k=26..32 is 1986, 452, 251, 173,
542, 254, 1214: the SECOND reversal, and the second-largest
opening in the observed series after k=26's one-off 1986.
The [200,700] probe window is negative at EVERY point for
a = 33..108 (501/501 over 76 rows, fully dirty - vs 72 rows at
k=31) while a=109 is CLEAN in the window (0/501 - the opening
at v=1214 lies beyond it, the FIRST top slice clean in the
scan window; at k=31 the top slice was partial 447/501).
a >= 110 is clean by the G32-POS chain with M32 = 0 exactly on
the band (spot-gated).

Watch items for T33 (finite outlook scan run in this session):
a0(33) = 114 (exact integer check: A=113 fails cond2, A=114
holds both; matches the 5c54cac8 long-term lane watch item),
NEXP expected 81 = a0(33)-33 (matches the long-term lane
prediction table), band-2 slices below base 114 will be
a=100..113 (band_33 = (a-34)//33, FOURTEEN slices), w(33) = 7
(bandwidth law floor(96/13) = 7 - the second seven-row band)
with the SAME interior shape as k=31/32 (finite scan: 3-neg at
a=34, 2-neg at 35..37, single at 38..40, clean at 41), regime
(ii) first nonempty at a = 65, and a0(34) = 119 / a0(35) = 123
/ a0(36) = 128 as continuing watch items (5c54cac8).

## Verification

`scripts/verify_t32exact.py`: stdlib only, deterministic,
fail-closed, byte-identical rerun.  8 gates ALL PASS:
63,128 checks in ~54 s; output md5 f9f4792066765f9f03bb3edb8690cf8d
(rerun-identical).

    G1-REG     1,764   engine regression (NumL(0), T1 form),
                       T-FACTOR t=32 per-a complete (deg 31,
                       lead 3*32^32*(a-5)), Q32 family deg_a <= 32
                       with 30/30 below-band mismatch rows,
                       THRESH-FLIP bases a0(5..31) + a0(32)=110
                       minimality
    G2-BAND      240   band_32 zeros, BOARD-ZEROS t in [1,31],
                       six-summand vanishing mechanism
    G3-TTPOS   3,792   C32_i family + certificates (base 34),
                       exception (33,32) s_min=31, NumL(32) sign
                       census a in [33,68) x v in [0,100)
    G4-OUT     3,966   P/S families, 33x32 bivariate s-decomp
                       grid, S31/E110 certs at 110, E_N scan
                       (N=78 first pass, table in output json),
                       exp bound, PAIR + main chain, B32 two
                       paths, B31 list reproduction, d30 re-tie
    G5-CENSUS  1,057   zero set a in [33,48) x v in [0,52),
                       95 published peek pins + the NEW depth-3
                       pin d_32(33,3) (two-path + pinned
                       literal), sparse tall rows
    G5X-EXT   12,080   zero set a in [33,110) x v in [0,150] +
                       sparse (110, 114, 155)
    G6-SMALL   5,852   77 per-a complete identities (v=0..a+1)
                       + 77 shift certificates (Newton AND
                       Taylor), incl. the second off=4 slice
    G7-DKX    34,377   DK-ZEROS k in {1..32}, exact converse
                       cross-tie k in {14..32} with published
                       exception-row skips (k=32: a=33..39)

Tamper battery 10/10 detected: band, q32lead, engine (NumL
coefficient 4t1 -> 5t1), a0 (base 110 -> 109), nexp (E_N=77
failure shape), excpin1 (new depth-3 pin d32(33,3) digit),
excpin2 (peek pin d32(36,2) digit), r31p (mult power 31 -> 30,
the S-side convention), bcoeff ((k-j-1) -> (k-j-2)), pair
(PAIR identity == m -> == m+1).

## Design note (same as the T28..T31 kits)

This verifier is a fresh from-first-principles implementation,
NOT a verbatim extension of verify_t31exact.py.  It contains
NO literal object tables: every object (Q32 family, C32, P32/S31,
E110, the 77 slice certificates, the B32 bracket coefficients) is
RECOMPUTED at run time from the engine by exact integer/Fraction
arithmetic, so there is no transcription surface between builder
and verifier.  The engine definition is byte-compatible with the
K8400..K8406 kit engine used by the t2..t31 kits.  Engine
equivalence to the published lineage is pinned in G5 against 95
published exact values (the K8478 k=27/k=28 peek pins and the
K8481 k=29..32 peek pins, machine-spliced from the published kit
sources, including this theorem's own twelve peeked exception
values and the a=40 clean pin) PLUS the new depth-3 pin
d_32(33,3) (not previously published anywhere in the repo,
repo-wide search; two-path verified inside G5: engine NumL sums
vs independent W*Q polynomial evaluation).  The B31 bracket
coefficient list published in K8486 (T31-EXACT README) is
reproduced from the closed formula in G4.  Transcription-slip
lesson APPLIED and recorded: the first G5 run caught TWO
hand-typing slips in the spliced k=27/k=28 pin literals
(d_28(33,2) and d_28(36,1), single-digit each); both were then
MACHINE-SPLICED from the published T31 kit source (byte-exact),
and the corrected table passes.  The only newly typed literal
in this kit is the v=3 value of a=33 (externally cross-checked
above).  Deterministic, fail-closed, stdlib only; byte-identical
rerun.
