from itertools import combinations
from functools import lru_cache
from math import gcd
from time import perf_counter_ns
from statistics import median
import random,json
def bits(m):
    while m:a=m&-m;yield a;m^=a
P1=[[0,12,16,20,34,41,60,87,93,94,95,101,105,113],[0,12,19,20,38,45,60,76,77,89,93,110],[0,12,20,31,55,60,74,82,93,95,106,109,111,112],[19,34,40,46,48,60,72,74,80,91,95,97,102],[2,6,21,40,43,48,60,72,79,80,94,95,101],[16,19,29,40,48,55,60,72,74,75,80,107,113],[7,13,33,37,49,55,60,65,71,110],[1,7,18,22,49,55,60,65,71,72,92,107,118],[8,14,43,49,55,60,65,71,75,86,99,110]]
P2=[[0,2,12,20,21,46,55,60,73,76,80,93,109],[0,1,12,19,20,27,33,56,60,91,93],[0,12,14,20,54,56,60,82,88,93,101,105],[7,11,21,26,40,48,60,72,80,95,113],[2,29,40,46,48,54,60,72,80,89,97,102],[5,11,18,23,40,43,48,60,64,72,80,82],[21,31,49,55,60,65,71,72,74,110,113,114],[4,8,15,49,55,60,65,71,74,78,111,113],[1,2,21,28,47,49,55,60,65,71,73]]
pts=[(i%11,i//11) for i in range(121)];sq=[x*x+y*y for x,y in pts];C={}
for i,j,k in combinations(range(121),3):
    x,y=pts[i];u,v=pts[j];w,z=pts[k];A=x*(v-z)+u*(z-y)+w*(y-v)
    if A:
        B=-(sq[i]*(v-z)+sq[j]*(z-y)+sq[k]*(y-v));D=sq[i]*(u-w)+sq[j]*(w-x)+sq[k]*(x-u);F=-(A*sq[i]+B*x+D*y)
    else:B=v-y;D=x-u;F=-B*x-D*y
    g=gcd(gcd(A,B),gcd(D,F))
    if next(t for t in (A,B,D,F) if t)<0:g=-g
    h=(A//g,B//g,D//g,F//g);C[h]=C.get(h,0)|(1<<i)|(1<<j)|(1<<k)
E={sum(q) for m in C.values() if m.bit_count()>=4 for q in combinations(bits(m),4)}
assert len(E)==95670
def residual(ids):
    s=sum(1<<i for i in ids);assert all(s&e!=e for e in E)
    blocked=s
    for e in E:
        q=e&~s
        if q and not q&(q-1):blocked|=q
    V=list(bits(((1<<121)-1)&~blocked));n=len(V);idx={a:i for i,a in enumerate(V)};av=sum(V)
    es={sum(1<<idx[a] for a in bits(e&~s)) for e in E if e&~(s|av)==0}
    keep=set()
    for e in sorted(es,key=lambda e:(e.bit_count(),e)):
        q=(e-1)&e
        while q and q not in keep:q=(q-1)&e
        if not q:keep.add(e)
    return n,tuple(sorted(keep))
suites=[[residual(x) for x in p] for p in (P1,P2)]
def prep(n,es):
    size=1<<n;ALL=(1<<size)-1;one=[]
    for i in range(n):
        stride=1<<i;p=((1<<stride)-1)<<stride;span=2*stride
        while span<size:p|=p<<span;span*=2
        one.append(p)
    bad=0
    for e in es:
        m=ALL
        for v in bits(e):m&=one[v.bit_length()-1]
        bad|=m
    return ALL&~bad,[ALL^m for m in one]
def retro(n,es,mode):
    t=perf_counter_ns();A,z=prep(n,es);prep_ns=perf_counter_ns()-t;t=perf_counter_ns()
    def pred(x):
        ans=0
        for i,m in enumerate(z):ans|=(x>>(1<<i))&m
        return ans
    target=1 if mode=='stop' else (sum(1<<v for v in bits((1<<n)-1)) if mode=='all' else A)
    P=N=0;rounds=0
    while target&~(P|N):
        N=A&pred(P);P=A&~pred(A&~N);rounds+=1
        assert not P&N
    assert not (target&~(P|N))
    return P,N,rounds,prep_ns,perf_counter_ns()-t
t=perf_counter_ns();TABLE=bytearray(65536);entries=0
for a in range(256):
    f=a
    while True:
        p=0
        for s in range(7,-1,-1):
            if a>>s&1 and not f>>s&1 and not any(p>>(s|v)&1 for v in bits(7^s)):p|=1<<s
        TABLE[(a<<8)|f]=p;entries+=1
        if f==0:break
        f=(f-1)&a
table_ns=perf_counter_ns()-t;assert entries==3**8
def block(n,es):
    assert n>=3;t=perf_counter_ns();A,_=prep(n,es);a=A.to_bytes(1<<(n-3),'little');prep_ns=perf_counter_ns()-t;t=perf_counter_ns()
    p=bytearray(len(a));h=(1<<(n-3))-1;nonzero=0
    for u in range(h,-1,-1):
        x=a[u]
        if not x:continue
        nonzero+=1;forced=0
        for v in bits(h^u):forced|=p[u|v]
        p[u]=TABLE[(x<<8)|(forced&x)]
    P=int.from_bytes(p,'little');return P,A^P,nonzero,prep_ns,perf_counter_ns()-t
def direct(n,es,mode):
    t=perf_counter_ns();f=(1<<n)-1
    @lru_cache(None)
    def legal(s):return all(s&e!=e for e in es)
    @lru_cache(None)
    def win(s):return any(not win(s|v) for v in bits(f^s) if legal(s|v))
    if mode=='stop':vals={0:win(0)}
    else:vals={v:win(v) for v in bits(f)}
    return vals,win.cache_info().currsize,perf_counter_ns()-t
def oracle(n,es):
    f=(1<<n)-1
    @lru_cache(None)
    def legal(s):return all(s&e!=e for e in es)
    @lru_cache(None)
    def g(s):
        vals={g(s|v) for v in bits(f^s) if legal(s|v)};i=0
        while i in vals:i+=1
        return i
    P=0;N=0
    for s in range(1<<n):
        if legal(s):
            if g(s):N|=1<<s
            else:P|=1<<s
    return P,N
rng=random.Random(20261231);random_checks=0
for n in range(3,9):
 for _ in range(20):
    es=tuple(sum(1<<v for v in x) for k in (2,3,4) for x in combinations(range(n),k) if rng.random()<0.15)
    p,q=oracle(n,es);assert retro(n,es,'full')[:2]==(p,q) and block(n,es)[:2]==(p,q);random_checks+=1
out=[]
for data in suites:
    records=[]
    for n,es in data:
        P,N=oracle(n,es);rb=retro(n,es,'full');bb=block(n,es)
        assert rb[:2]==bb[:2]==(P,N)
        for mode in ('stop','all'):
            rr=retro(n,es,mode)
            for s,w in direct(n,es,mode)[0].items():assert bool(rr[1]>>s&1)==w and bool(rr[0]>>s&1)==(not w)
        records.append(dict(n=n,edges=len(es),safe=(P|N).bit_count(),full_rounds=rb[2],nonzero_blocks=bb[2],root_N=bool(N&1),direct_all=direct(n,es,'all')[1],direct_stop=direct(n,es,'stop')[1]))
    methods=['direct_all','direct_stop','retro_all','retro_stop','retro_full','block']
    times={m:[] for m in methods};prep_times={m:[] for m in methods}
    for rep in range(31):
        for m in (methods if rep%2==0 else list(reversed(methods))):
            elapsed=pre=0
            for n,es in data:
                if m.startswith('direct'):elapsed+=direct(n,es,m.split('_')[1])[2]
                else:
                    z=block(n,es) if m=='block' else retro(n,es,m.split('_')[1])
                    pre+=z[3];elapsed+=z[3]+z[4]
            times[m].append(elapsed/1000);prep_times[m].append(pre/1000)
    out.append(dict(records=records,timing_us={m:[round(min(v),1),round(median(v),1),round(max(v),1)] for m,v in times.items()},prep_median_us={m:round(median(v),1) for m,v in prep_times.items()}))
print(json.dumps(dict(random_checks=random_checks,table_entries=entries,table_build_ms=round(table_ns/1e6,2),suites=out,status='PASS'),indent=2))
