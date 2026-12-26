# claim 2026-12-26 0645z orbitall

K3413 K63-ORBITALL (proved, universal): grand orbit theorem
for the whole M = 5^K q family (q = 1 mod 12 prime, q >= 13),
all K, both gamma types. (G0) pass criterion: orbit O_j passes
for rep r iff pi5^(K-2j) * r_eff in U6 (mod 6) for some eps
(r_eff = r or conj(r)); proof: B_j = pi5^j pi5c^(K-j) =
5^min(j,K-j) pi5^(2j-K) exact in Z[i], 5 involution mod 6,
5*U6 = U6, U6 = unit group of Z[i]/6; rep-independent within
each type. (G1) type R iff K-2j = 0,4 mod 8 (pi5 order 8 mod
6). (G2) type M iff K-2j = 2,6 mod 8. (G3) R/M passing sets
partition all K+1 orbits; k_R = K/2 + [4|K], k_M = K/2 +
[K=2 mod 4], k_R + k_M = K+1; endpoint advantage ALTERNATES
(K=0 mod 4 -> R, K=2 mod 4 -> M); both kx always nonempty,
one point per passing orbit per class. (G4) K=4/6/8 match
K3348/K3406/K3407/K3410; NEW K=10: R {1,3,5,7,9} k=5 pure
lift, M {0,2,4,6,8,10} k=6 with endpoints (opposite of
K3410's naive guess); NEW K=12: R {0..12} k=7, M {1,3,..,11}
k=6. (G5) ODD-K VACUITY: odd K gives C_1 = C_5 = EMPTY for
all q, both types (odd m never passes); the odd-K 5^K q
family contributes nothing (odd-K lane: K3349 I-family).

Verification: subcase 8 checks ALL PASS (pi5 order-8 table,
B_j identity K=2..16, criterion table 8 reps x m mod 8 both
eps, partition K=2..16, forced-unit uniqueness K in
{4,6,8,10}, grounding K in {4,6,8,10,12}, odd-K vacuity K in
{3,5,7}); sweep K in {4,6,8,10} q < 1e6: 19,564 q / 39,128
classes per K, 0 violations; oos [1e6, 2e6): 17,616 q /
35,232 classes per K, 0 violations; K=12 q < 1e5: 2,374 q /
4,748 classes, 0 violations. Kit:
research/experiments/korbitall-0645z-20261226/ (README,
scripts/korbitall.py, outputs x4, MANIFEST-sha256). Item:
research/knowledge/items/K3413-k63-orbitall.md.

Scope: universal (finite mod-6 criterion table + exact Z[i]
identity + residue arithmetic mod 8 + forced-unit finite
check; sweeps are confirmation, not the proof). Orbit-level
only: eps tuples, G tables, Gt, gap divisibility remain per-K
results. 11x11 empty board UNKNOWN-invariant, no verdicts
consumed; check.py/build.py not run (no repo checkout, per
fastlane convention).
