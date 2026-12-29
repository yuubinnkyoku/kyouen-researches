#!/usr/bin/env python3
"""verify_ub.py - law_ub vs engine: (A) all UB comps s<=30 (fit set, y<=60),
(B) stress: all UB comps 31<=s<=36, k>=5, y<=70 (fresh data)."""
import sys
sys.setrecursionlimit(1000000)
memo={}
def B(X): return sum(X)+len(X)-1
def row4(X,y):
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
def form_of(w,sig):
    last=-1
    for i,v in enumerate(w):
        if v!=sig: last=i
    if last==-1: return ('AS',None)
    if w[last]!=2: return ('OTHER','lastval%d@%d'%(w[last],last))
    for i in range(last):
        if w[i]!=1-sig: return ('OTHER','pre%d@%d'%(w[i],i))
    return ('P',last)
from law_ub import law_ub
from collections import Counter
def run(slo,shi,yhi):
    n_=bad_=oth=0; badex=[]
    for s in range(slo,shi+1):
        for X in partitions(s):
            k=len(X)
            if k<5: continue
            n=max(X); tau2=s-k-2*n+4; t=2*n-B(X)
            if not (t<0 and tau2>=0): continue
            sig=s%2
            w=[row4(X,y) for y in range(yhi+1)]
            f,tau=form_of(w,sig)
            if f=='OTHER':
                oth+=1
                if len(badex)<15: badex.append(('OTHER',X,f,tau))
                continue
            n_+=1
            pred=law_ub(X)
            if pred!=(f,tau):
                bad_+=1
                if len(badex)<15: badex.append(('BAD',X,'tau2=%d'%tau2,pred,(f,tau)))
    return n_,bad_,oth,badex
for (slo,shi,yhi,tag) in [(1,30,60,'A: fit set s<=30 y<=60'),(31,36,70,'B: stress 31<=s<=36 y<=70')]:
    n_,bad_,oth,badex=run(slo,shi,yhi)
    print(f"{tag}: {n_} comps, {bad_} mismatches, {oth} OTHER forms")
    for e in badex: print("   ",e)
