#!/usr/bin/env python3
"""Phase1: clean-room W(3,7) line graph, triangle-free checks on known covers,
exact counts of induced C4/C5. Writes under scratch/cycle-anchor-round37 only."""
import sys, os, json, time
from pathlib import Path
from collections import Counter
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'research/experiments/w37-global-spreads-round30-20261227'))
from geom30 import build
t0=time.time()
geo=build()
lines=[tuple(int(x) for x in L) for L in geo['lines']]
through=[list(x) for x in geo['through']]
N=400
adj=[0]*N
for p in range(N):
    th=through[p]
    for l in th:
        adj[l] |= sum(1<<q for q in th if q!=l)
assert all(a.bit_count()==56 for a in adj)
# Common-point quantity: line graph triangles must all be concurrent pencils.
# Exhaustively count all triangles of line graph as triples a<b<c pairwise adjacent,
# and check intersection of point sets nonempty.
tri_total=0; tri_nonconcurrent=0; concurrent_pens=0
for p in range(N):
    th=through[p]
    for i in range(8):
        for j in range(i+1,8):
            for k in range(j+1,8):
                concurrent_pens+=1
assert concurrent_pens==400*56==22400
# every concurrent triple gives a triangle
for a in range(N):
    nb=[b for b in range(a+1,N) if (adj[a]>>b)&1]
    for ii in range(len(nb)):
        b=nb[ii]
        for c in nb[ii+1:]:
            if (adj[b]>>c)&1:
                tri_total+=1
                if len(set(lines[a])&set(lines[b])&set(lines[c]))!=1:
                    tri_nonconcurrent+=1
assert tri_total==concurrent_pens and tri_nonconcurrent==0,(tri_total,tri_nonconcurrent)
print('line graph triangles',tri_total,'all concurrent; nonconcurrent',tri_nonconcurrent,flush=True)

def check_cover(m,label):
    orig=m
    assert m.bit_count()==100
    loads=[0]*N
    vs=[]
    while m:
        lb=m&-m; l=lb.bit_length()-1; m^=lb; vs.append(l)
        for p in lines[l]: loads[p]+=1
    assert loads==[2]*N,('loads',label)
    ts=sum(1 for a in vs for b in vs if a<b and (adj[a]>>b)&1)
    assert ts==400,('edges',label,ts)
    degs=[(adj[a]&orig).bit_count() for a in vs]
    assert all(d==8 for d in degs),('degree',label,min(degs),max(degs))
    return vs

def tri_in_S(vs):
    S=sum(1<<v for v in vs)
    # count edges among selected neighbors of each selected vertex; /3
    wedges=0
    for v in vs:
        nb=adj[v]&S
        x=nb
        while x:
            lb=x&-x; u=lb.bit_length()-1; x^=lb
            wedges+=(adj[u]&nb).bit_count()
    assert wedges%6==0
    return wedges//6
# validate known covers
EXP=ROOT/'research/experiments'
known_hex=json.loads((EXP/'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())['mask_hex']
assert len(known_hex)==10080
tri_counts=Counter()
for h in known_hex:
    m=int(h,16); vs=check_cover(m,h)
    tri_counts[tri_in_S(vs)]+=1
print('literal known10080 all valid; induced tri hist',dict(tri_counts),'elapsed',round(time.time()-t0,2),flush=True)
# known1428
k1428=[x.strip() for x in (EXP/'w37-orbit-flips-round27-20261227/out/known1428_hex.txt').read_text().splitlines() if x.strip()]
assert len(k1428)==1428 and all(h in set(known_hex) for h in k1428)
# Additional sampled nonliteral orbit39000 distinct from c47 map
import gzip
ohex=[]
with (HERE.parent/'orbit-exit-c47-round37/orbit_distinct_map.tsv').open() as f:
    f.readline()
    for ln in f:
        i,oid,h=ln.rstrip('\n').split('\t'); ohex.append(h)
assert len(ohex)==38996 and len(set(ohex))==38996
sample_ok=0
for h in ohex:
    check_cover(int(h,16),h); sample_ok+=1
print('orbit39000 distinct 38996 all valid and triangle-free/deg8; elapsed',round(time.time()-t0,2),flush=True)

# Induced C4 enumeration: min vertex a, unordered nonadjacent neighbor pair b<c,
# opposite common neighbor d>a not adjacent a.
C4=[]
for a in range(N):
    A=adj[a]
    nbs=[b for b in range(a+1,N) if (A>>b)&1]
    # nonadjacent pairs b<c among neighbors
    for ii,b in enumerate(nbs):
        Ab=adj[b]
        for c in nbs[ii+1:]:
            if (Ab>>c)&1: continue
            common=Ab & adj[c] & ~A  # d not adjacent a; common includes a but a is adjacent a, removed
            while common:
                lb=common&-common; d=lb.bit_length()-1; common^=lb
                if d>a:
                    C4.append(tuple(sorted((a,b,c,d))))
print('induced C4 count',len(C4),'unique',len(set(C4)),'elapsed',round(time.time()-t0,2),flush=True)
# Induced C5 enumeration: min a, unordered nonadjacent neighbor pair b<c.
C5=[]
for a in range(N):
    A=adj[a]
    nbs=[b for b in range(a+1,N) if (A>>b)&1]
    for ii,b in enumerate(nbs):
        Ab=adj[b]
        cand_d=Ab & ~A  # d adjacent b, not a
        for c in nbs[ii+1:]:
            if (Ab>>c)&1: continue
            # d must be adjacent b, not a, not adjacent c, >a, distinct b,c; d≠? a excluded by ~A
            ds=cand_d & ~adj[c] & ~(1<<c) & ~(1<<b)
            # also d > a? not required for correctness/count but cycles min=a implies all vertices >a; use filter >a
            Ac=adj[c]
            while ds:
                lb=ds&-ds; d=lb.bit_length()-1; ds^=lb
                if d<=a or d==c or d==b: continue
                # e adjacent c,d; e not adjacent a,b; e not in {b,c,d}; e>a
                es=Ac & adj[d] & ~A & ~Ab & ~(1<<d) & ~(1<<c)
                while es:
                    lb2=es&-es; e=lb2.bit_length()-1; es^=lb2
                    if e<=a or e in (b,c,d): continue
                    C5.append(tuple(sorted((a,b,c,d,e))))
print('induced C5 count raw',len(C5),'unique',len(set(C5)),'elapsed',round(time.time()-t0,2),flush=True)
# independent count by trace formulas? For triangle-free induced check via pattern count later.
import numpy as np
out=HERE/'phase1_counts.json'
out.write_text(json.dumps(dict(tri_total=tri_total,tri_nonconcurrent=tri_nonconcurrent,known10080_tri_hist=dict(tri_counts),c4=len(C4),c4_unique=len(set(C4)),c5=len(C5),c5_unique=len(set(C5)),seconds=round(time.time()-t0,2)),indent=1))
np.save(HERE/'c4_tuples.npy',np.array(C4,dtype=np.uint16))
np.save(HERE/'c5_tuples.npy',np.array(C5,dtype=np.uint16))
