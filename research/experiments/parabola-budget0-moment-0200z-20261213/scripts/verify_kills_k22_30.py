#!/usr/bin/env python3
# verify_kills_k22_30.py — cross-check of the k=22..30 boundary-board kill
# claims (0200z addendum sweep, 2026-12-13) with the INDEPENDENT Python
# implementation from the 0100z kit (verify_modpigeon.py: element expansion +
# itertools.combinations brute force, structurally different from the JS
# implementations). All new kills are at q <= 3, so the Python brute force is
# cheap. Surviving boards (k=22 n=779,780 / k=26 n=1311 / k=28 n=1650) are
# counting-feasible, NOT existence claims, and are not re-verified here.
import sys
sys.path.insert(0, 'scripts')
from verify_modpigeon import n_feasible, witness_ok

# (k, n, q, expected) ; expected 0 = kill claim
claims = [
    (23, 895, 2, 0), (23, 896, 2, 0),
    (24, 1022, 3, 0), (24, 1023, 3, 0),
    (25, 1161, 2, 0), (25, 1162, 2, 0),   # n=1162 is budget-0: also paper-killed (K2223)
    (26, 1312, 3, 0),
    (27, 1474, 2, 0), (27, 1475, 2, 0),
    (28, 1651, 3, 0),
    (29, 1840, 3, 0), (29, 1841, 2, 0),   # n=1841 is budget-0: also paper-killed (K2223)
    (30, 2043, 3, 0), (30, 2044, 3, 0),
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

print(f"# verify_kills_k22_30: total failures: {fails}")
sys.exit(0 if fails == 0 else 1)
