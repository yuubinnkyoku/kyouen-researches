"""HiGHS feasibility for a 28-point blocking set of W(3,5).

For K=28 the pair-counting identity forces E = sum_L C(k_L,2) <= 18, which in
particular excludes any line with all 6 points in C (that would give E >= 15 and
excess 5 on one line, forcing the remaining 7 excess units to add more than 3 to E).
So the model adds  sum_{p in L} x_p <= 5  for every line.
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


def read_board():
    toks = (HERE / "board.txt").read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return np_, nl, [vals[i * 6:(i + 1) * 6] for i in range(nl)]


def main():
    np_, nl, lines = read_board()
    rows, cols = [], []
    for li, L in enumerate(lines):
        for p in L:
            rows.append(li)
            cols.append(p)
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(nl, np_))
    M = csr_matrix(np.vstack([A.toarray(), A.toarray(), np.ones((1, np_))]))
    lo = np.concatenate([np.ones(nl), np.full(nl, -np.inf), np.array([28.0])])
    hi = np.concatenate([np.full(nl, np.inf), np.full(nl, 5.0), np.array([28.0])])
    t0 = time.time()
    res = milp(c=np.ones(np_), constraints=LinearConstraint(M, lo, hi),
               integrality=np.ones(np_), bounds=Bounds(0, 1),
               options={"time_limit": float(sys.argv[1]) if len(sys.argv) > 1 else 300.0,
                        "mip_rel_gap": 0.0, "disp": False})
    out = {
        "status": int(res.status), "message": str(res.message),
        "fun": None if res.fun is None else float(res.fun),
        "mip_dual_bound": None if getattr(res, "mip_dual_bound", None) is None else float(res.mip_dual_bound),
        "mip_gap": None if getattr(res, "mip_gap", None) is None else float(res.mip_gap),
        "mip_node_count": None if getattr(res, "mip_node_count", None) is None else int(res.mip_node_count),
        "seconds": round(time.time() - t0, 3),
    }
    if res.x is not None:
        sel = [int(i) for i in range(np_) if res.x[i] > 0.5]
        bad = [li for li, L in enumerate(lines) if not any(p in set(sel) for p in L)]
        out["x_size"] = len(sel)
        out["points"] = sel
        out["uncovered_lines"] = bad
        out["blocking"] = not bad
    (HERE / "mip_k28_nofull.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "points"}, indent=1))


if __name__ == "__main__":
    main()
