from itertools import combinations,permutations
from functools import lru_cache
import random,json
def mex(s):
    k=0
    while k in s:k+=1
    return k
def dual(n,fs):
    allj=(1<<len(fs))-1
    sig=[sum(1<<i for i,f in enumerate(fs) if f>>v&1) for v in range(n)]
    @lru_cache(None)
    def inter(j):return sum(1 for s in sig if s&j==j)
    def children(j):return sorted({j&s for s in sig if j&s and j&s!=j})
    @lru_cache(None)
    def g(j):return mex({g(t)^((inter(t)-inter(j)-1)&1) for t in children(j)})
    @lru_cache(None)
    def cls(j):
        seen=0
        for t in children(j):
            c=cls(t)
            if c<2:seen|=1<<(c^((inter(t)-inter(j)-1)&1))
            if seen==3:return 2
        return 1 if seen&1 else 0
    def value(s,mode=False):
        j=allj
        for v,t in enumerate(sig):
            if s>>v&1:j&=t
        assert j
        c=cls(j) if mode else g(j)
        if mode and c==2:return 2
        return c^((inter(j)-s.bit_count())&1)
    return value,g,cls,sig
def audit(n,legal,fs=None):
    @lru_cache(None)
    def g(s):return mex({g(s|1<<v) for v in range(n) if not s>>v&1 and legal(s|1<<v)})
    @lru_cache(None)
    def pn(s):return any(not pn(s|1<<v) for v in range(n) if not s>>v&1 and legal(s|1<<v))
    assert legal(0)
    root=g(0);assert pn(0)==bool(root)
    ss=[s for s in range(1<<n) if legal(s)]
    if fs is None:fs=[s for s in ss if all(s>>v&1 or not legal(s|1<<v) for v in range(n))]
    val,d,c,sig=dual(n,fs)
    assert val(0)==root and val(0,True)==min(root,2)
    root_class_states=c.cache_info().currsize
    for s in ss:assert val(s)==g(s) and val(s,True)==min(g(s),2)
    return dict(points=n,facets=len(fs),max_incidence=max(map(int.bit_count,sig),default=0),
                raw_sg_states=g.cache_info().currsize,raw_pn_states=pn.cache_info().currsize,
                dual_core_states=d.cache_info().currsize,dual_truncated_root_states=root_class_states,root_grundy=root)
def antichains(n):
    def rec(i,chosen):
        if i==1<<n:
            if chosen:yield tuple(chosen)
            return
        yield from rec(i+1,chosen)
        if all(i&f not in (i,f) for f in chosen):yield from rec(i+1,chosen+[i])
    yield from rec(0,[])
total=states=0
for n in range(5):
    for fs in antichains(n):
        z=audit(n,lambda s:any(s&f==s for f in fs),fs);states+=z['raw_sg_states'];total+=1
rng=random.Random(20261230); random_cases=random_sg=random_dual=random_pn=random_cls=0
for n in range(5,10):
    for _ in range(30):
        es=[sum(1<<v for v in x) for k in (2,3,4) for x in combinations(range(n),k) if rng.random()<0.12]
        z=audit(n,lambda s:all(s&e!=e for e in es))
        random_cases+=1;random_sg+=z['raw_sg_states'];random_dual+=z['dual_core_states']
        random_pn+=z['raw_pn_states'];random_cls+=z['dual_truncated_root_states']
terms=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))) for p in permutations(range(4))]
def det(pts):
    a=[[x*x+y*y,x,y,1] for x,y in pts]
    return sum(sign*a[0][p[0]]*a[1][p[1]]*a[2][p[2]]*a[3][p[3]] for p,sign in terms)
def geom(size,seed_points=()):
    pts=list((x,y) for x in range(size) for y in range(size))
    occupied=sum(1<<pts.index(p) for p in seed_points)
    es=[sum(1<<i for i in ids) for ids in combinations(range(len(pts)),4) if det([pts[i] for i in ids])==0]
    assert all(occupied&e!=e for e in es)
    avail=[i for i in range(len(pts)) if not occupied>>i&1 and all((occupied|1<<i)&e!=e for e in es)]
    support=occupied|sum(1<<i for i in avail)
    re=[sum(1<<j for j,i in enumerate(avail) if e>>i&1) for e in es if e&support==e]
    return dict(board=size,occupied=list(seed_points),**audit(len(avail),lambda s:all(s&e!=e for e in re)))
def chain(t):
    n=2*t
    fs=[((1<<k)-1)|(((1<<t)-1)^((1<<k)-1))<<t for k in range(t+1)]
    adj=[sum(1<<(t+j) for j in range(i+1)) for i in range(t)]+[sum(1<<i for i in range(j,t)) for j in range(t)]
    @lru_cache(None)
    def g(s):return mex({g(s|1<<v) for v in range(n) if not s>>v&1 and not s&adj[v]})
    @lru_cache(None)
    def pn(s):return any(not pn(s|1<<v) for v in range(n) if not s>>v&1 and not s&adj[v])
    a=g(0);val,d,c,sig=dual(n,fs)
    assert a==val(0) and val(0,True)==min(a,2) and pn(0)==bool(a)
    assert g.cache_info().currsize==(t+2)*(1<<(t-1))
    assert d.cache_info().currsize==(t+1)*(t+2)//2
    return dict(t=t,points=n,facets=len(fs),raw_sg=g.cache_info().currsize,
                raw_pn=pn.cache_info().currsize,dual_sg=d.cache_info().currsize,
                dual_truncated=c.cache_info().currsize,root=a)
geo=[geom(3),geom(4),geom(5,((0,0),(0,1),(1,0),(2,2),(4,3)))]
print(json.dumps(dict(antichains=total,antichain_safe_states=states,random_hypergraphs=random_cases,
 random_sg_states=random_sg,random_dual_states=random_dual,random_pn_states=random_pn,
 random_truncated_states=random_cls,geometry=geo,chain=[chain(t) for t in (4,8,12)],status="PASS"),indent=2))
