#!/usr/bin/env python3
"""Round30: direct 0-1 linear feasibility for a=35 restricted trades (all surviving histograms).
Variable x[s][a] = 1 iff a in A_s (within-class distinct). Equation (R) equivalent to
  for every t in F49 and every u in mu8: sum_s x[s][t - s*u] = y[t], y[t] in {0,1} independent of u, y[0]=0.
Nonsingularity: a not in s*mu8 forbidden.
"""
import sys, time, json
from ortools.sat.python import cp_model
P=7
def mul(x,y):
    a,b=x;c,d=y
    return ((a*c+3*b*d)%P,(a*d+b*c)%P)
def add(x,y): return ((x[0]+y[0])%P,(x[1]+y[1])%P)
def neg(x): return ((-x[0])%P,(-x[1])%P)
def sub(x,y): return add(x,neg(y))
def pw(x,e):
    r=(1,0)
    for _ in range(e): r=mul(r,x)
    return r
def tr(x): return (2*x[0])%P
F=[(a,b) for a in range(P) for b in range(P)]
FN=[x for x in F if x!=(0,0)]
MU8=sorted([x for x in FN if pw(x,8)==(1,0)])
mu8_scalar=set((pw(x,6)) for x in FN)  # =mu8
mu8=set(MU8)
assert len(MU8)==8

def solve(m, hint=None, max_time=60, workers=8):
    # m: dict s->class size (7 or14)
    B=sorted(m)
    model=cp_model.CpModel()
    x={}
    valid={}
    for s in B:
        s_el=(s,0)
        forb=set(mul(s_el,u) for u in MU8)
        valid[s]=[a for a in F if a not in forb]
        for a in valid[s]:
            x[s,a]=model.NewBoolVar(f'x_{s}_{a[0]}_{a[1]}')
        # m[s] is the number m_s of 7-point classes: |A_s| = 7*m_s
        model.Add(sum(x[s,a] for a in valid[s])==7*m[s])
    y={}
    for t in FN:
        y[t]=model.NewBoolVar(f'y_{t[0]}_{t[1]}')
    model.Add(y.get((0,0), None)==None) if False else None
    for t in F:
        for u in MU8:
            terms=[]
            for s in B:
                a=sub(t,mul((s,0),u))
                if a in valid[s]:
                    terms.append(x[s,a])
            if t==(0,0):
                if terms: model.Add(sum(terms)==0)
            else:
                model.Add(sum(terms)==y[t])
    # |T| = total number of selected a-values = 7 * sum_s m_s = 35
    model.Add(sum(y.values())==sum(7*m[s] for s in B))
    solver=cp_model.CpSolver()
    solver.parameters.max_time_in_seconds=max_time
    solver.parameters.num_search_workers=workers
    solver.parameters.random_seed=1
    status=solver.Solve(model)
    res={'m':m,'status':solver.StatusName(status),'time':solver.WallTime(),'conflicts':solver.NumConflicts(),'branches':solver.NumBranches()}
    if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        A={s:sorted([list(a) for a in valid[s] if solver.Value(x[s,a])]) for s in B}
        T=sorted([list(t) for t in FN if solver.Value(y[t])])
        res['A']=A; res['T']=T
        res['optimal']=status==cp_model.OPTIMAL
    return res

if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'k5'
    out=[]
    if mode=='k5':
        for r in range(1,7):
            B=[s for s in range(1,7) if s!=r]
            m={s:1 for s in B}
            r0=solve(m,max_time=float(sys.argv[2]) if len(sys.argv)>2 else 60)
            print(json.dumps(r0)[:500]); sys.stdout.flush()
            out.append(r0)
    elif mode=='k4':
        import itertools
        for B in itertools.combinations(range(1,7),4):
            B=list(B)
            for big in B:
                m={s:(2 if s==big else 1) for s in B}
                r0=solve(m,max_time=float(sys.argv[2]) if len(sys.argv)>2 else 20)
                print(B,big,json.dumps({k:v for k,v in r0.items() if k not in ('A','T')})); sys.stdout.flush()
                out.append(r0)
    open(f'scratch/a35-moments-round30/ilp_{mode}_results.json','w').write(json.dumps(out,indent=1))
