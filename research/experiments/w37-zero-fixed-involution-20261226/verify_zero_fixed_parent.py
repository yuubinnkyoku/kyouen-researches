#!/usr/bin/env python3
"""Independent verification of the pseudo-involution zero-fixed m4 parent.

Checks matrix/action, no selected fixed lines, loads, graph profile, full split
tests of C and complement D, and the 100-bit swapped-half split CNF.
"""
from __future__ import annotations

import itertools
import gzip
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix
from pysat.solvers import Solver

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402


def main():
    geo = wplane.build(7)
    pts, raw = geo["pts"], geo["iso_lines"]
    lines = [tuple(sorted(L)) for L in raw]
    pidx = {tuple(p): i for i, p in enumerate(pts)}
    inv7 = [0, 1, 4, 5, 2, 3, 6]

    def canon(v):
        v = [int(x) % 7 for x in v]
        for x in v:
            if x:
                ip = inv7[x]
                return tuple((y * ip) % 7 for y in v)
        raise ValueError("zero")

    pair_to_line = {}
    for li, L in enumerate(lines):
        for a, b in itertools.combinations(L, 2):
            pair_to_line[(a, b)] = li
    d = json.loads((HERE / "output/B_pseudo_zero_fixed_parent.json").read_text())
    M = np.array(d["matrix"], dtype=int) % 7
    J = np.zeros((4, 4), dtype=int)
    J[0, 2] = J[1, 3] = 1
    J[2, 0] = J[3, 1] = 6
    assert np.all(M.T @ J @ M % 7 == J)
    assert np.all(M @ M % 7 == 6 * np.eye(4, dtype=int) % 7)
    perm = []
    for L in lines:
        u = pidx[canon(M @ np.array(pts[L[0]], dtype=int))]
        v = pidx[canon(M @ np.array(pts[L[1]], dtype=int))]
        perm.append(pair_to_line[(min(u, v), max(u, v))])
    assert all(perm[perm[i]] == i for i in range(400))
    fixed = [i for i in range(400) if perm[i] == i]
    assert sorted(fixed) == sorted(d["fixed_lines"]) and len(fixed) == 8
    C = set(d["lines"])
    assert len(C) == 200 and not (C & set(fixed))
    assert all(perm[li] in C for li in C)
    pairs = []
    seen = set()
    for li in C:
        if li in seen:
            continue
        j = perm[li]
        assert j != li and j in C
        pairs.append((li, j))
        seen |= {li, j}
    assert len(pairs) == 100

    Y0 = set(json.loads((ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json").read_text())["solution"])

    def load_hist(T):
        h = [0] * 400
        for li in T:
            for p in lines[li]:
                h[p] += 1
        return h

    def graph_hist(T):
        arr = sorted(T)
        sets = [set(lines[li]) for li in arr]
        n = len(arr)
        A = np.zeros((n, n), dtype=int)
        for a in range(n):
            for b in range(a + 1, n):
                if sets[a] & sets[b]:
                    A[a, b] = A[b, a] = 1
        cn = A @ A
        h = Counter(int(cn[a, b]) for a, b in itertools.combinations(range(n), 2) if A[a, b] == 0)
        return {str(k): v for k, v in sorted(h.items())}

    def full_split_test(T):
        arr = sorted(T)
        idx = {li: i for i, li in enumerate(arr)}
        A = lil_matrix((400, 200), dtype=float)
        clauses = []
        for li in arr:
            for p in lines[li]:
                A[p, idx[li]] = 1
        res = milp(c=np.zeros(200), integrality=np.ones(200), bounds=Bounds(0, 1),
                   constraints=LinearConstraint(A.tocsr(), np.ones(400) * 2,
                                                np.ones(400) * 2),
                   options={"presolve": True, "time_limit": 60})
        for p in range(400):
            g = [idx[li] + 1 for li in arr if p in lines[li]]
            assert len(g) == 4
            for tri in itertools.combinations(range(4), 3):
                clauses.append([-g[k] for k in tri])
            for o1, o2 in itertools.combinations(range(4), 2):
                clauses.append([g[k] for k in range(4) if k not in (o1, o2)])
        with Solver(name="cadical195", bootstrap_with=clauses) as s:
            sat = s.solve()
        return dict(highs_status=int(res.status), highs=("infeasible" if res.status == 2 else str(res.status)),
                    cadical_sat=bool(sat), cnf_variables=100 if len(T) == 100 else 200,
                    cnf_clauses=len(clauses))

    loadC = load_hist(C)
    D = set(range(400)) - C
    loadD = load_hist(D)
    assert set(loadC) == {4} and set(loadD) == {4}
    histC, histD = graph_hist(C), graph_hist(D)
    # Compare to the four K3310 profiles and the 36 p5-invariant profiles.
    ver = json.loads((ROOT / "research/experiments/w37-symmetric-m4-covers-20261226/output/verification.json").read_text())
    k3310_hist = {json.dumps(r["graph_C"]["skew_common_neighbor_hist"], sort_keys=True)
                  for r in ver["covers"].values()}
    p5_path = ROOT / "research/experiments/w37-invariant-m4-census-20261226/output/p5_02_c_analysis.json"
    if p5_path.exists():
        p5 = json.loads(p5_path.read_text())
    else:
        with gzip.open(str(p5_path) + ".gz", "rt") as f:
            p5 = json.load(f)
    p5_hist = {json.dumps(h["hist"], sort_keys=True) for h in p5["hist_classes"]}
    keyC = json.dumps(histC, sort_keys=True)
    keyD = json.dumps(histD, sort_keys=True)
    assert keyC not in k3310_hist and keyC not in p5_hist
    extra_C_new_vs_all_known = True

    # Direct swapped-half CNF: x_i chooses first or second line of pair i.
    clauses = []
    for p in range(400):
        lits = []
        for i, (a, b) in enumerate(pairs):
            if p in lines[a]:
                lits.append(i + 1)
            if p in lines[b]:
                lits.append(-(i + 1))
        assert len(lits) == 4
        for tri in itertools.combinations(range(4), 3):
            clauses.append([-lits[k] for k in tri])
        for o1, o2 in itertools.combinations(range(4), 2):
            clauses.append([lits[k] for k in range(4) if k not in (o1, o2)])
    with Solver(name="cadical195", bootstrap_with=clauses) as s:
        swapped_sat = s.solve()
    assert not swapped_sat
    out = dict(
        matrix=M.tolist(), matrix_order=4, projective_order=2,
        fixed_lines=sorted(fixed), fixed_lines_selected=0,
        pairs_under_involution=len(pairs), invariant=True,
        parent_size=200, loads_C={"4": 400}, loads_complement_D={"4": 400},
        overlap_C_Y0=len(C & Y0), overlap_D_Y0=len(D & Y0),
        graph_C=histC, graph_D=histD,
        graph_C_new_vs_K3310_and_36_p5_profiles=extra_C_new_vs_all_known,
        split_C=full_split_test(C), split_D=full_split_test(D),
        swapped_half_CNF=dict(sat=False, variables=100, clauses=len(clauses)),
    )
    (HERE / "output/verification.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "graph_D"}, indent=1))


if __name__ == "__main__":
    main()
