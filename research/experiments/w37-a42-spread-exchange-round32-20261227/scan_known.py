import sys, json, time
from collections import Counter
sys.dont_write_bytecode=True
ROOT='.'
S=json.load(open('research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json'))['spreads']
S0=set(S[8])
partners=[]
for i,T in enumerate(S):
    t=set(T)
    if len(S0&t)==8: partners.append((i,t))
print('partners',len(partners))
oc=json.load(open('research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json'))
ms=oc['mask_hex']; print('masks',len(ms),len(set(ms)))
masks=[int(h,16) for h in ms]
assert len(set(masks))==10080
assert all(m.bit_count()==100 and m < (1<<400) for m in masks)
# geometry pointmasks
sys.path.insert(0,'research/experiments/w37-3ovoid-plane-20261205')
import wplane
t0=time.time(); geo=wplane.build(7); print('wplane build',time.time()-t0,'lines',len(geo['iso_lines']))
lines=[tuple(sorted(L)) for L in geo['iso_lines']]; through=geo['lines_through']
assert all(len(x)==8 for x in through)
ptmask=[0]*400
for p in range(400):
    m=0
    for l in through[p]: m|=1<<l
    ptmask[p]=m
# verify all known masks loads2
t0=time.time()
for j,m in enumerate(masks):
    for p in range(400):
        assert (m & ptmask[p]).bit_count()==2, (j,p)
print('all known masks verified loads{2:400}',time.time()-t0)
t0=time.time()
results=[]
valid=[]
for i,T in partners:
    R=sorted(S0-T); A=sorted(T-S0); D=sorted(S0&T)
    Rm=sum(1<<l for l in R); Am=sum(1<<l for l in A)
    contain=0; disjA=0; both=0; maxr=0; maxa=0
    histR=Counter()
    hits=[]
    for j,m in enumerate(masks):
        rv=(m&Rm).bit_count(); av=(m&Am).bit_count()
        histR[rv]+=1
        if rv>maxr: maxr=rv
        if rv==42:
            contain+=1
            if av==0:
                both+=1; hits.append(j)
    results.append(dict(T=i,R=R,A=A,D=D,contain_R=contain,disjoint_A=disjA,both=both,maxR=maxr,maxA=maxa,hits=hits))
    if hits:
        for j in hits:
            nm=masks[j]^Rm^Am
            valid.append((i,j,nm))
print('scan time',time.time()-t0)
print('contain_R hist by partner',Counter(r['contain_R'] for r in results))
print('num R with contain>=1',sum(1 for r in results if r['contain_R']>0),'total contain pairs',sum(r['contain_R'] for r in results))
print('max_R overlap hist',Counter(r['maxR'] for r in results))
print('both total',sum(r['both'] for r in results))
# histogram of C∩R sizes aggregated
agg=Counter()
for r in results:
    pass
# redo aggregate maybe stored? skip unless needed
knownset=set(masks)
okc=0
for i,j,nm in valid:
    assert nm.bit_count()==100
    assert all((nm&ptmask[p]).bit_count()==2 for p in range(400))
    okc+=1
print('valid switched candidates',len(valid),'verified',okc,'in_literal_known',sum(1 for _,_,nm in valid if nm in knownset))
print('sample results max R overlap', sorted([(r['maxR'],r['T'],r['contain_R']) for r in results],reverse=True)[:10])
json.dump(dict(results=results,valid=[(i,j,f'{nm:0100x}') for i,j,nm in valid]),open('scratch/a42-spread-exchange-round32/scan_known_raw.json','w'))
