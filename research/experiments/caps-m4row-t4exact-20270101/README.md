# caps-m4row-t4exact-20270101 (K8413, fast lane)

Theorem T4-EXACT: complete zero set of d_4(0)|(a,v) for all a >= 6, v >= 0:

    d_4(0)|(a,v) = 0  <=>  0 <= v <= (a-5)//4,
    strictly positive outside that band.

This discharges the K8409 open task "general-k EXACT" for k=4: the
converse direction of K8406 DK-ZEROS for k=4 (no extra zeros beyond
the band), with the outside-band sign fully determined. Together with
K8409 (T2-EXACT) and K8411 (T3-EXACT), the t=0 column is now exactly
resolved for all k <= 4, proving the k <= 4 case of the K-EXACT-FIXED
pattern observed in the K8411 G7-KMAP census.

## Proof (hand, universal)

d_4(0)|(a,v) = NumL(4) - 4 NumL(3) + 6 NumL(2) - 4 NumL(1),
NumL(0) = 0. Three regimes; band := (a-5)//4, v1 := (a-4)//3 + 1
(the start of the t=3 positive region, T3-EXACT K8411).

(i) v <= band: DK-ZEROS k=4 (K8406). All four NumL vanish; for
    NumL(4) each of the six summands vanishes individually
    (v = 0 via tv factors; v >= 1 via j = 4v+4 in [4, a-1] for
    t1/t2 and j = 4v+4 in [1, a-1] for t3/t4, i = 4v in [0, a-1]
    for t5 and [0, a-2] for t6). d_4 = 0.

(ii) band < v < v1: NumL(1) = 0 (T1, K8404: v <= a-2), NumL(2) = 0
    (BOARD-ZEROS t=2, K8406: v <= (a-3)//2 >= v1-1), NumL(3) = 0
    (BOARD-ZEROS t=3: v <= (a-4)//3 = v1-1). So d_4 = NumL(4) > 0
    by TT-POSITIVITY-T18 t=4 (K8407, universal).

(iii) v >= v1: split d_4 = [NumL(4) - 4 NumL(3)] + [6 NumL(2)
    - 4 NumL(1)].

    Tail bracket >= 0, three sub-ranges:
      v <= (a-3)//2:  NumL(2) = NumL(1) = 0, bracket = 0;
      (a-3)//2 < v <= a-2: NumL(1) = 0, bracket = 6 NumL(2) >= 0;
      v >= a-1: K8409-method certificate. Pairing 2v-m >= 2(v-m)
      (m >= 0) gives prod(2v-m) >= 2^(a-2) prod(v-m), Q_2(v) > 0
      (increasing, Q_2(a-1) = 2(5a^2-31a+32) > 0), so
        6 NumL(2) - 4 NumL(1) >= 6 prod_{m=0}^{a-3}(v-m) B_4(v),
        B_4(v) := 2^(a-2) Q_2(v) - 2(a-5)(v-a+2),
      linear in v with slope (a-5)(12*2^(a-2) - 2) > 0, and
        B_4(a-1) = 2^(a-1)(5a^2-31a+32) - 2(a-5) >= 50a + 10 > 0
      (5a^2-31a+32 >= 26 and 2^(a-2) >= a for a >= 6).

    Main comparison: PAIR-43, 3(4v-m) - 4(3v-m) = m >= 0, all
    factors positive on v >= v1 (3v-m >= 3v1-a+5 >= 2), gives
      W_4 >= (4/3)^(a-4) W_3 / (3v-a+4),  3v-a+4 >= 1,
    hence (T-FACTOR K8406, NumL(t) = W_t Q_t)
      NumL(4) - 4 NumL(3) >= W_3 F_a(v) / (3^(a-4)(3v-a+4)),
      F_a(v) := 4^(a-4) Q_4(v) - 4*3^(a-4) Q_3(v)(3v-a+4).

    Lemma F-POS (new, universal): F_a(v) > 0 for all a >= 6 and
    all real v >= (a-3)/3. Substitute s = 3v-a+3 >= 0, u = a-3+s:
      27 F = 4^(a-4) R_4(a,s) - 4*3^(a-4) R_3(a,s),
      R_4 = 768(a-5)u^3 - 576((a-5)^2+2)u^2 + 288(a-4)((a-4)^2+2)u
            - 27(2a^4-32a^3+178a^2-436a+432),
      R_3 = [243(a-5)u^2 - 81(2a^2-15a+25)u
             + 54(a^3-9a^2+29a-33)](s+1),
    both cubic in s: R_4 = sum P_i(a) s^i, R_3 = sum S_i(a) s^i with
      P_3 = 768(a-5),            S_3 = 243(a-5),
      P_2 = 1728a^2-12672a+19008, S_2 = 324a^2-2430a+4050,
      P_1 = 1440a^3-13824a^2+38592a-31104,
      S_1 = 135a^3-1134a^2+2700a-1377,
      P_0 = 426a^4-4992a^3+19962a^2-31428a+14256,
      S_0 = 135a^3-1458a^2+5373a-6642.
    For a >= 6, (3/4)^(a-4) <= 9/16 and S_i(a) > 0 (all-positive
    Taylor certificates at a=6), so each s-coefficient of 27F
    satisfies c_i >= 4^(a-4) [P_i - (9/4) S_i] = 4^(a-4) E_i / 4
    with E_i = 4 P_i - 9 S_i, and E_i again has an all-positive
    Taylor certificate at a = 6:
      E_3 = 885(a-5),
      E_2 = 3996(a-6)^2 + 19134(a-6) + 10530,
      E_1 = 4545(a-6)^3 + 36720(a-6)^2 + 79848(a-6) + 26865,
      E_0 = 1704(a-6)^4 + 19713(a-6)^3 + 79740(a-6)^2
            + 126063(a-6) + 52164.
    All Taylor coefficients positive -> S_i, E_i > 0 for all real
    a >= 6 -> every c_i > 0 -> 27F > 0 for all s >= 0. QED

    Hence NumL(4) - 4 NumL(3) > 0 (W_3 > 0 on v >= v1) and d_4 > 0.

## Kit contents

- scripts/verify_t4exact.py: stdlib-only, exact integer/Fraction,
  deterministic, fail-closed. 7 gates, ALL PASS in ~1.1 s,
  43,992 checks:
  - G1-REG (4,707): engine regression (NumL(0) = 0; T1 closed form;
    T-FACTOR product forms NumL(t) = W_t Q_t for t in {2,3,4} as
    per-a polynomial identities, a+1 points vs degree <= a,
    a in [6,40]: complete per-a); Q_2/Q_3/Q_4 closed forms vs the
    K8406 Q_poly product formula on bivariate grids exceeding the
    bidegrees (t=4: 40 > (4+1)(3+1), t=3: 20 > 16, t=2: 12 > 6).
  - G2-BAND (4,609): regime (i) incl. the six-summand vanishing
    mechanism of NumL(4), each summand checked == 0.
  - G3-MID1 (894): regime (ii) (empty for a in {6,7,8,9}).
  - G4-OUT (19,339): regime (iii) chain: PAIR-43 factor identity
    and product inequality (exact Fractions); s-decomposition of
    27F per-a complete (degree <= 3 in s, 4 points, a in [6,60]);
    R_4/R_3 s-coefficient closed forms on bivariate grids
    (30 > 20 resp. 16); E_i = 4P_i - 9S_i with complete Taylor
    reproduction grids and all-positive certificates (S_i, E_i,
    P_i); (3/4)^(a-4) <= 9/16 for a in [6,300]; direct c_i > 0
    support; the mid2 chain NumL(4)-4NumL(3) >= W_3 F/(...) > 0
    on a in [6,40] x v in [v1, v1+40]; tail-bracket pairing,
    B_4 chain, B_4 slope/B_4(a-1)/quadratic/2^(a-2) >= a pins
    (a in [6,100]); full bracket >= 0 with sub-range structure
    on a in [6,50] x v in [v1, v1+80].
  - G5-CENSUS (1,377): zero set exact match, a in [6,30] x
    v in [0,50] + sparse {50,100}.
  - G5X-EXT (8,305): extended census a in [6,60] x v in [0,150].
  - G6-DKX (4,761): DK-ZEROS cross-tie k in {1,..,5}; EXACT
    converse cross-tie k in {2,3,4} (K8409/K8411/K8413 agreement).
- output/t4exact_verification.json: gate outputs (byte-identical
  rerun, md5 a68eb6114f4a17120c23b61a8a71ac3d).
- MANIFEST.sha256.

Tamper tests: 8/8 detected, all exit 1 (band+1, Q_4 lead+1,
P_3 lead+1, Taylor E_0 const+1, engine t=4-selective +1, engine
t1-constant 4->5, PAIR-43 gap m->m+1, B_4 slope -2 -> -3).

## Epistemic status

Universal theorem, hand proof. The machine verifies every algebraic
identity completely: per-a polynomial identities (T-FACTOR forms,
s-decomposition) are complete over their stated degree; bivariate
closed forms (Q_t, P_i, S_i) are complete over their bidegrees;
Taylor certificates are reproduced on complete grids and asserted
all-positive (this is the universal step: positive Taylor
coefficients at a=6 give positivity for all real a >= 6). The
exponential bound (3/4)^(a-4) <= 9/16 is checked directly and is
monotone. Finite censuses (G5/G5X) and engine grids are support,
not the proof body. The proof builds on published universal
theorems K8404 (T1), K8406 (T-FACTOR, BOARD-ZEROS, DK-ZEROS),
K8407 (TT-POSITIVITY-T18), K8409 (T2-EXACT + B-method), K8411
(T3-EXACT). check.py/build.py not run (PC unreachable).
verdicts not consumed. All rows adoption-pending scratch.
WIN/LOSS determination is the chain owner's sole prerogative.

## Relation to the K-EXACT-FIXED conjecture

The K8411 G7-KMAP finite census (k in [1,12] x a in [max(6,k+1),45]
x v in [0,110]) observed: k-EXACT band formula clean for all k <= 4,
violations only at a = k+1 (k >= 5) and a = k+2 (k >= 9), and no
extra zeros anywhere. T4-EXACT promotes the k=4 slice of that
observation to a universal theorem. The k >= 5 slices remain
conjectural (finite observation only); the F-POS method (s-
substitution + Taylor certificates) is expected to generalize but
the coefficient domination (3/4)^(a-4) <= 9/16 must be replaced by
per-k analysis.
