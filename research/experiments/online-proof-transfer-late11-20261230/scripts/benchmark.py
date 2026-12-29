from itertools import combinations
from functools import lru_cache
from math import gcd
from time import perf_counter_ns
from statistics import median
import json,sys
def bits(m):
    while m:
        a=m&-m;yield a;m^=a
PREFIXES=[
[0,12,16,20,34,41,60,87,93,94,95,101,105,113],
[0,12,19,20,38,45,60,76,77,89,93,110],
[0,12,20,31,55,60,74,82,93,95,106,109,111,112],
[19,34,40,46,48,60,72,74,80,91,95,97,102],
[2,6,21,40,43,48,60,72,79,80,94,95,101],
[16,19,29,40,48,55,60,72,74,75,80,107,113],
[7,13,33,37,49,55,60,65,71,110],
[1,7,18,22,49,55,60,65,71,72,92,107,118],
[8,14,43,49,55,60,65,71,75,86,99,110]]
if '--extended' in sys.argv:
    PREFIXES=[
[0,2,12,20,21,46,55,60,73,76,80,93,109],
[0,1,12,19,20,27,33,56,60,91,93],
[0,12,14,20,54,56,60,82,88,93,101,105],
[7,11,21,26,40,48,60,72,80,95,113],
[2,29,40,46,48,54,60,72,80,89,97,102],
[5,11,18,23,40,43,48,60,64,72,80,82],
[21,31,49,55,60,65,71,72,74,110,113,114],
[4,8,15,49,55,60,65,71,74,78,111,113],
[1,2,21,28,47,49,55,60,65,71,73]]
geom_start=perf_counter_ns()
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
data=[]
for ids in PREFIXES:
    s=sum(1<<i for i in ids);assert all(s&e!=e for e in E)
    blocked=s
    for e in E:
        q=e&~s
        if q and not q&(q-1):blocked|=q
    V=list(bits(((1<<121)-1)&~blocked));n=len(V);assert 2<=n<=(16 if '--extended' in sys.argv else 10)
    index={a:i for i,a in enumerate(V)}
    es=tuple(sorted({sum(1<<index[a] for a in bits(e&~s)) for e in E if e&~(s|sum(V))==0}))
    assert all(e.bit_count()>=2 for e in es)
    data.append((n,es))
geom_ns=perf_counter_ns()-geom_start
COUNTERS=['classified','fresh','transferred','solve_calls','solve_expansions','solve_hits','build_calls','build_expansions','build_hits','proofs','proof_nodes','edge_transforms','transfer_masks','transfer_nodes','legal_checks']
TIMES=['solve_ns','build_ns','align_ns','check_ns','total_ns']
def run(n,es,online,stop):
    f=(1<<n)-1;roots=list(bits(f));memo={};legal_memo={};classified={};stats={k:0 for k in COUNTERS+TIMES};phase='solve'
    def safe(s):
        if s not in legal_memo:
            stats['legal_checks']+=1;legal_memo[s]=all(s&e!=e for e in es)
        return legal_memo[s]
    def solve(s):
        stats[phase+'_calls']+=1
        if s in memo:
            stats[phase+'_hits']+=1;return memo[s]
        stats[phase+'_expansions']+=1
        ans=any(not solve(s|v) for v in bits(f^s) if safe(s|v))
        memo[s]=ans;return ans
    def proof(src):
        dag={}
        def build(T):
            if T in dag:return
            w=solve(T|src);ch=[T|v for v in bits(f&~(T|src)) if safe(T|src|v)]
            if w:ch=[next(t for t in ch if not solve(t|src))]
            dag[T]=(w,tuple(ch))
            for t in ch:build(t)
        build(0);return dag
    def transfer(src,dag,pending):
        t0=perf_counter_ns();ALL=(1<<len(pending))-1;B={}
        for j,tgt in enumerate(pending):
            for r in {tgt,*(e&~tgt for e in es)}:
                x=r^(src|tgt) if bool(r&src)!=bool(r&tgt) else r
                B[x]=B.get(x,0)|(1<<j);stats['edge_transforms']+=1
        stats['align_ns']+=perf_counter_ns()-t0;t0=perf_counter_ns()
        @lru_cache(None)
        def L(T):
            illegal=0
            for k in range(1,min(4,T.bit_count())+1):
                for q in combinations(bits(T),k):illegal|=B.get(sum(q),0)
            return ALL&~illegal
        @lru_cache(None)
        def app(T):
            w,ch=dag[T]
            if w:return L(ch[0])&app(ch[0])
            m=ALL
            for v in bits(f^T):
                c=T|v;m&=(ALL&~L(c))|(app(c) if c in ch else 0)
                if not m:break
            return m
        mask=app(0);stats['transfer_masks']+=L.cache_info().currsize;stats['transfer_nodes']+=app.cache_info().currsize
        stats['check_ns']+=perf_counter_ns()-t0
        return [t for j,t in enumerate(pending) if mask>>j&1]
    t0=perf_counter_ns()
    for src in roots:
        if src in classified:
            if stop and not classified[src]:break
            continue
        phase='solve';start=perf_counter_ns();w=solve(src);stats['solve_ns']+=perf_counter_ns()-start
        classified[src]=w;stats['fresh']+=1
        if stop and not w:break
        pending=[t for t in roots if t not in classified]
        if online and pending:
            phase='build';start=perf_counter_ns();dag=proof(src);stats['build_ns']+=perf_counter_ns()-start
            stats['proofs']+=1;stats['proof_nodes']+=len(dag)
            for t in transfer(src,dag,pending):classified[t]=w;stats['transferred']+=1
    stats['total_ns']=perf_counter_ns()-t0
    stats['classified']=len(classified)
    parent=any(not w for w in classified.values())
    assert parent or len(classified)==n
    return stats,classified,parent
def verify(n,es):
    f=(1<<n)-1
    @lru_cache(None)
    def g(s):
        vals={g(s|a) for a in bits(f^s) if all((s|a)&e!=e for e in es)}
        z=0
        while z in vals:z+=1
        return z
    return {v:bool(g(v)) for v in bits(f)},bool(g(0))
modes=[('baseline_all',False,False),('online_all',True,False),('baseline_stop',False,True),('online_stop',True,True)]
first={}
for name,online,stop in modes:first[name]=[run(n,es,online,stop) for n,es in data]
oracles=[verify(n,es) for n,es in data]
for name,rows in first.items():
    for (st,classified,parent),(truth,expected) in zip(rows,oracles):
        assert parent==expected and all(truth[v]==w for v,w in classified.items())
def ag(rows,indices):return {k:sum(rows[i][0][k] for i in indices) for k in COUNTERS}
P=[i for i,(_,w) in enumerate(oracles) if not w];N=[i for i,(_,w) in enumerate(oracles) if w]
summary={name:dict(all=ag(rows,range(len(data))),P_parent=ag(rows,P),N_parent=ag(rows,N),
                   per_prefix=[{k:r[0][k] for k in ('classified','fresh','transferred','solve_expansions','build_expansions','proofs','proof_nodes','transfer_masks')} for r in rows]) for name,rows in first.items()}
times={name:{k:[] for k in TIMES} for name,_,_ in modes}
for rep in range(31):
    for name,online,stop in (modes if rep%2==0 else list(reversed(modes))):
        rows=[run(n,es,online,stop) for n,es in data]
        for k in TIMES:times[name][k].append(sum(r[0][k] for r in rows))
timing={name:{k:[round(min(v)/1000,1),round(median(v)/1000,1),round(max(v)/1000,1)] for k,v in ts.items()} for name,ts in times.items()}
print(json.dumps(dict(prefix_legal=[n for n,es in data],parent_P=P,parent_N=N,geometry_preprocess_ms=round(geom_ns/1e6,2),metrics=summary,timing_us_min_med_max=timing,repetitions=31,status='PASS'),indent=2))
