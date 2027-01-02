# Theorem T28-EXACT: complete zero set of d_28(0)|(a,v)

Fast lane, caps m4 row. Kit `caps-m4row-t28exact-20270102`.
This closes the t=0 column at k = 28: with K8409 (k=2), K8411
(k=3), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424 (k=8), K8426
(k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12), K8437 (k=13),
K8450 (k=14), K8451 (k=15), K8452 (k=16), K8455 (k=17), K8461
(k=18), K8471 (k=19), K8472 (k=20), K8473 (k=21), K8474 (k=22),
K8475 (k=23), K8476 (k=24), K8477 (k=25), K8478 (k=26), K8481
(k=27), the column is now exactly resolved for all k <= 28.

## Theorem T28-EXACT (universal, hand proof)

For all integers a >= 29, v >= 0:

    d_28(0)|(a,v) = 0  <=>  0 <= v <= (a-29)//28   (band_28 = floor((a-29)/28))

and d_28(0)|(a,v) > 0 everywhere outside that band for a >= 35,
with EXACTLY SIX exception rows below, fully characterized:

    a = 29 (row 1, a=k+1, 24th consecutive a=k+1 instance, TWO
        negative points):
        d_28(29,1) = -989715255943223900667146872635260928000000;
        d_28(29,2) = -62738712745994630493734100411591400882176000000;
        d_28(29,v) > 0 for v >= 3.
    a = 30 (row 2, a=k+2, 20th ever a=k+2 two-negative row):
        d_28(30,1) = -112337494905528904031121776302387888128000000;
        d_28(30,2) = -11253115461010153832064732390612583235715072000000;
        d_28(30,v) > 0 for v >= 3.
    a = 31 (row 3, a=k+3, FIFTH EVER a=k+3 two-negative row, the
        K8478 k=28 peek pinned it in advance as a finite
        observation, now proven universally):
        d_28(31,1) = -8992230869242037574480280688182268264448000000;
        d_28(31,2) = -988468260957146014580226478845499979253940224000000;
        d_28(31,v) > 0 for v >= 3.
    a = 32 (row 4, a=k+4, ELEVENTH EVER a=k+4 negative row):
        d_28(32,1) = -518704255705474598865107769325433703628800000000 < 0;
        d_28(32,v) > 0 for v >= 2.
    a = 33 (row 5, a=k+5, SEVENTH EVER):
        d_28(33,1) = -20024506226224839047311374050416452540825600000000 < 0;
        d_28(33,v) > 0 for v >= 2.
    a = 34 (row 6, a=k+6, SECOND EVER a=k+6 negative row - the first
        was k=27's a=33, proven in K8481; the K8478 k=28 peek pinned
        this in advance):
        d_28(34,1) = -270806510691496645817292680067174165066547200000000 < 0;
        d_28(34,v) > 0 for v >= 2.

The a=k+7 row is CLEAN: d_28(35,1) =
30362752595259416780934301127946007396063641600000000 > 0
(pinned in G5).

So w(28) = 6, the SECOND EVER six-row exception band, exactly as
the K8478 k=28 peek forecast (finite observation), with the same
row shape as k=27: a depth-2 block a=k+1..a=k+3 (all three rows
two-negative) followed by single-negative rows a=k+4, a=k+5,
a=k+6.  depth2(28) = 3 matches the {1,2} wave law
depth2(k) = floor((7k-25)/47): floor(171/47) = 3, and w(28) = 6
matches the bandwidth law w(k) = floor(3(k-1)/13) + [k in {9,18}]:
floor(81/13) = 6.  The six-row run k=27..31 predicted by the
K8481 k=29..31 peeks continues; T29-EXACT will need the same
six-row shape (a=30..35), T31-EXACT the first FOUR-row depth-2
block, T32-EXACT the first SEVEN-row band.

## THRESHOLD: a0(28) = 92, N = 64 exactly minimal

The out-regime certificate base is a >= 92 = a0(28), exactly the
K8422 THRESH-FLIP value (TWENTY-FIRST predictive consumption;
published bases 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/
63/67/71/75/79/84/88/92 = a0(5..28); machine-confirmed by the
exact rational check 28^(A-2) <= 27^(A-1) and 27^A < 28^(A-1),
first holding at A = 92, and A = 91 fails).

N = 64 = a0(28) - 28 is machine-confirmed MINIMAL for the E_N
G-certificate: the G4 scan (E_N = 28^N P_i - 28 27^N S_i, Newton
certificate at base 90, all 28 rows) shows N = 64 is the first
all-nonneg pass, CONTINUING the k <= 27 pattern N = a0(k) - k.
Failure table (finite observation, full dump in
output/t28_verification.json): N = 63 fails only on row i = 27
with 3 negative entries; N = 62 fails on rows {26: 4, 27: 3};
N = 61 on {25: 3, 26: 4, 27: 3}; N = 55 on rows 20..27 (52
negative entries over 8 rows).  CORRECTION NOTE: an earlier
working (unpublished) session note recorded "E_N first passes at
N = 62, the N = a0(k)-k minimality pattern breaks at k = 28";
the machine scan shows this was a transcription artifact - the
pattern does NOT break.  Recorded here to prevent the false
"collapse" claim from ever being published.

## Proof structure

Same shape as the t20..t27 kits (TT-POS substitution ->
BRACKET-DECOMP -> PAIR inequality -> G-POS certificates ->
small-a polynomial closure), with every object recomputed at
run time (see the design note below):

    d_28 = NumL(28) - 28 NumL(27) + 378 NumL(26) - ... (alternating
    binomial; NumL(0) = 0 identically).  band_28 = (a-29)//28.

    (i) v <= band_28: DK-ZEROS k=28 + BOARD-ZEROS (NumL(t) = 0 for
        1 <= t <= 27; the six summands of NumL(28) each vanish with
        the vanishing factor index inside the product range - the
        summand-level mechanism is checked in G2).
    (ii) band_28 < v <= band_27: NumL(1..27) = 0 so d_28 =
        NumL(28) > 0 by TT-POS-T28.  The regime is first nonempty
        at a = 55 (band_27(55) = 1 > band_28(55) = 0).
    (iii) v >= band_27+1, a >= 92: d_28 = M_28 + B_28.
        B_28 (K8419 BRACKET-DECOMP, TWENTY-SECOND consumption) =
        378 d_26 + 6552 d_25 + 61425 d_24 + 393120 d_23
        + 1883700 d_22 + 7104240 d_21 + 21756735 d_20
        + 55255200 d_19 + 118107990 d_18 + 214741800 d_17
        + 334639305 d_16 + 449305920 d_15 + 521515800 d_14
        + 524190240 d_13 + 456326325 d_12 + 343586880 d_11
        + 223092870 d_10 + 124324200 d_9 + 59053995 d_8
        + 23680800 d_7 + 7911540 d_6 + 2162160 d_5 + 470925 d_4
        + 78624 d_3 + 9450 d_2 + 728 d_1, with the closed
        coefficient formula b_j = (k-j-1) C(k, k-j) verified against
        the K8481-published B27 list.  B_28 is the FIRST bracket
        containing d_26; the d_26 re-tie needs a >= 32 per K8478's
        a=27..31 exception rows (usage here is a >= 92, verified
        on-grid in G4).
        PAIR-27-28: 27(28v-m) - 28(27v-m) = m >= 0 gives
        27^(a-28) (27v-a+28) W_28 >= 28^(a-28) W_27, hence
        M_28 >= W_27 G_28 / (27^(a-28)(s+1)) with s = 27v-a+27.
        G28-POS: 27^27 G_28 = 28^(a-28) R_28 - 28 27^(a-28) R_27'
        where R_28(a,s) = 27^27 Q_28(a,(a-27+s)/27) and
        R_27'(a,s) = 27^27 (s+1) Q_27(a,(a-27+s)/27) have integer
        coefficient polynomials P_i (deg_a <= 28) and S_i
        (deg_a <= 27); at a >= 92, c_i = 28^(a-28) P_i -
        28 27^(a-28) S_i >= 28^(a-92) E92_i > 0 where
        E92_i = 28^64 P_i - 28 27^64 S_i, since the P-terms cancel
        exactly and 28^(a-92) 27^64 >= 27^(a-28) with equality at
        a = 92.  S_i and E92_i carry all-nonneg Newton AND Taylor
        certificates at a = 92 (const > 0; the E92_1 certificate
        has a zero top entry - deg_a 27 - which is harmless).
        So G_28 > 0 and M_28 >= 0 with equality exactly on the
        band, and d_28 > 0.
    (iv) a in {35..91} (below the base): per-a complete
        polynomial identities on v = 0..a+1 (a+2 points, complete
        for degree a) plus shift certificates: p(off+w) all-positive
        Newton AND Taylor for off = 1 (a=35..56, band_28 = 0),
        off = 2 (a=57..84, band_28 = 1, structural zeros {0,1}),
        off = 3 (a=85..91, band_28 = 2, structural zeros
        {0,1,2} - SEVEN band-2 slices below the base, vs SIX at
        k=27, FIVE at k=26; slice counts 60 -> 63).
    (v) a = 29, 30, 31 (exception rows 1..3, two negative points
        each): p(off+3+w) all-positive beyond v = 2.
    (vi) a = 32, 33, 34 (exception rows 4..6, single negative):
        p(off+2+w) all-positive beyond v = 1.

TT-POS-T28: with s = 28v-(a-28), P_28(a,s) = 28^27 Q_28(a,
(a-28+s)/28) has integer coefficient polynomials C28_i with
deg_a <= 28 carrying all-nonneg Newton AND Taylor certificates
at base 30 = k+2 (const > 0), and the single a=29 exception row
is closed by the s_min = 27 all-positive certificate
P_28(29, 27+w) (v=1 gives s=27).  T-FACTOR t=28 holds for all
a >= 28 (exact division, deg 27, lead 3*28^28*(a-5)); the Q28
coefficient family does NOT extend below a = t (26/26 mismatch
rows for a in {2..27}, the t27-style finite observation).

## M28 qualitative facts (finite observation)

M28 = NumL(28) - 28 NumL(27) has first-negative drift over
a in [29,91]: 1 (x17, a=29..45), 2 (x10, 46..55), 3 (x7,
56..62), 4 (x5, 63..67), 5 (x3, 68..70), 6 (x3, 71..73),
7 (x2, 74,75), 8, 9, 10, 10, 11, 13, 14, 16, 19, 22, 26, 32,
41, 58, 95, 251 (a=76..91).  The top slice a=91 opens at
v = 251 - the opening CONTINUES TO SHRINK across kits
(1986 at k=26, 452 at k=27, 251 at k=28) while a0 grows
(84 -> 88 -> 92).  The [200,700] probe window is negative at
EVERY point for a = 80..90 (501/501) and from v = 251 for
a = 91 (450/501): M28's negative region is contiguous and the
window is FULLY dirty, the t20..t25 qualitative type (like
M27, unlike M26's clean window).  a >= 92 is clean by the
G28-POS chain with M28 = 0 exactly on the band (spot-gated).
Watch item for T29: a0(29) = 96 and a0(30) = 101 (exact
integer checks run in this session; to be machine-confirmed by
the T29/T30 kits), so if the opening shrink trend continues the
M29 window probe will matter even more.

## Verification

`scripts/verify_t28exact.py`: stdlib only, deterministic,
fail-closed, byte-identical rerun.  8 gates ALL PASS:
54,350 checks in ~43 s; output md5 65d6ec29989f4649f0e4e1170e4a7b4d
(rerun-identical).

    G1-REG     1,730   engine regression, T-FACTOR t=28 per-a,
                       Q28 family (deg_a <= 28) + 26/26 mismatch,
                       THRESH-FLIP bases a0(5..28)
    G2-BAND      204   regime (i): band zeros, BOARD-ZEROS,
                       six-summand vanishing mechanism
    G3-TTPOS   3,756   C28_i family + certificates (base 30),
                       exception (29,28) s_min=27, NumL(28) sign
                       census a in [29,64) x v in [0,100)
    G4-OUT     3,853   P/S families, 29x28 bivariate s-decomp
                       grid, S28/E92 certs at 92, E_N scan
                       (N=64 first pass, table in output json),
                       exp bound, PAIR + main chain, B28 two
                       paths, B27 list reproduction, d26 re-tie
    G5-CENSUS  1,055   zero set a in [29,44) x v in [0,51],
                       95 published peek pins, sparse tall rows
    G5X-EXT    9,966   zero set a in [29,92) x v in [0,150] +
                       sparse (92, 100, 150)
    G6-SMALL   4,095   63 per-a complete identities (v=0..a+1)
                       + 63 shift certificates (Newton AND
                       Taylor)
    G7-DKX    29,691   DK-ZEROS k in {1..28}, exact converse
                       cross-tie k in {14..28} with published
                       exception-row skips

Tamper battery 10/10 detected: band, q28lead, engine (NumL
coefficient 4t1 -> 5t1), a0 (92 -> 93), nexp (64 -> 63),
excpin1 (d28(29,1) digit), excpin2 (d28(29,2) digit), r27p
((s+1) -> (s+2) shift), bcoeff ((k-j-1) -> (k-j-2)), pair
(PAIR identity == m -> == m+1).

## Design note (differs from the t20..t27 kit family)

This verifier is a fresh from-first-principles implementation,
NOT a verbatim extension of verify_t27exact.py (whose 1.16 MB
table bulk could not be fetched in this lane's environment; the
engine definition was instead taken byte-compatible from the
K8400..K8406 kit engine used by the t2..t27 kits).  It contains
NO literal object tables: every object (Q28 family, C28, P28/S28,
E92, the 63 slice certificates, the B28 bracket coefficients) is
RECOMPUTED at run time from the engine by exact integer/Fraction
arithmetic, so there is no transcription surface between builder
and verifier.  Engine equivalence to the published kit lineage is
pinned in G5 against 95 published exact values: the 15 k=27
peek pins (K8478), the 16 k=28 peek pins (K8478 - w(28) = 6
forecast, now proven), and the 64 k=29..32 peek pins (K8481); all
95 match exactly.  The K8481-published B27 coefficient list is
reproduced from the closed formula b_j = (k-j-1) C(k,k-j).  Two
local working-table literals that could not be traced to a
published source were replaced by engine-recomputed values
before publication ((28,36,2) in the k=28 pin list; the (27,35,2)
row was removed - the K8478 k=27 peek is 15 points and never
included it).  Gate grids were recomputed from the new degrees
(deg_a <= 28 -> 29 points) per the K8474/K8478 lesson, not
copied from the predecessor kit's numeric ranges.

11x11 empty board: UNKNOWN.  Verdicts NOT consumed.  WIN/LOSS
adjudication is the chain owner's prerogative.
