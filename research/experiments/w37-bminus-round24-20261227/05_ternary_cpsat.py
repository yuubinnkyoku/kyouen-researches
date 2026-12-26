#!/usr/bin/env python3
"""Reduced e system: x_P in {-1,0,1} for 196 B-line-pairs, M0 x = 0 (Ne=0), nonzero ternary.
Find min support k (objective sum |x|), optionally enumerate small-support solutions.
Also test lift feasibility: given support/orientation, B-fixed-like y system K_rest y = 2 - t/2.
"""
import sys, json, time, itertools
from pathlib import Path
import numpy as np
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
M0 = np.load(OUT/"M0.npy").astype(np.int64)
K = np.load(OUT/"K.npy").astype(np.int64)
g = json.load(open(OUT/"geom.json"))
pairs = [tuple(x) for x in g["pairs"]]
fixed = g["fixed_lines"]
mode = sys.argv[1] if len(sys.argv) > 1 else "min"
secs = float(sys.argv[2]) if len(sys.argv) > 2 else 120.0
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1

model = cp_model.CpModel()
p = [model.NewBoolVar(f"p{P}") for P in range(196)]
n = [model.NewBoolVar(f"n{P}") for P in range(196)]
for i in range(196):
    model.Add(p[i] + n[i] <= 1)  # ternary {-1,0,1}
# M0 (p-n) = 0
for row in range(200):
    terms = []
    for P in range(196):
        c = int(M0[row, P])
        if c:
            terms.append(c * p[P] - c * n[P])
    if terms:
        model.Add(sum(terms) == 0)
support = sum(p) + sum(n)
model.Add(support >= 2)
model.Maximize(support) if mode == "max" else model.Minimize(support)

class CB(cp_model.CpSolverSolutionCallback):
    def __init__(self):
        super().__init__(); self.sols = []
    def on_solution_callback(self):
        x = [int(self.Value(p[i])) - int(self.Value(n[i])) for i in range(196)]
        k = sum(abs(v) for v in x)
        bad = np.abs(M0 @ np.array(x)) > 0
        self.sols.append((k, x))
        print(f"SOL k={k} t={time.time()-t0:.1f}s badrows={int(bad.sum())} x={''.join('+' if v>0 else '-' if v<0 else '0' for v in x)}", flush=True)

t0 = time.time()
solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = secs
solver.parameters.num_workers = 8
solver.parameters.random_seed = seed
solver.parameters.enumerate_all_solutions = (mode == "enum")
cb = CB()
if mode == "enum":
    # enumerate all solutions by no-good cuts loop
    class Stop(cp_model.CpSolverSolutionCallback):
        def __init__(self): super().__init__(); self.n=0
        def on_solution_callback(self):
            self.n += 1
            x=[int(self.Value(p[i]))-int(self.Value(n[i])) for i in range(196)]
            k=sum(abs(v) for v in x)
            print(f"SOL#{self.n} k={k} t={time.time()-t0:.1f}s x={''.join('+' if v>0 else '-' if v<0 else '0' for v in x)}", flush=True)
            # block this solution and its negative
            model.Add(sum((p[i] if x[i]>0 else n[i]) if x[i]!=0 else 0 for i in range(196)) <= k-1)
    st = solver.Solve(model, Stop())
    print("ENUM done status", solver.StatusName(st), "count", solver.NumSolutions(), "t", time.time()-t0, flush=True)
    json.dump({"mode": mode, "status": solver.StatusName(st), "seconds": time.time()-t0}, open(OUT/f"ternary_{mode}_s{seed}.json", "w"), indent=1)
else:
    st = solver.Solve(model, cb)
    print("DONE", mode, solver.StatusName(st), "obj", solver.ObjectiveValue() if cb.sols else None, "t", time.time()-t0, flush=True)
    json.dump({"mode": mode, "status": solver.StatusName(st), "obj": solver.ObjectiveValue() if cb.sols else None,
               "best_bound": solver.BestObjectiveBound(), "n_solutions": len(cb.sols),
               "solutions_k": [s[0] for s in cb.sols],
               "best_x": cb.sols[-1][1] if cb.sols else None,
               "seconds": time.time()-t0},
              open(OUT/f"ternary_{mode}_s{seed}.json", "w"), indent=1)
