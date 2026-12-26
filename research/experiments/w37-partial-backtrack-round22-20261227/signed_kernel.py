#!/usr/bin/env python3
"""Rigorous feasibility: nonzero x in {-1,0,1}^400 with M x = 0 over Z and support <= S.
M is the 400x400 point-line incidence matrix of W(3,7).
Any trade with disjoint sides A,B gives x=1_A-1_B in this set with support 2|A|;
conversely any such x yields equal positive/negative point loads (a trade in the
weak sense), so UNSAT for S=40 would rigorously exclude every trade with a<=20,
and in particular every partial-spread trade a=20.  WLOG x_0=+1 by Sp transitive
on lines and global sign.
Model: p_l,n_l binary; x_l=p_l-n_l; p_l+n_l<=1; p0=1; sum(p+n)<=S;
for every point sum_{l ni p} (p_l-n_l)=0.
"""
import sys, json, time
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import common
from ortools.sat.python import cp_model

def run(S,secs,workers,seed,tag):
    pts, lines, through, _=common.get_geom()
    m=cp_model.CpModel()
    P=[m.NewBoolVar(f"P{l}") for l in range(400)]
    N=[m.NewBoolVar(f"N{l}") for l in range(400)]
    for l in range(400):
        m.Add(P[l]+N[l]<=1)
    m.Add(P[0]==1); m.Add(N[0]==0)
    m.Add(sum(P[l]+N[l] for l in range(400)) <= S)
    for p in range(400):
        m.Add(sum(P[l]-N[l] for l in through[p]) == 0)
    # redundant: equal numbers of + and -, and load at each point <=4 automatically
    m.Add(sum(P)==sum(N))
    nvars=len(m.Proto().variables); ncons=len(m.Proto().constraints)
    solver=cp_model.CpSolver()
    solver.parameters.max_time_in_seconds=secs
    solver.parameters.num_search_workers=workers
    solver.parameters.random_seed=seed
    solver.parameters.cp_model_presolve=True
    t=time.time(); st=solver.Solve(m); wall=time.time()-t
    rec=dict(S=S,tag=tag,status=solver.StatusName(st),wall=round(wall,3),conflicts=solver.NumConflicts(),branches=solver.NumBranches(),nvars=nvars,ncons=ncons,workers=workers,seed=seed)
    print(json.dumps(rec),flush=True)
    if st in (cp_model.FEASIBLE,cp_model.OPTIMAL):
        pos=[l for l in range(400) if solver.Value(P[l])]
        neg=[l for l in range(400) if solver.Value(N[l])]
        loads=[sum(1 for l in pos if p in lines[l]) for p in range(400)]
        negloads=[sum(1 for l in neg if p in lines[l]) for p in range(400)]
        from collections import Counter
        rec.update(pos=pos,neg=neg,support=len(pos)+len(neg),possize=len(pos),negsize=len(neg),load_hist=dict(sorted(Counter(loads).items())),equal_loads=loads==negloads,partial=all(x<=1 for x in loads))
        print("SOLUTION support",rec["support"],"pos",len(pos),"neg",len(neg),"load_hist",rec["load_hist"],"partial",rec["partial"],"equal",rec["equal_loads"],flush=True)
    (HERE/f"signed_kernel_S{S}_{tag}.json").write_text(json.dumps(rec,indent=1)+"\n")
    return rec
if __name__=="__main__":
    S=int(sys.argv[1]); secs=float(sys.argv[2]); workers=int(sys.argv[3]); seed=int(sys.argv[4]); tag=sys.argv[5]
    run(S,secs,workers,seed,tag)
