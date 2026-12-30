"""Fresh bounded 7x7 geometric residuals; seed frozen before solver comparison."""
from itertools import combinations
from random import Random
from pathlib import Path
from collections import Counter
from time import perf_counter
import json,sys
from core import mini,raw,Core,project,bits,union
from incremental import Incremental,step
from time_core import indexedraw
P=[(i%7,i//7) for i in range(49)]
def determinant(a,b,c,d):
    x,y=P[a];q=x*x+y*y
    R=[(P[i][0]-x,P[i][1]-y,P[i][0]**2+P[i][1]**2-q) for i in (b,c,d)]
    (u,v,w),(r,s,t),(i,j,k)=R
    return u*(s*k-t*j)-v*(r*k-t*i)+w*(r*j-s*i)
def forbidden():
    return tuple(sum(1<<i for i in vs) for vs in combinations(range(49),4) if determinant(*vs)==0)
def make_residual(S,E):
    assert not any(e&S==e for e in E)
    V=(1<<49)-1;dead=0
    for e in E:
        q=e&~S
        if q.bit_count()==1:dead|=q
    live=tuple(bits(V&~(S|dead)));D=sum(live)
    es=[e&~S for e in E if not e&dead]
    assert all(e&~D==0 for e in es)
    r=mini(sum(1<<i for i,v in enumerate(live) if e&v) for e in es)
    return len(live),r,live
def frozen():
    E=forbidden();rng=Random(5320261231);rows=[];tries=0;seen=set()
    while len(rows)<36 and tries<2000:
        tries+=1;S=0;chosen=[]
        while True:
            dead=0
            for e in E:
                q=e&~S
                if q.bit_count()==1:dead|=q
            live=tuple(bits(((1<<49)-1)&~(S|dead)));n=len(live)
            if n<=16:break
            q=rng.choice(live);S|=q;chosen.append(q.bit_length()-1)
        if n<8 or S in seen:continue
        n,R,live=make_residual(S,E);seen.add(S);rows.append({'selected':sorted(chosen),'live':[v.bit_length()-1 for v in live],'n':n,'edges':R})
    assert len(rows)==36
    return E,rows,tries
def main():
    E,rows,tries=frozen()
    # Compare original quad legality to residual masks for every singleton/pair/triple/quad,
    # so original residual construction is validated at bounded rank without enumerating all original positions.
    comparisons=0
    for row in rows:
        S=sum(1<<v for v in row['selected']);live=row['live'];R=row['edges'];n=len(live)
        assert not any(e&S==e for e in E)
        assert {v for v in range(49) if not S>>v&1 and all((S|1<<v)&e!=e for e in E)}==set(live)
        # Precompute remaining original active clauses once; no solver used here.
        allowed=S|sum(1<<v for v in live)
        liveE=[e&~S for e in E if e&~allowed==0]
        for r in range(1,min(4,n)+1):
            for ids in combinations(range(n),r):
                a=sum(1<<j for j in ids);b=sum(1<<live[j] for j in ids)
                assert any(a&e==e for e in R)==any(b&e==e for e in liveE)
                comparisons+=1
    d=Counter()
    for row in rows:
        n,E0=row['n'],row['edges'];g=raw(n,E0);c=Incremental(n,E0);old=Core(n,E0,False);assert c.at(0)==old.at(0)==g[0]
        d['core_keys']+=c.G.cache_info().currsize
        for s,v in g.items():
            assert c.at(s)==old.at(s)==v
        d['legal_states']+=len(g)
    print(json.dumps({'seed':5320261231,'grid':7,'forbidden_quads':len(E),'tries':tries,'bounded_rank_legal_checks':comparisons,'audit':dict(d),'rows':rows},indent=2))
    methods={'raw':lambda r:indexedraw(r['n'],r['edges']),'generic':lambda r:Core(r['n'],r['edges'],False).at(0),'incremental':lambda r:Incremental(r['n'],r['edges']).at(0)}
    ref=[methods['raw'](r) for r in rows];times={k:[] for k in methods}
    for i in range(5):
        for name in list(methods)[i%3:]+list(methods)[:i%3]:
            t=perf_counter();assert [methods[name](r) for r in rows]==ref
            times[name].append(perf_counter()-t)
    print(json.dumps(times,indent=2),file=sys.stderr)
if __name__=='__main__':main()
