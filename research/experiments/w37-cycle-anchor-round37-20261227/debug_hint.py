import sys,json,time
from pathlib import Path
HERE=Path('scratch/cycle-anchor-round37').resolve(); ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'research/experiments/w37-global-spreads-round30-20261227'))
from geom30 import build
from ortools.sat.python import cp_model
geo=build(); through=geo['through']
j=json.loads((HERE/'anchor_hints.json').read_text()); h=j['c4'][0]['hex']; hm=int(h,16)
key=0x1c8200200; anch=[(key>>(9*i))&511 for i in range(4)]
model=cp_model.CpModel(); x=[model.NewBoolVar(f'x{l}') for l in range(400)]
for p in range(400): model.Add(sum(x[l] for l in through[p])==2)
model.Add(sum(x)==100)
for l in anch: model.Add(x[l]==1)
for l in range(400): model.AddHint(x[l],(hm>>l)&1)
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=10; s.parameters.num_search_workers=1; s.parameters.log_search_progress=True
t=time.time(); st=s.Solve(model); print('STATUS',s.StatusName(st),'time',time.time()-t,'obj',s.ObjectiveValue() if st in (cp_model.OPTIMAL,cp_model.FEASIBLE) else None)
if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    m=sum(1<<l for l in range(400) if s.Value(x[l])); print('is_hint',m==hm,'pop',m.bit_count())
