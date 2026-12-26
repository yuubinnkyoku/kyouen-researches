#!/usr/bin/env python3
"""Direct CP-SAT: 400 binary lines, each point load2, explicit non-B-fixed via 196 pair XORs.
Any model is OUTSIDE the known orbit because all 10080 known covers are B-fixed (re-verified).
Usage: python 02_direct_cpsat.py MODE SECONDS SEED WORKERS TAG
MODE: maxmix | feas | fixedmix
"""
import sys, json, time, os
from pathlib import Path
import numpy as np
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
N = np.load(OUT/"N.npy").astype(np.int64)
g = json.load(open(OUT/"geom.json"))
fixed = g["fixed_lines"]
pairs = [tuple(x) for x in g["pairs"]]
lp = np.load(OUT/"line_perm_B.npy")

mode = sys.argv[1] if len(sys.argv) > 1 else "maxmix"
secs = float(sys.argv[2]) if len(sys.argv) > 2 else 480.0
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
workers = int(sys.argv[4]) if len(sys.argv) > 4 else 8
tag = sys.argv[5] if len(sys.argv) > 5 else f"{mode}_s{seed}"
t0 = time.time()

model = cp_model.CpModel()
x = [model.NewBoolVar(f"x{i}") for i in range(400)]
# 400 point load equations (each point on 8 lines, load exactly 2)
for p in range(400):
    cols = np.flatnonzero(N[p]).tolist()
    assert len(cols) == 8
    model.Add(sum(x[c] for c in cols) == 2)
# redundant total size (implied by loads)
model.Add(sum(x) == 100)
# B-pair mixed indicators m_P = xor(x_l, x_lp[l])
m = []
for P, (l, bl) in enumerate(pairs):
    mv = model.NewBoolVar(f"m{P}")
    # AddBoolXOr([x_l, x_bl, Not(mv)]) is true iff odd number of these literals are true;
    # equivalently mv == x_l XOR x_bl.
    model.AddBoolXOr([x[l], x[bl], mv.Not()])
    m.append(mv)
# also linear bounds (redundant but helps propagation)
# non-B-fixed; for a 2-cover k=|support|=sum m is even and <=100, so k>=2.
model.Add(sum(m) >= 2)
model.Add(sum(m) <= 100)
# selected fixed lines f=sum_{fixed} x is even for a cover (size= f+2*p2+k=100, k even)
fexpr = sum(x[j] for j in fixed)
model.AddAllowedAssignments([fexpr], [[0], [2], [4], [6], [8]])

if mode == "maxmix":
    model.Maximize(sum(m))
elif mode == "minmix":
    model.Minimize(sum(m))
elif mode == "fixedmix":
    # e.g. target k=2*seed variants: use arg as target? not used
    pass

class CB(cp_model.CpSolverSolutionCallback):
    def __init__(self):
        super().__init__()
        self.best = None
        self.n = 0
    def on_solution_callback(self):
        self.n += 1
        xs = [int(self.Value(v)) for v in x]
        ms = [int(self.Value(v)) for v in m]
        # validate
        loads = (N @ np.array(xs, dtype=np.int64))
        if loads.min() != 2 or loads.max() != 2 or sum(xs) != 100 or sum(ms) == 0:
            print("BAD SOLUTION", flush=True); return
        rec = {"tag": tag, "mode": mode, "seed": seed, "time": time.time()-t0,
               "objective": self.ObjectiveValue(), "bound": self.BestObjectiveBound(),
               "k": sum(ms), "lines": [i for i, v in enumerate(xs) if v],
               "num_solutions": self.n, "elapsed_solver": self.WallTime()}
        if self.best is None or sum(ms) > self.best["k"]:
            self.best = rec
            json.dump(rec, open(OUT/f"CANDIDATE_{tag}.json", "w"), indent=1)
        print(f"SOLUTION #{self.n} t={time.time()-t0:.1f}s k={sum(ms)} obj={self.ObjectiveValue()} bound={self.BestObjectiveBound()}", flush=True)

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = secs
solver.parameters.num_workers = workers
solver.parameters.random_seed = seed
# randomize search a little across seeds
if mode == "maxmix":
    solver.parameters.randomize_search = False
elif mode == "feas":
    solver.parameters.randomize_search = True
solver.parameters.log_search_progress = False
cb = CB()
print(f"START {tag} mode={mode} secs={secs} seed={seed} workers={workers} vars=400+196", flush=True)
st = solver.Solve(model, cb)
print(f"DONE {tag} status={solver.StatusName(st)} wall={time.time()-t0:.1f}s solutions={cb.n} best_obj={solver.ObjectiveValue() if cb.n else None}", flush=True)
res = {"tag": tag, "mode": mode, "seed": seed, "status": solver.StatusName(st),
       "wall": time.time()-t0, "solutions": cb.n,
       "best": cb.best}
json.dump(res, open(OUT/f"direct_{tag}.json", "w"), indent=1)
