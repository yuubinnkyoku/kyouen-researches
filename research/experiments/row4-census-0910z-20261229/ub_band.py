#!/usr/bin/env python3
"""ub_band.py - k>=5 UB region (t<0, tau2>=0) P-band family criteria census.
For all comps s<=S_MAX, k>=5, tau2>=0: compute window y<=Y_MAX, detect form
(AS or P(tau)), collect invariants, dump table for rule mining.
Engine: pinned model 447f639d semantics, Row_4(X,y)=H(y+B-4,X,y) as row
recursion (dual-verified vs raw H in K3772 kit verify_row4.py)."""
import sys
sys.setrecursionlimit(1000000)
S_MAX = 30
Y_MAX = 60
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

def form_of(w, sig):
    last = -1
    for i,v in enumerate(w):
        if v != sig: last = i
    if last == -1: return ('AS', None)
    tau = last
    if w[tau] != 2: return ('OTHER', 'lastval%d@%d' % (w[tau], tau))
    for i in range(tau):
        if w[i] != (1-sig): return ('OTHER', 'pre%d@%d' % (w[i], i))
    return ('P', tau)

rows=[]
for s in range(1, S_MAX+1):
    for X in partitions(s):
        k=len(X)
        if k<5: continue
        n=max(X)
        tau2=s-k-2*n+4
        t=2*n-B(X)
        if not (t<0 and tau2>=0): continue
        sig=s%2
        w=[row4(X,y) for y in range(Y_MAX+1)]
        f,tau=form_of(w,sig)
        ones=X.count(1); twos=X.count(2)
        tau4=tau2-2*(k-4)
        rows.append((s,k,n,t,tau2,tau4,ones,twos,f,tau,X))

print("# UB region comps: %d" % len(rows))
from collections import Counter
fc=Counter(r[8] for r in rows)
print("# forms:", dict(fc))
print("# s k n t tau2 tau4 ones twos form tau X")
for r in sorted(rows, key=lambda r:(r[1],r[4],r[0],r[10])):
    print(r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7],r[8],r[9],r[10])
