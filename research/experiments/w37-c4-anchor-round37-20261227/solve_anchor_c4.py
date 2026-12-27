#!/usr/bin/env python3
"""Independent anchored induced-C4 residual completion model for W(3,7) 2-covers.
Anchor = induced C4 inside tracked Y0, extracted clean-room by prep_stats.py.
Residual: choose 96 lines among 372 avoiding the 4 saturated anchor points so
all 400 point residual demands (24x1, 372x2, 4x0) are met exactly.
Only writes scratch/c4-anchor-round37."""
import argparse, json, time, sys, gzip
from pathlib import Path
from collections import Counter
from ortools.sat.python import cp_model
HERE=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--mode',choices=['find','enum'],default='find')
ap.add_argument('--tag',default='test')
ap.add_argument('--time',type=float,default=20.0)
ap.add_argument('--workers',type=int,default=16)
ap.add_argument('--seed',type=int,default=1)
ap.add_argument('--hint',default='Y0',choices=['none','Y0'])
ap.add_argument('--max_solutions',type=int,default=0)
ap.add_argument('--randomize',action='store_true')
ap.add_argument('--objective',default='none',choices=['none','random','y0overlap'])
a=ap.parse_args(); t0=time.time()
st=json.loads((HERE/'anchor_stats.json').read_text())
lines=[tuple(x) for x in st['lines']]; C4=st['C4']; cand=st['cand']; d=st['d']; X0=set(st['X0']); Y0=int(st['Y0'],16)
# independent re-verify anchor and geometry
adj=[0]*400
for l in range(400):
    for p in lines[l]:
        pass
through=[[] for _ in range(400)]
for l,L in enumerate(lines):
    for p in L: through[p].append(l)
for p in range(400):
    for l in through[p]: adj[l]|=sum(1<<q for q in through[p] if q!=l)
AS=sum(1<<v for v in C4)
assert all((adj[v]&AS).bit_count()==2 for v in C4)
assert all(adj[C4[i]]>>C4[(i+1)%4]&1 for i in range(4))
assert not (adj[C4[0]]>>C4[2]&1) and not (adj[C4[1]]>>C4[3]&1)
assert len(cand)==372 and sum(d)==768
model=cp_model.CpModel()
x=[model.NewBoolVar(f'x{l}') for l in cand]
bypoint=[[] for _ in range(400)]
for j,l in enumerate(cand):
    for p in lines[l]: bypoint[p].append(j)
for p in range(400):
    if d[p]>0:
        assert len(bypoint[p])>=d[p]
        model.Add(sum(x[j] for j in bypoint[p])==d[p])
model.Add(sum(x)==96)
if a.hint=='Y0':
    for j,l in enumerate(cand): model.AddHint(x[j], 1 if l in X0 else 0)
if a.objective=='random':
    import random
    rng=random.Random(a.seed)
    weights=[rng.randint(0,10000) for _ in cand]
    model.Maximize(sum(weights[j]*x[j] for j in range(len(cand))))
elif a.objective=='y0overlap':
    model.Minimize(sum(x[j] for j,l in enumerate(cand) if l in X0))
solver=cp_model.CpSolver()
p=solver.parameters
p.max_time_in_seconds=a.time
p.num_search_workers=a.workers
p.random_seed=a.seed
p.log_search_progress=False
if a.mode=='enum':
    p.enumerate_all_solutions=True
    p.num_search_workers=1
    p.symmetry_level=0
    p.randomize_search=a.randomize
out=HERE/f'{a.mode}_{a.tag}.jsonl.gz'
sols=[]; times=[]; pathcount=0
class CB(cp_model.CpSolverSolutionCallback):
    def __init__(self):
        super().__init__(); self.t=time.time(); self.path=0; self.fh=gzip.open(out,'wt')
    def on_solution_callback(self):
        m=0
        for j,v in enumerate(x):
            if self.Value(v): m|=1<<cand[j]
        # include anchors
        for l in C4: m|=1<<l
        assert m.bit_count()==100
        # fast independent load check using lines
        loads=[0]*400
        mm=m
        while mm:
            lb=mm&-mm; l=lb.bit_length()-1; mm^=lb
            for q in lines[l]: loads[q]+=1
        assert loads==[2]*400, 'invalid cover'
        h=f'{m:0100x}'
        el=round(time.time()-self.t,4)
        self.fh.write(json.dumps(dict(hex=h,elapsed=el,index=self.path))+'\n'); self.fh.flush()
        sols.append(h); times.append(el); self.path+=1
        if self.path<=5 or self.path%1000==0:
            print('SOL',self.path,h[:24],'elapsed',round(time.time()-t0,3),flush=True)
        if a.max_solutions and self.path>=a.max_solutions: self.StopSearch()
    def on_solution_callback_end(self):
        pass
cb=CB(); t1=time.time(); status=solver.Solve(model,cb); elapsed=time.time()-t1
try: cb.fh.close()
except Exception: pass
sname=solver.StatusName(status)
res=dict(mode=a.mode,tag=a.tag,anchor=C4,time=a.time,workers=a.workers,seed=a.seed,hint=a.hint,randomize=a.randomize,objective=a.objective,status=sname,elapsed_s=round(elapsed,3),wall_s=round(time.time()-t0,3),num_solutions=len(sols),num_unique=len(set(sols)),complete=bool(a.mode=='enum' and sname=='OPTIMAL'),max_solutions=a.max_solutions,out=out.name)
(HERE/f'{a.mode}_{a.tag}.summary.json').write_text(json.dumps(res,indent=1)+'\n')
print('RESULT',json.dumps(res),flush=True)
