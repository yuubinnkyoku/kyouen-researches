#!/usr/bin/env python3
"""Feasibility of weight-w binary codewords in ker(M mod2), W(3,7), x0=1 WLOG."""
import sys, json, time
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import common
from ortools.sat.python import cp_model
def run(w,secs,workers,seed):
    pts, lines, through, _=common.get_geom()
    m=cp_model.CpModel()
    x=[m.NewBoolVar(f"x{l}") for l in range(400)]
    y=[m.NewIntVar(0,4,f"y{p}") for p in range(400)]
    for p in range(400):
        m.Add(sum(x[l] for l in through[p]) == 2*y[p])
    m.Add(x[0]==1)
    m.Add(sum(x)==w)
    solver=cp_model.CpSolver()
    solver.parameters.max_time_in_seconds=secs
    solver.parameters.num_search_workers=workers
    solver.parameters.random_seed=seed
    t=time.time(); st=solver.Solve(m); wall=time.time()-t
    rec=dict(w=w,status=solver.StatusName(st),wall=round(wall,3),conflicts=solver.NumConflicts(),branches=solver.NumBranches(),seed=seed)
    print(json.dumps(rec),flush=True)
    if st in (cp_model.FEASIBLE,cp_model.OPTIMAL):
        sup=[l for l in range(400) if solver.Value(x[l])]
        loads=[sum(1 for l in sup if p in lines[l]) for p in range(400)]
        from collections import Counter
        rec["support"]=sup; rec["load_hist"]=dict(sorted(Counter(loads).items()))
        print("FOUND weight",len(sup),"load_hist",rec["load_hist"],flush=True)
    return rec
if __name__=="__main__":
    res=[]
    for w in map(int,sys.argv[1].split(",")):
        res.append(run(w,float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])))
    (HERE/"code_weight_feas.json").write_text(json.dumps(res,indent=1)+"\n")
