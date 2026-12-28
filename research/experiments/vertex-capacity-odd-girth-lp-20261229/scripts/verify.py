from itertools import combinations, product
from fractions import Fraction as Q
from collections import Counter
import random,json
from scipy.optimize import linprog

def odd_girth(adj):
    n=len(adj)
    # small graph independent simple cycle enumeration
    best=n+1
    def visit(start,path):
        nonlocal best
        v=path[-1]
        if len(path)>=3 and len(path)%2 and start in adj[v]:best=min(best,len(path))
        if len(path)>=best:return
        for u in adj[v]:
            if u>start and u not in path:visit(start,path+[u])
    for u in range(n):visit(u,[u])
    return None if best==n+1 else best

def check(n,edges,cap,w):
    m=len(edges)
    if not m:return False,0,Q(0)
    mat=[[int(v in e) for e in edges] for v in range(n)]
    res=linprog([-a for a in w],A_ub=mat,b_ub=cap,bounds=(0,1),method='highs-ds')
    assert res.success
    rat=lambda a: Q(float(a)).limit_denominator(1000000)
    x=list(map(rat,res.x))
    y=[-rat(a) for a in res.ineqlin.marginals]
    z=[-rat(a) for a in res.upper.marginals]
    val=sum(a*b for a,b in zip(w,x))
    assert all(0<=a<=1 for a in x) and all(a>=0 for a in y+z)
    assert all(sum(a*b for a,b in zip(row,x))<=c for row,c in zip(mat,cap))
    assert all(y[u]+y[v]+z[j]>=w[j] for j,(u,v) in enumerate(edges))
    assert val==sum(c*a for c,a in zip(cap,y))+sum(z)
    assert all(a in (Q(0),Q(1,2),Q(1)) for a in x)
    frac={j for j,a in enumerate(x) if a==Q(1,2)}
    adj=[set() for _ in range(n)]
    for u,v in edges:adj[u].add(v);adj[v].add(u)
    g=odd_girth(adj)
    inc=[set(j for j,e in enumerate(edges) if v in e) for v in range(n)]
    stars=[sum(1<<j for j in ii) for ii in inc]
    def legal(mask):
        return all((mask&t).bit_count()<=c for t,c in zip(stars,cap))
    def weight(mask):
        return sum(w[j] for j in range(m) if mask>>j&1)
    optimum=max(weight(mask) for mask in range(1<<m) if legal(mask))
    chosen=sum(1<<j for j,a in enumerate(x) if a==1)
    count=0
    while frac:
        j=min(frac); comp={j}; vertices=set(edges[j]); todo=[j]
        while todo:
            a=todo.pop()
            for v in edges[a]:
                for b in inc[v]&frac:
                    if b not in comp:comp.add(b);vertices.update(edges[b]);todo.append(b)
        assert len(comp)==len(vertices) and len(comp)%2==1
        assert all(len(inc[v]&comp)==2 for v in vertices)
        best=max((weight(mask),mask) for mask in range(1<<m)
                 if mask.bit_count()==len(comp)//2
                 and all(not(mask>>b&1) or b in comp for b in range(m))
                 and all((mask&stars[v]).bit_count()<=1 for v in vertices))
        chosen|=best[1];frac-=comp;count+=1
    assert legal(chosen)
    assert optimum>=weight(chosen)
    if g is None: assert optimum==val and count==0
    else: assert weight(chosen)>=Q(g-1,g)*val
    if all(a==1 for a in w):assert val-optimum<=Q(count,2)
    return count>0,count,val-optimum

rng=random.Random(20261229); counts=Counter();fractional=Counter();cycles=0;maxgap=Q(0)
for n in range(1,5):
    all_edges=list(combinations(range(n),2))
    for mask in range(1<<len(all_edges)):
        edges=[e for j,e in enumerate(all_edges) if mask>>j&1]
        deg=[sum(v in e for e in edges) for v in range(n)]
        for cap in product(*(range(d+1) for d in deg)):
            for w in ([1]*len(edges),[rng.randrange(8) for e in edges]):
                f,k,gap=check(n,edges,cap,w)
                counts[n]+=1;fractional[n]+=f;cycles+=k;maxgap=max(maxgap,gap)
n=5; all_edges=list(combinations(range(n),2)); samples=set()
while len(samples)<256:
    samples.add((rng.randrange(1<<len(all_edges)),tuple(rng.randrange(4) for _ in range(n))))
for mask,cap in sorted(samples):
    edges=[e for j,e in enumerate(all_edges) if mask>>j&1]
    for w in ([1]*len(edges),[rng.randrange(8) for e in edges]):
        f,k,gap=check(n,edges,cap,w)
        counts[n]+=1;fractional[n]+=f;cycles+=k;maxgap=max(maxgap,gap)
sharp={}
for n in [3,5,7,9]:
    edges=[(j,(j+1)%n) for j in range(n)]
    f,k,gap=check(n,edges,[1]*n,[1]*n)
    assert f and k==1 and gap==Q(1,2)
    sharp[n]=str(Q(n-1,n))
print(json.dumps({'profiles_and_objectives_by_n':dict(counts),'total':sum(counts.values()),
                  'fractional_optima_by_n':dict(fractional),'fractional_cycles':cycles,
                  'largest_weighted_additive_gap':str(maxgap),'sharp_ratios':sharp,
                  'seed':20261229,'status':'PASS'},indent=2))
