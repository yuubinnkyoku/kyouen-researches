"""Minimum blocking set inside unions of j pencils, for q = 3,4,5,7, several configurations."""
import itertools, json, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
from pathlib import Path
OUT = Path("research/experiments/tau-q7-and-w35-census-20261202")

def build_board(q):
    Q = q
    def canon(v):
        for x in v:
            if x % Q:
                inv = pow(int(x), -1, Q); return tuple((inv*y) % Q for y in v)
        raise ValueError
    P = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
    IDX = {p: i for i, p in enumerate(P)}
    def bf(x, y): return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]) % Q
    lines = set()
    for i in range(len(P)):
        for j in range(i+1, len(P)):
            if bf(P[i], P[j]) != 0: continue
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if (a, b) == (0, 0): continue
                    w = tuple((a*P[i][k] + b*P[j][k]) % Q for k in range(4))
                    span.add(IDX[canon(w)])
            lines.add(tuple(sorted(span)))
    L = sorted(lines)
    adj = [set() for _ in range(len(P))]
    for Ln in L:
        for a in Ln:
            for b in Ln:
                if a != b: adj[a].add(b)
    return len(P), L, adj

def min_in(Uset, lines, timelimit=180.0):
    U = sorted(Uset); pos = {p: i for i, p in enumerate(U)}
    rows, cols = [], []
    for li, L in enumerate(lines):
        for p in L:
            if p in pos: rows.append(li); cols.append(pos[p])
    if not rows: return {"universe": len(U), "status": -1, "opt": None, "note": "empty"}
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(lines), len(U)))
    t0 = time.time()
    res = milp(c=np.ones(len(U)), constraints=LinearConstraint(A, np.ones(len(lines)), np.full(len(lines), np.inf)),
               integrality=np.ones(len(U)), bounds=Bounds(0, 1),
               options={"time_limit": timelimit, "mip_rel_gap": 0.0})
    o = {"universe": len(U), "status": int(res.status), "seconds": round(time.time()-t0, 2),
         "opt": None if res.fun is None else int(round(res.fun))}
    if res.x is not None:
        sel = [U[i] for i in range(len(U)) if res.x[i] > 0.5]
        o["size"] = len(sel); o["uncovered"] = sum(1 for L in lines if not (set(sel) & set(L)))
        S = set(sel); hist = {}
        for L in lines:
            k = len(S & set(L)); hist[k] = hist.get(k, 0) + 1
        o["hist"] = hist
    return o

res_all = {}
for q in (5, 7):
    np_, lines, adj = build_board(q)
    p1 = sorted(adj[0])[0]
    p2 = sorted(adj[0])[1]
    p3 = sorted(adj[0])[2]
    o1 = sorted(set(range(np_)) - adj[0] - {0})[0]
    o2 = sorted(set(range(np_)) - adj[0] - adj[o1] - {0})[0]
    cases = {
        "1": [0],
        "2col": [0, p1],
        "2noncol": [0, o1],
        "3star": [0, p1, p2],
        "3noncol": [0, o1, o2],
        "4star": [0, p1, p2, p3],
        "5star": [0, p1, p2, p3, sorted(adj[0])[3]],
    }
    print(f"=== q={q} np={np_} lines={len(lines)}")
    res_all[q] = {}
    for name, cs in cases.items():
        U = set(cs)
        for c in cs: U |= adj[c]
        r = min_in(U, lines)
        res_all[q][name] = r
        print(f"  {name:8s} U={r['universe']:4d} opt={r.get('opt')} status={r['status']} {r['seconds']}s")
OUT.joinpath("pencil_union_table.json").write_text(json.dumps(res_all, indent=1), encoding="utf-8")
print("wrote pencil_union_table.json")
