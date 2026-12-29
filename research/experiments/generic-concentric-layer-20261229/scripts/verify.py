#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import combinations
from math import lcm
import random, json

def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def diff(a,b): return a[0]-b[0],a[1]-b[1]
def unit(t):
    if t is None: return (F(-1),F(0))
    t=F(t); return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def det4(a,b,c,d):
    x,y=a
    B=[]
    for u,v in (b,c,d):
        B.append((u-x,v-y,u*u+v*v-x*x-y*y))
    return (B[0][0]*(B[1][1]*B[2][2]-B[1][2]*B[2][1])
            -B[0][1]*(B[1][0]*B[2][2]-B[1][2]*B[2][0])
            +B[0][2]*(B[1][0]*B[2][1]-B[1][1]*B[2][0]))
def classify(Q,p):
    groups={}
    for j in Q:
        i,u=p[j]; groups.setdefault(i,[]).append(u)
    if len(groups)==1: return True
    dirs=[p[j][1] for j in Q]
    if len(Q)==4 and len(groups)==2:
        A,B=groups.values()
        return len(A)==len(B)==2 and cross(diff(*A),diff(*B))==0
    return all(cross(dirs[0],u)==0 for u in dirs[1:])
def board(groups,rng):
    p=[(i,unit(t)) for i,ts in enumerate(groups) for t in ts]
    N=len(p); Q4=list(combinations(range(N),4))
    exp=[classify(Q,p) for Q in Q4]
    scale=lcm(*(v.denominator for _,u in p for v in u))
    for attempt in range(1,101):
        r=rng.sample(range(1,1000000),len(groups))
        pts=[tuple(int(scale*r[i]*v) for v in u) for i,u in p]
        act=[det4(*(pts[j] for j in Q))==0 for Q in Q4]
        if act==exp: break
    else: raise AssertionError("generic radii not found")
    banned={sum(1<<j for j in Q) for Q,x in zip(Q4,act) if x}
    five=0
    for Q in combinations(range(N),5):
        got=all(sum(1<<j for j in T) in banned for T in combinations(Q,4))
        assert got==classify(Q,p)
        five+=1
    return p,banned,len(Q4),five,attempt
def full(p,E):
    N=len(p); values={}; terminal=set()
    for S in range((1<<N)-1,-1,-1):
        if any(S&e==e for e in E): continue
        children={values[S|(1<<j)] for j in range(N) if not S>>j&1 and S|(1<<j) in values}
        g=0
        while g in children: g+=1
        if not children: terminal.add(S.bit_count())
        values[S]=g
    # Distinct mex evaluation from theorem: test only if threshold entirely satisfied.
    k=max(i for i,_ in p)+1
    counts=[sum(i==j for i,_ in p) for j in range(k)]
    if min(counts)>=(3 if k==1 else 8*k-5):
        assert terminal=={3*k}
        assert all(g==(3*k-S.bit_count())%2 for S,g in values.items())
    return len(values),values[0],sorted(terminal)
def sample_large(p,E,rng):
    k=max(i for i,_ in p)+1
    N=len(p); checked=0
    for _ in range(1000):
        S=0
        for j in rng.sample(range(N),N):
            if rng.randrange(3) and not any((S|(1<<j))&e==e for e in E):
                S|=1<<j
        for i in range(k):
            if sum((S>>j)&1 for j,(t,_) in enumerate(p) if t==i)<3:
                assert any(not(S>>j&1) and not any((S|(1<<j))&e==e for e in E) for j,(t,_) in enumerate(p) if t==i)
                checked+=1
    return checked
def main():
    rng=random.Random(9024)
    pool=[None,0,1,-1,2,-2,F(1,2),F(-1,2),3,F(-1,3),-3,F(1,3)]
    cases=[[[0,1,-1,None]],[[0,1,None],[0,-1,None],[0,1,None]],
           [[0,1],[0,None],[0,-1],[0,2]],[[0,None],[0],[None]],
           [[0,1,-1],[None,2,-2],[0,1,-1]]]
    for _ in range(28):
        cases.append([rng.sample(pool,rng.randint(1,4)) for _ in range(rng.randint(1,4))])
    n4=n5=ns=attempts=0; small=[]
    for groups in cases:
        p,E,a,b,c=board(groups,rng); n4+=a;n5+=b;attempts+=c
        s,g,t=full(p,E);ns+=s
        small.append(dict(sizes=list(map(len,groups)),states=s,grundy=g,terminal_sizes=t))
    # Threshold 11 for two layers: 22 points would make exhaustive mex expensive.
    groups=[pool[:11],pool[1:12]]
    p,E,a,b,c=board(groups,rng); n4+=a;n5+=b;attempts+=c
    checks=sample_large(p,E,rng)
    print(json.dumps(dict(status="PASS",seed=9024,boards=len(cases)+1,quadruples=n4,quintuples=n5,
        small_safe_states=ns,radius_attempts=attempts,large_sample_incomplete_layer_checks=checks,small=small),indent=2))
if __name__=="__main__": main()
