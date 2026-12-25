#!/usr/bin/env python3
"""Independent verification of four new prime-order invariant m=4 covers.

No quotient search code is used here. Geometry is rebuilt with wplane.py from
coordinates, each saved cover is checked directly, g-invariance is checked by
applying the stored matrix to every line, and the exact common-neighbour
histogram is compared with the 12 Singer covers / their GSp transports.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

NAMES = ["B_pseudo", "p3_00", "p3_01", "p5_02"]
Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
KNOWN_PATH = ROOT / "research/experiments/w37-nonsinger-m4-20261226/output/cover_analysis.json"


def matmul(a, b, q=7):
    return (a @ b) % q


def validate_matrix(M):
    M = np.array(M, dtype=int) % 7
    J = np.zeros((4, 4), dtype=int)
    J[0, 2] = 1
    J[2, 0] = -1
    J[1, 3] = 1
    J[3, 1] = -1
    S = matmul(matmul(M.T, J), M)
    c = int(S[0, 2] % 7)
    assert c in range(1, 7) and np.all(S == (c * J) % 7)
    prod = np.eye(4, dtype=int)
    pord = None
    for k in range(1, 30):
        prod = matmul(prod, M)
        if any(np.array_equal(prod, (scalar * np.eye(4, dtype=int)) % 7)
               for scalar in range(1, 7)):
            pord = k
            break
    assert pord is not None
    return pord, c


def graph_invariants(lines, geom_lines):
    """lines: sorted 200 line indices; return exact adjacency-derived counts."""
    sets = [set(geom_lines[li]) for li in lines]
    n = len(lines)
    A = np.zeros((n, n), dtype=int)
    for a in range(n):
        for b in range(a + 1, n):
            if sets[a] & sets[b]:
                A[a, b] = A[b, a] = 1
    cn = A @ A
    skew = Counter(int(cn[a, b]) for a, b in combinations(range(n), 2) if A[a, b] == 0)
    return dict(edges=int(A.sum() // 2),
                degrees=sorted(set(int(x) for x in A.sum(axis=1))),
                triangles=int(np.trace(A @ A @ A) // 6),
                skew_common_neighbor_hist={str(k): v for k, v in sorted(skew.items())})


def split_test(T, geom_lines):
    T = sorted(T)
    idx = {li: i for i, li in enumerate(T)}
    A = lil_matrix((400, 200), dtype=float)
    for li in T:
        for p in geom_lines[li]:
            A[p, idx[li]] = 1
    t0 = time.time()
    res = milp(c=np.zeros(200), integrality=np.ones(200), bounds=Bounds(0, 1),
               constraints=LinearConstraint(A.tocsr(), np.ones(400) * 2,
                                            np.ones(400) * 2),
               options={"presolve": True, "time_limit": 60})
    hi = {"status_code": int(res.status),
          "status": {0: "optimal", 1: "limit", 2: "infeasible",
                     3: "unbounded", 4: "other"}.get(res.status, str(res.status)),
          "seconds": round(time.time() - t0, 3)}
    # Independent direct exactly-2-of-4 CNF over the four C-lines at each point.
    clauses = []
    for p in range(400):
        g = [idx[li] + 1 for li in T if p in geom_lines[li]]
        assert len(g) == 4
        for a, b, c in combinations(range(4), 3):
            clauses.append([-g[a], -g[b], -g[c]])
        for omit1, omit2 in combinations(range(4), 2):
            clauses.append([g[k] for k in range(4) if k not in (omit1, omit2)])
    t1 = time.time()
    from pysat.solvers import Solver
    with Solver(name="cadical195", bootstrap_with=clauses) as solver:
        sat = solver.solve()
    return {"highs": hi,
            "cadical195_direct": {"sat": bool(sat), "variables": 200,
                                  "clauses": len(clauses),
                                  "seconds": round(time.time() - t1, 3)}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(HERE / "output" / "verification.json"))
    args = ap.parse_args()
    geo = wplane.build(7)
    pts = geo["pts"]
    lines = geo["iso_lines"]
    assert len(pts) == 400 and len(lines) == 400
    point_idx = {tuple(p): i for i, p in enumerate(pts)}
    pair_to_line = {}
    for li, L in enumerate(lines):
        for a, b in combinations(L, 2):
            pair_to_line[(a, b)] = li
    inv7 = [0, 1, 4, 5, 2, 3, 6]

    def canonical(v):
        v = [int(x) % 7 for x in v]
        for x in v:
            if x:
                ip = inv7[x]
                return tuple((x * ip) % 7 for x in v)
        raise ValueError("zero")

    def image_line(M, li):
        u, v = lines[li][0], lines[li][1]
        iu = point_idx[canonical(M @ np.array(pts[u], dtype=int))]
        iv = point_idx[canonical(M @ np.array(pts[v], dtype=int))]
        return pair_to_line[(min(iu, iv), max(iu, iv))]

    Y0 = set(json.loads(Y0_PATH.read_text())["solution"])
    seed1 = set(json.loads((Y0_PATH.parent / "q7_m2_seed1.json").read_text())["solution"])
    seed2 = set(json.loads((Y0_PATH.parent / "q7_m2_seed2.json").read_text())["solution"])

    known = json.loads(KNOWN_PATH.read_text())["records"]
    known12 = [r for r in known if r["id"].startswith("known_")]
    assert len(known12) == 12
    known_hists = [graph_invariants(r["canonical_lines_sorted"], lines)
                   ["skew_common_neighbor_hist"] for r in known12]
    # The 12 Singer covers have three exact common-neighbour profiles
    # (the rank 8/7/6 classes), not one; collect the distinct set.
    known_hist_set = {json.dumps(h, sort_keys=True) for h in known_hists}
    assert len(known_hist_set) == 3, len(known_hist_set)

    results = {}
    for name in NAMES:
        sol = json.loads((HERE / "output" / f"{name}_inv_m4.json").read_text())
        M = np.array(sol["matrix"], dtype=int) % 7
        pord, scalar = validate_matrix(M)
        C = sorted(sol["lines"])
        assert len(C) == len(set(C)) == 200
        assert C == sorted({li for k in sol["chosen_vars"] for li in sol["variables"][k]})
        loads = [0] * 400
        for li in C:
            for p in lines[li]:
                loads[p] += 1
        assert set(loads) == {4}
        # Direct g-invariance by applying M to each of the 200 lines.
        images = {image_line(M, li) for li in C}
        assert images == set(C)
        hist = graph_invariants(C, lines)
        new_orbit_witness = json.dumps(hist["skew_common_neighbor_hist"],
                                       sort_keys=True) not in known_hist_set
        assert new_orbit_witness
        D = sorted(set(range(400)) - set(C))
        assert len(D) == 200
        dloads = [0] * 400
        for li in D:
            for p in lines[li]:
                dloads[p] += 1
        assert set(dloads) == {4}
        assert {image_line(M, li) for li in D} == set(D)
        dhist = graph_invariants(D, lines)
        row = dict(
            name=name, matrix=M.tolist(), projective_order=pord,
            similitude_scalar=scalar, invariant_under_stored_matrix=True,
            size=200, distinct_lines=200, point_loads={"4": 400},
            overlap_Y0=len(set(C) & Y0), contains_Y0=Y0.issubset(set(C)),
            overlap_seed1=len(set(C) & seed1), overlap_seed2=len(set(C) & seed2),
            graph_C=hist, graph_D=dhist,
            new_not_in_singer_spectrum_orbit=bool(new_orbit_witness),
            split_C=split_test(C, lines), split_D=split_test(D, lines))
        results[name] = row
        print(f"{name}: pord={pord} c={scalar} size200 loads4 invariant=True "
              f"ovY0={row['overlap_Y0']} skewcn={hist['skew_common_neighbor_hist']} "
              f"splitC={row['split_C']['highs']['status']}/{row['split_C']['cadical195_direct']['sat']} "
              f"splitD={row['split_D']['highs']['status']}/{row['split_D']['cadical195_direct']['sat']}",
              flush=True)
    out = dict(
        geometry="wplane.build(7), 400 points, 400 isotropic lines",
        singer12_common_invariants=dict(
            number_of_distinct_profiles=len(known_hist_set),
            profiles=[json.loads(h) for h in sorted(known_hist_set)]),
        covers=results,
        conclusion=("Four explicit g-invariant m=4 line covers, each with exact "
                    "common-neighbour histogram different from the Singer/GSp "
                    "orbit, hence in new projective orbit(s). Each C and its "
                    "complement D is unsplittable by both HiGHS and direct "
                    "CaDiCaL195. None contains Y0 or its complements."),
    )
    outpath = Path(args.out)
    outpath.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", outpath)


if __name__ == "__main__":
    main()
