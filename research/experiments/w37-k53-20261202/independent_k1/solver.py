"""Shared exact MILP helpers (scipy.optimize.milp -> HiGHS) for maximum independent
sets / partial ovoids, plus direct verification on the board.

Independent set of a graph on n vertices:
    max sum x_v  s.t.  x_u + x_v <= 1 for every edge uv,  x in {0,1}^n.
Optional clique inequalities sum_{v in C} x_v <= 1 (valid for a clique C; they are
implied for integer points but strengthen the LP relaxation).
"""
from __future__ import annotations

import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix


def _matrix(rows, ncols):
    """rows: list of (row index, column index, value)."""
    if not rows:
        return coo_matrix((0, ncols)).tocsr()
    r = [x[0] for x in rows]
    c = [x[1] for x in rows]
    v = [x[2] for x in rows]
    return coo_matrix((v, (r, c)), shape=(max(r) + 1, ncols)).tocsr()


def _rows_for(n, edges, cliques):
    rows = []
    r = 0
    for (a, b) in edges:
        rows.append((r, a, 1.0))
        rows.append((r, b, 1.0))
        r += 1
    nrows = r
    if cliques:
        for C in cliques:
            if len(C) >= 3:
                for v in C:
                    rows.append((r, v, 1.0))
                r += 1
    return rows, nrows, r


def max_independent(n, edges, cliques=None, fixed_zero=(), time_limit=900.0, disp=False):
    """Exact maximum independent set.  fixed_zero: vertices forced to 0."""
    rows, n_edge_rows, nrows = _rows_for(n, edges, cliques)
    A = _matrix(rows, n)
    ub = np.ones(nrows)
    lb = np.full(nrows, -np.inf)

    lo = np.zeros(n)
    hi = np.ones(n)
    for v in fixed_zero:
        lo[v] = hi[v] = 0.0

    t = time.time()
    res = milp(
        -np.ones(n),
        constraints=LinearConstraint(A, lb, ub) if nrows else None,
        integrality=np.ones(n),
        bounds=Bounds(lo, hi),
        options={"time_limit": time_limit, "mip_rel_gap": 0, "disp": disp},
    )
    scale = time.time() - t
    out = {
        "status": int(res.status),
        "message": str(res.message),
        "seconds": round(scale, 2),
        "n": n,
        "rows": int(A.shape[0]),
        "clique_rows": nrows - n_edge_rows,
    }
    if res.x is not None:
        x = np.round(res.x).astype(int)
        out["value"] = int(round(-res.fun))
        out["selected"] = [int(i) for i in np.flatnonzero(x == 1)]
    if getattr(res, "mip_dual_bound", None) is not None:
        out["mip_dual_bound"] = float(res.mip_dual_bound)  # lower bound for -sum
        out["upper_bound_on_value"] = float(-res.mip_dual_bound)
    if getattr(res, "mip_gap", None) is not None:
        out["mip_gap"] = float(res.mip_gap)
    if getattr(res, "mip_node_count", None) is not None:
        out["node_count"] = int(res.mip_node_count)
    return out


def feasible_with_at_least(n, edges, k, cliques=None, time_limit=300.0):
    """Is there an independent set of size >= k?  Rows: edge/clique <= 1, sum x >= k."""
    rows, n_edge_rows, nrows = _rows_for(n, edges, cliques)
    for v in range(n):
        rows.append((nrows, v, 1.0))
    A = _matrix(rows, n)
    lb = np.full(nrows + 1, -np.inf)
    ub = np.ones(nrows + 1)
    lb[nrows] = float(k)
    ub[nrows] = np.inf
    t = time.time()
    res = milp(
        np.zeros(n),
        constraints=LinearConstraint(A, lb, ub),
        integrality=np.ones(n),
        bounds=Bounds(0, 1),
        options={"time_limit": time_limit, "mip_rel_gap": 0},
    )
    sec = time.time() - t
    return {
        "k": k,
        "status": int(res.status),
        "message": str(res.message),
        "feasible": int(res.status) == 0,
        "seconds": round(sec, 2),
        "selected": [int(i) for i in np.flatnonzero(np.round(res.x).astype(int) == 1)]
        if res.x is not None
        else None,
    }


def verify_independent(selected, adjmask):
    """adjmask: list of bitmasks (Python ints) indexed like `selected`."""
    for i, u in enumerate(selected):
        for v in selected[i + 1 :]:
            if (adjmask[u] >> v) & 1:
                return False, (u, v)
    return True, None
