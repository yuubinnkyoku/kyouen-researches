import sys, json, time
from pathlib import Path
from pysat.solvers import Cadical195
k=int(sys.argv[1]); d=int(sys.argv[2]); cnf=Path(sys.argv[3])
# read dimacs
clauses=[]; 
with cnf.open() as f:
    for line in f:
        if line.startswith(('p','c')): continue
        lits=[int(x) for x in line.split()]
        if lits:
            assert lits[-1]==0
            clauses.append(lits[:-1])
t0=time.time(); s=Cadical195(bootstrap_with=clauses); s.conf_budget(1000000)
res=s.solve_limited()
secs=round(time.time()-t0,3)
conf=s.accum_stats().get('conflicts')
status={True:'SAT',False:'SOLVER_UNSAT',None:'UNKNOWN'}[res]
print(json.dumps({'k':k,'d':d,'solver':'cadical195','status':status,'conflicts':conf,'seconds':secs}),flush=True)
if res: print('POINTS',len([l for l in s.get_model() if l>0]))
s.delete()
