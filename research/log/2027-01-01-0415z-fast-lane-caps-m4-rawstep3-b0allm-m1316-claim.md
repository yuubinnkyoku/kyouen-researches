# SCOPE CLAIM (0415z fast lane): RAW-STEP-3 B=0-region all-M theorem + M=13..16 slices (K8395 candidate)

Date: 2027-01-01 ~04:35Z. Lane: 0415z fast lane. Next free K number verified
against latest main (5ca40e07, n11 battery; newest K items K8392/K8393/K8394).

## Claimed scope (will be published as K8395)

**Part A - general-M structure theorems (u=3, RAW-STEP-3 program):**

1. **Lemma B0-STRUCT (all M)**: the B-product
   B(v,c) = prod_{k=-M+1}^{u} (uv+c+k) vanishes exactly on
   0 <= uv+c <= M-1 (index-range argument, uniform in M). On that region
   Psi_u = A*Br_u and
   **s_u(v,c) = (t(v+1)-4)!/(uv+c+u)! * Br_u(v,c)** in closed form
   (t = M+1+u, Br_u = 4Q4 + 2(t-1)t Q3 + t w R3, T=tv, w=(M-1)v-c-u).
   Machine-verified vs the NumL_a engine for M in 2..30 (0 mismatches).

2. **Lemma F**: the factorial part
   F(v,c) = ((M+4)v+M)!/((M+3)v+M-1)! * (2v+c+2)!/(3v+c+3)!
   of s3/s2 on the B=0 region is minimized at (v,c)=(2,2):
   F(v,c) >= F(2,2) = (3M+6)(3M+7)(3M+8)/990 for all M >= 9, v >= 2,
   0 <= c <= min(v, M-1-3v). Elementary monotonicity proof
   (F decreasing in c; row-minima increasing in v via
   X(v+1)/X(v) >= (M+4)v+2M+4 >= 48 and Y-ratio >= 4/9).

3. **Lemma G (all-M finite certificate)**: Br_3(v,c) - Br_2(v,c) >= 0 on the
   region. After the exact substitution M = 3v+c+1+g, v -> v+2, the
   difference is a 3-variable polynomial in (g,v,c) with **all 95
   coefficients nonnegative** (sympy-derived, will be re-derived and
   asserted with stdlib-only 3-var polynomial arithmetic in the kit).

4. **Theorem RAW-STEP-3-B0-ALLM (all M >= 9)**: for every M >= 9 and all
   v >= 2, 0 <= c <= min(v, M-1-3v):
   **s_3(v,c) > (M+4) s_2(v,c)**.
   Proof: s3/s2 = F * (Br_3/Br_2) >= F(2,2) * 1 > M+4, where the final
   1D inequality (3M+6)(3M+7)(3M+8)/990 > M+4 holds for all M >= 9
   (27M^3+189M^2-552M-3624 > 0, increasing, value 26400 at M=9).
   This proves RAW-STEP-3's inequality on the ENTIRE B=0 sub-region for
   every M >= 9 (kits K8380-K8394 cover M <= 12 completely; the B>0
   sub-region 3v+c >= M remains open for M >= 13).

5. **Theorem ANCHOR-ALLM (all M >= 0, independent second route)**: for
   M >= 9 the anchor margin has the exact closed form
   margin(M) = 8!(3M+8)(3M+7)(3M+6)Br_3(2,2) / (11!(M+4)Br_2(2,2))
   with Br_3(2,2) = (M+3)(M+4)(70M^3+421M^2+305M-1078),
   Br_2(2,2) = 2(M+2)(M+3)(35M^3+146M^2+39M-264), and
   N - D = 120960(M+2)(M+3)(M+4) Q(M),
   Q(M) = 630M^5+6939M^4+2510M^3-68761M^2-57170M+113872,
   whose Taylor expansion at M=9 has all coefficients positive
   [78587740, 39220536, 7964063, 762614, 35289, 315], so margin(M) > 1
   for all M >= 9. Combined with direct engine checks M in 0..8
   (kits K8380-K8393), the anchor inequality s_3(2,2) > (M+4)s_2(2,2)
   holds for ALL M >= 0.

6. **Corner closed forms (all M in stated ranges)**:
   delta-quad b00 = 12(M+4)!(M+3)! (M >= 2);
   psi-quad b00 = Psi_u(1,0) = (2t-4)!/t! * Br_u(1,0) with factored
   Br_u(1,0) = 2(M+3)(M+4)(5M^3+19M^2-29M-112) for u=3 (M >= 4),
   2(M+2)(M+3)(5M^3+12M^2-20M-39) for u=2 (M >= 3), both cubics
   increasing and positive on the stated ranges;
   strip b0 = Psi_u(2,2) closed form (M >= 2u+3);
   d_exact b0 closed form (M >= 13), positivity verified on 13..24
   (all-M positivity of d_exact b0 NOT claimed here).

**Part B - Theorems RAW-STEP-3-M13/M14/M15/M16 (4 slices, K8394 pattern):**
s_3 > 17/18/19/20 s_2 for all v >= 2, c in [0,v], a = 14v-c+14 .. 17v-c+17.
Precheck passed: derive_pins(M) for M in {13,14,15,16} - all certificate
tables all-nonneg, anchor > 1, worst point = (2,2):
M=13: anchor 41046651/5599660 (a=40), M=14: 5671505/687159 (a=43),
M=15: 28806401/3120480 (a=46), M=16: 464681/45274 (a=49).
Anchors coincide with the RAW-STEP-4 anchors of the same M (K8392 pattern).
This extends RAW-STEP-3 to M in {0..16} complete, D(p,3) unconditional
on M in {0..16}, and discharges the K8392 D(p,4) conditions on
M in {13..16} (D(p,4) unconditional on proved band M in {5..16}).

## Kit plan

Single kit `verify_rawstep3_b0allm_m1316.py` (stdlib only, deterministic,
fail-closed): Part A gates A1..A8 (B0-STRUCT identities vs engine,
Lemma F identities + conclusion, Lemma G 95-coefficient certificate with
stdlib 3-var arithmetic + cross-tie, final 1D polynomial facts, anchor
closed-form route with factorization verified by expansion + Taylor-at-9
coefficients, M in 0..8 direct anchors, B0-region conclusion on finite
sample M in 9..24, corner closed forms) + Part B gates G1..G7 x 4 slices
(identical logic to the published K8394 multi-slice kit, new pinned
tables for M=13..16).

## Relations to other lanes

- 0330z lane (K8392) log listed M=13..16 for RAW-STEP-4 (u=4) and
  Delta_4/D_4-exact structure work; this claim is RAW-STEP-3 (u=3)
  M=13..16 plus the u=3 B=0-region general-M program, no overlap.
- 0030z long-term lane: n11 battery, no overlap.
