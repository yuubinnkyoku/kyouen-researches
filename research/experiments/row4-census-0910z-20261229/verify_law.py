#!/usr/bin/env python3
"""verify_law.py - law_row4 vs engine, all comps s<=30 (k<=4) and s<=26 (k>=5
scope), y<=60. Also random comps s in [31,40] for k<=4."""
import sys, random
sys.setrecursionlimit(1000000)
from law_row4 import law_row4, B
memo = {}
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
Y=60
fails=[]; n_in=0; n_out=0
for s in range(1,31):
    for X in partitions(s):
        k=len(X)
        if k>=5 and s>26: continue
        lw=law_row4(X,Y)
        if lw is None: n_out+=1; continue
        n_in+=1
        w=[row4(X,y) for y in range(Y+1)]
        if w!=lw:
            fails.append((X,2*max(X)-B(X),w[:10],lw[:10]))
print("law scope: %d comps checked, %d out of scope (k>=5 P-band)"%(n_in,n_out))
print("fails: %d"%len(fails))
for f in fails[:10]: print("  FAIL X=%s t=%d engine=%s law=%s"%f)
# random k<=4 comps s in [31,44]
random.seed(20261229)
rfails=0; rn=0
for trial in range(4000):
    s=random.randint(31,44)
    while True:
        X=[]
        rem=s
        while rem>0:
            mx=max(1,min(rem, 12 if not X else max(1,X[-1])))
            p=random.randint(1,mx)
            X.append(p); rem-=p
        X=tuple(sorted(X,reverse=True))
        if sum(X)==s and len(X)<=4: break
    lw=law_row4(X,Y)
    if lw is None: continue
    rn+=1
    w=[row4(X,y) for y in range(Y+1)]
    if w!=lw:
        rfails+=1
        if rfails<=5: print("  RAND FAIL X=%s t=%d engine=%s law=%s"%(X,2*max(X)-B(X),w[:10],lw[:10]))
print("random k<=4 s in [31,44]: %d checked, fails=%d"%(rn,rfails))
print("RESULT:", "ALL PASS" if not fails and not rfails else "FAILURES")
