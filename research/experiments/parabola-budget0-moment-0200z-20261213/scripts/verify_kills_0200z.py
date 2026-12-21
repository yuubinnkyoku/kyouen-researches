#!/usr/bin/env python3
# verify_kills_0200z.py — cross-check of the 0200z session's residue-pigeonhole
# kill claims with the INDEPENDENT Python implementation from the 0100z kit
# (verify_modpigeon.py: element expansion + itertools.combinations brute force,
# structurally different from both JS implementations).
# Scope: all kill claims with q <= 6 (cheap for the Python brute force).
# The two high-q kills (12,115,q=14) and (20,578,q=9) are covered by the
# independent JS implementation indep_pigeon.mjs (Python brute force would
# need ~10^9..10^10 combination steps there).
import sys
sys.path.insert(0, 'scripts')
from verify_modpigeon import n_feasible, witness_ok

# (k, n, q, expected) ; expected 0 = kill claim
claims = [
    (11, 87, 4, 0), (13, 148, 2, 0), (13, 149, 2, 0),
    (14, 187, 6, 0), (14, 188, 3, 0),
    (15, 233, 2, 0), (15, 234, 2, 0),
    (17, 346, 2, 0), (17, 347, 2, 0), (17, 348, 2, 0),
    (18, 416, 3, 0),
    (20, 579, 3, 0),
    (21, 673, 2, 0), (21, 674, 2, 0), (21, 675, 2, 0),
]
fails = 0
for k, n, q, exp in claims:
    cnt, reason = n_feasible(n, k, q)
    ok = cnt == exp
    if not ok:
        fails += 1
    print(f"k={k} n={n} q={q}: python feasible_distributions={cnt} "
          f"(expected {exp}) [{'OK' if ok else '*** MISMATCH ***'}]")

# real-witness sanity (must be feasible at every q = 2..20)
w32 = [-20, -10, -7, -4, -3, -1, 1, 19, 32]
w40 = [-24, -15, -12, -4, -1, 0, 1, 6, 32, 34]
for label, w, n in [('n32-9pt', w32, 32), ('n40-10pt', w40, 40)]:
    bad = [q for q in range(2, 21) if not witness_ok(w, n, q)]
    if bad:
        fails += 1
    print(f"sanity {label}: infeasible-q list = {bad} (empty = pass)")

print(f"# verify_kills_0200z: total failures: {fails}")
sys.exit(0 if fails == 0 else 1)
