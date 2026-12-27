import sys, json, time
from pathlib import Path
from collections import Counter, defaultdict
import numpy as np
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'research/experiments/w37-global-spreads-round30-20261227'))
from geom30 import build
t0=time.time(); geo=build(); lines=[tuple(int(x) for x in L) for L in geo['lines']]; through=geo['through']
adj=[0]*400
for p in range(400):
    th=through[p]
    for l in th: adj[l]|=sum(1<<q for q in th if q!=l)
# verify shared adj read-only if still present
sp=ROOT/'scratch/cycle-anchor-round37/adj400.npy'
if sp.exists():
    A=np.load(sp); assert all(int(A[i].sum())==adj[i].bit_count() for i in range(400)); assert all(sum(int(A[i,j])<<j for j in range(400))==adj[i] for i in range(400)); print('shared adj400.npy matches independent geometry')
Y0=int((ROOT/'research/experiments/w37-full-known-orbit-round36-20261227/out/start_y0.hex').read_text().strip(),16)
assert Y0.bit_count()==100
loads=[0]*400
for l in range(400):
    if Y0>>l&1:
        for p in lines[l]: loads[p]+=1
assert loads==[2]*400
Sv=[l for l in range(400) if Y0>>l&1]
tri=sum(1 for i,a in enumerate(Sv) for b in Sv[i+1:] if (adj[a]>>b)&1)
degs=[(adj[a]&Y0).bit_count() for a in Sv]
print('Y0 valid tri',tri,'edges',sum(degs)//2,'deg set',set(degs))
# extract first induced C4 in Y0: a<b<c<d? walk pattern a-b-c-d-a
C4=None
for i,a in enumerate(Sv):
    for b in Sv[i+1:]:
        if not (adj[a]>>b&1): continue
        for c in Sv:
            if c==a or c==b or not ((adj[b]>>c)&1) or ((adj[a]>>c)&1): continue
            for d in Sv:
                if d in (a,b,c): continue
                if ((adj[c]>>d)&1) and ((adj[d]>>a)&1) and not ((adj[b]>>d)&1):
                    C4=(a,b,c,d); break
            if C4: break
        if C4: break
    if C4: break
assert C4
print('extracted induced C4 from Y0:',C4,'elapsed',round(time.time()-t0,2))
# verify induced pattern
mask=sum(1<<v for v in C4)
print('degrees in anchor',[ (adj[v]&mask).bit_count() for v in C4]); print('adj matrix',[[ (adj[u]>>v)&1 for v in C4] for u in C4])
# anchor points loads
inc=[0]*400
for l in C4:
    for p in lines[l]: inc[p]+=1
sat=[p for p in range(400) if inc[p]==2]
print('anchor point load histogram',Counter(inc),'saturated points',sat)
assert len(sat)==4 and all(inc[p]<=2 for p in range(400))
# verify four anchor lines pairwise intersections: each adjacent pair gives distinct saturated point
ip=defaultdict(list)
for l in C4:
    for p in lines[l]:
        if inc[p]>=1: ip[p].append(l)
print('sat->lines',{p:ip[p] for p in sat})
# candidate pool
anchset=set(C4)
bad=[l for l in range(400) if l not in anchset and any(inc[p]>0 and inc[p]>=2 and p in lines[l] for p in range(400))]
# bad lines through saturated points
bad=[l for l in range(400) if any(inc[p]==2 and l in through[p] for p in range(400))]
print('lines touching saturated points',len(bad),'anchors in bad',sum(l in bad for l in C4))
cand=[l for l in range(400) if l not in bad]
assert len(cand)==372 and not (set(cand)&anchset)
d=[2-inc[p] for p in range(400)]
print('residual demand hist',Counter(d),'sum',sum(d),'need lines',sum(d)//8)
assert sum(d)==96*8
# per-point candidate counts and tightness
reqpoints=[p for p in range(400) if d[p]>0]
cnt=[sum(1 for l in cand if p in lines[l]) for p in range(400)]
print('cand counts hist',Counter(cnt))
# each residual selected line must hit points; total incidences candidates=372*8
# print anchors' remaining requirements: for each anchor line, its non-saturated points each need exactly1 candidate chosen
for a in C4:
    pts=[p for p in lines[a] if inc[p]==1]
    print('anchor',a,'6 free points',pts,'candidates touching each',[sum(1 for l in cand if p in lines[l]) for p in pts])
# Y0 residual hint
X0=[l for l in Sv if l not in anchset]
assert len(X0)==96 and all(l in set(cand) for l in X0)
print('Y0 residual in candidates',len(X0))
json.dump(dict(C4=list(C4),sat=sat,cand=cand,d=d,X0=X0,Y0=f'{Y0:0100x}',lines=[list(L) for L in lines]),open(HERE/'anchor_stats.json','w'),indent=1)
print('saved anchor_stats.json elapsed',round(time.time()-t0,2))

