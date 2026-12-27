#!/usr/bin/env python3
"""Anchored residual exact-cover completion for induced-cycle representatives.
Only writes under scratch/cycle-anchor-round37."""
import sys, os, json, time, argparse
from pathlib import Path
from collections import Counter
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'research/experiments/w37-global-spreads-round30-20261227'))
from geom30 import build
from ortools.sat.python import cp_model
ap=argparse.ArgumentParser()
ap.add_argument('--anchor',required=True,choices=['c4','c5'])
ap.add_argument('--tag',default='all')
ap.add_argument('--max_time',type=float,default=300.0)
ap.add_argument('--workers',type=int,default=1)
ap.add_argument('--enumerate_all',action='store_true')
ap.add_argument('--max_solutions',type=int,default=0,help='stop after this many (0 unlimited)')
ap.add_argument('--hint_hex',default='')
ap.add_argument('--randomize',action='store_true')
ap.add_argument('--seed',type=int,default=0)
ap.add_argument('--fix_hint',action='store_true')
ap.add_argument('--repair_hint',action='store_true')
a=ap.parse_args()
t0=time.time()
geo=build(); lines=[tuple(int(x) for x in L) for L in geo['lines']]; through=geo['through']
keys={'c4':0x1c8200200,'c5':0x70200200200}
key=keys[a.anchor]; n=4 if a.anchor=='c4' else 5
anch=[(key>>(9*i))&511 for i in range(n)]
assert all(anch[i]<400 for i in range(n)) and len(set(anch))==n
# verify anchor is induced cycle in line adjacency
adj=[0]*400
for p in range(400):
    th=through[p]
    for l in th: adj[l]|=sum(1<<q for q in th if q!=l)
# encoded keys store sorted vertex tuples; verify induced graph is a single cycle C_n
AS=0
for l in anch: AS|=1<<l
degs=[(adj[l]&AS).bit_count() for l in anch]
edges=sum(degs)//2
assert all(d==2 for d in degs) and edges==n,(a.anchor,anch,degs,edges)
# connected + all degree2 => C_n (simple n=4 or5)
seen={anch[0]}; stack=[anch[0]]
while stack:
    u=stack.pop()
    for v in anch:
        if v!=u and ((adj[u]>>v)&1) and v not in seen: seen.add(v); stack.append(v)
assert len(seen)==n
model=cp_model.CpModel()
x=[model.NewBoolVar(f'x{l}') for l in range(400)]
for p in range(400):
    model.Add(sum(x[l] for l in through[p])==2)
model.Add(sum(x)==100)
for l in anch: model.Add(x[l]==1)
# Optional hint from a known cover containing anchor (or any cover)
if a.hint_hex:
    hm=int(a.hint_hex,16)
    for l in range(400): model.AddHint(x[l],(hm>>l)&1)
if a.randomize:
    # random linear objective only for find-only mode (would kill enumeration semantics)
    import random
    rng=random.Random(a.seed)
    model.Maximize(sum(rng.randint(0,1000)*x[l] for l in range(400)))
solver=cp_model.CpSolver()
solver.parameters.max_time_in_seconds=a.max_time
solver.parameters.num_search_workers=a.workers
solver.parameters.random_seed=a.seed
if a.fix_hint: solver.parameters.fix_variables_to_their_hinted_value=True
if a.repair_hint: solver.parameters.repair_hint=True
if a.enumerate_all:
    solver.parameters.enumerate_all_solutions=True
    solver.parameters.num_search_workers=1
    solver.parameters.symmetry_level=0
    solver.parameters.randomize_search=a.randomize
sol_hex=[]
sol_records=[]
class CB(cp_model.CpSolverSolutionCallback):
    def __init__(self):
        super().__init__(); self.start=time.time()
    def on_solution_callback(self):
        m=0
        for l in range(400):
            if self.Value(x[l]): m|=1<<l
        if m.bit_count()!=100:
            print('BAD popcount',m.bit_count(),flush=True); return
        loads=[0]*400
        mm=m
        while mm:
            lb=mm&-mm; l=lb.bit_length()-1; mm^=lb
            for p in lines[l]: loads[p]+=1
        if loads!=[2]*400:
            print('BAD loads',flush=True); return
        h=f'{m:0100x}'
        sol_hex.append(h)
        rec=dict(index=len(sol_hex)-1,hex=h,elapsed_s=round(time.time()-self.start,3))
        sol_records.append(rec)
        with (HERE/f'sol_{a.anchor}_{a.tag}.tsv').open('a') as f:
            f.write(f"{rec['index']}\t{h}\t{rec['elapsed_s']}\n")
        if len(sol_hex)%100==0 or len(sol_hex)<=5:
            print('sol',len(sol_hex),h[:24],'elapsed',round(time.time()-t0,2),flush=True)
        if a.max_solutions and len(sol_hex)>=a.max_solutions:
            self.StopSearch()
out_tsv=HERE/f'sol_{a.anchor}_{a.tag}.tsv'
if out_tsv.exists(): out_tsv.unlink()
cb=CB()
t1=time.time()
status=solver.Solve(model,cb)
elapsed=time.time()-t1
status_name=solver.StatusName(status)
res=dict(anchor=a.anchor,tag=a.tag,anchor_vertices=anch,max_time=a.max_time,workers=a.workers,enumerate_all=a.enumerate_all,randomize=a.randomize,seed=a.seed,fix_hint=a.fix_hint,repair_hint=a.repair_hint,status=status_name,elapsed_s=round(elapsed,3),wall_s=round(time.time()-t0,3),num_solutions=len(sol_hex),num_unique=len(set(sol_hex)),enumeration_complete=bool(a.enumerate_all and status_name=='OPTIMAL'),solutions=sol_records)
out=HERE/f'res_{a.anchor}_{a.tag}.json'
out.write_text(json.dumps(res,indent=1)+'\n')
print('RESULT',a.anchor,a.tag,'status',status_name,'solutions',len(sol_hex),'unique',len(set(sol_hex)),'elapsed',round(elapsed,2),'complete',res['enumeration_complete'],flush=True)
