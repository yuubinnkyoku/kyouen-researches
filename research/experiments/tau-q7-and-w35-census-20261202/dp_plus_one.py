"""Does one extra point outside a collinear double plane reduce the minimum?  (q=5, q=7)"""
import itertools, json, time, sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
from pathlib import Path
OUT = Path("research/experiments/tau-q7-and-w35-census-20261202")

def load(path):
    toks = Path(path).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:]))
    per = len(vals)//nl
    return np_, [vals[i*per:(i+1)*per] for i in range(nl)]

def adj_of(np_, lines):
    a = [set() for _ in range(np_)]
    for L in lines:
        for x in L:
            for y in L:
                if x != y: a[x].add(y)
    return a

def min_in(Uset, lines, np_, timelimit=60.0):
    U = sorted(Uset); pos = {p: i for i, p in enumerate(U)}
    rows, cols = [], []
    for li, L in enumerate(lines):
        for p in L:
            if p in pos: rows.append(li); cols.append(pos[p])
    if len(rows) < len(lines): return None   # some line misses U
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(lines), len(U)))
    res = milp(c=np.ones(len(U)), constraints=LinearConstraint(A, np.ones(len(lines)), np.full(len(lines), np.inf)),
               integrality=np.ones(len(U)), bounds=Bounds(0, 1), options={"time_limit": timelimit, "mip_rel_gap": 0.0})
    if res.fun is None: return None
    return int(round(res.fun))

for q, path in [(5, "research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt"),
                (7, str(OUT / "w37_board.txt"))]:
    np_, lines = load(path); adj = adj_of(np_, lines)
    x = 0; y = sorted(adj[0])[0]
    DP = {x, y} | adj[x] | adj[y]
    base = min_in(DP, lines, np_)
    t0 = time.time(); vals = {}
    for z in range(np_):
        if z in DP: continue
        v = min_in(DP | {z}, lines, np_)
        vals[z] = v
    from collections import Counter
    c = Counter(vals.values())
    print(f"q={q}: double plane |U|={len(DP)} base min={base}; with one extra point: distribution {dict(c)}  ({round(time.time()-t0,1)}s)")
    best = min(v for v in vals.values() if v is not None)
    argbest = [z for z, v in vals.items() if v == best]
    print(f"   min over all 1-point extensions: {best} (achieved for {len(argbest)} points)")
    OUT.joinpath(f"double_plane_plus_one_q{q}.json").write_text(json.dumps({"base": base, "best": best, "argbest": argbest[:20], "dist": {str(k): v for k, v in c.items()}}, indent=1), encoding="utf-8")
