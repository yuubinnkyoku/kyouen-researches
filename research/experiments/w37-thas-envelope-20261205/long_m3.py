"""Long, symmetry-broken exact-3 search for a 3-ovoid of W(3,7).

Motivation (the K item for this directory).  The two-sided census shows that on
the point side the only infeasible m for q = 3, 5 are m = 1 and m = q, and these
are one statement, because the complement of an m-ovoid is a
(q+1-m)-ovoid and q+1-1 = q.  So all known point-side infeasibility in W(3,q)
is Thas's no-ovoid theorem.  At q = 7, m = 3 pairs with m = 5 and neither is 1
or 7, so m = 3 is the first point-side case Thas does not reach.

Every relaxation tried so far is feasible at (q, m) = (7, 3): rational LP, mod 2,
the integer box, all moment identities.  Earlier rounds read that as an
obstruction.  The alternative reading is that the object exists and the sensors
are too weak, which the previous round measured directly: HiGHS could not find
the *known* 3-cover of W(3,7) in 120 s either.

This script runs the plain 0/1 system for a long time under the largest
lossless symmetry break available, so a positive answer is a genuine 3-ovoid and
a negative answer is a genuine infeasibility proof.

Lossless breaks (exact, not heuristic):

  * PSp(4,7) is transitive on the 400 points and a 3-ovoid has 150 > 0 points,
    so some translate of any 3-ovoid contains the fixed point p0: x[p0] = 1.
  * Let L be a fixed isotropic line through p0 and G_L the subgroup of
    PSp(4,7) fixing p0 and L.  G_L acts on L fixing p0 as a group of order 7,
    transitive on the 7 points of L other than p0.  A 3-ovoid meets L in p0 plus
    two others, so some element of G_L can be used to place one of them at the
    fixed point q0: x[q0] = 1.

The break-1 run is kept as a control.  If break2 is infeasible while break1 is
feasible, the G_L transitivity claim above is false and the break2 result must
be discarded.
"""
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "w37-dualside-census-20261205"))

import geom  # noqa: E402

OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)


def build(q=7):
    """geom.build already returns lines as sets of point indices."""
    pts, idx, raw = geom.build(q)
    n = len(pts)
    lines = [sorted(L) for L in raw]
    rows, cols = [], []
    for i, L in enumerate(lines):
        for j in L:
            rows.append(i)
            cols.append(j)
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(lines), n))
    return A, n, pts, idx, lines


def point_perp_rows(q, pts, idx):
    """Matrix E with (E x)_p = |S cap p^perp|.

    Redundant given the line rows (sum the q+1 isotropic lines through p), but
    redundant rows can still strengthen the LP relaxation, so they are offered
    as an option rather than assumed to help.
    """
    rows, cols = [], []
    for j, p in enumerate(pts):
        for k, w in enumerate(pts):
            if (p[0] * w[1] - p[1] * w[0] + p[2] * w[3] - p[3] * w[2]) % q == 0:
                rows.append(j)
                cols.append(k)
    return csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(pts), len(pts)))


def verify(x, m, pts, idx, lines):
    """Exact re-check of the 0/1 system, independent of the solver's report."""
    if any(abs(v - round(v)) > 1e-9 for v in x):
        return False, None
    loads = {}
    for L in lines:
        k = sum(int(round(x[j])) for j in L)
        loads[k] = loads.get(k, 0) + 1
    ok = all(k == m for k in loads) and sum(int(round(v)) for v in x) == m * (7**2 + 1)
    return ok, {str(k): v for k, v in sorted(loads.items())}


def solve(name, A, n, extra, m, fixed, time_limit, pts, idx, lines, q=7):
    cons = [LinearConstraint(A, np.full(A.shape[0], m), np.full(A.shape[0], m))]
    if extra is not None:
        # |S cap p^perp| - (q+1)m + q*x_p = 0
        E2 = extra + q * csr_matrix(
            (np.ones(extra.shape[0]), (np.arange(extra.shape[0]), np.arange(extra.shape[0]))),
            shape=extra.shape,
        )
        rhs = np.full(extra.shape[0], (q + 1) * m, dtype=float)
        cons.append(LinearConstraint(E2, rhs, rhs))
    lo = np.zeros(n)
    hi = np.ones(n)
    for j, v in fixed.items():
        lo[j] = v
        hi[j] = v
    t0 = time.time()
    res = milp(
        c=np.zeros(n),
        constraints=cons,
        integrality=np.ones(n),
        bounds=Bounds(lo, hi),
        options={"time_limit": float(time_limit), "mip_rel_gap": 0.0},
    )
    dt = time.time() - t0
    rec = {
        "job": name,
        "m": m,
        "fixed": {str(k): int(v) for k, v in sorted(fixed.items())},
        "time_limit_s": time_limit,
        "wall_s": round(dt, 2),
        "status": int(res.status),
        "status_meaning": {0: "optimal", 1: "time limit", 2: "infeasible"}.get(
            int(res.status), str(res.message)[:60]
        ),
    }
    if res.x is not None:
        ok, hist = verify(res.x, m, pts, idx, lines)
        rec["load_histogram"] = hist
        rec["verified_m_ovoid"] = bool(ok)
        rec["sum"] = int(round(sum(res.x)))
        if ok:
            rec["point_set"] = [j for j in range(n) if int(round(res.x[j]))]
    else:
        rec["load_histogram"] = None
        rec["verified_m_ovoid"] = False
    print(json.dumps({k: v for k, v in rec.items() if k != "point_set"}), flush=True)
    return rec


if __name__ == "__main__":
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 1800.0
    A, n, pts, idx, lines = build(7)
    perp = point_perp_rows(7, pts, idx)

    p0 = 0
    L0 = next(L for L in lines if p0 in L)
    q0 = next(j for j in L0 if j != p0)

    jobs = [
        ("break2_plain", None, {p0: 1, q0: 1}),
        ("break1_control", None, {p0: 1}),
        ("break2_perp", perp, {p0: 1, q0: 1}),
    ]
    out = []
    for name, ex, fixed in jobs:
        out.append(solve(name, A, n, ex, 3, fixed, budget, pts, idx, lines))
        with open(os.path.join(OUT, "long_m3.json"), "w") as f:
            json.dump(out, f, indent=1)
    print("done", flush=True)
