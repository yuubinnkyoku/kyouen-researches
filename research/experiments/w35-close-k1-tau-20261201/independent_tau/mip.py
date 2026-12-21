"""Exact MIP (HiGHS via scipy.optimize.milp) for the blocking number of W(3,5).

Model A (plain set cover):  min sum_p x_p  s.t.  sum_{p in L} x_p >= 1 (156 lines), x binary.
Model B (structured 27):   same + sum_{p in L} x_p <= 2 for every line (no 3 collinear)
                           + sum_p x_p = 27.
Model C (plain 27/28):     same as A + sum_p x_p = k.

Writes mip_*.json next to this file.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

HERE = Path(__file__).resolve().parent
Q = 5


def read_board():
    toks = (HERE / "board.txt").read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    lines = [vals[i * 6:(i + 1) * 6] for i in range(nl)]
    return np_, nl, lines


def incidence(np_, nl, lines):
    rows, cols = [], []
    for li, L in enumerate(lines):
        for p in L:
            rows.append(li)
            cols.append(p)
    return csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(nl, np_))


def solve(np_, nl, A, extra_lower=None, extra_upper=None, card=None, time_limit=120.0):
    """extra_lower/upper: (matrix, rhs) lists; card: equality on |x|."""
    blocks = [A]
    lo, hi = [np.full(nl, 1.0)], [np.full(nl, np.inf)]
    if extra_lower is not None:
        M, rhs = extra_lower
        blocks.append(M)
        lo.append(np.full(M.shape[0], rhs))
        hi.append(np.full(M.shape[0], np.inf))
    if extra_upper is not None:
        M, rhs = extra_upper
        blocks.append(M)
        lo.append(np.full(M.shape[0], -np.inf))
        hi.append(np.full(M.shape[0], rhs))
    if card is not None:
        M = csr_matrix(np.ones((1, np_)))
        blocks.append(M)
        lo.append(np.array([float(card)]))
        hi.append(np.array([float(card)]))
    M = csr_matrix(np.vstack([b.toarray() if hasattr(b, "toarray") else b for b in blocks]))
    lc = LinearConstraint(M, np.concatenate(lo), np.concatenate(hi))
    t0 = time.time()
    res = milp(
        c=np.ones(np_),
        constraints=lc,
        integrality=np.ones(np_),
        bounds=Bounds(0, 1),
        options={"time_limit": time_limit, "mip_rel_gap": 0.0, "disp": False},
    )
    secs = time.time() - t0
    out = {
        "status": int(res.status),
        "message": str(res.message),
        "fun": None if res.fun is None else float(res.fun),
        "mip_dual_bound": None if getattr(res, "mip_dual_bound", None) is None else float(res.mip_dual_bound),
        "mip_gap": None if getattr(res, "mip_gap", None) is None else float(res.mip_gap),
        "mip_node_count": None if getattr(res, "mip_node_count", None) is None else int(res.mip_node_count),
        "seconds": round(secs, 3),
    }
    if res.x is not None:
        sel = [int(i) for i in range(np_) if res.x[i] > 0.5]
        out["x_size"] = len(sel)
        out["points"] = sel
        out["blocking"] = all(any(p in set(L) for p in sel) for L in [set(L_) for L_ in MILP_LINES])
    return out


MILP_LINES: list = []


def main():
    global MILP_LINES
    np_, nl, lines = read_board()
    MILP_LINES = lines
    A = incidence(np_, nl, lines)
    upper2 = csr_matrix(A.toarray())  # same incidence matrix, used with rhs 2
    results = {}

    # A: plain minimum blocking set
    results["min_plain"] = solve(np_, nl, A, time_limit=float(sys.argv[1]) if len(sys.argv) > 1 else 120.0)
    (HERE / "mip_min_plain.json").write_text(json.dumps(results["min_plain"], indent=1), encoding="utf-8")

    # B: structured 27 (no triple + cardinality 27)
    results["k27_no_triple"] = solve(
        np_, nl, A, extra_upper=(upper2, 2.0), card=27,
        time_limit=float(sys.argv[2]) if len(sys.argv) > 2 else 120.0,
    )
    (HERE / "mip_k27_no_triple.json").write_text(json.dumps(results["k27_no_triple"], indent=1), encoding="utf-8")

    # C: plain cardinality 27
    results["k27_plain"] = solve(np_, nl, A, card=27, time_limit=float(sys.argv[3]) if len(sys.argv) > 3 else 120.0)
    (HERE / "mip_k27_plain.json").write_text(json.dumps(results["k27_plain"], indent=1), encoding="utf-8")

    # C: plain cardinality 28
    results["k28_plain"] = solve(np_, nl, A, card=28, time_limit=float(sys.argv[4]) if len(sys.argv) > 4 else 120.0)
    (HERE / "mip_k28_plain.json").write_text(json.dumps(results["k28_plain"], indent=1), encoding="utf-8")

    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "points"} for k, v in results.items()}, indent=1))


if __name__ == "__main__":
    main()
