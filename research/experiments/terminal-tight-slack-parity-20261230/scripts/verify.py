from fractions import Fraction as F
from itertools import combinations
from math import gcd,ceil,floor
from random import Random
from collections import Counter
from time import perf_counter
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from reference import late,direct,inc_list
from check_certificate import check_certificate

def bits(m):
    while m:
        b=m&-m;m-=b;yield b
def carriers(n):
    P=[(i//n,i%n) for i in range(n*n)];groups={}
    for i,j,k in combinations(range(n*n),3):
        x,y=P[i];u,v=P[j];w,z=P[k];q=x*x+y*y
        a,b,c=u-x,v-y,u*u+v*v-q;d,e,f=w-x,z-y,w*w+z*z-q
        A=a*e-b*d;B=b*f-c*e;C=c*d-a*f;D=-A*q-B*x-C*y
        g=gcd(gcd(abs(A),abs(B)),gcd(abs(C),abs(D)))
        if next(t for t in (A,B,C,D) if t)<0:g=-g
        key=(A//g,B//g,C//g,D//g)
        groups[key]=groups.get(key,0)|(1<<i)|(1<<j)|(1<<k)
    C=sorted(s for s in groups.values() if s.bit_count()>=4);E=set()
    for s in C:E.update(sum(q) for q in combinations(bits(s),4))
    return C,sorted(E)
def cliques(N,E):
    adj=[0]*N
    for e in E:
        if e.bit_count()==2:
            a,b=list(bits(e));adj[a.bit_length()-1]|=b;adj[b.bit_length()-1]|=a
    out=[]
    def go(S,P,X):
        if not(P|X):
            if S.bit_count()>2:out.append(S)
            return
        u=max(bits(P|X),key=lambda b:(P&adj[b.bit_length()-1]).bit_count())
        for v in bits(P&~adj[u.bit_length()-1]):
            A=adj[v.bit_length()-1];go(S|v,P&A,X&A);P&=~v;X|=v
    go(0,(1<<N)-1,0);return out
def mandatory(N,E,rng):
    inc=inc_list(N,E);out=[]
    for i,L in enumerate(inc):
        v=1<<i;req=[e&~v for e in L]
        if req:
            common=req[0]
            for q in req[1:]:common&=q
            for x in bits(common):out.append((-1,x|v,-1,"mandatory",i))
        for trial in range(8):
            remaining=set(req);W=0
            while remaining:
                counts=Counter(x for e in remaining for x in bits(e))
                if trial==0:x=min(counts,key=lambda b:(-counts[b],b))
                else:
                    m=max(counts.values());xs=sorted(b for b in counts if counts[b]==m)
                    x=rng.choice(xs)
                W|=x;remaining={e for e in remaining if not e&x}
            # Inclusion-minimize W independently of random greedy order.
            for x in list(bits(W)):
                if all(e&(W&~x) for e in req):W&=~x
            out.append((-1,W|v,-1,"mandatory",i))
    return out
def rows_for(N,E,rng,capacities=()):
    rows=[]
    for i in range(N):
        rows += [(1,1<<i,1,"box",None),(-1,1<<i,0,"box",None)]
    rows += [(1,e,e.bit_count()-1,"safety",None) for e in E]
    rows += [(1,e,1,"capacity",None) for e in cliques(N,E)]
    rows += [(1,m,c,"capacity",None) for m,c in capacities if m.bit_count()>c]
    M=mandatory(N,E,rng);rows += M
    # Pair-transversal clauses give a lower clique capacity: at most one omitted.
    pairs=sorted({m for s,m,b,k,v in M if m.bit_count()==2})
    rows += [(-1,m,1-m.bit_count(),"mandatory_clique",None) for m in cliques(N,pairs)]
    uniq={}
    for row in rows:uniq.setdefault(row[:3],row)
    return list(uniq.values())
def matrix(rows,N):
    A=np.asarray([[s*int(m>>i&1) for i in range(N)] for s,m,_,_,_ in rows],dtype=int)
    b=np.asarray([x[2] for x in rows],dtype=int);return A,b
def exact_dual(A,b,c,res):
    if not res.success:return None
    z=[(j,F(float(-v)).limit_denominator(1000000)) for j,v in enumerate(res.ineqlin.marginals) if abs(v)>1e-9]
    if any(v<0 for _,v in z):return None
    if any(sum(v*int(A[j,i]) for j,v in z)!=-int(t) for i,t in enumerate(c)):return None
    return z,-sum(v*int(b[j]) for j,v in z)
def solve(A,b,c):
    return linprog(c,A_ub=A,b_ub=b,bounds=[(None,None)]*A.shape[1],method="highs")
def parity(rows,T,N):
    basis={}
    for j in T:
        _,m,b,*_=rows[j];v=b%2;cert=1<<j
        while m:
            p=m.bit_length()-1
            if p not in basis:basis[p]=(m,v,cert);break
            z,w,u=basis[p];m^=z;v^=w;cert^=u
        if not m:assert not v
    m=(1<<N)-1;v=0;cert=0
    while m:
        p=m.bit_length()-1
        if p not in basis:return None
        z,w,u=basis[p];m^=z;v^=w;cert^=u
    return v,[j for j in T if cert>>j&1]
def row_cert(rows,N):
    if N==0:return dict(lower=0,upper=0,parity=0,tight=[],parity_combination=[],lp_calls=0)
    A,b=matrix(rows,N);ones=np.ones(N,dtype=int);calls=0
    lo=exact_dual(A,b,ones,solve(A,b,ones));calls+=1
    hi=exact_dual(A,b,-ones,solve(A,b,-ones));calls+=1
    lower=ceil(lo[1]) if lo else 0;upper=floor(-hi[1]) if hi else N
    T=list(range(len(rows)));dual=None
    for _ in range(len(rows)+1):
        if not T:break
        c=A[T].sum(axis=0);rhs=int(b[T].sum());res=solve(A,b,c);calls+=1
        if not res.success:break
        z=exact_dual(A,b,c,res)
        if z is not None and z[1]==rhs:dual=z[0];break
        slack=b[T]-A[T]@res.x
        T2=[j for j,d in zip(T,slack) if d<1e-7]
        if T2==T:break
        T=T2
    if dual is None:T=[]
    par=parity(rows,T,N)
    pack=lambda z:[[j,str(v)] for j,v in z] if z is not None else None
    return dict(lower=lower,upper=upper,parity=par[0] if par else None,
                tight=T,parity_combination=par[1] if par else [],lp_calls=calls,
                dual_lower=pack(lo[0]) if lo else None,dual_upper=pack(hi[0]) if hi else None,
                dual_tight=pack(dual))
def audit(N,E,name,rng,caps=(),meta=None):
    t=perf_counter();rows=rows_for(N,E,rng,caps);C=row_cert(rows,N);sec=perf_counter()-t
    t=perf_counter();check_certificate(N,E,rows,C);checksec=perf_counter()-t
    g,G,Ff,states,_=direct(N,E)
    sizes=sorted({f.bit_count() for f in Ff});actual_par=sizes[0]%2 if len({x%2 for x in sizes})==1 else None
    assert C["lower"]<=min(sizes)<=max(sizes)<=C["upper"]
    if C["lower"]==C["upper"]:assert bool(g)==bool(C["lower"]%2)
    if C["parity"] is not None:assert C["parity"]==actual_par and bool(g)==bool(C["parity"])
    out=dict(name=name,N=N,rank_hist=dict(Counter(e.bit_count() for e in E)),safe_states=len(states),
             terminal_sizes=sizes,actual_parity=actual_par,grundy=g,lower=C["lower"],upper=C["upper"],
             certified_parity=C["parity"],tight_rows=len(C["tight"]),certificate_rows=len(rows),
             lp_calls=C["lp_calls"],seconds=sec,check_seconds=checksec)
    if meta:out.update(meta)
    return out,dict(N=N,edges=E,rows=rows,certificate=C,terminal_sizes=sizes,name=name)
def main():
    rng=Random(9061);synthetic=[];witness=None;sunflower_witness=None
    # Stars K1,3/K1,5: terminal cardinalities differ, but all odd.
    for m in (3,5,7):
        E=[1|1<<i for i in range(1,m+1)];r,c=audit(m+1,E,f"odd-star-{m}",rng)
        assert r["certified_parity"]==1 and len(r["terminal_sizes"])==2
        synthetic.append(r);witness=c
    for rank in (3,4):
        for m in (3,5):
            core=(1<<(rank-1))-1;E=[core|1<<i for i in range(rank-1,rank-1+m)];r,c=audit(rank-1+m,E,f"sunflower-r{rank}-m{m}",rng)
            assert r["certified_parity"]==(rank-1)%2 and len(r["terminal_sizes"])==2
            synthetic.append(r);sunflower_witness=c
    for N in range(2,10):
        for i in range(8):
            E=sorted({sum(1<<j for j in Q) for q in range(2,min(N,4)+1) for Q in combinations(range(N),q)
                      if rng.random()<.16},key=lambda x:(x.bit_count(),x));R=[]
            for e in E:
                if not any(f&e==f for f in R):R.append(e)
            r,_=audit(N,R,f"synthetic-{N}-{i}",rng);synthetic.append(r)
    C,E=carriers(11);assert len(E)==95670
    starts=[[],[60],[60,27],[10,20,57,60],[0,12,20,60,93],[10,12,20,26,60,93]]
    actual=[];seen=set();geo_witness=None
    for cap,reps in ((16,2),(10,4),(8,4)):
        for i,S0 in enumerate(starts):
            for j in range(reps):
                seed=9056+2*i+j if cap==16 else 9061+100*cap+4*i+j
                S,ids,R=late(121,E,seed,S0,cap)
                if S in seen:continue
                seen.add(S);caps=[]
                for c in C:
                    u=sum(1<<j for j,i0 in enumerate(ids) if c>>i0&1);b=3-(c&S).bit_count()
                    if u.bit_count()>b:caps.append((u,b))
                meta=dict(cap=cap,seed=seed,occupied=[i for i in range(121) if S>>i&1],remaining_ids=ids)
                r,z=audit(len(ids),R,f"grid-{cap}-{i}-{j}",rng,caps,meta)
                actual.append(r)
                if r["certified_parity"] is not None and len(r["terminal_sizes"])>1:geo_witness=z|meta
    out=Path("output");out.mkdir(exist_ok=True)
    (out/"certificate-star.json").write_text(json.dumps(witness,indent=2))
    (out/"certificate-sunflower.json").write_text(json.dumps(sunflower_witness,indent=2))
    if geo_witness:(out/"certificate-grid.json").write_text(json.dumps(geo_witness,indent=2))
    print(json.dumps(dict(status="PASS",grid_forbidden=len(E),synthetic=synthetic,actual=actual,
                          varying_parity_certified_grid=geo_witness is not None),indent=2))
if __name__=="__main__":main()
