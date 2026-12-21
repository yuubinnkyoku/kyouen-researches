#!/usr/bin/env python3
"""Self-contained verification of saturated sets on the n=33 parabola board.

Independent of any search engine: recomputes safety in three equivalent
formulations (instance-quad table, zero-sum 4-subsets, independent geometric
generalized-circle determinant via geom.py) and saturation in two, directly on
the integer board t in [-33, 33].

Checks (default): the 10-point upper-bound witness S10 (s(33) <= 10).
With --witness9 t1,t2,...: also checks a 9-point witness (s(33) <= 9).
"""
import json
import os
import sys
from itertools import combinations
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom

N = 33
S10 = [-17, -12, -8, -6, -4, 0, 1, 6, 30, 32]

def check(S_T, label):
    inst_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "..", "solver", "instance_n33.json")
    inst = json.load(open(inst_path))
    points = inst["points"]
    quads = [tuple(q) for q in inst["quads"]]
    m = len(points)
    assert m == 2 * N + 1 and points == list(range(-N, N + 1))
    assert sorted(S_T) == S_T and len(set(S_T)) == len(S_T)
    sset = set(S_T)
    ok = True
    bad_a = [q for q in quads if set(points[i] for i in q) <= sset]
    print(f"[{label} 1a] quads fully inside S: {len(bad_a)} (expect 0)")
    ok &= not bad_a
    zero4 = [c for c in combinations(S_T, 4) if sum(c) == 0]
    print(f"[{label} 1b] 4-subsets of S summing to 0: {len(zero4)}/{len(list(combinations(S_T, 4)))} (expect 0)")
    ok &= not zero4
    bad_g = [c for c in combinations(S_T, 4) if geom.independent_forbidden(c)]
    print(f"[{label} 1c] cocircular (independent det) 4-subsets: {len(bad_g)} (expect 0)")
    ok &= not bad_g
    unblocked = [t for t in range(-N, N + 1) if t not in sset
                 and not any(sum(tri) + t == 0 for tri in combinations(S_T, 3))]
    print(f"[{label} 2a] outside points: {m - len(S_T)}, unblocked: {len(unblocked)} (expect 0)")
    ok &= not unblocked
    ts = set(sum(c) for c in combinations(S_T, 3))
    need = sorted(-t for t in range(-N, N + 1) if t not in sset)
    missing = [v for v in need if v not in ts]
    print(f"[{label} 2b] distinct triple sums: {len(ts)}, needed values: {len(need)}, missing: {len(missing)} (expect 0)")
    ok &= not missing
    return ok

def main():
    ok = check(S10, "S10")
    if len(sys.argv) > 2 and sys.argv[1] == "--witness9":
        w9 = sorted(int(x) for x in sys.argv[2].split(","))
        ok &= check(w9, "S9")
    print("VERDICT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
