#!/usr/bin/env python3
"""Minimum weight of nonzero binary even-line-set code ker(M mod2), W(3,7).
Variables x_l in {0,1}; constraints sum_{l through p} x_l = 2*y_p.
Symmetry: WLOG x_0=1 (Sp transitive on lines and any nonzero support has a line).
Hint: tracked a24 partial trade union (weight 48).
"""
import sys, json, time
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import common
from ortools.sat.python import cp_model
pts, lines, through, _=common.get_geom()
m=cp_model.CpModel()
x=[m.NewBoolVar(f"x{l}") for l in range(400)]
y=[m.NewIntVar(0,4,f"y{p}") for p in range(400)]
for p in range(400):
    m.Add(sum(x[l] for l in through[p]) == 2*y[p])
m.Add(x[0]==1)
# hint a24
hint=json.loads(Path(r"research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json").read_text())
S=set(hint["A"])|set(hint["R"])
print("hint weight",len(S),"contains0",0 in S,flush=True)
# apply? hint contains line0 already per normalized
for l in range(400): m.AddHint(x[l], 1 if l in S else 0)
m.Minimize(sum(x))
solver=cp_model.CpSolver()
solver.parameters.max_time_in_seconds=float(sys.argv[1]) if len(sys.argv)>1 else 120
solver.parameters.num_search_workers=int(sys.argv[2]) if len(sys.argv)>2 else 8
solver.parameters.random_seed=int(sys.argv[3]) if len(sys.argv)>3 else 1
solver.parameters.log_search_progress=False
t=time.time(); st=solver.Solve(m); wall=time.time()-t
rec=dict(status=solver.StatusName(st),wall=round(wall,3),obj=solver.ObjectiveValue() if st in (cp_model.FEASIBLE,cp_model.OPTIMAL) else None,
         best_bound=solver.BestObjectiveBound(),conflicts=solver.NumConflicts(),branches=solver.NumBranches(),walltime=solver.WallTime(),workers=solver.parameters.num_search_workers)
print(json.dumps(rec),flush=True)
if st in (cp_model.FEASIBLE,cp_model.OPTIMAL):
    sup=[l for l in range(400) if solver.Value(x[l])]
    rec["support"]=sup
    loads=[sum(1 for l in sup if p in lines[l]) for p in range(400)]
    from collections import Counter
    rec["load_hist"]=dict(sorted(Counter(loads).items()))
    print("support weight",len(sup),"load_hist",rec["load_hist"])
(HERE/"code_minweight_result.json").write_text(json.dumps(rec,indent=1)+"\n")
