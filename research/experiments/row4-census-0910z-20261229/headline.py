#!/usr/bin/env python3
"""headline.py - final extension: C&k>=5 -> AS and k>=5&t>=0 -> AS,
ALL compositions s<=30, y<=90. Plus k>=5 t<0 tau2>=0 (UB region) census note."""
import sys
sys.setrecursionlimit(1000000)
memo = {}
def B(X): return sum(X)+len(X)-1
def row4(X, y):
    key=(X,y)
    if key in memo: return memo[key]
    R=y+B(X)-4
    if R==0 or len(X)==0:
        memo[key]=0; return 0
    opts=set(); byval={}
    for x in X: byval[x]=byval.get(x,0)+1
    for x in byval:
        rest=list(X); rest.remove(x)
        if x>=2: opts.add(row4(tuple(sorted(rest+[x-1],reverse=True)),y))
        else: opts.add(row4(tuple(sorted(rest,reverse=True)),y+1))
    if y>=1: opts.add(1^row4(X,y-1))
    g=0
    while g in opts: g+=1
    memo[key]=g; return g
def partitions(s):
    out=[]
    def rec(rem,mx,cur):
        if rem==0: out.append(tuple(cur)); return
        for f in range(min(mx,rem),0,-1):
            cur.append(f); rec(rem-f,f,cur); cur.pop()
    rec(s,s,[]); return out
c1n=c1f=c2n=c2f=0
from collections import Counter
ub=Counter()
for s in range(1,31):
    for X in partitions(s):
        k=len(X); t=2*max(X)-B(X); tau2=s-k-2*max(X)+4; sig=s%2
        if k>=5 and t<0 and tau2<0:
            c1n+=1
            w=[row4(X,y) for y in range(91)]
            if any(v!=sig for v in w):
                c1f+=1
                if c1f<=3: print("C1 FAIL X=%s t=%d tau2=%d"%(X,t,tau2))
        if k>=5 and t>=0:
            c2n+=1
            w=[row4(X,y) for y in range(91)]
            if any(v!=sig for v in w):
                c2f+=1
                if c2f<=3: print("C2 FAIL X=%s t=%d"%(X,t))
        if k>=5 and t<0 and tau2>=0:
            # UB-region census: form types
            w=[row4(X,y) for y in range(91)]
            if all(v==sig for v in w): ub["AS"]+=1
            else:
                # find tau
                found=None
                for tau in range(91):
                    if all(w[y]==((1-sig) if y<tau else (2 if y==tau else sig)) for y in range(91)):
                        found=tau; break
                ub["P(%s)"%found if found is not None else "SPEC"]+=1
print("C&k>=5 -> AS: %d comps s<=30 y<=90, fails=%d"%(c1n,c1f))
print("k>=5&t>=0 -> AS: %d comps s<=30 y<=90, fails=%d"%(c2n,c2f))
print("UB-region (k>=5, t<0, tau2>=0) forms s<=30:", dict(ub))
