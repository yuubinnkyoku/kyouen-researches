from itertools import combinations
from collections import Counter
from functools import lru_cache
import json

def check(n, edges):
    m=len(edges)
    stars=[sum(1<<j for j,e in enumerate(edges) if v in e)
           for v in range(n)]
    deg=[s.bit_count() for s in stars]
    assert min(deg)>=1
    L=0
    for v in range(n):
        if deg[v]==1: L|=stars[v]
    A={v for v in range(n) if deg[v]>=2 and not stars[v]&L}
    adj=[set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v); adj[v].add(u)
    triangles={tuple(sorted((u,v,w))) for u,v in edges
               for w in adj[u]&adj[v] if deg[u]==deg[v]==deg[w]==2}
    tv={v for tri in triangles for v in tri}
    classify=all(not(u in A and v in A) or (u in tv and v in tv)
                 for u,v in edges)
    allmask=(1<<m)-1
    K=[s for s in range(1<<m) if all((s&t)!=t for t in stars)]
    F=set(K)
    # Direct exchange via all pairs: precompute legal one-element additions.
    ext={s:sum(1<<j for j in range(m)
                 if not(s>>j&1) and (s|1<<j) in F) for s in K}
    layers={}
    for s in K: layers.setdefault(s.bit_count(),[]).append(s)
    exchange=True
    for a in K:
        aa=a.bit_count()
        for k,bb in layers.items():
            if k>aa and any(not(ext[a]&b) for b in bb):
                exchange=False; break
        if not exchange: break
    assert classify==exchange,(n,edges,classify,exchange)
    if classify:
        r=m-L.bit_count()-len(A)+len(triangles)
        assert max(s.bit_count() for s in K)==r
        @lru_cache(None)
        def g(s):
            vals={g(s|1<<j) for j in range(m) if ext[s]>>j&1}
            a=0
            while a in vals:a+=1
            return a
        for s in K: assert g(s)==(r-s.bit_count())%2
    return classify,len(K), {s.bit_count() for s in K if not ext[s]}

counts=Counter(); matroids=Counter(); statecount=0; pure_nonmatroids=0
for n in range(2,6):
    all_edges=list(combinations(range(n),2))
    for mask in range(1<<len(all_edges)):
        edges=[e for j,e in enumerate(all_edges) if mask>>j&1]
        if len({v for e in edges for v in e})!=n: continue
        c,k,term=check(n,edges)
        counts[n]+=1
        if c:
            matroids[n]+=1; statecount+=k
        elif len(term)==1: pure_nonmatroids+=1
c,k,term=check(4,[(0,1),(1,2),(2,3),(0,3)])
assert not c and term=={2}
print(json.dumps({'graphs_by_n':dict(counts),'total_graphs':sum(counts.values()),
                  'matroids_by_n':dict(matroids),'matroid_states_mex_checked':statecount,
                  'pure_nonmatroid_graphs':pure_nonmatroids,
                  'C4_terminal_sizes':sorted(term),'status':'PASS'},indent=2))
