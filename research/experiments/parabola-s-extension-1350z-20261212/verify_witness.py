"""Independent witness verification (mirrors go_search.py verify_witness):
zero-sum safety on all 4-subsets, determinant spot-check, saturation of the
complement (every outside point is blocked by a zero-sum triple in the set).
"""
import itertools, json, sys
import geom

def verify(n, ts):
    ts = list(ts)
    assert len(ts) == len(set(ts)), (n, "dup", ts)
    # safety: no forbidden 4-subset, by BOTH predicates
    for quad in itertools.combinations(ts, 4):
        assert not geom.primary_forbidden(quad), (n, "primary", quad)
        assert not geom.independent_forbidden(quad), (n, "det", quad)
    # saturation: every outside point t has a triple in ts with sum + t == 0
    wset = set(ts)
    for t in range(-n, n + 1):
        if t in wset:
            continue
        assert any(sum(tri) + t == 0 for tri in itertools.combinations(ts, 3)), (n, t)
    return True

CASES = {
    23: [-23, -2, -1, 2, 4, 6, 9, 14],
    24: [-24, -14, 0, 1, 2, 4, 7, 14],
}
for n, ts in CASES.items():
    verify(n, ts)
    print(f"n={n} witness {sorted(ts)}: SAFE (both predicates) + SATURATED -> maximal, size {len(ts)}")
print("ALL WITNESS CHECKS PASS")
