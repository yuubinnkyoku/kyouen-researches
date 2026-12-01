"""Minimum blocking set inside the union of TWO double planes at q=7 (and q=5 for calibration)."""
import itertools, json, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
from pathlib import Path
OUT = Path("research/experiments/w37-k53-20261202")

def load(path):
    toks = Path(path).read_text(encoding="utf-8").split()
    np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:])); per = len(vals)//nl
    return np_, [vals[i*per:(i+1)*per] for i in range(nl)]

def adj_of(np_, lines):
    a = [set() for _ in range(np_)]
    for L in lines:
        for x in L:
            for y in L:
                if x != y: a[x].add(y)
    return a

def min_in(Uset, lines, timelimit=300.0):
    U = sorted(Uset); pos = {p: i for i, p in enumerate(U)}
    rows, cols = [], []
    for li, L in enumerate(lines):
        for p in L:
            if p in pos: rows.append(li); cols.append(pos[p])
    if len(rows) < len(lines): return {"infeasible_missing_lines": len(lines) - len(set(rows))}
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(lines), len(U)))
    t0 = time.time()
    res = milp(c=np.ones(len(U)), constraints=LinearConstraint(A, np.ones(len(lines)), np.full(len(lines), np.inf)),
               integrality=np.ones(len(U)), bounds=Bounds(0, 1), options={"time_limit": timelimit, "mip_rel_gap": 0.0})
    return {"U": len(U), "status": int(res.status), "opt": None if res.fun is None else int(round(res.fun)),
            "seconds": round(time.time()-t0, 1),
            "mip_gap": None if getattr(res, "mip_gap", None) is None else round(float(res.mip_gap), 4),
            "dual": None if getattr(res, "mip_dual_bound", None) is None else round(float(res.mip_dual_bound), 2)}

for q, path in [(5, "research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt"),
                (7, str(OUT.parent / "tau-q7-and-w35-census-20261202/w37_board.txt"))]:
    np_, lines = load(path); adj = adj_of(np_, lines)
    x = 0; y = sorted(adj[0])[0]
    def D(a, b): return {a, b} | adj[a] | adj[b]
    cases = {}
    # two double planes sharing x but with different second points
    z = sorted(adj[0])[1]
    cases["D(0,y) u D(0,z)  [3-pencil star]"] = D(x, y) | D(x, z)
    # two double planes with y2 far away (not collinear with 0)
    far = sorted(set(range(np_)) - adj[0] - {0})[0]
    far2 = sorted(adj[far])[0]
    cases["D(0,y) u D(far,far2) [disjoint-ish]"] = D(x, y) | D(far, far2)
    # two double planes sharing one point only
    cases["D(0,y) u D(y,far) [share y]"] = D(x, y) | D(y, far)
    out = {}
    for name, U in cases.items():
        r = min_in(U, lines)
        out[name] = r
        print(f"q={q} {name}: U={r.get('U')} opt={r.get('opt')} status={r.get('status')} dual={r.get('dual')} gap={r.get('mip_gap')} {r.get('seconds')}s", flush=True)
    OUT.joinpath(f"two_double_planes_q{q}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
