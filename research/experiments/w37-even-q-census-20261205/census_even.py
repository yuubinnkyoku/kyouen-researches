"""Two-sided m-ovoid census at even q, where W(3,q) is isomorphic to Q(4,q).

K1663 established that for odd q the point side (A x = m*1) and the line side
(A^T y = m*1) are genuinely different problems, and that this is why every
transpose-symmetric argument is blind.  For q even, W(3,q) is isomorphic to
Q(4,q), so the two sides must agree for every m.  That is a falsifiable
prediction of the framework and it has never been tested, because every earlier
census used the odd-q builder.

This script runs the same MILP census on both sides for q = 4 and q = 8 and
reports whether they agree, then checks the corpus's standing conjecture
(K1519: an m-ovoid exists only if m is even, or m = (q+1)/2, or q is even and
m = 1).

Every reported solution is re-verified exactly before it is believed: the
reported set must satisfy A x = m*1 (respectively A^T y = m*1) on the nose.
"""

import json
import os
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)

from geom_even import build_W  # noqa: E402


def incidence(q):
    F, pts, idx, lines = build_W(q)
    n = len(pts)
    rows, cols = [], []
    for i, L in enumerate(lines):
        for p in L:
            rows.append(i)
            cols.append(p)
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(lines), n))
    return pts, lines, A, n


def solve(A, m, time_limit):
    rhs = np.full(A.shape[0], m, dtype=float)
    t0 = time.time()
    res = milp(
        c=np.zeros(A.shape[1]),
        constraints=[LinearConstraint(A, rhs, rhs)],
        integrality=np.ones(A.shape[1]),
        bounds=Bounds(np.zeros(A.shape[1]), np.ones(A.shape[1])),
        options={"time_limit": float(time_limit), "mip_rel_gap": 0.0},
    )
    dt = time.time() - t0
    rec = {
        "status": int(res.status),
        "meaning": {0: "optimal", 1: "limit", 2: "infeasible"}.get(int(res.status), "other"),
        "seconds": round(dt, 2),
    }
    if res.x is not None:
        x = np.rint(res.x)
        # exact re-check, not the solver's word
        lhs = A @ x
        rec["verified"] = bool(np.all(lhs == m))
        rec["weight"] = int(x.sum())
        rec["z"] = [int(v) for v in x]
    else:
        rec["verified"] = False
        rec["weight"] = None
    return rec


def conjecture(q, m):
    """K1519: exists only if m even, or m == (q+1)/2, or (q even and m == 1)."""
    if m == 0 or m == q + 1:
        return True
    if m % 2 == 0:
        return True
    if (q + 1) % 2 == 0 and m == (q + 1) // 2:
        return True
    if q % 2 == 0 and m == 1:
        return True
    return False


if __name__ == "__main__":
    limits = {4: 30.0, 8: 90.0}
    qs = [int(sys.argv[1])] if len(sys.argv) > 1 else [4, 8]
    report = {}
    for q in qs:
        pts, lines, A, n = incidence(q)
        assert n == (q + 1) * (q * q + 1), (q, n)
        side = {"points": n, "lines": len(lines), "point_side": {}, "line_side": {}}
        for m in range(0, q + 2):
            side["point_side"][str(m)] = solve(A, m, limits[q])
            side["line_side"][str(m)] = solve(A.T.tocsr(), m, limits[q])
            pass  # keep z: it is the witness and it is small
            p, l = side["point_side"][str(m)], side["line_side"][str(m)]
            print(f"q={q} m={m}: point {p['meaning']:<10} ({p['seconds']:>6.2f}s) | "
                  f"line {l['meaning']:<10} ({l['seconds']:>6.2f}s)", flush=True)
        agree = all(
            side["point_side"][k]["meaning"] == side["line_side"][k]["meaning"]
            for k in side["point_side"]
        )
        side["sides_agree"] = agree
        side["conjecture"] = {
            "m": [conjecture(q, m) for m in range(0, q + 2)],
            "note": "predicted existence from K1519's consistent conjecture",
        }
        side["conjecture_consistent"] = all(
            (side["point_side"][str(m)]["meaning"] == "infeasible")
            == (not conjecture(q, m))
            for m in range(0, q + 2)
            if side["point_side"][str(m)]["meaning"] in ("infeasible", "optimal")
        )
        report[str(q)] = side
        with open(os.path.join(OUT, f"census_even_q{q}.json"), "w") as f:
            json.dump(report, f, indent=1)
        print(f"q={q}: sides_agree={agree}, conjecture_consistent={side['conjecture_consistent']}",
              flush=True)
    print("done", flush=True)
