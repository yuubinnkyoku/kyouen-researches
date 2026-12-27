import time,os,sys
from run_sat import parse_dimacs
t=time.time(); cl,nv,nc=parse_dimacs(os.path.join(os.getcwd(),"lex_natural.cnf")); print("parsed",nv,nc,len(cl),"%.2fs"%(time.time()-t),flush=True)
from pysat.solvers import Solver
for name in ["cadical195","cadical300","glucose42"]:
    t=time.time(); s=Solver(name=name,bootstrap_with=cl,use_timer=True); print(name,"constructed %.2fs"%(time.time()-t),flush=True); s.delete()
