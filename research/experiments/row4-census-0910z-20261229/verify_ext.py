#!/usr/bin/env python3
"""verify_ext.py - extend K3772 verification to ALL compositions 31<=s<=36.
k<=4: full window equality (law_row4 vs engine, y<=70).
k>=5, t>=0 or C-class (t<0, tau2<0): all-sigma check.
(k>=5 UB covered by verify_ub.py / K3773.)"""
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
from law_row4 import law_row4
nk4=badk4=nas=badas=nnone=0; ex=[]
Y=70
for s in range(31,37):
    for X in partitions(s):
        k=len(X)
        sig=s%2
        if k<=4:
            w=[row4(X,y) for y in range(Y+1)]
            lw=law_row4(X,Y)
            if lw is None:
                nnone+=1; continue
            nk4+=1
            if lw!=w:
                badk4+=1
                if len(ex)<15: ex.append(('K4',X,lw[:8],w[:8]))
        else:
            n=max(X); tau2=s-k-2*n+4; t=2*n-B(X)
            if t>=0 or tau2<0:
                nas+=1
                w=[row4(X,y) for y in range(Y+1)]
                if any(v!=sig for v in w):
                    badas+=1
                    if len(ex)<15: ex.append(('AS',X,'tau2=%d t=%d'%(tau2,t)))
print(f"k<=4 window equality (31<=s<=36, y<=70): {nk4} comps, {badk4} mismatches, {nnone} out-of-scope")
print(f"k>=5 AS regions (t>=0 or C): {nas} comps, {badas} non-all-sigma")
for e in ex: print("  ",e)
