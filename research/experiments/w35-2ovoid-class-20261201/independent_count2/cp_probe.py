import sys, time, itertools
sys.path.insert(0,'_vendor')
from ortools.sat.python import cp_model
P=5; INV={0:0,1:1,2:3,3:2,4:4}
def canon(v):
    for x in v:
        if x%P:
            f=INV[x%P]; return tuple((y*f)%P for y in v)
def B(u,v): return (u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2])%P
pts=sorted({canon(v) for v in itertools.product(range(P),repeat=4) if any(v)})
idx={p:i for i,p in enumerate(pts)}
lines=set()
for i in range(156):
    for j in range(i+1,156):
        if B(pts[i],pts[j])==0:
            L=frozenset(idx[canon(tuple((a*pts[i][k]+b*pts[j][k])%P for k in range(4)))] for a in range(P) for b in range(P) if (a,b)!=(0,0))
            lines.add(L)
lines=sorted(lines,key=sorted)
model=cp_model.CpModel(); x=[model.NewBoolVar(f'x{i}') for i in range(156)]
for L in lines: model.Add(sum(x[i] for i in L)==2)
model.Add(x[31]==1); model.Add(x[1]==1)
solver=cp_model.CpSolver(); solver.parameters.num_search_workers=1; solver.parameters.enumerate_all_solutions=True; solver.parameters.max_time_in_seconds=10
class CB(cp_model.CpSolverSolutionCallback):
    def __init__(self): super().__init__(); self.n=0
    def OnSolutionCallback(self):
        self.n+=1
        if self.n%100==0: print('solutions',self.n, flush=True)
cb=CB(); t=time.time(); st=solver.SearchForAllSolutions(model,cb); dt=time.time()-t
out=f'status={solver.StatusName(st)} count={cb.n} wall={dt:.2f}\n'
print(out); open('cp_probe.txt','w').write(out)
