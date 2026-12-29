from itertools import combinations,product
from functools import lru_cache
from math import gcd
from collections import Counter,defaultdict
import random,json
def bits(m):
    while m:
        x=m&-m;yield x;m^=x
def mex(s):
    k=0
    while k in s:k+=1
    return k
def minimal(es):
    keep=set()
    for e in sorted(set(es),key=lambda v:(v.bit_count(),v)):
        if not any(f&e==f for f in keep):keep.add(e)
    return keep
def ismodule(M,es):
    for e in es:
        a=e&M
        if a and a!=e:
            if a&(a-1):return False
            if any(((e^a)|y) not in es for y in bits(M)):return False
    return True
def adjac(n,es):
    ad=[0]*n
    for e in es:
        if e.bit_count()==2:
            a,b=bits(e);ad[a.bit_length()-1]|=b;ad[b.bit_length()-1]|=a
    return ad
def close(M,n,es,ad,cnt):
    full=(1<<n)-1
    while M!=full:
        union=0;inter=full
        for a in bits(M):
            x=ad[a.bit_length()-1];union|=x;inter&=x
        spl=(union^inter)&~M
        if spl:M|=spl;cnt[0]+=1;continue
        old=M
        for e in es:
            cnt[1]+=1
            a=e&M
            if a and a!=e and (a&(a-1) or any(((e^a)|y) not in es for y in bits(M))):
                M|=e;break
        if M==old:break
    return M
def sg(n,es):
    @lru_cache(None)
    def g(s):return mex({g(s|v) for v in bits(((1<<n)-1)^s) if not any((s|v)&e==e for e in es)})
    ans=g(0);opts={g(v) for v in bits((1<<n)-1) if not any(v&e==e for e in es)}
    return ans,opts,g.cache_info().currsize
rng=random.Random(20261230); closure_checks=0
for n in range(2,9):
    for _ in range(20):
        es=minimal(sum(1<<i for i in x) for k in (2,3,4) for x in combinations(range(n),k) if rng.random()<0.12)
        ad=adjac(n,es);mods=[m for m in range(1,1<<n) if ismodule(m,es)]
        for i,j in combinations(range(n),2):
            a=(1<<i)|(1<<j);expected=(1<<n)-1
            for m in mods:
                if m&a==a:expected&=m
            assert close(a,n,es,ad,[0,0])==expected
            closure_checks+=1
subcases=rawstates=weightedstates=localstates=0
for _ in range(180):
    k=rng.randint(2,4);sizes=[rng.randint(1,3) for i in range(k)];n=sum(sizes)
    blocks=[];p=0
    for size in sizes:
        blocks.append([1<<i for i in range(p,p+size)]);p+=size
    locals=[];internal=set()
    for vs in blocks:
        local=minimal(sum(1<<i for i in x) for r in (2,3) for x in combinations(range(len(vs)),r) if rng.random()<0.3)
        _,o,c=sg(len(vs),local);locals.append(o);localstates+=c
        internal|={sum(vs[i] for i in range(len(vs)) if e>>i&1) for e in local}
    q=minimal(sum(1<<i for i in x) for r in (2,3,4) for x in combinations(range(k),r) if rng.random()<0.3)
    es=internal|{sum(e) for h in q for e in product(*(blocks[i] for i in range(k) if h>>i&1))}
    assert all(ismodule(sum(vs),es) for vs in blocks)
    @lru_cache(None)
    def wg(a):return mex({wg(a|1<<i)^h for i in range(k) if not a>>i&1 and not any((a|1<<i)&e==e for e in q) for h in locals[i]})
    g,opts,count=sg(n,es)
    assert wg(0)==g
    assert {wg(1<<i)^h for i in range(k) for h in locals[i]}==opts
    subcases+=1;rawstates+=count;weightedstates+=wg.cache_info().currsize
pts=[(i%11,i//11) for i in range(121)]
squares=[x*x+y*y for x,y in pts];circles={}
for i,j,k in combinations(range(121),3):
    x,y=pts[i];u,v=pts[j];w,z=pts[k]
    A=x*(v-z)+u*(z-y)+w*(y-v)
    if A:
        B=-(squares[i]*(v-z)+squares[j]*(z-y)+squares[k]*(y-v))
        C=squares[i]*(u-w)+squares[j]*(w-x)+squares[k]*(x-u)
        D=-(A*squares[i]+B*x+C*y)
    else:B=v-y;C=x-u;D=-B*x-C*y
    d=gcd(gcd(A,B),gcd(C,D))
    if next(e for e in (A,B,C,D) if e)<0:d=-d
    key=(A//d,B//d,C//d,D//d)
    circles[key]=circles.get(key,0)|(1<<i)|(1<<j)|(1<<k)
E=set()
for m in circles.values():
    if m.bit_count()>=4:E.update(map(sum,combinations(bits(m),4)))
assert len(E)==95670
def residual(s):
    assert not any(e&s==e for e in E)
    ri={e&~s for e in E};blocked=sum(e for e in ri if e.bit_count()==1)
    avail=((1<<121)-1)&~(s|blocked)
    ri={e for e in ri if not e&blocked};keep=set()
    for e in sorted(ri,key=lambda e:(e.bit_count(),e)):
        a=(e-1)&e
        while a and a not in keep:a=(a-1)&e
        if not a:keep.add(e)
    v=list(bits(avail));ns=len(v);index={a:i for i,a in enumerate(v)}
    es={sum(1<<index[a] for a in bits(e)) for e in keep}
    return ns,es
def scan(label,s):
    n,es=residual(s);ad=adjac(n,es);cnt=[0,0];proper=set();whole=0
    for i,j in combinations(range(n),2):
        m=close((1<<i)|(1<<j),n,es,ad,cnt)
        if m==((1<<n)-1):whole+=1
        else:proper.add(m)
    return dict(label=label,depth=s.bit_count(),legal=n,rank_counts=dict(Counter(e.bit_count() for e in es)),whole_pair_closures=whole,
                proper_module_closure_sizes=dict(Counter(m.bit_count() for m in proper)),graph_splitter_rounds=cnt[0],hyperedge_visits=cnt[1])
positions=[('K0414-hard5',sum(1<<i for i in (0,12,20,60,93))),('K0423-loss5',sum(1<<i for i in (40,48,60,72,80))),('K0423-win5',sum(1<<i for i in (49,55,60,65,71))),('K0638-six',int('0000000000000020380a000000000000',16)),('K0638-seven',int('0000000000000020380a100000000000',16)),('K0672-six',int('00000000000000203808000000000040',16)),('K1095-eight',int('00000000000000801202000000901010',16))]
geo=[scan(label,s) for label,s in positions]
print(json.dumps(dict(closure_checks=closure_checks,substitution_cases=subcases,raw_states=rawstates,weighted_states=weightedstates,local_states=localstates,total_decomposed_states=weightedstates+localstates,forbidden_quads=len(E),geometry=geo,status='PASS'),indent=2,sort_keys=True))
