# m6orbit-0645z-20261226 — K63-M6ORBIT (K3407): type M I6R1 orbit-level theorem (M = 5^6 q)

fastlane 0645z, 2026-12-26. Verifier: `scripts/m6orbit.py` (deterministic, stdlib only).
Companion of K3406 (K63-R6LIFT, type R I6R1); together these complete the K = 6
I6R1 orbit-level picture for both gamma types.

## Setting

M = 15625q = 5^6 q, q ≡ 1 (mod 12) prime, q ≥ 13, π_q = a+bi canonical
(a ≥ b ≥ 1, q = a²+b²). q ≡ 1 (mod 12) forces (a mod 6, b mod 6) ∈
{(1,0),(0,1),(5,0),(0,5)} (type R) ∪ {(3,2),(2,3),(3,4),(4,3)} (type M).
Type M reps: 4 reps, 2 classes (kx ∈ {1,5}), elements from K3347's orbit
structure O_j = unit · π5^j π5c^(6−j) · π_q^ε, ε ∈ {0,1}.

## Theorem (M1–M4), universal over all type M q

**(M1) Orbit level.** Every type M I6R1 class C_kx (kx ∈ {1,5}) has exactly
k = 4 points, one per passing orbit O_0, O_2, O_4, O_6; both kx classes are
always nonempty. This is a constructive proof of GAMMATYPE B4's I6R1 type M
k = 4 prediction. The lifted orbits {2,4} = 5×{1,3} inherit K3348's type M
pair geometry pointwise (K3406 L0 transfer with kx swapped); the endpoint
orbits {0,6} (bases π5c⁶ = −117−44i, π5⁶ = −117+44i) pass with forced units
per rep (finite mod-6 check; odd orbits {1,3,5} fail for all type M reps).

**(M2) eps quadruples** (eps(O_0), eps(O_2), eps(O_4), eps(O_6)) for kx = 1
(kx = 5 flips every eps; "im form" = im of the eps=1 candidate, linear in (a,b)):

| rep (a,b) mod 6 | O_0 | O_2 | O_4 | O_6 | free orbit | threshold (eps=1 iff) |
|---|---|---|---|---|---|---|
| (3,2) | 0 (−44,−117) | 1 (100,−75) | 1 (100,75) | e6 (−44,117) | O_6 | 117b > 44a |
| (2,3) | 0 (−117,44) | 0 (−75,−100) | e4 (75,−100) | 1 (117,44) | O_4 | 3a > 4b |
| (3,4) | 1 (44,117) | 0 (−100,75) | 0 (−100,−75) | e6 (44,−117) | O_6 | 44a > 117b |
| (4,3) | 1 (117,−44) | 1 (75,100) | e4 (−75,100) | 0 (−117,−44) | O_4 | 4b > 3a |

Exactly ONE free orbit per rep. Free-orbit thresholds are the π5^m coefficient
ratios with m = |K−2j|: 44/117 (m = 6, π5⁶ = −117+44i) for O_6, 3/4 (m = 2,
π5² = 3+4i) for O_4. Together with K3406's 7/24 (type R, m = 4), this
confirms ALL THREE ETHRESH E7 K = 6 predictions {3/4, 7/24, 44/117}.
Border equalities are impossible: 3a = 4b → q = 25t²; 44a = 117b or
117b = 44a → q = (44²+117²)t² = 15625t² = 5⁶ t² — never prime.

**(M3) G tables.** G(O_i,O_j) = 5^(min(xi,xj)+min(6−xi,6−xj)) · q^[same eps],
xi = orbit exponent (j if eps = 1 else 6−j); Gt (gcd of all four) analogous.
NEW VALUES vs K = 4: 5⁶ = 15625 appears (e.g. G(O_0,O_4) for (3,2)/(2,3),
G(O_0,O_6) for (3,2) e6=1 / (3,4) e6=0); G(O_0,O_6) = q for (3,2) e6=0 and
(3,4) e6=1 (5-exponent 0 with same eps); and **Gt = 1** for (3,2) e6=0 and
(3,4) e6=1 — the four points are JOINTLY COPRIME, the first Gt = 1 in the
M = 5^K q family (K = 4 minimum was 25; K3348/K3406). Gt = q never occurs
(eps quadruples are always mixed).

**(M4) re-gaps.** All 6 pairwise re-gaps are explicit linear forms in (a,b);
every re-gap is divisible by 18 on type M residues (inner forms ≡ 3 mod 6),
the same 18-divisibility as K = 4 type R (K3348).

## Verification

- `outputs/m6orbit-subcase.json` — 5 checks ALL PASS: forced units per
  (rep, orbit, kx) with odd-orbit failure; symbolic eps forms with mirror
  negation, exactly-one-free-orbit, π5^m ratio identification; border
  impossibilities (t² identities); K3406 L0 lift identities for j ∈ {2,4};
  grounding on the smallest real instance of all 8 (rep, eps-branch) keys
  with the full per-q check.
- `outputs/m6orbit-sweep-1000000.json` — exhaustive sweep, all type M q < 10⁶:
  9,804 q, 19,608 classes, 0 violations (k = 4, orbit set, eps quadruples,
  lifted pair = 5×K=4 pair pointwise, all 6 G values + Gt vs exact Gaussian
  gcd, 18 | re-gaps). Gt = 1 in 2,245 q.
- `outputs/m6orbit-sweep-oos-1600000.json` — out-of-sample [10⁶, 1.6·10⁶):
  5,296 q, 10,592 classes, 0 violations; Gt = 1 in 1,215 q.

Total: 15,100 q, 30,200 classes, 0 violations.

## Scope

Universal over all type M I6R1 q (proof: forced-unit mod-6 finiteness +
symbolic linear-form sign classification + K3406 L0 lifting; sweep is
confirmation, not the proof). 11×11 empty board is UNKNOWN-invariant,
consumes no verdicts; check.py/build.py not run (no repo checkout, per
fastlane convention). Related: K3347 (ORBIT6), K3348 (K2SHAPE), K3346
(FAM1), K3397 (RSHAPE), K3396 (DX3FAM1), K3403 (ETHRESH), K3404
(GAMMATYPE), K3406 (R6LIFT).
