import sys,json,time
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path('scratch/core-completion-round32/scripts').resolve()))
import solve_cores as S
from ortools.sat.python import cp_model
assets=S.load_assets(); A,lines,through,masks,ws=assets
for c in [76,72,68,67,65]:
    core=S.build(c,ws[c],A,lines,through,masks)
    d=core['d']; cand=core['cand']; r=core['r']; Rs=set(core['R_s']); Rt=set(core['R_t']); Cset=set(core['Cl'])
    for name,R in [('Rs',Rs),('Rt',Rt)]:
        xs=set(R); loads=A[:,sorted(xs)].sum(axis=1).astype(int)
        print('c',c,name,'subsetcand',xs<=set(cand),'disjointC',not(xs&Cset),'len',len(xs),'loads==d',np.array_equal(loads,d),'maxdiff',int(np.abs(loads-d).max()))
    # direct
    for mode in ['default','enum_w1','enum_w4']:
        model=cp_model.CpModel(); xs=[model.NewBoolVar(f'x{l}') for l in cand]
        for p in range(400):
            if d[p]>0:
                vs=[xs[j] for j,l in enumerate(cand) if A[p,l]]
                model.Add(sum(vs)==int(d[p]))
        model.Add(sum(xs)==r)
        solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=10
        if mode=='enum_w1': solver.parameters.enumerate_all_solutions=True; solver.parameters.num_search_workers=1
        if mode=='enum_w4': solver.parameters.enumerate_all_solutions=True; solver.parameters.num_search_workers=4
        class CB(cp_model.CpSolverSolutionCallback):
            def __init__(self): super().__init__(); self.sols=[]
            def on_solution_callback(self):
                self.sols.append(sorted(cand[j] for j,v in enumerate(xs) if self.Value(v)))
        cb=CB(); st=solver.Solve(model,cb)
        print('c',c,mode,solver.StatusName(st),'nsol',len(cb.sols),'matchesRs/Rt',[s==sorted(Rs) or s==sorted(Rt) for s in cb.sols],)
    # fix each known
    for name,R in [('Rs',Rs),('Rt',Rt)]:
        model=cp_model.CpModel(); xs=[model.NewBoolVar(f'x{l}') for l in cand]
        for p in range(400):
            if d[p]>0:
                vs=[xs[j] for j,l in enumerate(cand) if A[p,l]]
                model.Add(sum(vs)==int(d[p]))
        model.Add(sum(xs)==r)
        for j,l in enumerate(cand): model.Add(xs[j]==(1 if l in R else 0))
        solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=10
        st=solver.Solve(model)
        print('c',c,'fix',name,solver.StatusName(st),'elapsed',solver.WallTime())

