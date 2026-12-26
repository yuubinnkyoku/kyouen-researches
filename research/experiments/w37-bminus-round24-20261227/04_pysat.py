#!/usr/bin/env python3
"""PySAT exact2of8 CNF per point + aux m_P = x_l xor x_Bl + blocking clause OR m_P."""
import sys, json, time
from pathlib import Path
import numpy as np
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
N = np.load(OUT/"N.npy").astype(np.int64)
g = json.load(open(OUT/"geom.json"))
pairs = [tuple(x) for x in g["pairs"]]
lp = np.load(OUT/"line_perm_B.npy")
solver_name = sys.argv[1] if len(sys.argv) > 1 else "cadical153"
secs = float(sys.argv[2]) if len(sys.argv) > 2 else 400.0
tag = sys.argv[3] if len(sys.argv) > 3 else solver_name
t0 = time.time()
cnf = CNF()
clauses = []
# vars 1..400 = line x. IMPORTANT: advance top id for each point's CardEnc auxiliary vars.
top = 400
for p in range(400):
    cols = [int(c)+1 for c in np.flatnonzero(N[p])]
    assert len(cols) == 8
    c_atmost = CardEnc.atmost(lits=cols, bound=2, vpool=None, top_id=top, encoding=EncType.seqcounter)
    top = max(top, c_atmost.nv)
    c_atleast = CardEnc.atleast(lits=cols, bound=2, vpool=None, top_id=top, encoding=EncType.seqcounter)
    top = max(top, c_atleast.nv)
    clauses.extend(c_atmost.clauses)
    clauses.extend(c_atleast.clauses)
# aux m_P vars start at top+1
base = top
cnf.extend(clauses)
m = []
for P, (l, bl) in enumerate(pairs):
    mv = base + 1 + P
    m.append(mv)
    x, y = l+1, bl+1
    # allowed (x,y,m): 000,011,101,110; forbid 001,010,100,111
    cnf.append([x, y, -mv])      # forbid x=0,y=0,m=1
    cnf.append([x, -y, mv])      # forbid x=0,y=1,m=0
    cnf.append([-x, y, mv])      # forbid x=1,y=0,m=0
    cnf.append([-x, -y, -mv])    # forbid x=1,y=1,m=1
cnf.nv = max(cnf.nv, base+len(pairs))
# blocking clause: at least one mixed pair
cnf.append(m)
print(f"CNF vars={cnf.nv} clauses={len(cnf.clauses)} solver={solver_name} t={time.time()-t0:.2f}s", flush=True)
res = {"tag": tag, "solver": solver_name, "nv": cnf.nv, "nclauses": len(cnf.clauses)}
with Solver(name=solver_name, bootstrap_with=cnf.clauses, use_timer=True) as S:
    # solve with interrupt time limit
    import threading
    timer = threading.Timer(secs, S.interrupt)
    timer.start()
    try:
        sat = S.solve_limited(expect_interrupt=True)
    finally:
        timer.cancel()
    res["wall"] = time.time()-t0
    res["time_solver"] = S.time()
    if sat is True:
        model = S.get_model()
        xs = [1 if model[i] > 0 else 0 for i in range(400)]
        loads = N @ np.array(xs, dtype=np.int64)
        k = sum(xs[l] ^ xs[bl] for l, bl in pairs)
        res["status"] = "SAT"; res["k"] = k; res["size"] = int(sum(xs))
        res["valid"] = bool((loads == 2).all() and sum(xs) == 100 and k > 0)
        res["lines"] = [i for i, v in enumerate(xs) if v]
        print("SAT", "k", k, "size", sum(xs), "valid", res["valid"], flush=True)
        json.dump(res, open(OUT/f"CANDIDATE_pysat_{tag}.json", "w"), indent=1)
    else:
        res["status"] = "UNKNOWN" if sat is None else "UNSAT"
        print("result", res["status"], "wall", res["wall"], "solver_time", res["time_solver"], flush=True)
json.dump(res, open(OUT/f"pysat_{tag}.json", "w"), indent=1)
