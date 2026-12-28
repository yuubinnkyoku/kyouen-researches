from itertools import combinations
from math import prod,comb,isqrt
from collections import Counter
from functools import lru_cache
import json


def det(a):
    if not a:return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in a[1:]])
               for i,x in enumerate(a[0]))


def divisors(n):
    small=[i for i in range(1,isqrt(n)+1) if n%i==0]
    return sorted(set(small+[n//i for i in small]))


def geometry(n):
    ds=divisors(n)
    h=0
    for q in combinations(ds,4):
        expected=prod(q)==n*n
        assert (det([[x*x+(n//x)**2,x,n//x,1] for x in q])==0)==expected
        h+=expected
    positive=[x for x in ds if x*x>n]
    witness=positive+([n//positive[0]] if positive else [])+([isqrt(n)] if isqrt(n)**2==n else [])
    assert len(witness)==min(len(ds),len(ds)//2+1+(isqrt(n)**2==n))
    assert all(prod(q)!=n*n for q in combinations(witness,4))
    return len(ds),h


def cube(k):
    m=1<<k
    full=m-1
    # A triple completes exactly when no unanimous coordinate; the fourth
    # point is the opposite of their bitwise majority.
    edges=set()
    for a,b,c in combinations(range(m),3):
        if ((a&b&c)|(~(a|b|c)&full)):continue
        d=full^((a&b)|(a&c)|(b&c))
        if d not in (a,b,c):edges.add(tuple(sorted((a,b,c,d))))
    assert len(edges)==(6**k-3*2**k)//24
    deg=Counter(x for e in edges for x in e)
    codeg=Counter(p for e in edges for p in combinations(e,2))
    assert all(deg[x]==4*len(edges)//m for x in range(m))
    for a,b in combinations(range(m),2):
        h=(a^b).bit_count()
        assert codeg[a,b]==(1<<(h-1))-(h==k)
    # independent four-way coordinate check for all k<=5
    if k<=5:
        brute={q for q in combinations(range(m),4)
               if all(sum((x>>i)&1 for x in q)==2 for i in range(k))}
        assert edges==brute
    masks=[sum(1<<x for x in e) for e in sorted(edges)]
    inc=[[] for _ in range(m)]
    for e in edges:
        mask=sum(1<<x for x in e)
        for x in e:inc[x].append(mask^(1<<x))
    def legal(s,x):return not any(s&b==b for b in inc[x])
    # Fix the unique doubled antipodal pair (0,full), count possible
    # maximum sets. All doubled pairs equally numerous by cube flips.
    pairs=[(x,full^x) for x in range(1,m//2)]
    amax=0
    def choose(s,i):
        nonlocal amax
        if i==len(pairs):
            amax+=1;return
        for x in pairs[i]:
            if legal(s,x):choose(s|(1<<x),i+1)
    if k<=6:choose(1|(1<<full),0)
    out=dict(k=k,vertices=m,forbidden=len(edges),degree=4*len(edges)//m,
             checked_pair_codegrees=comb(m,2),capacity=m//2+1,
             maximum_sets=amax*(m//2) if k<=6 else None)
    if k<=4:
        terminals=Counter()
        @lru_cache(None)
        def g(s):
            sizes={g(s|(1<<x)) for x in range(m) if not (s>>x&1) and legal(s,x)}
            if not sizes:
                terminals[s.bit_count()]+=1
            i=0
            while i in sizes:i+=1
            return i
        root=g(0)
        assert max(terminals)==out['capacity'] and terminals[max(terminals)]==out['maximum_sets']
        out.update(safe_positions=g.cache_info().currsize,root_grundy=root,
                   terminal_histogram=dict(sorted(terminals.items())))
    return out


if __name__=='__main__':
    geo={n:geometry(n) for n in range(1,151)}
    print(json.dumps(dict(geometry_n=[1,150],geometric_quadruples=sum(comb(t[0],4) for t in geo.values()),
                   geometry_forbidden=sum(t[1] for t in geo.values()),cubes=[cube(k) for k in range(1,7)]),indent=2))
