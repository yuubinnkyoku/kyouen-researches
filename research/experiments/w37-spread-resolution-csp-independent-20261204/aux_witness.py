"""Auxiliary witness hunting with HiGHS (scipy.optimize.milp).

This is NOT the experiment's solver; it exists only to establish, by a route
that shares no code with the DFS, that the (7,2) instance really is satisfiable.
Every object it returns is verified with geom_from_scratch.validate_ovoid.

Formulation 1 (preferred): four-colouring / 4-partition.
    y[p][c] in {0,1},  sum_c y[p][c] = 1 for every point p,
                       sum_{p in L} y[p][c] = 2 for every line L and colour c.
Any colour class of a feasible y is a 2-ovoid of W(3,7), and the four colour
classes are pairwise disjoint and cover all 400 points.  This is a much more
constrained system than a single 2-ovoid, hence far easier for branch and bound.

Formulation 2 (fallback): a single 2-ovoid, with the (harmonic) symmetry
breaking x[p0] = 1 plus the redundant total sum = 100 and a random objective to
escape the degenerate LP face.
"""

import json
import sys
import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix

import geom_from_scratch as G


def four_colouring_milp(A, time_limit=150.0):
    nlines, npoints = A.shape
    C = 4
    nvar = npoints * C
    rows = []
    lb = []
    ub = []
    # sum_c y[p][c] = 1
    for p in range(npoints):
        rows.append({p * C + c: 1.0 for c in range(C)})
        lb.append(1.0)
        ub.append(1.0)
    # sum_{p in L} y[p][c] = 2
    for li in range(nlines):
        for c in range(C):
            d = {}
            for p in np.nonzero(A[li])[0]:
                d[int(p) * C + c] = 1.0
            rows.append(d)
            lb.append(2.0)
            ub.append(2.0)
    M = lil_matrix((len(rows), nvar))
    for i, d in enumerate(rows):
        for j, v in d.items():
            M[i, j] = v
    res = milp(c=np.zeros(nvar),
               constraints=LinearConstraint(csr_matrix(M),
                                            np.array(lb), np.array(ub)),
               integrality=np.ones(nvar),
               bounds=Bounds(np.zeros(nvar), np.ones(nvar)),
               options={"time_limit": time_limit, "disp": False})
    return res


def single_ovoid_milp(A, m, fixed_in=(), total=None, seed=0, time_limit=120.0):
    nlines, npoints = A.shape
    rng = np.random.RandomState(seed)
    cons = [(A, np.full(nlines, m, float), np.full(nlines, m, float))]
    lo = np.zeros(npoints)
    hi = np.ones(npoints)
    for p in fixed_in:
        lo[p] = hi[p] = 1.0
    if total is not None:
        cons.append((np.ones((1, npoints)), np.array([total], float),
                     np.array([total], float)))
    Aeq = np.vstack([c[0] for c in cons])
    lb = np.concatenate([c[1] for c in cons])
    ub = np.concatenate([c[2] for c in cons])
    cost = rng.choice([-1.0, 1.0], size=npoints)
    res = milp(c=cost,
               constraints=LinearConstraint(csr_matrix(Aeq), lb, ub),
               integrality=np.ones(npoints),
               bounds=Bounds(lo, hi),
               options={"time_limit": time_limit, "disp": False})
    return res


def main():
    q = 7
    pts, lines = G.build_isotropic_lines(q)
    A = np.zeros((len(lines), len(pts)), dtype=np.int64)
    for li, L in enumerate(lines):
        for p in L:
            A[li, p] = 1

    out = {}
    # ---------------- formulation 1
    t0 = time.time()
    res = four_colouring_milp(A, time_limit=150.0)
    secs = round(time.time() - t0, 2)
    print("4-colouring MILP: status %d (%s) %.1fs"
          % (int(res.status), res.message, secs), flush=True)
    out["four_colouring"] = {"status": int(res.status),
                             "message": str(res.message),
                             "seconds": secs}
    if int(res.status) == 0:
        y = np.round(res.x).astype(int).reshape(len(pts), 4)
        classes = [[p for p in range(len(pts)) if y[p][c] == 1] for c in range(4)]
        checks = []
        for c, sel in enumerate(classes):
            v = G.validate_ovoid(sel, lines, 2, q)
            checks.append({"class": c, "size": v["size"],
                           "is_2ovoid": v["is_m_ovoid"],
                           "hist": v["line_count_histogram"]})
            print("  class %d: size %d is_2ovoid %s hist %s"
                  % (c, v["size"], v["is_m_ovoid"], v["line_count_histogram"]),
                  flush=True)
        allp = [p for sel in classes for p in sel]
        out["four_colouring"].update({
            "classes": checks,
            "pairwise_disjoint_and_cover": (len(set(allp)) == len(pts) == len(allp)),
            "witness_first_class": classes[0],
        })
        with open("runs/twoovoid_witness_from_milp.json", "w", encoding="utf-8") as f:
            json.dump(classes[0], f)
        with open("runs/four_2ovoid_partition_from_milp.json", "w", encoding="utf-8") as f:
            json.dump(classes, f)
    else:
        # ---------------- formulation 2 fallback
        for seed in range(3):
            t0 = time.time()
            res2 = single_ovoid_milp(A, 2, fixed_in=(0,), total=2 * (q * q + 1),
                                     seed=seed, time_limit=90.0)
            secs2 = round(time.time() - t0, 2)
            print("single 2-ovoid MILP seed %d: status %d (%s) %.1fs"
                  % (seed, int(res2.status), res2.message, secs2), flush=True)
            out.setdefault("single_ovoid", []).append(
                {"seed": seed, "status": int(res2.status),
                 "message": str(res2.message), "seconds": secs2})
            if int(res2.status) == 0:
                sel = [int(i) for i in np.nonzero(res2.x > 0.5)[0]]
                v = G.validate_ovoid(sel, lines, 2, q)
                print("  FOUND size %d valid %s" % (len(sel), v["is_m_ovoid"]),
                      flush=True)
                out["single_ovoid"][-1]["valid"] = v["is_m_ovoid"]
                if v["is_m_ovoid"]:
                    with open("runs/twoovoid_witness_from_milp.json", "w",
                              encoding="utf-8") as f:
                        json.dump(sel, f)
                break
    with open("runs/aux_witness.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("written runs/aux_witness.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
