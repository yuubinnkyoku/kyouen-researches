# caps-m4row-frontier-deep-20270101 (K8441 + K8442)

Deep census FRONTIER-DEEP plus the FRONT-DECOMP theorem
machinery for the near-diagonal sign frontier of the caps
m=4 row t=0 column. Fast lane, 2027-01-01 (1130z session).
The census parts are FINITE OBSERVATIONS; the theorem parts
(FRONT-DECOMP corollaries LEADFLIP-GEN and NOFRONT-V4) carry
explicit machine certificates. See the K-items for the exact
epistemic split.

## New results

1. CONJ-FRONT1 (K8440) strengthened: k_frontier(j,1) =
   ceil(13j/3)+1 confirmed 196/196 for j in [5, 200]
   (frontier k up to 867). Old: 26/26 for j <= 30.

2. v=2 law identified (was open in K8440):
   k_frontier(j,2) = (47j + e_{j mod 7})/7 with
   e = [28, 30, 25, 27, 29, 31, 26] (0-based, e[0] for
   j = 0 mod 7), with two exceptions: j = 1 gives 10, and
   j = 2 mod 7 with 16 <= j <= 51 uses e = 32 (a +1 bump at
   j = 16, 23, 30, 37, 44, 51). Confirmed 150/150 for
   j in [1, 150]. The slope is EXACTLY 47/7 (K8440's LSQ
   74/11 estimate is superseded). The bump disappears
   from j = 58 on.

3. CONJ-FRONT3 (K8440) REFUTED: the law
   ceil((33j+29)/2) fails first at j = 23 (observed 395,
   predicted 394) and matches only 34/140 points. The true
   structure is a slip law: k_frontier(j,3) = (33j + g_j)/2
   with g_j even on even j and odd on odd j, organised in
   ladder regimes
       (g_odd, g_even) = (29,30) j<=22, (31,30) 23..47,
       (31,32) 48..74, (33,32) 75..101, (33,34) 102..128,
       (35,34) 129..140
   i.e. single-parity slips +2 at j = 23, 48, 75, 102, 129
   (spacing 25, 27, 27, 27; parities odd, even, odd, even,
   odd). Confirmed 140/140 for j in [1, 140]. Asymptotic
   slope candidate 33/2 + 1/54 = 446/27; next slip predicted
   at j = 156 (even parity, g_even 34 -> 36).

4. NOFRONT-V4 (theorem, K8441): for j in [2, 6] and
   v in [4, 12] (45 slices) the slice d_k(0)|(k+j, v) >= 0
   for ALL k >= 10. Proof: explicit per-slice tail
   certificate (two-base dominance, A(j,v) <= 1500, checked
   exactly at a = A, 2A, 10A) + finite sweep to
   k = 8000..12000 with zero negative cells. Together with
   K8430 (j = 1) and TT-POS-4-12 (K8438) this closes the
   near-diagonal band v >= 4 for j <= 6.

5. FRONT-DECOMP (theorem machinery, K8441): on the diagonal
   a = k + j, for every v >= 1
       d_k(0)|(a,v) * S^{j+1} = k! * [ (v+1)^{a-4} * P_j(a,v)
                                     + v^{a-1} * Q_j(a,v) ]
   with S = v(v+1) and P_j, Q_j explicit polynomials in a of
   degree <= 2j+2 (rational coefficients; near-diagonal
   Stirling x Faulhaber symmetric functions). Interpolated
   exactly (Fractions) for j in {1,2,3}, v in [1,10] with
   5-point a-holdout + direct-engine cross-checks per slice;
   j = 1 matches the published K8430 J2-BIVAR bivariate
   closed form exactly (10/10 v-values, p_i_val = v^2 p_i,
   q_i_val = (v+1)^2 q_i).

6. LEADFLIP-GEN (theorem, K8441): the a-leading coefficient
   p_{2j+2}(v) of P_j is negative at v in {1,2,3} and
   positive for all real v >= 4, for j in {1,2,3,4}
   (machine certificate: the shift v = w+4 has all-positive
   coefficients; v-degrees 7, 9, 11, 13; p(4) = 96, 256,
   512, 4096/5). This explains the v-steepening of the
   frontier slopes (13/3, 47/7, 33/2+, infinity at v >= 4).

7. Mechanism observation (finite): the P_j sign-flip point
   equals the D-frontier in 75/75 samples (v=1 j in [5,60],
   v=2 j in [10,60], v=3 j in [5,40]); at all 225 boundary
   cells sign(P) = sign(D) and |W| < |U| (the (v+1)-base
   term dominates). CONJ-FRONT1 reduces to the polynomial
   sign claim P_j(a,1) < 0 iff a >= ceil(13j/3)+1+j.

8. Census hygiene: 528 scans, 723,271 cells, all 24,507
   zeros are in-band structural zeros (k <= floor((j-1)/v))
   with 0 formula mismatches, 0 monotonicity violations.

## Kit layout

    README.md                 this file
    MANIFEST.sha256           sha256 of every kit file
    scripts/engine.py         direct engine (published semantics)
    scripts/fastfront.py      O(j)-per-cell incremental evaluator
    scripts/validate_fast.py  identity + published-table validation
    scripts/census.py         deep sweeps -> merged census records
    scripts/interp.py         FRONT-DECOMP interpolation -> decomp_results
    scripts/certs.py          LEADFLIP-GEN + tail certificates
    scripts/mech.py           P-flip mechanism -> mech_results
    scripts/finalize.py       merges everything -> deep_census.json
    scripts/verify_deep.py    fail-closed verifier (G1..G11)
    output/deep_census.json   final merged census (528 scans, frontier
                              tables, law checks, per-scan records)
    output/decomp_results.json  FRONT-DECOMP slices + leading coeffs
    output/certs_results.json   LEADFLIP-GEN + eventual-pos certificates
    output/certs_ext.json       extended certificates j in [2,6] v in [4,12]
    output/mech_results.json    P-flip mechanism samples

The raw intermediate sweep files (deep_results.json, v1_ext.json,
v3_ext.json, vhi_ext.json) are regenerated deterministically by
scripts/census.py and are fully merged into deep_census.json
(per-scan records and frontier tables); they are not part of the
published kit.

## Verification

    cd scripts && python3 verify_deep.py

Gates G1..G11 ALL PASS (~29 s): G1 META, G2 BOUNDARY (dense
boundary subsample re-verified with d(k_f) < 0 and
d(k_f-1) >= 0, full re-scan of all None (v >= 4) slices,
direct-engine spot checks at 13 boundary cells), G3 CONJ1
(196 stored points), G4 CONJ3-REF (refutation re-checked at
j = 23, 25, 129), G5 LAW2 (150 points), G6 LAW3 (140
points), G7 ZEROS (in-band zero formula per scan), G8
DECOMP (interpolation + holdout + engine + K8430 match),
G9 CERTS (all certificates recomputed and matched), G10
MECH (8 recomputed mechanism tasks), G11 IDENT (fast
evaluator == direct engine exactly, incl. k = 521).
Tamper 8/8 exit 1.

Epistemic note: the frontier laws (items 1-3) are census
observations, not universal theorems. FRONT-DECOMP (item 5)
is verified machinery for j in {1,2,3} (and proved for j=1
via the K8430 match); its universal-j form is a conjecture.
LEADFLIP-GEN and NOFRONT-V4 (items 4, 6) are proved for the
stated (j, v) ranges by explicit exact-arithmetic
certificates, conditional on the FRONT-DECOMP slice
polynomiality that the kit verifies per slice. check.py/
build.py not run (PC unreachable, scheduled task). 11x11
empty board UNKNOWN. Verdicts NOT consumed.
