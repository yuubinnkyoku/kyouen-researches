from itertools import combinations, permutations, product
from fractions import Fraction as Q
from functools import lru_cache
from collections import defaultdict
import random,json

def greedy(order,b):
    r=list(b); k=0
    for u,v in order:
        if r[u]>0 and r[v]>0:r[u]-=1;r[v]-=1;k+=1
    return k

def coupling(order,b,c):
    x=list(b);y=list(c);a=d=0
    bound=sum(abs(u-v) for u,v in zip(x,y))
    for u,v in order:
        if x[u]>0 and x[v]>0:x[u]-=1;x[v]-=1;a+=1
        if y[u]>0 and y[v]>0:y[u]-=1;y[v]-=1;d+=1
        norm=sum(abs(p-q) for p,q in zip(x,y))
        assert norm<=bound
        bound=norm
    return a,d

def graphs(n):
    es=list(combinations(range(n),2))
    for mask in range(1<<len(es)):yield tuple(e for i,e in enumerate(es) if mask>>i&1)

@lru_cache(None)
def dist(es,b):
    legal=[(u,v) for u,v in es if b[u] and b[v]]
    if not legal:return {0:Q(1)}
    r=defaultdict(Q)
    for u,v in legal:
        c=list(b);c[u]-=1;c[v]-=1
        for k,p in dist(tuple(e for e in legal if e!=(u,v)),tuple(c)).items():
            r[k+1]+=p/len(legal)
    return dict(r)

def cover_weight(n,es,b):
    effective=[(u,v) for u,v in es if b[u] and b[v]]
    degrees=[sum(v in e for e in effective) for v in range(n)]
    w=[min(b[v],degrees[v])**2 for v in range(n)]
    return min(sum(w[v] for v in range(n) if m>>v&1) for m in range(1<<n)
               if all((m>>u&1) or (m>>v&1) for u,v in effective))

def main():
    rng=random.Random(20261229); capcases=ordercases=prefixcouplings=varcases=blockcases=0
    maxratio=Q(0)
    for n in range(1,5):
        for es in graphs(n):
            orders=list(permutations(es)) if n<=3 else [tuple(es),tuple(rng.sample(es,len(es)))]
            for b in product(range(4),repeat=n):
                capcases+=1
                law=dist(es,b);mu=sum(k*p for k,p in law.items())
                var=sum((k-mu)**2*p for k,p in law.items())
                w=cover_weight(n,es,b);assert var<=Q(w,4);varcases+=1
                if w:maxratio=max(maxratio,4*var/w)
                for order in orders:
                    ordercases+=1
                    for v in range(n):
                        for t in range(b[v]+1,4):
                            c=b[:v]+(t,)+b[v+1:]
                            a,d=coupling(order,b,c);assert 0<=d-a<=t-b[v]
                            prefixcouplings+=1
                        original=greedy(order,b)
                        new=[e for e in order if v not in e]
                        moved=[e for e in order if v in e];rng.shuffle(moved)
                        for e in moved:new.insert(rng.randrange(len(new)+1),e)
                        assert abs(original-greedy(new,b))<=min(b[v],len(moved))
                        blockcases+=1
                    c=tuple(rng.randrange(4) for _ in b)
                    a,d=coupling(order,b,c)
                    assert abs((sum(c)-sum(b))-2*(d-a))<=sum(abs(p-q) for p,q in zip(b,c))
                    prefixcouplings+=1
    print(json.dumps(dict(graph_capacity_cases=capcases,order_capacity_cases=ordercases,
        prefix_couplings=prefixcouplings,reordered_vertex_blocks=blockcases,variance_cases=varcases,
        exact_probability_cache_states=dist.cache_info().currsize,max_variance_bound_ratio=str(maxratio),seed=20261229,status="PASS"),indent=2))
if __name__=='__main__':main()
