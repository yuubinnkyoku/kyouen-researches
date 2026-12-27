import sys,json,time
from pathlib import Path
HERE=Path('scratch/cycle-anchor-round37').resolve(); ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'research/experiments/w37-global-spreads-round30-20261227'))
from geom30 import build
geo=build(); through=geo['through']
from ortools.sat.python import cp_model
j=json.loads((HERE/'anchor_hints.json').read_text()); hm=int(j['c4'][0]['hex'],16)
model=cp_model.CpModel(); x=[model.NewBoolVar(f'x{l}') for l in range(400)]
for p in range(400): model.Add(sum(x[l] for l in through[p])==2)
for l in range(400):
    if (hm>>l)&1: model.Add(x[l]==1)
    else: model.Add(x[l]==0)
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=10; s.parameters.num_search_workers=1
t=time.time(); st=s.Solve(model); print('fully fixed status',s.StatusName(st),'time',time.time()-t)
