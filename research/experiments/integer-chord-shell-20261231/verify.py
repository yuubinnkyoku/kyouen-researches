"""Coordinate/isqrt oracle vs component multiset predicted from integer exponents."""
from collections import Counter,defaultdict
from itertools import combinations,product
from math import isqrt,prod
import json
def spec(n):
    m=n; p=2; odd=[]; exps=[]
    while m>1:
        if p*p>m:p=m
        e=0
        while m%p==0:e+=1;m//=p
        if e:
            if p%4==3 and e%2:return Counter()
            if p%4==1:exps.append(e)
            if e%2:odd.append(p)
        p+=1
    out=Counter()
    for bs in product(range(2),repeat=len(exps)):
        k=2*prod((e-b)//2+1 for e,b in zip(exps,bs))
        out[('B' if odd else 'K',k)]+=2
    if odd:
        for key in out: assert out[key]%2==0;out[key]//=2
    return out
def oracle(pts):
    adj={z:set() for z in pts}
    for p,q in combinations(pts,2):
        d=(p[0]-q[0])**2+(p[1]-q[1])**2
        if isqrt(d)**2==d: adj[p].add(q);adj[q].add(p)
    unseen=set(pts); result=Counter()
    while unseen:
        s=next(iter(unseen)); comp={s}; wave=[s]
        while wave:
            u=wave.pop()
            for v in adj[u]-comp: comp.add(v);wave.append(v)
        unseen-=comp; k=len(comp)
        if all(adj[u]==comp-{u} for u in comp):
            result['K',k]+=1
        else:
            A=comp-adj[s];B=adj[s]
            assert len(A)==len(B) and all(adj[a]==B for a in A) and all(adj[b]==A for b in B)
            result['B',len(A)]+=1
    return result,sum(map(len,adj.values()))//2
def main():
    lim=50000; cap=isqrt(lim); shells=defaultdict(list)
    for x in range(-cap,cap+1):
        h=isqrt(lim-x*x)
        for y in range(-h,h+1):
            n=x*x+y*y
            if n:shells[n].append((x,y))
    npts=nedge=npair=ncomp=0
    for n in range(1,lim+1):
        pts=shells.get(n,[]); act,edges=oracle(pts)
        assert act==spec(n),(n,act,spec(n))
        npts+=len(pts);nedge+=edges;npair+=len(pts)*(len(pts)-1)//2;ncomp+=sum(act.values())
    print(json.dumps(dict(limit=lim,nonempty=len(shells),points=npts,compared_pairs=npair,integral_chords=nedge,components=ncomp,examples={n:{f'{kind}{k}':count for (kind,k),count in sorted(spec(n).items())} for n in [1,2,5,25,50,65,125,325,4225]}),indent=2))
if __name__=='__main__':main()
