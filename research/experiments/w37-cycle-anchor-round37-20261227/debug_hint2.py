import sys,json,time
from pathlib import Path
HERE=Path('scratch/cycle-anchor-round37').resolve(); ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'research/experiments/w37-global-spreads-round30-20261227'))
from geom30 import build
geo=build(); through=geo['through']
from ortools.sat.python import cp_model
j=json.loads((HERE/'anchor_hints.json').read_text()); hm=int(j['c4'][0]['hex'],16)
def run(name,setup,T=12):
    model=cp_model.CpModel(); x=[model.NewBoolVar(f'x{l}') for l in range(400)]
    for p in range(400): model.Add(sum(x[l] for l in through[p])==2)
    model.Add(sum(x)==100)
    key=0x1c8200200; anch=[(key>>(9*i))&511 for i in range(4)]
    for l in anch: model.Add(x[l]==1)
    setup(model,x)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=T; s.parameters.num_search_workers=1
    t=time.time(); st=s.Solve(model); el=time.time()-t
    sol=None
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        m=sum(1<<l for l in range(400) if s.Value(x[l])); sol=(m==hm,m.bit_count())
    print(name,'status',s.StatusName(st),'elapsed',round(el,2),'sol',sol,flush=True)
def setup_addhint(model,x):
    for l in range(400): model.AddHint(x[l],(hm>>l)&1)
run('AddHint',setup_addhint)
