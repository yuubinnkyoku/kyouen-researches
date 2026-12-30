"""Independent complete-family audit and rank-submask minimizer comparison."""
from functools import cache
from collections import Counter
from itertools import combinations
from time import perf_counter
from pathlib import Path
import sys,json,random
import core
from core import Core,mex
from time_core import indexedraw
original=core.mini
def submask_minimum(edges):
    E=set(edges)
    if 0 in E:raise ValueError('illegal empty edge')
    out=[]
    for e in E:
        t=(e-1)&e
        while t and t not in E:t=(t-1)&e
        if not t:out.append(e)
    return tuple(sorted(out))
def ideals(n):
    a=[0,1]
    for k in range(n):
        a=[u|(v<<(1<<k)) for u in a for v in a if not v&~u]
    return a
ct=Counter()
for n in range(6):
    V=(1<<n)-1
    for family in ideals(n):
        if not family&1:continue
        F={t for t in range(V+1) if family>>t&1}
        E=tuple(sorted(t for t in range(1,V+1) if t not in F and all(t^(1<<i) in F for i in range(n) if t>>i&1)))
        T=[t for t in F if all(t|(1<<i) not in F for i in range(n) if not t>>i&1)]
        g={}
        for s in sorted(F,reverse=True):g[s]=mex(g[t] for i in range(n) if not s>>i&1 and (t:=s|(1<<i)) in F)
        assert submask_minimum(E)==original(E)
        core.mini=submask_minimum
        c=Core(n,E,False);assert c.at(0)==g[0]
        closure={}
        for s in F:
            C=V
            for t in T:
                if s&t==s:C&=t
            a,e=core.project(V^s,[q&~s for q in E])
            assert s|e==C and c.at(s)==g[s]
            if C in closure:assert closure[C]==a
            closure[C]=a
        ct['families']+=1;ct['states']+=len(F);ct['closures']+=len(closure);ct['distinct_cores']+=len(set(closure.values()))
# compare original and submask on arbitrarily redundant zero-free constraints
rng=random.Random(1253)
for n in range(1,13):
    for _ in range(200):
        es=[e for e in range(1,1<<n) if e.bit_count()<=4 and rng.random()<.1]
        assert submask_minimum(es)==original(es)
        ct['redundant_cases']+=1
print(json.dumps(dict(ct),indent=2))
def implicit(n,E,fast):
    core.mini=submask_minimum if fast else original
    return Core(n,E,False).at(0)
base=Path(sys.argv[1]);times={}
for name in ['fixed27','holdout36','fresh36']:
    rows=list(core.read(base/(name+'.txt')));ref=[indexedraw(n,E) for n,E in rows]
    result={}
    methods={'raw':indexedraw,'subset_loop':lambda n,E:implicit(n,E,False),'submask_hash':lambda n,E:implicit(n,E,True)}
    for i in range(3):
        for key in list(methods)[i:]+list(methods)[:i]:
            t=perf_counter();assert [methods[key](n,E) for n,E in rows]==ref
            result.setdefault(key,[]).append(perf_counter()-t)
    times[name]=result
print(json.dumps(times,indent=2),file=sys.stderr)
