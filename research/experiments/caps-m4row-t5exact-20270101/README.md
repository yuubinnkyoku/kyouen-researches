# caps-m4row-t5exact-20270101 (K8414, fast lane)

Theorem T5-EXACT: complete zero set of d_5(0)|(a,v) for all a >= 6,
v >= 0, with the a=6 exception fully characterized:

    (1) for all a >= 7, v >= 0:
        d_5(0)|(a,v) = 0  <=>  0 <= v <= (a-6)//5,
        strictly positive outside that band;
    (2) a = 6: d_5(0)|(6,0) = 0; d_5(0)|(6,v) < 0 for v in {1,2}
        (explicit -26880, -129360); d_5(0)|(6,v) > 0 for all v >= 3.

In particular the zero set is exactly the band for every a >= 6 (no
extra zeros anywhere in the plane), and the only non-positive
out-of-band values are the two points (6,1), (6,2). This discharges
the K8413 open task "k=5 EXACT" and promotes the k=5 slice of the
K8411 G7-KMAP finite observation to a universal theorem with the
a=k+1 violation set exactly characterized (KMAP observed negatives
at v in {1,2}; T5-EXACT proves these are the only ones and that
v >= 3 is positive). Together with K8409 (k=2), K8411 (k=3), K8413
(k=4), the t=0 column is now exactly resolved for all k <= 5.

## Proof (hand, universal)

d_5(0)|(a,v) = NumL(5) - 5 NumL(4) + 10 NumL(3) - 10 NumL(2)
+ 5 NumL(1), NumL(0) = 0. band := (a-6)//5, v2 := (a-5)//4 + 1
(start of the t=4 positive region, T4-EXACT K8413), v_lo :=
(a-1)//2 = (a-3)//2 + 1 (start of the t=2 positive region).

(i) v <= band, a >= 6: DK-ZEROS k=5 (K8406). All five NumL vanish;
    for NumL(5) each of the six summands vanishes individually
    (v = 0 via tv factors; v >= 1 via j = 5v+5 in [4, a-1] for t1/t2,
    j = 5v+5 in [1, a-1] for t3/t4, i = 5v in [0, a-1] for t5 and
    [0, a-2] for t6; uses 5v <= a-6). d_5 = 0.

(ii) band < v < v2: NumL(1) = 0 (T1, K8404), NumL(2) = 0
    (BOARD-ZEROS t=2), NumL(3) = 0 (BOARD-ZEROS t=3), NumL(4) = 0
    (BOARD-ZEROS t=4: v <= v2-1 = (a-5)//4). So d_5 = NumL(5) > 0
    by TT-POSITIVITY-T18 t=5 (K8407, needs a >= 7; empty for a=7).

(iii) v >= v2, a >= 8: split d_5 = [NumL(5) - 5 NumL(4)] + BRACKET,
    BRACKET := 10 NumL(3) - 10 NumL(2) + 5 NumL(1) >= 0 in three
    sub-ranges:
      v <= (a-4)//3: all three vanish, BRACKET = 0;
      (a-4)//3 < v <= (a-3)//2: NumL(2) = NumL(1) = 0,
        BRACKET = 10 NumL(3) > 0 (TT-POSITIVITY t=3);
      v >= v_lo: K8411 E_a chain (PAIR-32 + E_a > 0 on [v_lo,inf),
        the T3-EXACT mid2 certificate) gives
        NumL(3) - NumL(2) >= W_2 E_a(v)/(2^(a-3)(2v-a+3)) > 0,
        and NumL(1) >= 0 (T1), so BRACKET > 0.

    Main comparison: PAIR-54, 4(5v-m) - 5(4v-m) = m >= 0, all
    factors positive on v >= v2, gives
      W_5 >= (5/4)^(a-5) W_4 / (4v-a+5),  4v-a+5 >= 1,
    hence (T-FACTOR K8406; Q_5 > 0 on v >= v2 from TT-POSITIVITY
    t=5 + W_5 > 0 + T-FACTOR)
      NumL(5) - 5 NumL(4) >= W_4 G_a(v) / (4^(a-5)(4v-a+5)),
      G_a(v) := 5^(a-5) Q_5(v) - 5*4^(a-5) Q_4(v)(4v-a+5).

    Lemma G-POS (new, universal for a >= 8): G_a(v) > 0 for all
    integers a >= 8 and all real s := 4v-a+4 >= 0. Substitute
    u = a-4+s = 4v:
      256 G = 5^(a-5) R_5(a,s) - 5*4^(a-5) R_4(a,s),
      R_5 = 256 Q_5(a, u/4),  R_4 = 256 Q_4(a, u/4)(s+1),
    both quartic in s: R_5 = sum P_i(a) s^i, R_4 = sum S_i(a) s^i
    with integer polynomials in a (closed forms pinned in the kit).
    For a >= 8, 5(4/5)^(a-5) <= 5(4/5)^3 = 64/25 and S_i(a) > 0,
    so each s-coefficient c_i = 5^(a-5)P_i - 5*4^(a-5)S_i of 256G
    satisfies
      c_i >= 5^(a-5) [P_i - (64/25) S_i] = 5^(a-5) E8_i(a) / 125,
      E8_i := 125 P_i - 320 S_i.
    Both S_i and E8_i have all-positive Taylor certificates at
    a = 8 (e.g. S_4 = 3072(a-5) -> 9216 + 3072(a-8),
    E8_4 = 188835(a-5) -> 566505 + 188835(a-8)), hence positive
    for all real a >= 8 -> every c_i > 0 -> 256G > 0 for all
    s >= 0. Note the a=8 certificate constant 320/125 = 2.56 is
    exactly 5(4/5)^3: the crude K8413-style bound (16/5 = 3.2)
    FAILS here (E_4 = 5P_4 - 16S_4 < 0 for a <= 10), and the
    a >= 7 slice genuinely fails (c_4(7) < 0, G < 0 for v >= 18),
    which is why a = 7 is closed separately.

(iv) a = 7 (band = 0, v2 = 1, mid1 empty): explicit per-a complete
    polynomial identity
      d_5(0)|(7,v) = -17280v + 39960v^2 + 153360v^3 - 220680v^4
                     + 108000v^5 + 100800v^6,
    and as p(w+1) = 164160 + 784800w + 1767960w^2 + 2366640w^3
    + 1831320w^4 + 712800w^5 + 100800w^6, all coefficients
    positive -> d_5(7,v) > 0 for all v >= 1.

(v) a = 6 (band = 0): explicit per-a complete polynomial identity
      d_5(0)|(6,v) = 4680v + 360v^2 - 35520v^3 - 1800v^4 + 5400v^5,
    p(w+3) = 224640 + 1040400w + 1041480w^2 + 428880w^3 + 79200w^4
    + 5400w^5, all positive -> d_5(6,v) > 0 for v >= 3; explicit
    values d_5(6,1) = -26880 < 0, d_5(6,2) = -129360 < 0.

## Kit contents

- scripts/verify_t5exact.py: stdlib-only, exact integer/Fraction,
  deterministic, fail-closed. 8 gates, ALL PASS in ~1.3 s,
  51,252 checks:
  - G1-REG (5,592): engine regression (NumL(0) = 0; T1 closed form;
    T-FACTOR product forms NumL(t) = W_t Q_t for t in {2,3,4,5} as
    per-a polynomial identities, a+1 points vs degree <= a,
    a in [6,40]: complete per-a; the t=5 form is new here);
    Q_2/Q_3/Q_4/Q_5 closed forms vs the K8406 Q_poly product
    formula on bivariate grids exceeding the bidegrees (t=5:
    45 > (5+1)(4+1) = 30, t=4: 40 > 20, t=3: 20 > 16, t=2: 12 > 6).
  - G2-BAND (3,960): regime (i) incl. the six-summand vanishing
    mechanism of NumL(5), each summand checked == 0.
  - G3-MID1 (623): regime (ii) (empty for a=7,8).
  - G4-OUT (25,272): regime (iii) chain: PAIR-54 factor identity
    and product inequality (exact Fractions); s-decomposition of
    256G per-a complete (degree <= 4 in s, 5 points, a in [8,60]);
    R_5/R_4 s-coefficient closed forms on bivariate grids
    (45 > 30 resp. 25); E8_i = 125P_i - 320S_i identity on
    complete grids; Taylor certificates of S_i and E8_i at a=8
    reproduced on complete grids and asserted all-positive
    (universal step: positive Taylor coefficients at a=8 give
    positivity for all real a >= 8); exponential bound
    125*4^(a-5) <= 64*5^(a-5) (a in [8,300]); direct c_i > 0
    support (a in [8,60]); the mid2 chain NumL(5)-5NumL(4) >=
    W_4 G/(...) > 0 on a in [8,40] x v in [v2, v2+40]; Q_5 > 0
    support; bracket >= 0 with three-sub-range structure on
    a in [8,50] x v in [v2, v2+80]; the K8411 E_a chain
    NumL(3)-NumL(2) >= W_2 E_a/(2^(a-3)(2v-a+3)) > 0 on
    a in [8,40] x v in [v_lo, v_lo+40]; full E_a positivity
    certificate block lifted from K8411 (A > 0, E' bound,
    coefficient identities, E_a(v_lo) parity closed forms with
    Pe/Po lower-bound pins, monotonicity tie; covers a >= 8).
  - G5-CENSUS (1,377): zero set exact match, a in [7,30] x
    v in [0,50] + sparse {50,100}; a=6 exception values
    (0, -26880, -129360, positive v in [3,50]).
  - G5X-EXT (8,302): extended census a in [7,60] x v in [0,150]
    + a=6 positive v in [3,150].
  - G6-SMALL (81): a=6,7 explicit polynomials: per-a complete
    identity (a+11 points > deg+1), shifted all-positive forms
    (identity + sign), taylor_shift reproduction, T-FACTOR
    composition match, a=6 exception values via polynomial.
  - G7-DKX (6,045): DK-ZEROS cross-tie k in {1,..,6}; EXACT
    converse cross-tie k in {2,3,4,5} (K8409/K8411/K8413/K8414
    agreement; k=5 restricted to a >= 7 per the theorem).
- output/t5exact_verification.json: gate outputs (byte-identical
  rerun, md5 4b9b4fd77bebbc6507ccf54093b083fb).
- MANIFEST.sha256.

Tamper tests: 8/8 detected, all exit 1 (band+1, Q_5 lead+1,
P_4 lead+1, Taylor E8_0 const+1, Taylor S_0 const+1, engine t=5
selective +1, D5_7 v-coefficient +1, E8_0 constant +1).

## Epistemic status

Universal theorem, hand proof. The machine verifies every algebraic
identity completely: per-a polynomial identities (T-FACTOR forms,
s-decomposition, small-case polynomials) are complete over their
stated degree; bivariate closed forms (Q_t, P_i, S_i) are complete
over their bidegrees; Taylor certificates are reproduced on complete
grids and asserted all-positive (the universal step). The exponential
bound 5(4/5)^(a-5) <= 64/25 is checked directly and is monotone.
Finite censuses (G5/G5X) and engine grids are support, not the proof
body. The proof builds on published universal theorems K8404 (T1),
K8406 (T-FACTOR, BOARD-ZEROS, DK-ZEROS), K8407 (TT-POSITIVITY-T18),
K8409 (T2-EXACT), K8411 (T3-EXACT incl. E_a), K8413 (T4-EXACT).
check.py/build.py not run (PC unreachable). verdicts not consumed.
All rows adoption-pending scratch. WIN/LOSS determination is the
chain owner's sole prerogative.

## Relation to the K-EXACT-FIXED conjecture

The K8411 G7-KMAP finite census observed for k=5: violations only at
a = 6 (= k+1), v in {1,2} (negative), and no extra zeros. T5-EXACT
promotes this to a universal theorem: the k=5 slice is clean for all
a >= 7, and the a=6 exception is exactly the two negative points
with v >= 3 positive (closed by an explicit shifted all-positive
polynomial). The k >= 6 slices remain conjectural; the G-POS method
(s-substitution + per-k exponential bound + Taylor certificates)
plus per-k small-a closures (explicit polynomials for a = k+1, ...,
k+J_k) is the designated attack. Observation for the next slice:
for k=6 the crude bound 6(5/6)^(a-6) at a = k+2 = 8 is 250/36 ~
6.94, and the certificate structure E_i = 6^?P_i - c S_i will need
its own base search; the KMAP observed violations at a = k+1 (k >= 5)
suggest a = 7 will again need an explicit polynomial closure.
