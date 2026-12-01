"""EXACT uniform computation over ALL Z, no sampling.

   f*(F) := min_{Z subset P\\D, |Z| <= F}  min{ |C| : C subset D u Z, C blocks } 
         = min{ |C| : C blocks W(3,q), |C \\ D| <= F }

because C subset D u Z  <=>  C\\D subset Z, and such a Z of size <= F exists iff
|C\\D| <= F.  So the whole "few points outside D" question is ONE ILP per F:

   minimise sum x_p   s.t.  sum_{p in L} x_p >= 1  (all lines),  sum_{p not in D} x_p <= F.

f*(F) is non-increasing in F and f*(F) >= tau(W(3,q)).  A value <= tau(q)-1 at any F
would be a blocking set of size tau-1 -- a new upper bound for tau(W(3,q)).
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dpz import Board, load_board, build_board, double_plane, is_blocking

HERE = Path(__file__).resolve().parent
Q7 = HERE.parents[1] / "tau-q7-and-w35-census-20261202" / "w37_board.txt"
Q5 = HERE.parents[1] / "w35-close-k1-tau-20261201" / "independent_tau" / "board.txt"


def get_board(q):
    return load_board({7: Q7, 5: Q5}[q]) if q in (7, 5) else build_board(q)


def exact_all_Z(q, Fmax, timelimit=900.0):
    npnt, lines = get_board(q)
    D, x, y = double_plane(npnt, lines)
    tau = q * q + q - 1
    pos = np.arange(npnt)
    rows, cols = [], []
    for li, L in enumerate(lines):
        rows.extend([li] * len(L))
        cols.extend(L)
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(lines), npnt))
    out_row = np.array([0.0 if p in D else 1.0 for p in range(npnt)])
    res_tab = {}
    for F in range(0, Fmax + 1):
        A2 = csr_matrix(np.vstack([A.toarray(), out_row[None, :]]))
        lo = np.concatenate([np.ones(len(lines)), [-np.inf]])
        hi = np.concatenate([np.full(len(lines), np.inf), [F]])
        t0 = time.time()
        r = milp(c=np.ones(npnt), constraints=LinearConstraint(A2, lo, hi),
                 integrality=np.ones(npnt), bounds=Bounds(0, 1),
                 options={"time_limit": timelimit, "mip_rel_gap": 0.0})
        dt = round(time.time() - t0, 2)
        if r.fun is None or r.x is None:
            res_tab[F] = {"status": r.status, "value": None, "time": dt}
            print(f"q={q} F<={F:2d}: FAILED/status={r.status} ({dt}s)", flush=True)
            continue
        xv = np.round(r.x).astype(int)
        C = set(np.nonzero(xv)[0].tolist())
        nout = int(sum(1 for p in C if p not in D))
        res_tab[F] = {"status": int(r.status), "value": int(round(r.fun)),
                      "n_outside_used": nout, "C": sorted(C),
                      "blocks": bool(is_blocking(C, lines)),
                      "complete": int(r.status) == 0, "time": dt}
        print(f"q={q} F<={F:2d}: f*(F) = {int(round(r.fun)):3d}  "
              f"(outside used {nout:2d}, new bound {'YES' if r.fun <= tau-1 else 'no'}, "
              f"status={r.status}, {dt}s)", flush=True)
    return {"q": q, "tau": tau, "D_size": len(D), "D": sorted(D), "x": x, "y": y,
            "results": {str(k): v for k, v in res_tab.items()}}


if __name__ == "__main__":
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    Fmax = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    out = exact_all_Z(q, Fmax)
    p = HERE / "results" / f"exact_all_Z_q{q}.json"
    p.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("wrote", p, flush=True)
