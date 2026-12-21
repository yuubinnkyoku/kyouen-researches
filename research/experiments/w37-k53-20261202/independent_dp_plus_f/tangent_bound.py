"""Uniform lower bound: for EVERY Z (not just sampled ones) with |Z| <= F,
every blocking set C inside D u Z has |C| >= min_{B subset P\\D, |B|<=F} (N(B) + |B|),
where N(B) = #{p in D : B misses some line L with L n D = {p}}.

Proof of the bound.  Let L be a line with L n D = {p}.  L must meet C = A u B
(A = C n D, B = C n Z), so either p in A or L n B != 0.  Hence every p in D whose
"tangent family" T(p) = {L : L n D = {p}} is missed by B must lie in A.  So
A superset {p : T(p) missed by B}, giving |C| = |A|+|B| >= N(B)+|B|, B = C n Z subset Z.  []

So a single exact computation over all B with |B| <= F settles all Z at once.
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


def analyse(q, Fmax):
    npnt, lines = get_board(q)
    B = Board(npnt, lines)
    D, x, y = double_plane(npnt, lines)
    outside = [p for p in range(npnt) if p not in D]
    outpos = {p: i for i, p in enumerate(outside)}
    # tangent families
    T = {p: [] for p in D}
    ltype = {}
    for L in lines:
        k = len(set(L) & D)
        ltype[k] = ltype.get(k, 0) + 1
        if k == 1:
            p = next(iter(set(L) & D))
            T[p].append([z for z in L if z not in D])
    P = sorted(p for p in D if T[p])
    m = len(P)
    tdeg = {p: len(T[p]) for p in P}
    print(f"q={q} |D|={len(D)} |out|={len(outside)}  line-type (|L n D| -> count): {dict(sorted(ltype.items()))}")
    print(f"  tangent D-points m={m} (of {len(D)});  t(p) values: "
          f"{ {v: sum(1 for p in P if tdeg[p]==v) for v in sorted(set(tdeg.values()))} }")
    print(f"  is P a blocking set of the board? {is_blocking(set(P), lines)}   |P|={m}  (q^2+q-1={q*q+q-1})")

    # ILP: minimise  m - sum h_p + sum b_z   s.t. h_p <= sum_{z in L-p} b_z
    nz, np_ = len(outside), m
    pidx = {p: i for i, p in enumerate(P)}
    rows, cols, rhs = [], [], []
    r = 0
    con = []
    for p in P:
        for L in T[p]:
            # h_p - sum_{z in L} b_z <= 0
            idx = [np_ + outpos[z] for z in L] + [pidx[p]]
            con.append(idx)
    A = np.zeros((len(con), nz + np_))
    for i, idx in enumerate(con):
        for j in idx:
            A[i, j] = 1.0 if j < np_ else A[i, j]
    # rebuild properly
    A[:] = 0.0
    for i, (p, L) in enumerate([(p, L) for p in P for L in T[p]]):
        A[i, pidx[p]] = 1.0
        for z in L:
            A[i, np_ + outpos[z]] -= 1.0
    Aub = csr_matrix(A)
    lb = np.full(len(con), -np.inf)
    ub = np.zeros(len(con))
    c = np.concatenate([-np.ones(np_), np.ones(nz)])
    integ = np.ones(nz + np_)
    out = {}
    for F in range(0, Fmax + 1):
        # sum b <= F
        A2 = csr_matrix(np.vstack([Aub.toarray(), np.concatenate([np.zeros(np_), np.ones(nz)])[None, :]]))
        lb2 = np.concatenate([lb, [-np.inf]])
        ub2 = np.concatenate([ub, [F]])
        t0 = time.time()
        res = milp(c=c, constraints=LinearConstraint(A2, lb2, ub2),
                   integrality=integ, bounds=Bounds(0, 1),
                   options={"time_limit": 300.0, "mip_rel_gap": 0.0})
        if res.fun is None:
            out[F] = {"status": res.status, "value": None, "lower_bound": None}
            print(f"  F<={F:2d}: FAILED status={res.status}")
            continue
        bound = int(round(res.fun)) + m
        xv = np.round(res.x).astype(int)
        Bsel = [outside[i] for i in range(nz) if xv[i] == 1]
        hits = [P[i] for i in range(np_) if xv[np_ + i] == 1]
        out[F] = {"status": res.status, "nB": len(Bsel), "B": sorted(Bsel),
                  "N_B": m - len(hits), "value": bound}
        print(f"  F<={F:2d}: min over all B of (N(B)+|B|) = {bound}   "
              f"[|B|={len(Bsel)}, N(B)={m-len(hits)}]  "
              f"({round(time.time()-t0,1)}s)  tau(q)={q*q+q-1}  "
              f"{'>= tau-1  OK' if bound >= q*q+q-1 else 'BELOW tau!!'}")
    return {"q": q, "m_tangent_points": m, "line_types": {str(k): v for k, v in ltype.items()},
            "tdeg_hist": {str(v): sum(1 for p in P if tdeg[p] == v) for v in sorted(set(tdeg.values()))},
            "P": P, "bound_by_F": {str(k): v for k, v in out.items()}}


if __name__ == "__main__":
    summary = {}
    for q, F in [(7, 20), (5, 20), (3, 18)]:
        summary[str(q)] = analyse(q, F)
    (HERE / "results" / "tangent_bound.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print("wrote results/tangent_bound.json")
