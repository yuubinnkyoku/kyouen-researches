import geom
from pysat.formula import CNF
from pysat.solvers import Solver
d=geom.data(); lines=d['lines']; A=d['A']; y0=d['y0']
# ovoid inside Y0: 50 lines, each point exactly 1
cnf=CNF()
for l in y0:
    for p in lines[l]: pass
for p in range(400):
    ls=[y0.index(l)+1 for l in d['plines'][p] if l in d['Y0']]
    assert len(ls)==2
    cnf.append(ls); cnf.append([-ls[0],-ls[1]])
print('ovoid-in-Y0 clauses',len(cnf.clauses))
for name in ['cadical195']:
    with Solver(name=name,bootstrap_with=cnf.clauses) as s:
        ok=s.solve(assumptions=[1] if False else [])
        print('ovoid inside Y0 exists?',ok)
        if ok:
            m=set(v for v in s.get_model() if v>0); S=[y0[i] for i in range(100) if i+1 in m]; print(len(S),S)
