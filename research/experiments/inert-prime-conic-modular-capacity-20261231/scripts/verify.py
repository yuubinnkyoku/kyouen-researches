#!/usr/bin/env python3
"""Independent exact integer determinant, group product, and restricted-set audit. Python stdlib."""
from itertools import combinations
from math import comb
import json


def census(n,edges):
    """Branch include/exclude each labelled vertex; discard include only if it completes a prior edge."""
    before=[[] for _ in range(n)]
    for e in edges:
        u=max(e); before[u].append(sum(1<<x for x in e if x!=u))
    best=-1; maximizers=[]; visited=0
    def walk(i,mask,k):
        nonlocal best,maximizers,visited
        visited+=1
        if k+n-i<best:return
        if i==n:
            if k>best:best=k;maximizers=[]
            if k==best:maximizers.append(mask)
            return
        if all(mask&u!=u for u in before[i]): walk(i+1,mask|(1<<i),k+1)
        walk(i+1,mask,k)
    walk(0,0,0)
    return best, maximizers


def cyclic_cases():
    out=[]
    for n in range(2,23,2):
        phase=[]
        for c in range(n):
            es=[q for q in combinations(range(n),4) if sum(q)%n==c]
            best,sol=census(n,es)
            if n>=18 and c%2==1:
                even=sum(1<<x for x in range(0,n,2)); odd=((1<<n)-1)^even
                assert set(sol)=={even,odd}
            if n in (18,20,22) and c%2==0:assert best<n//2
            phase.append([best,len(sol)])
        assert len({tuple(r) for r in phase[1::2]})==1
        out.append(dict(order=n,by_target=phase))
    return out


def det(q):
    (a,b),*vs=q
    # Translate to the origin without modular reduction; three-lift row determinant.
    (x,y,u),(r,s,v),(j,k,w)=[(x-a,y-b,(x-a)**2+(y-b)**2) for x,y in vs]
    return x*(s*w-v*k)-y*(r*w-v*j)+u*(r*k-s*j)


def torus(p):
    def mul(a,b):return ((a[0]*b[0]-a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    def add(a,b):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
    def bar(a):return (a[0],-a[1]%p)
    def norm(a):return (a[0]**2+a[1]**2)%p
    T=[(x,y) for x in range(p) for y in range(p) if norm((x,y))==1]
    H={mul(t,t) for t in T}
    ks=[k for k in range(p) if pow((1+k*k)%p,(p-1)//2,p)==p-1]
    assert len(ks)==(p+1)//2 and len(H)*2==len(T)==p+1
    # Use several choices of b, not just a single distinguished curve.
    rows=[]
    for k in (ks if p<=19 else [ks[0],ks[-1]]):
        b=(1,k); beta=mul(b,b); beta=tuple(x*pow(norm(b),-1,p)%p for x in beta)
        assert beta in T and beta not in H
        P=[add(t,mul(b,bar(t))) for t in T]
        assert len(set(P))==p+1
        geom=[];badreal=0;certs=0
        for I in combinations(range(p+1),4):
            i,j,r,s=I
            prod=mul(mul(T[i],T[j]),mul(T[r],T[s]))
            D=det([P[u] for u in I])
            assert (prod==beta)==(D%p==0)
            if D%p==0:geom.append(I)
            if all(T[u] in H for u in I) or all(T[u] not in H for u in I):
                assert D%p and D!=0;certs+=1
            if D==0:badreal+=1
        row=dict(b=list(b),norm=norm(b),total_quads=comb(p+1,4),mod_edges=len(geom),int_edges=badreal,certified_quads=certs)
        if p<=19:
            sz,maxs=census(p+1,geom); row.update(max_size=sz,max_set_count=len(maxs))
            if p>=19:assert set(maxs)=={sum((T[i] in H)<<i for i in range(p+1)),sum((T[i] not in H)<<i for i in range(p+1))}
        if p==19 and k==ks[0]:
            row['certificate_points']=[list(P[i]) for i in range(p+1) if T[i] in H]
        rows.append(row)
    return dict(p=p,torus_size=len(T),tested=rows)

def other_conics(p):
    # Two independent coordinates and determinant over ordinary integers. Use no circle-completion algorithm.
    def mul(a,b):return ((a[0]*b[0]-a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    def norm(a):return (a[0]**2+a[1]**2)%p
    def conj(a):return (a[0],-a[1]%p)
    def add(a,b):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
    T=[(x,y) for x in range(p) for y in range(p) if norm((x,y))==1]
    ans={}
    for typ in ('split-square','split-nonsquare','nonsplit-square','parabola','ordinary-circle'):
        if typ.startswith('split'):
            wanted=1 if typ=='split-square' else p-1
            w=next((x,y) for x in range(p) for y in range(1,p) if pow(norm((x,y)),(p-1)//2,p)==wanted)
            params=list(range(1,p));P=[((t+w[0]*pow(t,-1,p))%p,(w[1]*pow(t,-1,p))%p) for t in params]
            def bad(a,b,c,d):return a*b*c*d%p==norm(w)
        elif typ=='nonsplit-square':
            beta0=next((x,y) for x in range(p) for y in range(p) if norm((x,y)) not in (0,1) and pow(norm((x,y)),(p-1)//2,p)==1)
            params=T;P=[add(t,mul(beta0,conj(t))) for t in T]
            def bad(a,b,c,d):return mul(mul(mul(a,b),mul(c,d)),conj(beta0))==beta0
        elif typ=='parabola':
            params=list(range(p));P=[(t,t*t%p) for t in params]
            def bad(a,b,c,d):return (a+b+c+d)%p==0
        else:
            params=T;P=T[:]
            def bad(*args):return True
        assert len(set(P))==len(params)
        edges=[]
        for I in combinations(range(len(P)),4):
            geom=(det([P[j] for j in I])%p==0)
            assert geom==bad(*(params[j] for j in I))
            if geom:edges.append(I)
        ans[typ]=dict(quads=comb(len(P),4),edges=len(edges))
        if p in (7,11,19):
            sz,ss=census(len(P),edges);ans[typ].update(max_size=sz,count=len(ss))
    return ans


if __name__=='__main__':
    print(json.dumps(dict(cyclic=cyclic_cases(),torus=[torus(p) for p in (3,7,11,19,23,31,43,47)],other_conics={p:other_conics(p) for p in (7,11,19,23,31)}),indent=2))
