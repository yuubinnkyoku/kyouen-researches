from itertools import combinations
from math import gcd
from random import Random
from functools import lru_cache
from collections import Counter
import json,time

def geometry(n):
    """Normalized generalized-circle coefficients from each nondegenerate lifted triple."""
    P=[(i//n,i%n) for i in range(n*n)];groups={}
    for i,j,k in combinations(range(n*n),3):
        x,y=P[i];u,v=P[j];w,z=P[k];q=x*x+y*y
        a,b,c=u-x,v-y,u*u+v*v-q;d,e,f=w-x,z-y,w*w+z*z-q
        A=a*e-b*d;B=b*f-c*e;C=c*d-a*f;D=-A*q-B*x-C*y
        g=gcd(gcd(abs(A),abs(B)),gcd(abs(C),abs(D)))
        assert g
        if next(t for t in (A,B,C,D) if t)<0:g=-g
        key=(A//g,B//g,C//g,D//g)
        groups[key]=groups.get(key,0)|(1<<i)|(1<<j)|(1<<k)
    edges=set()
    for S in groups.values():
        if S.bit_count()>=4:
            ids=[i for i in range(n*n) if S>>i&1]
            edges.update(sum(1<<i for i in q) for q in combinations(ids,4))
    return sorted(edges)
def inc_list(N,E):
    inc=[[] for _ in range(N)]
    for e in E:
        z=e
        while z:
            b=z&-z;z-=b;inc[b.bit_length()-1].append(e)
    return inc
def late(N,E,seed,S0,cap=16):
    inc=inc_list(N,E);S=sum(1<<i for i in S0);allmask=(1<<N)-1
    blocked=0
    for e in E:
        assert e&S!=e
        if (e&S).bit_count()==3:blocked|=e&~S
    rng=Random(seed)
    while True:
        avail=allmask&~(S|blocked)
        if avail.bit_count()<=cap:break
        ids=[i for i in range(N) if avail>>i&1]
        v=rng.choice(ids);S|=1<<v
        for e in inc[v]:
            if (e&S).bit_count()==3:blocked|=e&~S
    ids=[i for i in range(N) if avail>>i&1]; rem=[]
    for e in E:
        r=e&~S
        if r&avail==r:
            rem.append(sum(1<<j for j,i in enumerate(ids) if r>>i&1))
    R=[]
    for e in sorted(set(rem),key=lambda x:(x.bit_count(),x)):
        if not any(f&e==f for f in R):R.append(e)
    assert all(e.bit_count()>=2 for e in R)
    return S,ids,R
def direct(N,E):
    inc=inc_list(N,E);mask=(1<<N)-1
    legal={}
    def children(S):
        z=mask&~S;out=[]
        while z:
            b=z&-z;z-=b
            if not any(e&(S|b)==e for e in inc[b.bit_length()-1]):out.append(S|b)
        return out
    fac=[]
    @lru_cache(None)
    def g(S):
        C=children(S);legal[S]=C
        if not C:fac.append(S);return 0
        seen={g(t) for t in C};v=0
        while v in seen:v+=1
        return v
    value=g(0)
    return value,g,fac,legal,children
def detect(N,E,p,children):
    # Bounded independent ordered safe-subset terminal enumeration baseline.
    # This is not a SAT backend and no detection speedup is assumed.
    allmask=(1<<N)-1;exc=[];visits=0
    def go(S,last):
        nonlocal visits
        visits+=1;C=children(S)
        if not C:
            if S.bit_count()%2!=p:exc.append(S)
            return
        for T in C:
            i=(T^S).bit_length()-1
            if i>last:go(T,i)
    go(0,-1)
    return exc,visits
def decision(children):
    @lru_cache(None)
    def win(S):return any(not win(t) for t in children(S))
    ans=win(0)
    return ans,win.cache_info().currsize
def exception(N,E,p,F,children,all_states=None):
    # p=1 first player wins at baseline terminals; p=0 second.
    # x(S) means anomalous player (1-p) can force absolute victory.
    exc=[f for f in F if f.bit_count()%2!=p]
    # In production these facets would be enumerated using projected SAT+UNSAT.
    # Here they were measured by exhaustive full control; cost is reported separately.
    @lru_cache(None)
    def live(S):return any(S&f==S for f in exc)
    visits=0;exits=0
    @lru_cache(None)
    def x(S):
        nonlocal visits,exits
        if not live(S):exits+=1;return False
        visits+=1;C=children(S)
        if not C:return True
        # turn=1 if first to move, 0 second. Anomalous player turn iff turn!=p.
        turn=1-S.bit_count()%2
        if turn!=p:return any(x(t) for t in C)
        return all(x(t) for t in C)
    start=time.perf_counter();result=p^int(x(0));root_visits=visits;root_exits=exits
    root_seconds=time.perf_counter()-start
    downset=sum(live(S) for S in all_states) if all_states is not None else None
    return result,dict(baseline=p,exception_facets=len(exc),exception_downset=downset,
                       root_decision_states=root_visits,exit_states=root_exits,root_seconds=root_seconds),x
def audit(N,E,name,meta=None):
    t=time.perf_counter();g,G,F,states,children=direct(N,E);dt=time.perf_counter()-t
    row=dict(name=name,N=N,residual_edges=len(E),grundy=g,safe_states=len(states),
             terminal_hist=dict(Counter(f.bit_count() for f in F)),direct_seconds=dt)
    t=time.perf_counter();win,vis=decision(children);row["direct_decision_seconds"]=time.perf_counter()-t
    row["direct_decision_states"]=vis;assert win==bool(g)
    arr=[]
    for p in (0,1):
        t=time.perf_counter();exc,dvis=detect(N,E,p,children);dsec=time.perf_counter()-t
        assert set(exc)=={f for f in F if f.bit_count()%2!=p}
        t=time.perf_counter();winner,detail,X=exception(N,E,p,F,children,states);sec=time.perf_counter()-t
        assert winner==int(g!=0),(name,p,g,winner)
        for S in states:
            actual_winner=(1-S.bit_count()%2) if G(S)!=0 else S.bit_count()%2
            assert p^int(X(S))==actual_winner,(name,p,S)
        detail.update(decision_and_downset_seconds=sec,detection_seconds=dsec,detection_states=dvis);arr.append(detail)
    row["baseline_options"]=arr
    if meta:row.update(meta)
    return row
def main():
    rng=Random(9056);synthetic=[]
    for N in range(2,10):
        for i in range(20):
            E=[]
            for q in range(2,min(N,4)+1):
                E.extend(sum(1<<j for j in Q) for Q in combinations(range(N),q) if rng.random()<.11)
            synthetic.append(audit(N,E,f"synthetic-{N}-{i}"))
    start=time.perf_counter();E=geometry(11);geo=time.perf_counter()-start
    assert len(E)==95670
    seeds=[[],[60],[60,27],[10,20,57,60],[0,12,20,60,93],[10,12,20,26,60,93]]
    actual=[]
    for i,S0 in enumerate(seeds):
        for j in range(2):
            t=time.perf_counter();S,ids,R=late(121,E,9056+2*i+j,S0);prep=time.perf_counter()-t
            actual.append(audit(len(ids),R,f"grid11-late-{i}-{j}",
                          dict(seed=9056+2*i+j,initial=S0,occupied=[v for v in range(121) if S>>v&1],
                               remaining_ids=ids,prepare_seconds=prep)))
    print(json.dumps(dict(status="PASS",grid_forbidden=len(E),grid_generation_seconds=geo,
        synthetic_boards=len(synthetic),synthetic_states=sum(x["safe_states"] for x in synthetic),
        actual=actual),indent=2))
if __name__=="__main__":main()
