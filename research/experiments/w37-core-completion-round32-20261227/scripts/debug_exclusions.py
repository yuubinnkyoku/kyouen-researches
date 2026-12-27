import sys,json,time
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path('scratch/core-completion-round32/scripts').resolve()))
import solve_cores as S
from ortools.sat.python import cp_model
assets=S.load_assets(); A,lines,through,masks,ws=assets
for c in [76,72,68,67,65,64,63,62,61,60]:
    core=S.build(c,ws[c],A,lines,through,masks)
    d=core['d']; cand=core['cand']; r=core['r']; Rs=set(core['R_s']); Rt=set(core['R_t'])
    print('=== c',c)
    for name,exsets in [('none',[]),('exclude_Rs(N)',[Rs]),('exclude_Rt(P)',[Rt]),('exclude_both',[Rs,Rt])]:
      for presolve in ([True,False] if name=='exclude_both' else [True]):
        model=cp_model.CpModel(); xs=[model.NewBoolVar(f'x{l}') for l in cand]
        for p in range(400):
            if d[p]>0:
                vs=[xs[j] for j,l in enumerate(cand) if A[p,l]]
                model.Add(sum(vs)==int(d[p]))
        model.Add(sum(xs)==r)
        for ex in exsets:
            model.Add(sum(xs[j] for j,l in enumerate(cand) if l in ex)<=r-1)
        solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=20; solver.parameters.enumerate_all_solutions=True; solver.parameters.num_search_workers=1
        solver.parameters.cp_model_presolve=presolve
        class CB(cp_model.CpSolverSolutionCallback):
            def __init__(self): super().__init__(); self.sols=[]
            def on_solution_callback(self):
                self.sols.append(sorted(cand[j] for j,v in enumerate(xs) if self.Value(v)))
        cb=CB(); st=solver.Solve(model,cb)
        kinds=[('Rs' if s==sorted(Rs) else 'Rt' if s==sorted(Rt) else 'OTHER') for s in cb.sols]
        print(f"  {name:16s} presolve={presolve} status={solver.StatusName(st):10s} sols={len(cb.sols)} kinds={kinds} elapsed={solver.WallTime():.4f}s branches={solver.NumBranches()} conflicts={solver.NumConflicts()}")
