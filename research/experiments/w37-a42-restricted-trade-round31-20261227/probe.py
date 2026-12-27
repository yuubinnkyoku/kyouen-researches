#!/usr/bin/env python3
"""Quick timing/status probe for the a=42 direct 0-1 model (scratch only)."""
import itertools, json, sys, time
from ortools.sat.python import cp_model
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix

P = 7
def add(x,y): return ((x[0]+y[0])%P,(x[1]+y[1])%P)
def neg(x): return ((-x[0])%P,(-x[1])%P)
def sub(x,y): return add(x,neg(y))
def mul(x,y):
    a,b=x; c,d=y
    return ((a*c+3*b*d)%P,(a*d+b*c)%P)
def pw(x,e):
    r=(1,0)
    for _ in range(e): r=mul(r,x)
    return r
ZERO=(0,0); ONE=(1,0)
F=[(a,b) for a in range(P) for b in range(P)]
FN=[x for x in F if x!=ZERO]
MU8=sorted([x for x in FN if pw(x,8)==ONE])
VALID={}
for s in range(1,7):
    forb={mul((s,0),u) for u in MU8}
    VALID[s]=[a for a in F if a not in forb]
assert len(MU8)==8 and all(len(VALID[s])==41 for s in VALID)

def histograms():
    out=[]
    for k in range(1,7):
        for B in itertools.combinations(range(1,7),k):
            for cuts in itertools.combinations(range(1,6),k-1):
                parts=[]; prev=0
                for c in cuts+(6,):
                    parts.append(c-prev); prev=c
                out.append({s:parts[i] for i,s in enumerate(B)})
    return out
HISTS=histograms()
assert len(HISTS)==462

def build(m, us=MU8):
    B=sorted(m)
    xs=[(s,a) for s in B for a in VALID[s]]
    ys=FN[:]
    xi={v:i for i,v in enumerate(xs)}; yi={t:len(xs)+i for i,t in enumerate(ys)}
    n=len(xs)+len(ys)
    rows=[]; cols=[]; vals=[]; lbs=[]; ubs=[]; r=0
    for s in B:
        for a in VALID[s]:
            rows.append(r); cols.append(xi[s,a]); vals.append(1.0)
        lbs.append(float(7*m[s])); ubs.append(float(7*m[s])); r+=1
    for t in ys:
        rows.append(r); cols.append(yi[t]); vals.append(1.0)
    lbs.append(42.0); ubs.append(42.0); r+=1
    terms_by_row=[]
    for t in FN:
        for u in us:
            terms=[]
            for s in B:
                a=sub(t,mul((s,0),u))
                if a in VALID[s]:
                    terms.append(xi[s,a])
            for j in terms:
                rows.append(r); cols.append(j); vals.append(1.0)
            rows.append(r); cols.append(yi[t]); vals.append(-1.0)
            lbs.append(0.0); ubs.append(0.0); r+=1
            terms_by_row.append(terms)
    A=coo_matrix((vals,(rows,cols)),shape=(r,n)).tocsr()
    return B,xs,ys,xi,yi,A,np.array(lbs,float),np.array(ubs,float)

def solve_cp(m, us=MU8, tl=60.0, workers=1, seed=1):
    B=sorted(m); model=cp_model.CpModel()
    x={(s,a):model.NewBoolVar(f'x_{s}_{a[0]}_{a[1]}') for s in B for a in VALID[s]}
    for s in B: model.Add(sum(x[s,a] for a in VALID[s])==7*m[s])
    y={t:model.NewBoolVar(f'y_{t[0]}_{t[1]}') for t in FN}
    model.Add(sum(y.values())==42)
    for t in FN:
        for u in us:
            terms=[]
            for s in B:
                a=sub(t,mul((s,0),u))
                if a in VALID[s]: terms.append(x[s,a])
            model.Add(sum(terms)==y[t])
    solver=cp_model.CpSolver()
    solver.parameters.max_time_in_seconds=tl
    solver.parameters.num_search_workers=workers
    solver.parameters.random_seed=seed
    t0=time.time(); st=solver.Solve(model); wall=time.time()-t0
    out={'status':solver.StatusName(st),'wall':wall,'cpsat_wall':solver.WallTime(),
         'conflicts':solver.NumConflicts(),'branches':solver.NumBranches()}
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        out['x']=[[s,list(a)] for (s,a) in x if solver.Value(x[s,a])]
        out['y']=[list(t) for t in y if solver.Value(y[t])]
        out['optimal']=st==cp_model.OPTIMAL
    return out

def solve_highs(m, us=MU8, tl=60.0):
    B,xs,ys,xi,yi,A,lb,ub=build(m,us)
    n=A.shape[1]; t0=time.time()
    res=milp(c=np.zeros(n),integrality=np.ones(n),bounds=Bounds(0,1),
             constraints=LinearConstraint(A,lb,ub),
             options={'time_limit':tl,'mip_rel_gap':0.0,'presolve':True})
    wall=time.time()-t0
    out={'status':int(res.status),'message':str(res.message),'wall':wall}
    if res.x is not None:
        out['x']=[xs[i] for i in range(len(xs)) if res.x[i]>0.5]
        out['y']=[ys[i] for i in range(len(ys)) if res.x[len(xs)+i]>0.5]
    return out

if __name__=='__main__':
    cases=[
        ('k6_all1',{1:1,2:1,3:1,4:1,5:1,6:1}),
        ('k1_m6',{1:6}),
        ('k2_m5_1',{1:5,2:1}),
        ('k2_m3_3',{1:3,2:3}),
        ('k3_m4_1_1',{1:4,2:1,3:1}),
        ('k4_m3_1_1_1',{1:3,2:1,3:1,4:1}),
        ('k5_m2_1_1_1_1',{1:2,2:1,3:1,4:1,5:1}),
        ('k4_m2_2_1_1',{1:2,2:2,3:1,4:1}),
    ]
    for name,m in cases:
        print('CASE',name,m,flush=True)
        cp=solve_cp(m,tl=float(sys.argv[1]) if len(sys.argv)>1 else 60)
        print(' CP', {k:v for k,v in cp.items() if k not in ('x','y')}, 'nx',len(cp.get('x',[])),'ny',len(cp.get('y',[])),flush=True)
        hs=solve_highs(m,tl=float(sys.argv[1]) if len(sys.argv)>1 else 60)
        print(' HIGHS', {k:v for k,v in hs.items() if k not in ('x','y')}, 'nx',len(hs.get('x',[])),'ny',len(hs.get('y',[])),flush=True)
