#!/usr/bin/env python3
"""ub_summary.py - regenerate the UB cross-tab summary + stress mismatches.
Engine census (same as ub_band.py) for s<=30, plus stress 31..36; writes
output/ub_xtab_s30.txt (cross-tab evidence) and prints stress mismatch dump."""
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
    if w[last]!=2: return ('OTHER',None)
    for i in range(last):
        if w[i]!=1-sig: return ('OTHER',None)
    return ('P',last)
from collections import Counter
xtab=Counter(); nfit=0; noth=0
for s in range(1,31):
    for X in partitions(s):
        k=len(X)
        if k<5: continue
        n=max(X); tau2=s-k-2*n+4; t=2*n-B(X)
        if not (t<0 and tau2>=0): continue
        sig=s%2
        w=[row4(X,y) for y in range(61)]
        f,tau=form_of(w,sig)
        if f=='OTHER': noth+=1; continue
        nfit+=1
        ones=X.count(1); twos=X.count(2)
        xtab[(k,tau2,min(ones,9),min(twos,9),(f,tau))]+=1
with open('output/ub_xtab_s30.txt','w') as fh:
    fh.write("# UB region (k>=5, t<0, tau2>=0) census s<=30 y<=60: %d comps, %d OTHER\n" % (nfit,noth))
    fh.write("# columns: k tau2 ones twos form tau count   (ones/twos capped at 9)\n")
    for key in sorted(xtab):
        k,tau2,ones,twos,ft=key
        fh.write("%d %d %d %d %s %s %d\n" % (k,tau2,ones,twos,ft[0],ft[1],xtab[key]))
print("fit:",nfit,"other:",noth)
# stress
from law_ub import law_ub
nstr=0; bads=[]
for s in range(31,37):
    for X in partitions(s):
        k=len(X)
        if k<5: continue
        n=max(X); tau2=s-k-2*n+4; t=2*n-B(X)
        if not (t<0 and tau2>=0): continue
        sig=s%2
        w=[row4(X,y) for y in range(71)]
        f,tau=form_of(w,sig)
        if f=='OTHER':
            bads.append(('OTHER',X,'tau2=%d'%tau2)); continue
        nstr+=1
        pred=law_ub(X)
        if pred!=(f,tau): bads.append(('BAD',X,'k=%d tau2=%d ones=%d twos=%d'%(k,tau2,X.count(1),X.count(2)),pred,(f,tau)))
print("stress:",nstr,"mismatches:",len(bads))
with open('output/ub_stress_mismatches.txt','w') as fh:
    fh.write("# law_ub mismatches + OTHER on fresh range 31<=s<=36 (y<=70): %d bad / %d comps\n" % (len(bads),nstr))
    for b in bads: fh.write(str(b)+"\n")
byk=Counter(b[2].split()[0] for b in bads if b[0]=='BAD')
print("by k:",dict(byk))
