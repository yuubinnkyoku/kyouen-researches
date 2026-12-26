# k8orbit-0645z-20261226 — K63-K8ORBIT (K3410): K = 8 family orbit-level theorem, both gamma types (M = 5^8 q)

fastlane 0645z, 2026-12-26. Verifier: `scripts/k8orbit.py` (deterministic, stdlib only).
Completes the K = 8 I8R1 picture for both gamma types; companion of K3406 (K = 6
type R) and K3407 (K = 6 type M).

## Setting

M = 390625q = 5^8 q, q ≡ 1 (mod 12) prime, q ≥ 13, π_q = a+bi canonical
(a ≥ b ≥ 1). Type R reps {(1,0),(0,1),(5,0),(0,5)}, type M reps
{(3,2),(2,3),(3,4),(4,3)} (K3347). Orbits O_j = unit · π5^j π5c^(8−j) · π_q^ε.

## LEMMA G (general, whole M = 5^K q family)

For class points w = u·π5^s π5c^(K−s) π_q^ε, w' = u'·π5^s' π5c^(K−s') π_q^ε'
(π5 = 2+i, π5c = 2-i, π_q = a+bi pairwise non-associate Gaussian primes):
gcd(w,w') = π5^min(s,s') π5c^min(K−s,K−s') π_q^[ε=ε'] up to a unit, so
**G(w,w') = 5^(min(s,s')+min(K−s,K−s')) · q^[ε=ε']**. This is the engine
behind the G tables of K3348 (K=4), K3406, K3407 and this kit (UFD argument;
not a per-K coincidence).

## Theorem (R1–R4, M1), universal over all q

**(R1) Type R K=8.** Every class C_kx (kx ∈ {1,5}) has exactly k = 5 points,
one per passing orbit O_0, O_2, O_4, O_6, O_8; both kx always nonempty
(constructive proof of GAMMATYPE B4's I8R1 type R k=5 prediction). Lifted
{2,4,6} = 5×K=6 {1,3,5} pointwise (K3406 L0, kx swapped); endpoint orbits
O_0 (π5c⁸ = −527+336i) and O_8 (π5⁸ = −527−336i) pass with forced units per
rep (finite mod-6 check; odd orbits {1,3,5,7} fail).

**(R2) eps 5-tuples** for kx = 1 (kx = 5 flips all; f1 = im of the aq=1
candidate, linear in (a,b); conjugation lemma: the aq=0 candidate's im form
is identically −f1, so eps = 1 iff f1 > 0):

| rep | (O_0,O_2,O_4,O_6,O_8) | free orbit | threshold (eps=1 iff) |
|---|---|---|---|
| (1,0) | (e0,1,1,0,0) | O_0 | 336a > 527b |
| (5,0) | (e0,0,0,1,1) | O_0 | 527b > 336a |
| (0,1) | (1,e2,0,0,1) | O_2 | 24b > 7a |
| (0,5) | (0,e2,1,1,0) | O_2 | 7a > 24b |

Exactly ONE free orbit per rep. NEW threshold **336/527** (m = 8, π5⁸ =
−527−336i coefficient ratio) at the new endpoint O_0 for b ≡ 0 (mod 6)
reps; a ≡ 0 (mod 6) reps keep the lifted 7/24 (m = 4) at O_2.
**Canonical-ordering lemma**: a ≥ b ⟹ 527a − 336b ≥ 191a > 0, so O_8 is
FIXED (eps = 1 for (0,1), 0 for (0,5)) — the m = 8 threshold in the
a-direction is decided by the canonical ordering, not free. Borders:
336a = 527b → q = (336²+527²)t² = 5⁸ t² (never prime); 7a = 24b → 625t².

**(R3) G tables by LEMMA G.** NEW VALUES at K = 8: 5⁸ = 390625 (G(O_0,O_8)
for (1,0) e0=1 and (5,0) e0=0); G(O_0,O_8) = q (all other branches); 25q
(G(O_2,O_8) for (0,1)/(0,5) e2=1); and **Gt = 1** for (0,1)/(0,5) ALWAYS
and for (1,0) e0=0 / (5,0) e0=1 — the FIVE points are JOINTLY COPRIME,
the first Gt = 1 for type R in the M = 5^K q family (K = 6 type R minimum
was 625). Gt = 625 in the complementary branches.

**(R4) re-gap divisibility** (universal, per pair, all reps/branches;
mirror symmetry (0,j) ↔ (8−j,8)):
18 | gap(0,2), gap(6,8); 288 | gap(0,4), gap(4,8); 702 | gap(0,6), gap(2,8);
450 | gap(2,4), gap(4,6) (= 5×90, lifted); 4032 | gap(0,8); 7200 | gap(2,6)
(= 5×1440, lifted).

**(M1) Type M K=8.** Every class has exactly k = 4 points, one per passing
orbit O_1, O_3, O_5, O_7 = 5×K=6 {0,2,4,6} pointwise — a PURE LIFT (endpoint
orbits {0,8} FAIL for all type M reps, finite mod-6 check; constructive
proof of GAMMATYPE B4's I8R1 type M k=4 prediction). eps quadruples
(kx = 1, orbits (O_1,O_3,O_5,O_7)) = K3407's kx=5 tables flipped:

| rep | (O_1,O_3,O_5,O_7) | free orbit | threshold |
|---|---|---|---|
| (3,2) | (1,0,0,e) | O_7 | 44a > 117b |
| (2,3) | (1,1,e,0) | O_5 | 4b > 3a |
| (3,4) | (0,1,1,e) | O_7 | 117b > 44a |
| (4,3) | (0,0,e,1) | O_5 | 3a > 4b |

One free orbit per rep; thresholds unchanged (44/117 m = 6, 3/4 m = 2).
G tables = 25×K3407 (LEMMA G); Gt ∈ {25, 625} (K = 6's Gt = 1 becomes 25;
the sweep's m_gt25 = 2,245 q exactly matches K3407's gt1 = 2,245 q —
cross-validation of the lift); new value 5⁸ = 390625 (G(O_1,O_7) for
(3,2)/(3,4) e = 0). re-gaps = 5×K3407: 90 | gap(1,3), gap(5,7);
1440 | gap(1,5), gap(3,7); 2250 | gap(3,5); 3510 | gap(1,7).

**ASYMMETRY**: the K=6 → K=8 step adds 2 new endpoint orbits to type R
(k: 3 → 5, even orbits) and none to type M (k: 4 → 4, odd orbits) — the
two gamma types alternate orbit parity under lifting.

## Verification

- `outputs/k8orbit-subcase.json` — 8 checks ALL PASS: forced units /
  pass-fail orbit pattern (both types, 9 orbits × 2 kx × 2 aq × 8 reps);
  conjugation lemma f0 = −f1 (symbolic); eps forms with one-free-orbit
  identification, kx mirror, exact new-endpoint forms (336,−527)/(527,−336)/
  (−175,600); canonical-ordering lemma; border t² identities (5⁸, 5⁶, 5⁴, 5²);
  L0 lift j ∈ 1..7; symbolic gap divisibility via the 6-lattice for every
  (type, rep, branch, pair); grounding on the smallest real instance of all
  16 (type, rep, eps-branch) keys with the full per-q check.
- `outputs/k8orbit-sweep-1000000.json` — exhaustive sweep, all q < 10⁶ (both
  types): 19,564 q, 39,128 classes, 0 violations (k, orbit set, eps tables,
  lifted pointwise vs K = 6, all 10/6 G values + Gt vs exact Gaussian gcd,
  gap divisibility). Type R Gt = 1 in 6,225 q; type M Gt = 25 in 2,245 q.
- `outputs/k8orbit-sweep-oos-1600000.json` — out-of-sample [10⁶, 1.6·10⁶):
  10,641 q, 21,282 classes, 0 violations; r_gt1 = 3,429, m_gt25 = 1,215.

Total: 30,205 q, 60,410 classes, 0 violations.

## Scope

Universal over all q (proof: finite mod-6 forced-unit check + symbolic
linear-form sign classification + conjugation lemma + K3406 L0 lifting +
LEMMA G UFD argument; sweeps are confirmation, not the proof). 11×11 empty
board is UNKNOWN-invariant, consumes no verdicts; check.py/build.py not run
(no repo checkout, per fastlane convention). Related: K3347 (ORBIT6), K3348
(K2SHAPE), K3346 (FAM1), K3397 (RSHAPE), K3396 (DX3FAM1), K3403 (ETHRESH),
K3404 (GAMMATYPE), K3406 (R6LIFT), K3407 (M6ORBIT).
