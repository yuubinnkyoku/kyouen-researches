"""Independent exact transition and SG tests; fixed-rank setup-inclusive timing."""
from pathlib import Path
from collections import Counter
from time import perf_counter
import sys,json,random
from core import Core,mini,project,bits,union,read,raw
from incremental import Incremental,step
from time_core import indexedraw
from itertools import combinations
def ideals(n):
    a=[0,1]
    for i in range(n):a=[x|(y<<(1<<i)) for x in a for y in a if not y&~x]
    return a
def test(n,E):
    F=raw(n,E);c=Incremental(n,E)
    for s,g in F.items():
        e,f=project(((1<<n)-1)^s,[q&~s for q in E]);A=union(e)
        for v in bits(A):
            assert step(A,e,v)==project(A^v,[q&~v for q in e])
            totals['transitions']+=1
        assert c.at(s)==g
    totals['states']+=len(F);totals['games']+=1
totals=Counter()
for n in range(6):
    V=(1<<n)-1
    for family in ideals(n):
        if not family&1:continue
        F={s for s in range(V+1) if family>>s&1};E=[t for t in range(1,V+1) if t not in F and all(t^(1<<i) in F for i in range(n) if t>>i&1)]
        test(n,E)
base=Path(sys.argv[1]);tms={};counts={}
for name in ['fixed27','holdout36','fresh36']:
    rows=list(read(base/(name+'.txt')))
    before=dict(totals)
    for n,E in rows:test(n,E)
    counts[name]={k:totals[k]-before[k] for k in totals}
    ref=[indexedraw(n,E) for n,E in rows]
    methods={'raw':indexedraw,'generic':lambda n,E:Core(n,E,False).at(0),'incremental':lambda n,E:Incremental(n,E).at(0)}
    tms[name]={k:[] for k in methods}
    for i in range(5):
        for k in list(methods)[i%3:]+list(methods)[:i%3]:
            t=perf_counter();assert [methods[k](n,e) for n,e in rows]==ref
            tms[name][k].append(perf_counter()-t)
print(json.dumps({'all':dict(totals),'frozen':counts},indent=2))
print(json.dumps(tms,indent=2),file=sys.stderr)
