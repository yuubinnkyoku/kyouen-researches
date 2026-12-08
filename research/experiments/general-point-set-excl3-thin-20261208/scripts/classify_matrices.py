#!/usr/bin/env python3
"""Full classification of thin CE grid sets from the JS 6x6 runs.
Dedupe by compressed class matrix; group by (r,s); dihedral orbits of matrices."""
import json
import os
from collections import Counter

W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")
data = json.load(open(os.path.join(W, "thin_excl3_indep_out.json")))

def compress(pts):
    xs = sorted({p[0] for p in pts}); ys = sorted({p[1] for p in pts})
    xi = {v: i for i, v in enumerate(xs)}; yi = {v: i for i, v in enumerate(ys)}
    r, s = len(xs), len(ys)
    M = [[0]*s for _ in range(r)]
    for x, y in pts: M[xi[x]][yi[y]] += 1
    return M

def mat_key(M):
    return ";".join(",".join(map(str, row)) for row in M)

def dihedral_orbit_rep(M):
    """min over 8 symmetries of the class matrix (transpose + row/col reversals)."""
    forms = set()
    def variants(M):
        yield M
        yield [list(row) for row in zip(*M)]  # transpose
    for N in variants(M):
        for f in (lambda M: M,
                  lambda M: [row[::-1] for row in M],
                  lambda M: M[::-1],
                  lambda M: [row[::-1] for row in M[::-1]]):
            forms.add(mat_key(f(N)))
    return min(forms)

for mkey in ("exh66_m10", "exh66_m11"):
    lst = data[mkey]["thin_ce_list"]
    total = data[mkey]["thin_counterexamples"]
    assert len(lst) == total, (len(lst), total)
    mats = {}
    for pts in lst:
        M = compress([tuple(p) for p in pts])
        k = mat_key(M)
        mats.setdefault(k, {"M": M, "count": 0})
        mats[k]["count"] += 1
    print(f"== {mkey}: {total} grid sets -> {len(mats)} distinct compressed matrices ==")
    # multiplicity check: count == C(6,r)*C(6,s)
    from math import comb
    bad = 0
    by_rs = Counter()
    orbits = set()
    for k, v in mats.items():
        M = v["M"]; r, s = len(M), len(M[0])
        mult = comb(6, r) * comb(6, s)
        if v["count"] != mult:
            bad += 1
            print(f"  MULTPLICITY MISMATCH r={r} s={s} count={v['count']} expected={mult}")
        by_rs[(r, s)] += 1
        orbits.add(dihedral_orbit_rep(M))
    print(f"multiplicity C(6,r)*C(6,s) holds for all: {bad == 0}")
    print(f"matrices by (r,s): {dict(sorted(by_rs.items()))}")
    print(f"distinct dihedral orbits of matrices: {len(orbits)}")
    # orbit sizes
    orb_count = Counter()
    for k, v in mats.items():
        orb_count[dihedral_orbit_rep(v["M"])] += 1
    print(f"orbit size distribution: {dict(sorted(Counter(orb_count.values()).items()))}")
    print()
