#!/usr/bin/env python3
"""census_big.py - Row_4 master-classification discovery census, big run.
All compositions s<=S_MAX, windows y<=Y_MAX. Classifies forms and tabulates
by (k, t, tau2). Dumps per-composition form table to output/."""
import sys
sys.setrecursionlimit(1000000)
S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20
Y_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 70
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
def classify(w, sig):
    n=len(w)
    if all(v==sig for v in w): return ("AS", None)
    for tau in range(n):
        if all(w[y]==((1-sig) if y<tau else (2 if y==tau else sig)) for y in range(n)):
            return ("P", tau)
    if all(v==1-sig for v in w): return ("Pbig", None)
    return ("SPEC", None)
from collections import defaultdict
rows=[]
kt=defaultdict(lambda: defaultdict(list))
ncomp=0
for s in range(1,S_MAX+1):
    for X in partitions(s):
        ncomp+=1
        sig=s%2; k=len(X); n=max(X); t=2*n-B(X); tau2=s-k-2*n+4
        w=[row4(X,y) for y in range(Y_MAX+1)]
        form,tau=classify(w,sig)
        rows.append((X,s,k,n,t,tau2,sig,form,tau,w[:16]))
        if form=="P": key="P(%d)"%tau
        elif form=="AS": key="AS"
        elif form=="Pbig": key="Pbig"
        else: key="SPEC"
        kt[(k,t)][key].append(X)
print("Row_4 census: all comps s<=%d y<=%d: %d comps"%(S_MAX,Y_MAX,ncomp))
with open("output/census_big_s%d_y%d.txt"%(S_MAX,Y_MAX),"w") as f:
    f.write("Row_4 census: all comps s<=%d y<=%d: %d comps\n"%(S_MAX,Y_MAX,ncomp))
    f.write("columns: X s k n t tau2 sig form tau w[0:16]\n")
    for (X,s,k,n,t,tau2,sig,form,tau,w16) in rows:
        f.write("%s %d %d %d %d %d %d %s %s %s\n"%(X,s,k,n,t,tau2,sig,form,tau,w16))
    f.write("\n=== (k,t) form table ===\n")
    for (k,t) in sorted(kt):
        forms=kt[(k,t)]
        summary={f:len(v) for f,v in forms.items()}
        f.write("k=%2d t=%4d: %s\n"%(k,t,summary))
# print condensed (k,t) table to stdout
for (k,t) in sorted(kt):
    forms=kt[(k,t)]
    summary={f:len(v) for f,v in forms.items()}
    print("k=%2d t=%4d: %s"%(k,t,summary))
