"""f(m) = min blocking set inside DP u Z, |Z| = m, for q=5 (exhaustive m<=2, sampled m=3) and q=7 (sampled)."""
import itertools, json, random, time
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
    if len(rows) < len(lines): return None
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(lines), len(U)))
    res = milp(c=np.ones(len(U)), constraints=LinearConstraint(A, np.ones(len(lines)), np.full(len(lines), np.inf)),
               integrality=np.ones(len(U)), bounds=Bounds(0, 1), options={"time_limit": timelimit, "mip_rel_gap": 0.0})
    return None if res.fun is None else int(round(res.fun))

rng = random.Random(20261202)
summary = {}
for q, path in [(5, "research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt"),
                (7, str(OUT / "w37_board.txt"))]:
    np_, lines = load(path); adj = adj_of(np_, lines)
    x, y = 0, sorted(adj[0])[0]
    DP = {x, y} | adj[x] | adj[y]
    outside = [p for p in range(np_) if p not in DP]
    t0 = time.time(); res = {}
    for m in (2, 3, 4):
        if q == 5 and m == 2:
            pairs = list(itertools.combinations(outside, 2))
        else:
            n = 400 if q == 7 else 300
            seen = set(); pairs = []
            while len(pairs) < n:
                s = tuple(sorted(rng.sample(outside, m)))
                if s not in seen: seen.add(s); pairs.append(s)
        vals = []
        for Z in pairs:
            v = min_in(DP | set(Z), lines, np_)
            if v is not None: vals.append(v)
        from collections import Counter
        c = Counter(vals)
        res[m] = {"cases": len(pairs), "dist": {str(k): v for k, v in sorted(c.items())}, "min": min(vals) if vals else None}
        print(f"q={q} m={m}: {len(pairs)} cases, min={res[m]['min']}, dist={res[m]['dist']}  ({round(time.time()-t0,1)}s)", flush=True)
    summary[q] = res
OUT.joinpath("dp_plus_m.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
print("wrote dp_plus_m.json")
