"""Minimum blocking set inside the union of j pencils of W(3,q)."""
import itertools, json, sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
from pathlib import Path

def load(path):
    toks = Path(path).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:]))
    per = (len(vals)//nl) if nl else 0
    return np_, [vals[i*per:(i+1)*per] for i in range(nl)]

def build_adj(np_, lines):
    adj = [set() for _ in range(np_)]
    for L in lines:
        for a in L:
            for b in L:
                if a != b: adj[a].add(b)
    return adj

def pencil_union(centres, adj, np_):
    U = set(centres)
    for c in centres: U |= adj[c]
    return sorted(U)

def min_blocking_in(Uset, lines, np_, timelimit=120.0):
    U = sorted(Uset); pos = {p: i for i, p in enumerate(U)}
    rows, cols = [], []
    for li, L in enumerate(lines):
        for p in L:
            if p in pos:
                rows.append(li); cols.append(pos[p])
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(lines), len(U)))
    lo = np.ones(len(lines)); hi = np.full(len(lines), np.inf)
    t0 = time.time()
    res = milp(c=np.ones(len(U)), constraints=LinearConstraint(A, lo, hi),
               integrality=np.ones(len(U)), bounds=Bounds(0, 1),
               options={"time_limit": timelimit, "mip_rel_gap": 0.0})
    out = {"universe": len(U), "status": int(res.status), "message": str(res.message)[:60],
           "seconds": round(time.time()-t0, 2),
           "opt": None if res.fun is None else int(round(res.fun))}
    if res.x is not None:
        sel = [U[i] for i in range(len(U)) if res.x[i] > 0.5]
        out["set"] = sel; out["size"] = len(sel)
        S = set(sel); out["uncovered"] = sum(1 for L in lines if not (S & set(L)))
    return out

for (q, path, taus) in [(5, "research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt", 29),
                        (7, "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt", None)]:
    np_, lines = load(path)
    adj = build_adj(np_, lines)
    # pick some centres: 0, a collinear partner, a non-collinear point, another collinear one
    partner = sorted(adj[0])[0]
    other = sorted(set(range(np_)) - adj[0] - {0})[0]
    partner2 = sorted(adj[0])[1]
    partner3 = sorted(adj[0])[2]
    cases = {
        "1 pencil {0}": [0],
        "2 pencils {0,p1} collinear": [0, partner],
        "2 pencils {0,o} noncollinear": [0, other],
        "3 pencils {0,p1,p2} star": [0, partner, partner2],
        "3 pencils {0,p1,p3} star": [0, partner, partner3],
        "4 pencils {0,p1,p2,p3} star": [0, partner, partner2, partner3],
    }
    print(f"=== q={q} (tau={taus}) np={np_} lines={len(lines)}")
    res = {}
    for name, cs in cases.items():
        U = pencil_union(cs, adj, np_)
        # lines disjoint from U?
        empty = [li for li, L in enumerate(lines) if not (set(L) & set(U))]
        if empty:
            print(f"  {name}: universe={len(U)}  LINES DISJOINT={len(empty)} -> infeasible")
            res[name] = {"universe": len(U), "lines_disjoint": len(empty)}
            continue
        r = min_blocking_in(U, lines, np_)
        res[name] = r
        print(f"  {name}: universe={r['universe']} opt={r['opt']} status={r['status']} {r['seconds']}s uncovered={r.get('uncovered')}")
    Path(f"research/experiments/tau-q7-and-w35-census-20261202/pencil_union_q{q}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
