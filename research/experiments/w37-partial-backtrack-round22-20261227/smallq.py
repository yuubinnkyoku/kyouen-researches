import itertools, sys, time
import numpy as np
from ortools.sat.python import cp_model

def geom(q):
    # points: normalized nonzero vectors in F_q^4 (first nonzero =1)
    pts=[]
    for v in itertools.product(range(q),repeat=4):
        if not any(v): continue
        for i,a in enumerate(v):
            if a:
                inv=pow(a,q-2,q)
                if a==1 or True:
                    pass
        # normalize first nonzero to1
        i=next(i for i,a in enumerate(v) if a)
        inv=pow(v[i],q-2,q)
        w=tuple((a*inv)%q for a in v)
        if w==v: pts.append(v)
    # symplectic form J: x0 y2 - x2 y0 + x1 y3 - x3 y1
    def bil(u,v):
        return (u[0]*v[2]-u[2]*v[0]+u[1]*v[3]-u[3]*v[1])%q
    ptset=set(pts)
    lines=set()
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            u,v=pts[i],pts[j]
            if bil(u,v)!=0: continue
            span=set()
            for a in range(q):
                for b in range(q):
                    if a==0 and b==0: continue
                    x=tuple((a*u[t]+b*v[t])%q for t in range(4))
                    idx=next(k for k,c in enumerate(x) if c)
                    inv=pow(x[idx],q-2,q)
                    x=tuple((c*inv)%q for c in x)
                    span.add(x)
            if len(span)==q+1: lines.add(tuple(sorted(pts.index(x) for x in span)))
    lines=sorted(lines)
    return pts,lines
for q in [2,3,5]:
    pts,lines=geom(q)
    print("q",q,"pts",len(pts),"lines",len(lines),"per line",len(lines[0]))
    # incidence M
    n=len(pts)
    rows=[]
    through=[[] for _ in range(n)]
    for li,L in enumerate(lines):
        for p in L: through[p].append(li)
    rank=0; basis={}
    for p in range(n):
        v=0
        for l in through[p]: v|=1<<l
        while v:
            b=v.bit_length()-1
            if b in basis: v^=basis[b]
            else: basis[b]=v; rank+=1; break
    print("rank mod2",rank,"nullity",n-rank)
    if q<=3:
        m=cp_model.CpModel()
        x=[m.NewBoolVar(f"x{l}") for l in range(n)]
        y=[m.NewIntVar(0,(q+1)//2,f"y{p}") for p in range(n)]
        for p in range(n): m.Add(sum(x[l] for l in through[p])==2*y[p])
        m.Add(x[0]==1); m.Minimize(sum(x))
        s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=60; s.parameters.num_search_workers=8
        st=s.Solve(m); print(" minweight",s.StatusName(st),s.ObjectiveValue() if st in (cp_model.FEASIBLE,cp_model.OPTIMAL) else None,solver_wall:=round(s.WallTime(),2), "conf",s.NumConflicts())
