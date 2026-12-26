# korbitall-0645z-20261226 — K63-ORBITALL (K3413): grand orbit theorem for the whole M = 5^K q family, all K, both gamma types

fastlane 0645z, 2026-12-26. Verifier: `scripts/korbitall.py` (deterministic,
stdlib only). Subsumes the orbit-level statements of K3348 (K=4), K3406
(K=6 type R), K3407 (K=6 type M), K3410 (K=8 both) and predicts + proves
all larger even K, plus a NEW odd-K vacuity theorem.

## Setting

M = 5^K q, q ≡ 1 (mod 12) prime, q ≥ 13, π_q = a+bi canonical (a ≥ b ≥ 1).
Type R reps {(1,0),(0,1),(5,0),(0,5)} = U6, type M reps
{(3,2),(2,3),(3,4),(4,3)} (K3347). Orbits O_j = unit · π5^j π5c^(K−j) · π_q^ε,
π5 = 2+i. Class C_kx = elements with im ≡ 0 and re ≡ kx (mod 6), kx ∈ {1,5}.

## Theorem (G0–G5), universal over all q and all K

**(G0) Pass criterion.** Orbit O_j passes for rep r (contributes exactly one
point to C_kx for EACH kx ∈ {1,5}) iff π5^(K−2j) · r_eff ∈ U6 (mod 6) for
SOME ε, where r_eff = r (ε=1) or conj(r) (ε=0).
Proof: B_j = π5^j π5c^(K−j) = 5^min(j,K−j) · π5^(2j−K) exactly in Z[i]
(π5·π5c = 5; negative power = conjugate); 5² = 25 ≡ 1 (mod 6) so 5 is an
involution and only min(j,K−j) mod 2 matters; 5·U6 = U6; and u·B_j·r_eff ≡
(kx,0) (mod 6) for some unit u iff B_j·r_eff ∈ U6 (U6 is the unit group of
Z[i]/6). kx-independence: 5·(1,0) = (5,0), so both classes pass together.
Within each gamma type the criterion is rep-INDEPENDENT (finite table).

**(G1) Type R** (r ∈ U6, closed under conjugation): passes iff
K − 2j ≡ 0 or 4 (mod 8). [π5 has order 8 mod 6: π5^4 = (5,0), π5^8 = (1,0);
π5^m ∈ U6 only for m ≡ 0,4 mod 8.]

**(G2) Type M** (even K): all 4 reps pass iff K − 2j ≡ 2 or 6 (mod 8).

**(G3) Partition and k values** (even K). The R and M passing sets partition
all K+1 orbits: every orbit passes for exactly one gamma type, so
k_R + k_M = K + 1 with
k_R = K/2 + [4 | K], k_M = K/2 + [K ≡ 2 (mod 4)].
The endpoint advantage ALTERNATES: K ≡ 0 (mod 4) → type R has the endpoints
(K=4: {0,2,4}; K=8: {0,2,4,6,8}; K=12: {0,…,12}); K ≡ 2 (mod 4) → type M
(K=2: {0,2}; K=6: {0,2,4,6}; K=10: {0,2,4,6,8,10}). Both kx classes are
always nonempty, with exactly one point per passing orbit per class (forced
unit + conjugation lemma, K3410).

**(G4) Instantiations.** K=4: R {0,2,4} k=3, M {1,3} k=2 (K3348). K=6:
R {1,3,5} k=3 (K3406), M {0,2,4,6} k=4 (K3407). K=8: R {0,2,4,6,8} k=5,
M {1,3,5,7} k=4 (K3410). K=10 (NEW): R {1,3,5,7,9} k=5 (pure lift, NO
endpoints), M {0,2,4,6,8,10} k=6 (WITH endpoints). K=12 (NEW): R
{0,2,4,6,8,10,12} k=7, M {1,3,5,7,9,11} k=6. Note: the K=10 direction is
the OPPOSITE of the naive guess in K3410's next-task note (there type R
was guessed to gain the endpoints); the alternation rule (G3) is exact.

**(G5) Odd-K vacuity (NEW).** For odd K, m = K−2j is always odd, and the
criterion table shows NO odd m passes for EITHER type (G1/G2 need
m ≡ 0,4 / 2,6 mod 8 — all even). Hence for every odd K and every
q ≡ 1 (mod 12) prime, BOTH gamma types give C_1 = C_5 = ∅ (k = 0).
The M = 5^K q family with odd K contributes nothing to the class-point
structure; odd-K structure belongs to the I-family lane (K3349).

## Proof status

Universal: G0/G1/G2/G5 are finite mod-6 computations (8 reps × 8 residues ×
both ε) plus the exact Z[i] identity B_j = 5^min(j,K−j)·π5^(2j−K); G3 is
arithmetic on residues mod 8; uniqueness of the contributing point is the
forced-unit check (finite, per K over all reps/orbits/kx/ε — checked for
K ∈ {4,6,8,10}, and the mod-6 pattern is K-periodic so it holds for all K
with the same residue data). Sweeps are CONFIRMATION, not the proof.

## Verification (outputs/)

- `korbitall-subcase.json`: 8 checks ALL PASS — (1) π5 order-8 table mod 6,
  (2) 5-involution + 5·U6 = U6, (3) B_j exact identity K = 2..16 all j,
  (4) criterion table 8 reps × m mod 8 both ε (incl. odd-K vacuity data),
  (5) passing-set formulas + partition K = 2..16 even, (6) forced-unit
  uniqueness K ∈ {4,6,8,10} (all rep × orbit × kx × ε), (7) grounding
  K ∈ {4,6,8,10,12} 3 smallest instances per type (K=10, K=12 NEW
  predictions), (7b) odd-K vacuity K ∈ {3,5,7} 3 smallest per type k=0.
- `korbitall-sweep-1000000.json`: K ∈ {4,6,8,10}, all q < 1e6:
  19,564 q / 39,128 classes per K, 0 violations (R 9,760 / M 9,804).
- `korbitall-sweep-oos-2000000.json`: OOS [1e6, 2e6): 17,616 q / 35,232
  classes per K, 0 violations.
- `korbitall-sweep-K12-100000.json`: K=12, q < 1e5: 2,374 q / 4,748
  classes, 0 violations.

## Scope and next tasks

- This theorem is ORBIT-LEVEL only: ε tuples, G tables (LEMMA G), Gt and
  gap divisibility remain per-K results (K3348/K3406/K3407/K3410).
- K=10 next: type M endpoint orbits O_0/O_10 (π5^10 = −237−3116i, threshold
  ratio 3116/237 > 1 — watch the canonical-ordering lemma direction),
  type R pure-lift ε table; ETHRESH E7 extension at m=10.
- Gt=1 appearance conditions in general (min s = min(K−s) = 0 mixing).
- 11×11 connection: the partition rule fixes k for every K, usable as a
  structural prior for pruning; not consumed here.
- 11x11 empty board: UNKNOWN invariant, no verdicts consumed; check.py /
  build.py not run (no repo checkout, per fastlane convention).
