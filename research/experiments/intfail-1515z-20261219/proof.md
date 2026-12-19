# proof.md — intfail (1515z): integer failures in the k-ladder

Session: 2026-12-19 1515z, fast lane s11. Claim:
`research/claims/2026-12-19-1515z-intfail-claim.md`.

All statements below are labeled **[PROVED]** (universal, hand proof, machine
checked), **[COMPUTED]** (exact finite computation, stated range), or
**[OBSERVED]** (sampled/finite evidence, no universal claim).

## 0. Setup and notation

k-ladder model (Tka, K2649) at real t > 1: rung coordinates

  H_r + i·x_r = (t − i)^{k+r} (t + i)^{k−r}   (r = 1..k),
  H_0 = (t²+1)^k,  x_0 = 0.

Point set: (0, ±H_0) plus the four sign combinations (±x_r, ±H_r) per rung,
4k+2 points total. For rational t = A/B everything is homogenized to Gaussian
integers: H_r + i·x_r = (A − iB)^{k+r}(A + iB)^{k−r}, H_0 = (A²+B²)^k, and all
spans scale by B^{2k}, so failure status is unchanged.

Key identity: |H_r + i·x_r| = (t²+1)^k =: m for every r (including r = 0).
Writing φ = arctan(1/t) and θ_r = −2rφ (the argument of the rung-r point),

  |x_r| = m·|sin θ_r|,   |H_r| = m·|cos θ_r|,
  ε_r := dist(2rφ, πℤ) ∈ [0, π/2]   ⟹   |x_r| = m·sin ε_r, |H_r| = m·cos ε_r.

For a 5-point set P: W(P) = max(xspan(P), yspan(P)); D(P) is the same in the
45°-rotated frame u = x−y, v = x+y: D(P) = max(uspan(P), vspan(P)).
W = min over all 5-subsets, D likewise. failure ⟺ W = D (nonzero; rational t
never collapses to 0, Corollary D of K2664).

## 1. Lemma P1 **[PROVED]**

If P (5 points of the ladder) is closed under x-reflection (x, y) → (−x, y),
then uspan(P) = vspan(P).

Proof. u(−x, y) = −x − y = −v(x, y). The reflection is a bijection of P, so
the u-value multiset of P equals the negated v-value multiset. Negation and
span commute. ∎

Machine check: exhaustive over x-reflection-closed 5-subsets at
(k, t) ∈ {1..7} × {2, 3, 5/2, 7/3} (946 closed subsets, 0 bad) plus 200
seeded random closed subsets at k ∈ {10, 16, 24} (0 bad). outputs/p1.json.

## 2. Lemma P2 **[PROVED]**

Let r' ≠ R in {1..k}, x' = |x_{r'}|, h' = |H_{r'}|, x = |x_R|, h = |H_R|,
and let

  S = {(0, −H_0)} ∪ {(±x', −h')} ∪ {(±x, −h)}

(the same-side pair structure: one rung-0 point and two horizontal pairs on
the same open side of the x-axis). Then:

  xspan(S) = 2·max(x, x'),  yspan(S) = H_0 − min(h, h'),
  uspan(S) = vspan(S) = M + δ, where
  M = max(H_0, x'+h', x+h),  δ = max(x'−h', x−h).

Proof. The u-values of S are {H_0, ±(x'+h'), ±(x+h)}; the v-values are
{−H_0, ±(x'−h'), ±(x−h)}. Since x'+h' ≥ |x'−h'| and x+h ≥ |x−h|, and
h ≤ m = H_0 (so h−x ≤ H_0 and similarly h'−x' ≤ H_0):

  max u = M, min u = min(h'−x', h−x) = −δ,
  max v = δ (both x'−h' and x−h are ≥ −H_0 because |x'−h'| ≤ m),
  min v = −M.

Hence uspan = M+δ = vspan. xspan/yspan are immediate. ∎

Note: S is NOT x-reflection closed (it lives on one side), so P2 is not an
instance of P1; the u/v multisets differ, but their spans agree.

## 3. Theorem T (pair-structure tie biconditional) **[PROVED]**

Label the two rungs so that x = |x_R| ≥ x' = |x_{r'}| (if x = x' then
ε_R = ε_{r'} by injectivity of sin on [0, π/2], hence h = h', and the labeling
is immaterial). Then

  W(S) = D(S) = 2x   ⟺   (T1) x + h ≥ x' + h'
                     and   (T2) 2x + min(h, h') ≥ H_0.

Moreover the two conditions are separate: D(S) = 2x ⟺ (T1), and
W(S) = 2x ⟺ (T2).

Proof.
(1) D(S) = 2x ⟺ (T1). By P2, D(S) = M + δ.
  (⟸) Assume (T1): x+h ≥ x'+h'. Also x+h ≥ H_0 always, because
  x+h = m(sin ε_R + cos ε_R) ≥ m = H_0 (sin+cos ≥ 1 on [0, π/2]).
  So M = x+h. For δ: x−h ≥ x'−h' ⟺ x−x' ≥ h−h'
  ⟺ m(sin ε_R − sin ε_{r'}) ≥ m(cos ε_R − cos ε_{r'})
  ⟺ g(ε_R) ≥ g(ε_{r'}) with g(ε) = sin ε − cos ε.
  g is strictly increasing on [0, π/2], and x ≥ x' ⟺ sin ε_R ≥ sin ε_{r'}
  ⟺ ε_R ≥ ε_{r'}, so δ = x−h. Hence D(S) = (x+h)+(x−h) = 2x.
  (⟹) If (T1) fails, x+h < x'+h', so M ≥ x'+h' and
  D(S) = M+δ ≥ (x'+h') + (x−h) > (x+h)+(x−h) = 2x, so D(S) ≠ 2x.
(2) W(S) = 2x ⟺ (T2). W(S) = max(xspan, yspan) = max(2x, H_0 − min(h, h')),
  which equals 2x iff 2x ≥ H_0 − min(h, h') iff (T2). ∎

In ε-form the conditions are
  (T1) ⟺ sin ε_R + cos ε_R ≥ sin ε_{r'} + cos ε_{r'},
  (T2) ⟺ 2 sin ε_R + cos(max(ε_R, ε_{r'})) ≥ 1.

Machine check: biconditional verified on 8,832 (structure, spot) cases — all
rung pairs of k = 1..10 at integer t = 2..25 and k = 1..7 at all rationals
A/B with 2 ≤ A/B ≤ 4, B = 2..7 — with 0 mismatches and 0 structure-internal
ties at any value other than 2x. outputs/tie.json.

## 4. Corollary (previous session's Proposition M) **[PROVED]**

(C2) h' ≥ h and (C3) x ≤ h imply (T1) and (T2).

Proof. (C2)∧(C3) ⟺ ε_{r'} ≤ ε_R ≤ π/4. (T1): f(ε) = sin ε + cos ε is
increasing on [0, π/4], so ε_{r'} ≤ ε_R ≤ π/4 gives f(ε_R) ≥ f(ε_{r'}).
(T2): max(ε_R, ε_{r'}) = ε_R, and 2 sin ε_R + cos ε_R ≥ 1 on [0, π/2]
(equality only at ε_R = 0). ∎

So Proposition M's sufficient conditions are a special case of the exact
biconditional; Theorem T also covers ties with ε_R > π/4, which (C3) excludes:
at k = 2, t = 5 (and every real t ∈ [2+√5, cot(π/16) ≈ 5.027)) one has
ε_2 = 4φ > π/4, (C3) fails, yet the structure ties — (T1) still holds.

## 5. The k = 2 family, completely **[COMPUTED] + exact algebra**

For k = 2 the census and a dense rational grid give a complete structural
account (all values exact homogenized integers):

- D-winner for all t examined in [3.4, 4.6] and all integers 5..300: the
  same-side pair structure S(1,2) (or its y-mirror). Its D-value is 2x_2 in
  the tie region t ≥ 2+√3 (T1 fails below: T1 ⟺ f(4φ) ≥ f(2φ) ⟺ 6φ ≤ π/2
  ⟺ t ≥ cot(π/12) = 2+√3), and (x_1+h_1) + max(x_1−h_1, x_2−h_2) below.
- W-winner: the "staircase" St = {r0 point, bottom pair of rung 1, vertical
  pair of rung 2} with W(St) = max(x_1+x_2, H_0+h_2), except in the failure
  region where the pair structure takes over. Empirically, at every grid
  point: W = min(2x_2, max(x_1+x_2, H_0+h_2)) and D = pair-structure value.
- Exact crossing algebra (homogenized t = A/B, k = 2):
  H_2 + i·x_2 = (A−iB)⁴, so H_2 = A⁴−6A²B²+B⁴ and x_2 = −4AB(A²−B²)
  (sign irrelevant). On the branch H_2 > 0,

    H_0 + h_2 − 2x_2 = (A²+B²)² + (A⁴−6A²B²+B⁴) − 8AB(A²−B²)
                     = 2(A²−B²)² − 8AB(A²−B²),

  which vanishes iff A²−B² = 4AB, i.e. t² − 4t − 1 = 0, i.e.
  **t = 2+√5**. So the staircase stops beating the pair structure exactly
  at t = 2+√5, and

  failure(k=2) ⟺ t ≥ 2+√3 (tie region) ∧ t ≥ 2+√5 ⟺ t ≥ 2+√5.

  For rational t the boundary is unreachable, giving t > 2+√5 — Theorem F's
  threshold re-derived from the structure theory. The gap region
  [2+√3, 2+√5) is exactly where the pair structure ties internally but the
  staircase still wins W (W = H_0+h_2 < 2x_2 = D): structure-tie without
  failure.
- Grid verification: 363 rational spots t = A/B in [3.4, 4.6] (all B ≤ 24):
  W = min(2x_2, stair) exactly, D = pair-structure value exactly,
  failure ⟺ t ≥ 2+√5: 111 predicted, 111 observed, 0 mismatches.
  Integer t = 5..300: winner = pair structure, D-winner = y-mirror,
  (T1)(T2) hold, 296/296. outputs/k2.json.

The universal claim "no third structure ever wins for k = 2" is verified on
the grid only (C(10,5) = 252 subsets per spot); a proof would enumerate the
12 structure classes up to symmetry. Left open.

## 6. Census **[COMPUTED]**

Exact integer census of integer-t failure over k ≤ 48, t ≤ 300
(13,754 spots, WD_core extreme-pair evaluation validated against full
C(n,5) enumeration on small k and 6 published anchors; deterministic, two
independent runs byte-identical on the failure list):

- 314 failures: the k = 2 family (t ≥ 5, 296 points, Theorem F) plus 18
  sparse failures with k ≥ 3:
  (7,4), (10,2), (10,3), (10,6), (13,8), (16,5), (19,4), (21,13), (22,7),
  (24,15), (32,20), (35,22), (38,6), (38,12), **(43,27), (44,3), (44,14),
  (46,29)** (last four new vs the k ≤ 40, t ≤ 250 census).
- No monotonicity in k at fixed t (t = 3 fails at k = 10 and 44 but not in
  between; t = 4 fails at k = 7 and 19 only).
- (46,29) is the first sparse failure whose value rung R = 45 < k = 46.

## 7. Winner structure at every sparse failure **[OBSERVED → structured]**

At all 18 sparse failures (machine extraction of the actual W/D-winning
5-subsets): the W-winner is a same-side pair structure S(r', R), the
D-winner is its y-mirror, W = D = 2|x_R|, and (T1)(T2) hold (18/18).
This is consistent with Theorem T but the optimality (that S wins over all
other 5-subsets) is a finite observation, not proved. outputs/propm.json.

## 8. cot-hit necessary condition **[OBSERVED]**

Every sparse failure (18/18) has a rung R ≤ k with
|t − cot(mπ/(2R))| ≤ 1/2 for some 1 ≤ m ≤ R/2. But 682 non-failure spots in
the census range also hit, so the rule is necessary (empirically) and far
from sufficient. outputs/cotrule.txt. The ε-table (R, m, ε_R, cot, deviation)
for all 18 failures is outputs/eps.json.

## 9. Negative result: the naive pair model **[COMPUTED]**

Reducing W to min over pair structures only (and D likewise) reproduces D on
12,576/13,754 spots but W on only 18/13,754: the generic W-winner is a
staircase-type structure, and the pair structure wins W exactly at the
sparse failures (and the k = 2 family). outputs/pairmodel.txt.

## 10. Record correction to K2666

K2666 states "FIRST INTEGER FAILURES IN THE LADDER: t = 2, 3, 6 …
(all k ≤ 9 rational failures were non-integer)" and "t=2 is the
smallest-magnitude failure value in the ladder". Both are incorrect as
written:

- k = 7, t = 4 is an integer failure, published in the K2658 kit
  (k7farey-B1-6.json, t = "4/1", W = D = 233,186,704), before K2666.
- k = 2 fails for every integer t ≥ 5 (Theorem F), e.g. t = 5: W = D = 960.
- Smallest failure values: k = 2, t = 5 gives 960; k = 3, t = 7/5 gives
  497,280 — both below 4,031,000 (k = 10, t = 2). Restricted to k = 10
  integer failures, t = 2 does give the smallest value of {t = 2, 3, 6}.

Correct statement: t = 2, 3, 6 are the integer failures **of the k = 10
model**; they are the first integer failures at k = 10, not in the ladder.

## 11. Limits and next tasks

- Theorem T and P1/P2 are universal (all real t > 1, all k, all rung pairs).
- The census is finite (k ≤ 48, t ≤ 300); no characterization of the sparse
  failure set is claimed. cot-hit is an empirical necessary condition.
- Winner-optimality claims are finite observations except k = 2 (grid +
  exact crossing, still grid-only for "no third structure").
- Next: (a) prove the k = 2 winner trichotomy universally (12 structure
  classes); (b) extend the census (k ≤ 60, t ≤ 500) cheaply via the
  (T1)/(T2) pre-filter: a sparse failure needs a rung pair with
  (T1)∧(T2), which is an O(k²) integer test per (k,t) before any WD
  evaluation; (c) connect (T1) to the C5/C9/C10 interval boundary
  machinery of K2661/K2665/K2667: the failure intervals' endpoints are
  exactly where (T1)∧(T2)-pairs stop/start tying against staircases.
