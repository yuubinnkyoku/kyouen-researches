"""Exact integer rank test and rational circle determinant audit."""
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
from math import gcd
from functools import reduce
import json

def normalize(v):
    g=reduce(gcd,v,0)
    if not g:return tuple(v)
    return tuple(x//g for x in v)

def reduce_row(v,base):
    v=tuple(v)
    for p,b in base:
        if v[p]:v=normalize([b[p]*x-v[p]*y for x,y in zip(v,b)])
    return v

def add(v,base):
    v=reduce_row(v,base)
    if not any(v):return base
    p=next(i for i,x in enumerate(v) if x)
    return tuple(sorted((*base,(p,v))))

def vectors(n):
    Q=tuple(combinations(range(n),4))
    rows=[tuple(int(i in q) for i in range(n)) for q in Q]
    diffs=[tuple(int(i==a)-int(i==b) for i in range(n)) for a,b in combinations(range(n),2)]
    return Q,rows,diffs

def status(rows,diffs,base,mask):
    if any(not any(reduce_row(d,base)) for d in diffs):return "collision"
    if any(not any(reduce_row(r,base)) for i,r in enumerate(rows) if not (mask>>i)&1):
        return "forced-extra-edge"
    return "realizable"

def census(n):
    Q,rows,diffs=vectors(n)
    stats=Counter()
    examples={}
    def visit(i,mask,base):
        if i==len(rows):
            s=status(rows,diffs,base,mask)
            stats[s]+=1
            if s not in examples:examples[s]=[Q[j] for j in range(len(Q)) if mask>>j&1]
            return
        visit(i+1,mask,base)
        visit(i+1,mask|1<<i,add(rows[i],base))
    visit(0,0,())
    return dict(n=n,counts=dict(stats),example=examples)

def vecs(n,edges):
    Q,rows,diffs=vectors(n); mask=sum(1<<Q.index(e) for e in edges); base=()
    for e in edges:base=add(rows[Q.index(e)],base)
    return Q,rows,diffs,mask,base

def witness(n,edges):
    Q,rows,diffs,mask,base=vecs(n,edges)
    assert status(rows,diffs,base,mask)=="realizable"
    ps={p for p,b in base}; free=[i for i in range(n) if i not in ps]
    from itertools import count
    from math import lcm
    for T in count(1):
        x=[F(0)]*n
        for j,i in enumerate(free):x[i]=F(T**j)
        for p,b in reversed(base):
            x[p]=-sum(b[i]*x[i] for i in range(p+1,n))/b[p]
        if len(set(x))<n:continue
        if any(not sum(x[i] for i in q) for q in Q if q not in edges):continue
        x=[int(v*lcm(*(v.denominator for v in x))) for v in x]
        # Audit no extra geometry with rational coordinates (2^x,2^-x).
        pts=[(F(2)**v,F(2)**-v) for v in x]
        for q in Q:
            a=[[F(1),p,p2,p*p+p2*p2] for p,p2 in (pts[i] for i in q)]
            rank=0
            for j in range(4):
                k=next((k for k in range(rank,4) if a[k][j]),None)
                if k is None:continue
                a[rank],a[k]=a[k],a[rank]
                for k in range(rank+1,4):
                    c=a[k][j]/a[rank][j]
                    a[k]=[u-c*v for u,v in zip(a[k],a[rank])]
                rank+=1
            assert (rank<4)==(q in edges)
        return dict(n=n,edges=edges,exponents=x,determinants=len(Q))

def obstruction(n,edges):
    Q,rows,diffs,mask,base=vecs(n,edges)
    assert status(rows,diffs,base,mask)=="forced-extra-edge"
    extra=[q for j,q in enumerate(Q) if not (mask>>j)&1 and not any(reduce_row(rows[j],base))]
    return dict(n=n,edges=edges,forced_extra_edges=extra)

if __name__=="__main__":
    print(json.dumps(dict(census=[census(n) for n in (4,5,6)],
      obstruction=obstruction(8,[(0,1,2,3),(2,3,4,5),(4,5,6,7)]),
      examples=[witness(6,[(0,1,2,3),(0,1,4,5),(2,3,4,5)]),
                witness(8,[(0,1,2,3),(0,1,4,5),(0,2,6,7)]),
                witness(6,[])]),indent=2))
