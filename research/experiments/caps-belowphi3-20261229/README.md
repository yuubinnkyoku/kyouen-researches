# caps-belowphi3-20261229 — d=3 runner-up theorem, manifest identity 3B(2,2)−S3(1,1,2), and the universal below-Φ(3) tier (K8061 Conjecture C upgraded)

Fast lane, 2026-12-29. Candidate K-item: K8067 (provisionally numbered
K8063 at kit build; renumbered after phase31 took K8063–K8065 at 19:25:38Z
and the parallel caps-w4-ladder-absence kit took K8066 at 19:29:13Z;
K8062 taken by the parallel caps-wstar-ladder kit at 19:16Z).
Depends on: K8052 (per-d champion theorem, uniqueness), K8053 (crit2 ladder
strict monotonicity), K8058 (CF1, CF3, Φ(d) strict decrease, S22−2Φ(4)
identity, d=3 weak coordinate monotonicity ΔS ≥ 1), K8061 (Thm A non-ladder
d=2 champion = B(2,2), Thm B sub-Φ(3) d=2 max, Conjecture C, Observation D),
K8060 (a_min, rank theorem).

Notation (identical to K8058/K8061): q ≥ 4, t = q−1, w ≥ 3, N = t(w−1).
B = floor(raw_S/d) for a profile with deficiency d; S(i,j) is raw_S of the
d=2 profile with deficient entries (t−i, t−j); S3(1,1,2) is raw_S of the d=3
profile with deficient entries (t−1, t−1, t−2) = (q−2, q−2, q−3);
Φ(d) = 2C(N−d+1,t) + (t−1)C(N−d+1,t−1) − 2(w−d) + (t−1).

## 1. Identity I1 (manifest, new)

For all q ≥ 4, w ≥ 3:

  3·B(2,2) − S3(1,1,2) = 2C(N−3, t−1) + 2(t−2)C(N−3, t−2) − 8 ≥ 4.

*Derivation (hand).* From the definition (k = tw − Σc_i, k − r_i =
N − (Σc_j − c_i)):

  S(2,2)   = 4C(N−2,t) + 2(t−2)C(N−2,t−1) + 2(t−2) − 4(w−2),
  S3(1,1,2) = 4C(N−3,t) + 2(t−1)C(N−3,t−1) + 2C(N−2,t) + (t−2)C(N−2,t−1)
              + 3t − 4 − 6(w−3).

B(2,2) = S(2,2)/2 exactly (both deficient entries equal, so raw_S is even).
Take 3·S(2,2)/2 − S3(1,1,2) and Pascal-expand C(N−2,t) = C(N−3,t) + C(N−3,t−1)
and C(N−2,t−1) = C(N−3,t−1) + C(N−3,t−2):

  3B(2,2) − S3(1,1,2)
  = 4C(N−2,t) − 4C(N−3,t) + 2(t−2)C(N−2,t−1) − 2(t−1)C(N−3,t−1) − 8
  = [4 + 2(t−2) − 2(t−1)]C(N−3,t−1) + 2(t−2)C(N−3,t−2) − 8
  = 2C(N−3,t−1) + 2(t−2)C(N−3,t−2) − 8.

Manifest positivity: for t ≥ 3, w ≥ 3 we have N−3 ≥ 2t−3 ≥ 3, so
C(N−3,t−1) ≥ C(3,2) = 3 and (t−2)C(N−3,t−2) ≥ 1·C(3,1) = 3, giving
rhs ≥ 6 + 6 − 8 = 4 (equality at q=4, w=3; both terms nondecreasing in N
and t). QED.

*Corollary I1′ (crossing risk resolved).* Since S3(1,1,2) ≤ 3B(2,2) − 4,

  B(1,1,2) = floor(S3(1,1,2)/3) ≤ B(2,2) − 2   for all q ≥ 4, w ≥ 3.

K8061's recorded risk factor (B(1,1,2)/B(2,2) → 1 from below as w grows,
0.9881 at (30,14), "crossing at extreme w unresolved") is therefore closed:
the ratio approaches 1 but **never crosses**, and the gap is at least 2 in B
(minus the floor, exactly 2 at q=4, w=3 and along the w=3 line; G2 records
min gap 2 over q=4..24 × w=3..80).

## 2. Theorem RU3 (d=3 runner-up = B(1,1,2), universal)

For all q ≥ 4, w ≥ 3: every deficiency-3 class other than the d=3 champion
(q−2, q−2, q−2, (q−1)^{w−3}) satisfies B ≤ B(1,1,2), and B(1,1,2) is
attained. (Ties are not excluded; the attainment set is recorded by G4.)

*Proof.* Let p be a non-champion d=3 profile with deficient entries sorted
x₁ ≥ x₂ ≥ x₃ (each ≤ t−1). Since p is not the champion, x₃ ≤ t−2, hence p is
coordinatewise ≤ (t−1, t−1, t−2). Chain p up to (t−1, t−1, t−2) by
single-entry increments; every intermediate profile still has deficiency 3
(all entries stay ≤ t−1). K8058's d=3 weak coordinate monotonicity states
that each such increment raises raw_S by

  ΔS = 1 + C(y+z+M, t−1) + 2C(x+z+M, t−1) + yC(x+z+M, t−2)
       + 2C(x+y+M, t−1) + zC(x+y+M, t−2) ≥ 1,   M = t(w−3),

(the +1 is the sum-of-entries term; the other terms are the per-row
2C(k−r_i,t) and r_iC(k−r_i,t−1) increments; the −2h·d term is unchanged
because h = w−3 and d = 3 are fixed). S strictly increases along the chain,
so B = floor(S/3) is non-decreasing (floor is monotone). Hence
B(p) ≤ B(t−1, t−1, t−2) = B(1,1,2). QED.

The assembly is short but the domination step (every non-champion d=3
profile sits coordinatewise below (t−1,t−1,t−2), the *unique* coordinatewise
maximal non-champion profile) is the new structural observation; it is the
d=3 analogue of the K8052 Thm E anchor argument, and it needs only *weak*
monotonicity, which K8058's ΔS ≥ 1 already provides.

## 3. Theorem BT (below-Φ(3) tier over all d ≥ 2, universal)

Define L := max{ B(a, q−2) : B(a, q−2) < Φ(3) } (max over the ladder family
values strictly below Φ(3); L = −∞ if none). Then for all q ≥ 4, w ≥ 3:

  max{ B(C) : d≥2 class C with B(C) < Φ(3) } = max{ L, B(2,2) },

and the maximum is attained (by (2,2), which is below Φ(3) by K8058 CF1:
B(2,2) ≤ Φ(3) − 4; or by the ladder class attaining L when L > B(2,2)).

*Proof (assembly over d).*
- d = 2: non-ladder classes have B ≤ B(2,2) (K8061 Thm A); ladder classes
  with B < Φ(3) have B ≤ L by definition of L. The remaining d=2 classes,
  (1,1) and the ladder a ≥ a_min, are ≥ Φ(3)+... i.e. in or above the Φ(3)
  block (K8060/K8058: (1,1) = Φ(2) > Φ(3); ladder a ≥ a_min have B > Φ(3)
  by definition of a_min and K8053 strict monotonicity).
- d = 3: the champion equals Φ(3) (not below); every other d=3 class has
  B ≤ B(1,1,2) ≤ B(2,2) − 2 (Thm RU3 + Corollary I1′).
- d ≥ 4: every class has B ≤ Φ(d) ≤ Φ(4) (K8052 per-d champion + K8058
  strict decrease), and Φ(4) < B(2,2) by the K8058 identity
  S(2,2) − 2Φ(4) = 2C(N−3,t−1) + 2(t−2)C(N−3,t−2) − 10 ≥ 2
  (same manifest terms as I1 minus 2; B(2,2) = S(2,2)/2 ≥ Φ(4) + 1).
So the below-Φ(3) maximum is max{L, B(2,2)}, attained. QED.

## 4. Lemma NT (no-tie; wide finite verification, labeled)

For all a ∈ [0, q−3] and all scanned (q, w) with q = 4..80, w = 3..60
(178,640 (q,w,a) points, closed form D(a) := 2Φ(3) − S(a,1), engine
spot-checked per race):

  (i) B(a, q−2) ≠ Φ(3)  (0 ties; D(a) ∉ {0, −1});
  (ii) stronger gap: D(a) ∉ [−4, 17] — positive D ≥ 18, negative D ≤ −5.
      In crit2 language: crit2(a) = B(a,q−2) − Φ(3) ∉ [−9, 0], i.e. the
      ladder values skip the whole window [Φ(3)−9, Φ(3)];
  (iii) a_min ≥ 1 always (D(0) ≥ 18, i.e. B(0,q−2) ≤ Φ(3) − 9).

This is a labeled finite verification, NOT a universal proof. Under NT,
L = B(a_min − 1, q−2) (the largest ladder value below Φ(3) is the rung just
under the crossing), and Theorem BT becomes exactly K8061's Conjecture C:

  (NT)  below-Φ(3) tier over all d ≥ 2 = M := max{ B(a_min−1, q−2), B(2,2) }.

K8061's Conjecture C is thereby upgraded: its genuinely open part (the
d ≥ 3 runner-up domination and the B(1,1,2) crossing risk) is now theorem
grade (Sections 1–3, universal); the only remaining caveat is the tie
technicality, machine-excluded on the wide grid of this Section 4.

## 5. Verification gates (all fail-closed, all PASS)

- G1 Identity I1 == engine (494 pts, q=4..16 × w=3..40), rhs ≥ 4 with min
  exactly 4 (at q=4, w=3), engine cross-checks of S(2,2), S3(1,1,2), B(2,2).
- G2 Corollary I1′ direct: B(1,1,2) ≤ B(2,2) − 2 on 1,638 pts
  (q=4..24 × w=3..80), min gap exactly 2.
- G3 d=3 weak B-monotonicity: all 36,828 single-entry increments
  non-decreasing (q=4..14 × w=3..11); K8058 ΔS identity re-verified against
  the engine at 12,276 points (ΔS ≥ 1 everywhere).
- G4 Theorem RU3 by full enumeration: max over non-champion d=3 == B(1,1,2)
  on 92 races (w=3..8 × q=4..12, w=3 × q=13..40, large-w (10,5)..(12,12)).
- G5 d≥4 chain: S22 − 2Φ(4) identity regression (481 pts, ≥ 2), Φ(d) strict
  decrease regression, and all d≥4 classes ≤ Φ(4) < B(2,2) by enumeration
  (55 races with w ≥ 4).
- G6 Theorem BT by full enumeration: below-Φ(3) tier over ALL d≥2 classes
  == max{L, B(2,2)} on 92 races.
- G7 Lemma NT scan: 178,640 (q,w,a) points, ties = 0, gap violations = 0,
  min positive D = 18, max negative D = −5, min D(0) = 18, closed form
  engine spot-checked at a_min per race (0 bad).
- G8 BT == M (K8061 Conjecture C form) on the same 92 races (NT holds
  there; winner table recorded in the JSON).

Output: `output/belowphi3_verification.json`.
Run: `python3 scripts/verify_belowphi3.py` (exit 0 iff all gates pass;
single deterministic run ~26 s).

## 6. Cross-check note (parallel lane)

During this session the parallel fast lane published K8062
(caps-wstar-ladder, 19:16Z): the w=3 intruder thresholds
q* = 10/28/73/179/421/967/2186/4878/10770/23574 (j=1..10) with Sturm
certificates. This kit's independent scratch derivation of the W_j wedge
polynomials (Pascal expansion of S(j,1) − 2Φ(3) onto the C(2t−j, t−j+1)
basis; largest real roots ≈ 8.27/26.88/71.88/177.37/419.36/965.86/2184.86
for j=3..9) reproduces their thresholds 10/28/73/179/421/967/2186 exactly
and is recorded here as an independent cross-check only; no claim of this
kit depends on it.

## 7. Scope and non-claims

- Theorems RU3 and BT and Identity I1 are universal over q ≥ 4, w ≥ 3
  (row-profile axis, no in-row positions).
- Lemma NT is a labeled finite verification (q ≤ 80, w ≤ 60); the statement
  "below-tier = M with M = max{B(a_min−1), B(2,2)}" is theorem grade
  conditional on NT; D(0) ≥ 18 and the [−4, 17] gap are observations.
- No claims about d=1/d=0 classes, w=2, q ≤ 3, 11×11 boards, or game
  outcomes; CAPS verdicts are not consumed.
- check.py/build.py not run (PC unreachable, scheduled task; standard
  disclosure).
