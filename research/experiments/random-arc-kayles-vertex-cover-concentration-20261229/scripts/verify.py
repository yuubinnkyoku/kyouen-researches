from itertools import combinations,permutations
from functools import lru_cache
from fractions import Fraction as Q
from collections import defaultdict
import random,json

def greedy(order):
    covered=set(); chosen=set()
    for e in order:
        if not covered.intersection(e):
            chosen.add(e);covered.update(e)
    return chosen

def verify_delete(order,v):
    a=greedy(order); b=greedy(e for e in order if v not in e)
    d=a^b
    assert len(a)-len(b) in (0,1)
    if d:
        p={v}
        while True:
            q=p|{u for e in d if p.intersection(e) for u in e}
            if q==p:break
            p=q
        assert all(set(e)<=p for e in d)
        assert sum(v in e for e in d)==1
        assert all(sum(u in e for e in d)<=2 for u in p)
    return len(a)

def cover(n,es):
    for k in range(n+1):
        for c in combinations(range(n),k):
            if all(set(c).intersection(e) for e in es):return c

@lru_cache(None)
def dist(es):
    if not es:return {0:Q(1)}
    r=defaultdict(Q)
    for e in es:
        for k,p in dist(tuple(f for f in es if not set(e).intersection(f))).items():
            r[k+1]+=p/len(es)
    return dict(r)

def graphs(n):
    e=list(combinations(range(n),2))
    for mask in range(1<<len(e)):
        yield tuple(x for i,x in enumerate(e) if mask>>i&1)

def main():
    gcount=ocount=dcount=bcount=0; maxratio=Q(0)
    rng=random.Random(20261229)
    for n in range(1,6):
        for es in graphs(n):
            c=cover(n,es);law=dist(es);mean=sum(k*p for k,p in law.items())
            var=sum((k-mean)**2*p for k,p in law.items())
            assert var<=Q(len(c),4)
            if c:maxratio=max(maxratio,4*var/len(c))
            gcount+=1
            orders=permutations(es) if n<=4 else [tuple(rng.sample(es,len(es))) for _ in range(12)]
            # Same nonincident order groups; exhaustive for n<=4.
            ranges={}
            for order in orders:
                a=greedy(order);ocount+=1
                for v in range(n):
                    k=verify_delete(order,v);dcount+=1
                    key=(v,tuple(e for e in order if v not in e))
                    lo,hi=ranges.get(key,(k,k))
                    lo=min(lo,k);hi=max(hi,k);assert hi-lo<=1
                    ranges[key]=(lo,hi)
                # independently resample owner-block priorities: other order unchanged
                owner={e:next(v for v in c if v in e) for e in es}
                for v in c:
                    remaining=[e for e in order if owner[e]!=v]
                    moved=[e for e in order if owner[e]==v];rng.shuffle(moved)
                    for e in moved:remaining.insert(rng.randrange(len(remaining)+1),e)
                    assert abs(len(a)-len(greedy(remaining)))<=1
                    bcount+=1
    print(json.dumps(dict(graph_count=gcount,order_count=ocount,
                          vertex_deletion_checks=dcount,owner_block_checks=bcount,
                          distribution_states=dist.cache_info().currsize,
                          max_variance_to_cover_bound_ratio=str(maxratio),seed=20261229,status="PASS"),indent=2))
if __name__=='__main__':main()
