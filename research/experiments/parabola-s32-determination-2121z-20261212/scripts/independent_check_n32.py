#!/usr/bin/env python3
"""Self-contained verification of the n=32 k=9 witness (2121z session).

Independent of any search engine and of verify_new_witnesses.py: recomputes
safety in three equivalent formulations and saturation in two, directly on
the integer board t in [-32, 32].

Witness (found by satcheck2.mjs at 1,022,676,845 nodes):
  t = {-20, -10, -7, -4, -3, -1, 1, 19, 32}
"""
import json
import os
import sys
from itertools import combinations
from collections import defaultdict

N = 32
S_T = [-20, -10, -7, -4, -3, -1, 1, 19, 32]


def main():
    inst_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "..", "solver", "instance_n32.json")
    inst = json.load(open(inst_path))
    points = inst["points"]
    quads = [tuple(q) for q in inst["quads"]]
    m = len(points)
    assert m == 2 * N + 1 and points == list(range(-N, N + 1))
    assert sorted(S_T) == S_T and len(set(S_T)) == 9

    sset = set(S_T)
    ok = True

    # (1) safety, formulation A: no quad of the instance lies inside S
    bad_a = [q for q in quads if set(points[i] for i in q) <= sset]
    print(f"[1a] quads fully inside S: {len(bad_a)} (expect 0)")
    ok &= not bad_a

    # (2) safety, formulation B: no 4-subset of S sums to zero
    zero4 = [c for c in combinations(S_T, 4) if sum(c) == 0]
    print(f"[1b] 4-subsets of S summing to 0: {len(zero4)}/{len(list(combinations(S_T,4)))} (expect 0)")
    ok &= not zero4

    # (3) safety, formulation C: no two disjoint pairs of S carry opposite sums
    ps = defaultdict(list)
    for a, b in combinations(range(9), 2):
        ps[S_T[a] + S_T[b]].append(frozenset((a, b)))
    conflicts = [(s, x, y) for s, pairs in ps.items() if -s in ps
                 for x in pairs for y in ps[-s] if x.isdisjoint(y)]
    print(f"[1c] opposite-sum disjoint pair conflicts: {len(conflicts)} (expect 0)")
    ok &= not conflicts

    # (4) saturation, formulation A: every outside t is blocked by a zero-sum triple
    unblocked = [t for t in range(-N, N + 1) if t not in sset
                 and not any(sum(tri) + t == 0 for tri in combinations(S_T, 3))]
    print(f"[2a] outside points: {m - 9}, unblocked: {len(unblocked)} (expect 0)")
    ok &= not unblocked

    # (5) saturation, formulation B: the 56 needed values -t are all triple sums
    ts = set(sum(c) for c in combinations(S_T, 3))
    need = sorted(-t for t in range(-N, N + 1) if t not in sset)
    missing = [v for v in need if v not in ts]
    print(f"[2b] distinct triple sums: {len(ts)}/84, needed values: {len(need)}, missing: {len(missing)} (expect 0)")
    ok &= not missing

    print("VERDICT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
