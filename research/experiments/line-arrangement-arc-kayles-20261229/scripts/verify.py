"""Deterministic rational line arrangement, integer determinant, all-mask game audits."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import lcm, comb
from functools import cache
import json,random
PERM=[(p,(-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2))) for p in permutations(range(4))]
def det(q):
    a=[(1,x,y,x*x+y*y) for x,y in q]
    return sum(s*a[0][p[0]]*a[1][p[1]]*a[2][p[2]]*a[3][p[3]] for p,s in PERM)
def frac_det(q):
    d=lcm(*(v.denominator for pt in q for v in pt))
    return det([(int(x*d),int(y*d)) for x,y in q])
def point(L,i,j):
    m,b=L[i]; n,c=L[j]
    x=F(c-b,m-n)
    return x,m*x+b
def construct(k):
    rng=random.Random(1303+k); edges=list(combinations(range(k),2))
    bound=comb(k,2)+2*comb(k,3)+11*comb(len(edges),4)
    if not k:return [],[],[],1,0
    attempts=0
    while True:
        attempts+=1
        L=[(m,rng.randrange(bound+1)) for m in rng.sample(range(bound+1),k)] if k>1 else [(0,0)]
        P=[point(L,i,j) for i,j in edges]
        if len(P)!=len(set(P)):continue
        carriers=[set(e) for e in edges]
        if any(not set.intersection(*(carriers[i] for i in q)) and not frac_det([P[i] for i in q])
               for q in combinations(range(len(P)),4)):continue
        break
    for i,(m,b) in enumerate(L):
        for j in range(2):
            cap=2*comb(len(P),3)+len(P)+k-1
            for x in range(cap+1):
                p=(F(x),F(m*x+b))
                if p in P:continue
                if any(y==p[1] for z,(n,c) in enumerate(L) if z!=i for y in [n*x+c]):continue
                if any(not (i in set.intersection(*(carriers[t] for t in q))) and not frac_det([P[t] for t in q]+[p])
                       for q in combinations(range(len(P)),3)):continue
                P.append(p);carriers.append({i});break
            else:raise AssertionError("private-point bound failed")
    scale=lcm(*(v.denominator for p in P for v in p))
    return L,[(int(x*scale),int(y*scale)) for x,y in P],carriers,scale,attempts
def audit(k):
    L,P,C,scale,attempts=construct(k)
    edges=list(combinations(range(k),2)); m=len(edges); N=len(P)
    forb=[]
    for q in combinations(range(N),4):
        got=not det([P[i] for i in q])
        exp=bool(set.intersection(*(C[i] for i in q)))
        assert got==exp,(k,q)
        if got:forb.append(sum(1<<i for i in q))
    anchors=((1<<N)-1)^((1<<m)-1)
    assert not any(anchors&f==f for f in forb)
    # Geometric legality checked directly on preoccupied anchors and every edge subset.
    geo=[not any((s|anchors)&f==f for f in forb) for s in range(1<<m)]
    match=[]
    for s in range(1<<m):
        used=[v for i,e in enumerate(edges) if s>>i&1 for v in e]
        match.append(len(used)==len(set(used)))
    assert geo==match
    graph_masks=range(1<<m) if k<=5 else random.Random(101).sample(range(1<<m),24)
    comparisons=0; outcomes={}
    @cache
    def arc(available):
        opt=set()
        for i,(u,v) in enumerate(edges):
            if available>>i&1:
                remain=sum(1<<j for j,e in enumerate(edges) if available>>j&1 and not ({u,v}&set(e)))
                opt.add(arc(remain))
        x=0
        while x in opt:x+=1
        return x
    for mask in graph_masks:
        safe=[s for s in range(1<<m) if geo[s] and s&mask==s]
        g={}
        for s in reversed(safe):
            child={g[t] for i in range(m) if mask>>i&1 and not s>>i&1 for t in [s|1<<i] if geo[t]}
            x=0
            while x in child:x+=1
            g[s]=x
        for s,x in g.items():
            used={v for i,e in enumerate(edges) if s>>i&1 for v in e}
            avail=sum(1<<i for i,e in enumerate(edges) if mask>>i&1 and not (used&set(e)))
            assert arc(avail)==x
            comparisons+=1
        outcomes[g[0]]=outcomes.get(g[0],0)+1
    return dict(k=k,lines=L,scale=scale,points=P,attempts=attempts,graph_masks=len(graph_masks),
                determinants=comb(N,4),legal_subset_count=sum(geo),geo_arc_mex_comparisons=comparisons,
                root_nimber_distribution=outcomes)
if __name__=="__main__":
    print(json.dumps([audit(k) for k in range(2,7)],indent=2))
