import itertools, os
from collections import defaultdict
HERE=os.path.dirname(os.path.abspath("x"))
Q=7
def canon(v):
    for c in v:
        if c%Q:
            inv=pow(c,-1,Q); return tuple((x*inv)%Q for x in v)
pts=sorted({canon(v) for v in itertools.product(range(Q),repeat=4) if any(v)})
lines=[frozenset(int(x) for x in ln.split()) for ln in open("lines.txt")]
lid={L:k for k,L in enumerate(lines)}
# generators
ints=[]
for ln in open("../independent_orbits_fix/gens.txt"):
    if ln.startswith("#"): continue
    ints += [int(x) for x in ln.split()]
NG=len(ints)//400
gens=[ints[g*400:(g+1)*400] for g in range(NG)]
print("gens",NG)
# line images under each generator
img=[[0]*400 for _ in range(NG)]
for g in range(NG):
    for l,L in enumerate(lines):
        img[g][l]=lid[frozenset(gens[g][x] for x in L)]
seen=[-1]*400; orb=[]; sizes=[]
for l in range(400):
    if seen[l]>=0: continue
    k=len(orb); q=[l]; seen[l]=k; mem=[]
    while q:
        x=q.pop(); mem.append(x)
        for g in range(NG):
            y=img[g][x]
            if seen[y]<0: seen[y]=k; q.append(y)
    orb.append(sorted(mem)); sizes.append(len(mem))
print("line orbits:",len(orb),"sizes",sorted(sizes))
hist=defaultdict(int)
for s in sizes: hist[s]+=1
print("histogram",dict(sorted(hist.items())))
# point coverage vector of each orbit
cov=[]
for mem in orb:
    c=[0]*400
    for l in mem:
        for p in lines[l]: c[p]+=1
    cov.append(c)
open("line_orbits.txt","w").write("\n".join(" ".join(map(str,m)) for m in orb)+"\n")
# search subsets of orbits (one size-6, two size-24, two size-48) with coverage exactly 3
import itertools as it
idx_by_size=defaultdict(list)
for i,s in enumerate(sizes): idx_by_size[s].append(i)
print("orbits by size", {s:v for s,v in sorted(idx_by_size.items())})
target=[3]*400
found=None
cands=[v for s,v in sorted(idx_by_size.items())]
# brute force over combinations of all orbits summing to 150 with coverage 3
import numpy as np
n=len(orb)
C=np.array(cov,dtype=np.int16)
sol=[]
def rec(start, chosen, tot):
    global found
    if found: return
    if tot==150:
        if (C[chosen].sum(axis=0)==3).all():
            found=list(chosen)
        return
    if tot>150 or start>=n: return
    for i in range(start,n):
        rec(i+1, chosen+[i], tot+sizes[i])
rec(0,[],0)
print("3-cover as union of K-orbits on lines:",found, [sizes[i] for i in found] if found else None)
if found:
    sel=sorted(l for i in found for l in orb[i])
    cnt=[0]*400
    for l in sel:
        for p in lines[l]: cnt[p]+=1
    print("lines",len(sel),"min",min(cnt),"max",max(cnt),"VALID",len(sel)==150 and set(cnt)=={3})
    open("cover3_lines.txt","w").write(" ".join(map(str,sel))+"\n")
