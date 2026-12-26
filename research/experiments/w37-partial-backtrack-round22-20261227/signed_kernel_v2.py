#!/usr/bin/env python3
"""Signed kernel support<=S CP-SAT v2: explicit point loads k_p=inc_P=inc_N in 0..4,
a=|P|=|N|<=S/2, and implied line constraints sum_{p in l} k_p <= a+6 s_l,
sum_{p in l} k_p >= 8 s_l, where s_l=P_l+N_l (at most1)."""
import sys, json, time
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import common
from ortools.sat.python import cp_model

def run(S,secs,workers,seed,tag,partial_only=False):
    pts, lines, through, _=common.get_geom()
    m=cp_model.CpModel()
    P=[m.NewBoolVar(f"P{l}") for l in range(400)]
    N=[m.NewBoolVar(f"N{l}") for l in range(400)]
    a=m.NewIntVar(0,S//2,"a")
    k=[m.NewIntVar(0,1 if partial_only else 4,f"k{p}") for p in range(400)]
    for l in range(400):
        m.Add(P[l]+N[l]<=1)
    m.Add(P[0]==1); m.Add(N[0]==0)
    m.Add(sum(P)==a); m.Add(sum(N)==a)
    for p in range(400):
        m.Add(sum(P[l] for l in through[p])==k[p])
        m.Add(sum(N[l] for l in through[p])==k[p])
    # redundant implied
    for l in range(400):
        s=P[l]+N[l]
        sk=sum(k[p] for p in lines[l])
        m.Add(sk>=8*s)
        m.Add(sk<=a+6*s)
    nvars=len(m.Proto().variables); ncons=len(m.Proto().constraints)
    solver=cp_model.CpSolver()
    solver.parameters.max_time_in_seconds=secs
    solver.parameters.num_search_workers=workers
    solver.parameters.random_seed=seed
    t=time.time(); st=solver.Solve(m); wall=time.time()-t
    rec=dict(S=S,tag=tag,status=solver.StatusName(st),wall=round(wall,3),conflicts=solver.NumConflicts(),branches=solver.NumBranches(),nvars=nvars,ncons=ncons,workers=workers,seed=seed,partial_only=partial_only)
    print(json.dumps(rec),flush=True)
    if st in (cp_model.FEASIBLE,cp_model.OPTIMAL):
        pos=[l for l in range(400) if solver.Value(P[l])]
        neg=[l for l in range(400) if solver.Value(N[l])]
        loads=[sum(1 for l in pos if p in lines[l]) for p in range(400)]
        from collections import Counter
        rec.update(pos=pos,neg=neg,support=len(pos)+len(neg),possize=len(pos),negsize=len(neg),load_hist=dict(sorted(Counter(loads).items())),partial=all(x<=1 for x in loads))
        print("SOLUTION support",rec["support"],"pos",len(pos),"neg",len(neg),"load_hist",rec["load_hist"],"partial",rec["partial"],flush=True)
        if rec["partial"] and len(pos)<24:
            (HERE/f"FOUND_signed_{tag}.json").write_text(json.dumps(rec,indent=1)+"\n")
    (HERE/f"signed_v2_S{S}_{tag}.json").write_text(json.dumps(rec,indent=1)+"\n")
    return rec
if __name__=="__main__":
    S=int(sys.argv[1]); secs=float(sys.argv[2]); workers=int(sys.argv[3]); seed=int(sys.argv[4]); tag=sys.argv[5]; partial_only=(len(sys.argv)>6 and sys.argv[6]=="partial")
    run(S,secs,workers,seed,tag,partial_only)
