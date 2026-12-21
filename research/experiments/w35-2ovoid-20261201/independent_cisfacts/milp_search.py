"""MILP feasibility search for m-ovoids of W(3,5) using scipy's HiGHS interface.

Variables x_p in {0,1}; constraints sum_{p in L} x_p = m for all 156 lines.
HiGHS is exact for the integrality/infeasibility questions it reports, and every
feasible point it returns is re-verified point-by-point against all 156 lines.
"""
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds


def incidence_matrix(masks):
    v, b = masks["v"], masks["b"]
    A = np.zeros((b, v), dtype=float)
    for li, L in enumerate(masks["lines"]):
        A[li, L] = 1.0
    return A


def milp_m_ovoid(masks, m, time_limit=120.0, seed=0):
    """Return status/node-count/timing, and a verified 0/1 solution if one is found."""
    v, b = masks["v"], masks["b"]
    A = incidence_matrix(masks)
    target = np.full(b, float(m))
    res = milp(
        c=np.zeros(v),
        constraints=LinearConstraint(A, target, target),
        integrality=np.ones(v),
        bounds=Bounds(0.0, 1.0),
        options={"time_limit": float(time_limit), "mip_rel_gap": 0.0,
                 "presolve": True},
    )
    out = {
        "status": int(res.status),
        "message": res.message,
        "mip_node_count": int(getattr(res, "mip_node_count", -1) or -1),
        "lp_relaxation_feasible": None,
        "time_limit": time_limit,
        "x": None,
    }
    if res.x is not None:
        x = np.round(res.x).astype(int)
        if np.array_equal(A @ x, target.astype(int)) and np.all((x == 0) | (x == 1)):
            out["x"] = x
    return out


def milp_points(out):
    if out["x"] is None:
        return None
    return [int(i) for i in np.nonzero(out["x"])[0]]
