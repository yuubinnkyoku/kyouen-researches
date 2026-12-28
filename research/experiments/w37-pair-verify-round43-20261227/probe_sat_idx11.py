import sys, os, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
from common import R40, load_orbits, incidence
ORB=load_orbits(); A=incidence(); pv=A['pv']
# fixed CNF text already built idx11. Try PySAT solvers on fixed clauses directly
from pysat.formula import CNF
from pysat.solvers import Solver
path=os.path.join(HERE,'cpsat_proof_test','idx11_fixed.cnf')
cnf=CNF(from_file=path)
print('clauses', len(cnf.clauses), 'nvars', cnf.nv)
for name in ['cadical195','glucose42','maplechrono','mergesat3','kissat404','cadical153','minisat22']:
    try:
        t=time.time()
        s=Solver(name=name, bootstrap_with=cnf.clauses, use_timer=True)
        r=s.solve_limited(expect_interrupt=True) if False else s.solve()
        dt=time.time()-t
        print(name, 'result', r, 'time', round(dt,3), 'stats', s.accum_stats(), flush=True)
        s.delete()
    except Exception as e:
        print(name, 'ERR', type(e).__name__, str(e)[:200], flush=True)
