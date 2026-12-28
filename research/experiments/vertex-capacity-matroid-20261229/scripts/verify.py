from itertools import combinations, product
from collections import Counter
from functools import lru_cache
import random,json

def check(n, edges, cap):
    m=len(edges)
    stars=[sum(1<<j for j,e in enumerate(edges) if v in e) for v in range(n)]
    L=0
    for v in range(n):
        if cap[v]==0:L|=stars[v]
    H=[e for j,e in enumerate(edges) if not L>>j&1]
    adj=[set() for _ in range(n)]
    for u,v in H: adj[u].add(v); adj[v].add(u)
    d=list(map(len,adj))
    A={v for v in range(n) if 0<cap[v]<d[v]}
    triangles={tuple(sorted((u,v,w))) for u,v in H
        for w in adj[u]&adj[v] if all(d[x]==2 and cap[x]==1 for x in (u,v,w))}
    goodv={v for tri in triangles for v in tri}
    predicted=all(not(u in A and v in A) or (u in goodv and v in goodv) for u,v in H)
    K=[s for s in range(1<<m) if all((s&star).bit_count()<=c for star,c in zip(stars,cap))]
    F=set(K)
    ext={s:sum(1<<j for j in range(m) if not s>>j&1 and s|1<<j in F) for s in K}
    layers={}
    for s in K:layers.setdefault(s.bit_count(),[]).append(s)
    exchange=True
    for a in K:
        if any(not(ext[a]&b) for k,bb in layers.items() if k>a.bit_count() for b in bb):
            exchange=False; break
    assert exchange==predicted,(n,edges,cap,exchange,predicted)
    if predicted:
        rank=m-L.bit_count()-sum(d[v]-cap[v] for v in A)+len(triangles)
        assert rank==max(s.bit_count() for s in K)
        @lru_cache(None)
        def sg(s):
            vals={sg(s|1<<j) for j in range(m) if ext[s]>>j&1}
            k=0
            while k in vals:k+=1
            return k
        for s in K:assert sg(s)==(rank-s.bit_count())%2
    return predicted,len(K)

counts=Counter();matroids=Counter();states=0
for n in range(1,5):
    all_edges=list(combinations(range(n),2))
    for mask in range(1<<len(all_edges)):
        edges=[e for j,e in enumerate(all_edges) if mask>>j&1]
        for cap in product(range(4),repeat=n):
            c,k=check(n,edges,cap)
            counts[n]+=1
            if c:matroids[n]+=1; states+=k
rng=random.Random(20261229)
n=5; all_edges=list(combinations(range(n),2))
sample=set()
while len(sample)<2048:
    sample.add((rng.randrange(1<<len(all_edges)),tuple(rng.randrange(4) for _ in range(n))))
for mask,cap in sorted(sample):
    edges=[e for j,e in enumerate(all_edges) if mask>>j&1]
    c,k=check(n,edges,cap)
    counts[n]+=1
    if c:matroids[n]+=1;states+=k
print(json.dumps({'profiles_by_n':dict(counts),'total_profiles':sum(counts.values()),
                  'matroids_by_n':dict(matroids),'matroid_states_mex_checked':states,
                  'n5_random_seed':20261229,'status':'PASS'},indent=2))
