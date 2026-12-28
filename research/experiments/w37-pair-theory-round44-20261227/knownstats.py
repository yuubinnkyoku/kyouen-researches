import json, os, collections, itertools
import numpy as np
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
R40=os.path.join(ROOT,'research/experiments/w37-c4-sat-enum-round40-20261227')
R41=os.path.join(ROOT,'research/experiments/w37-known-anchor-census-round41-20261227')
R42=os.path.join(ROOT,'research/experiments/w37-pair-decomposition-round42-20261227')
meta=json.load(open(os.path.join(R40,'cnf_meta.json')))
lines=[list(map(int,l)) for l in meta['lines']]; cand=list(map(int,meta['cand'])); dem=np.array(meta['dem'])
struct=json.load(open(os.path.join(R42,'structure.json')))
pairs=struct['pair_lines']; pvar=[p['var0'] for p in pairs]
D1=[p for p in range(400) if dem[p]==1]; d1idx={p:i for i,p in enumerate(D1)}
h1=[[p for p in lines[cand[j]] if dem[p]==1] for j in range(372)]
h2=[[p for p in lines[cand[j]] if dem[p]==2] for j in range(372)]
kvars=set(j for j in range(372) if len(h1[j])==2)
svars=[j for j in range(372) if len(h1[j])==1]
nvars=[j for j in range(372) if len(h1[j])==0]
XA={0,3,5}; YA={1,2,4}; XB={6,8,11}; YB={7,9,10}
A=set(range(6)); B=set(range(6,12))
O6={tuple(sorted(x)) for x in [(0,1),(2,5),(3,4),(6,9),(7,8),(10,11)]}
def analyse_mask(m):
    sel=[j for j in range(372) if (m>>cand[j])&1]
    selset=set(sel)
    P=tuple(q for q in range(12) if pvar[q] in selset)
    # e counts for E pairs
    ec=collections.Counter(); mm=collections.Counter(); Z=0
    for j in sel:
        if j in kvars: continue
        if j in svars: continue
        pts=set(h2[j]); met=tuple(q for q in range(12) if pts & set(pairs[q]['d2_points']))
        if len(met)==0: Z+=1
        elif len(met)==2: ec[met]+=1
        elif len(met)==4:
            a=[q for q in met if q<6]; b=[q for q in met if q>=6]
            mm[(tuple(a),tuple(b))]+=1
        else: raise ValueError(met)
    # singleton targets
    sy=collections.Counter()
    for j in sel:
        if j in svars:
            u=h1[j][0]; pts=set(h2[j]); t=[q for q in range(12) if pts & set(pairs[q]['d2_points'])][0]
            sy[t]+=1
    return P,selset,ec,mm,Z,sy
# load masks and get P quickly
masks=[]
with open(os.path.join(R41,'generated_raw_masks.tsv')) as f:
    for line in f:
        if line.startswith('#') or not line.strip(): continue
        lab,hx=line.rstrip().split('\t'); masks.append((lab,int(hx,16)))
print('masks',len(masks))
# We'll sample by P orbit rep: group masks by P using precomputed? Parse all maybe 37k*372 ~14M bits int shifts okay ~few sec.
byP=collections.defaultdict(list)
for lab,m in masks:
    P=tuple(q for q in range(12) if (m>>cand[pvar[q]])&1)
    byP[P].append(m)
print('distinct P',len(byP),'counts',collections.Counter(len(v) for v in byP.values()))
def color_pairs(ec, block):
    if block=='A': xs=XA; ys=YA
    else: xs=XB; ys=YB
    out=collections.Counter()
    for (q,r),v in ec.items():
        if q in A:
            # both same block
            pass
    return out
# Detailed stats for representative P of each pattern: (), (0,), (0,1) O6, (1,2) M, (0,6) cross, (1,2,6) M+single, (0,3,6) M+single, (0,1,7,8) O6xO6
for P in [(),(0,),(0,1),(1,2),(0,6),(1,2,6),(0,3,6),(0,1,7,8)]:
    ms=byP.get(P,[])
    if not ms: print('no masks',P); continue
    print('\n=== P',P,'models',len(ms),'===')
    # aggregate distributions
    Zs=collections.Counter(); EAs=collections.Counter(); EBs=collections.Counter(); MMs=collections.Counter(); ytot=collections.Counter(); mmsplit=collections.Counter()
    e_detail=collections.Counter(); mm_detail=collections.Counter(); y_detail=collections.Counter()
    sols=[]
    for m in ms:
        P2,sel,ec,mm,Z,sy=analyse_mask(m)
        Zs[Z]+=1
        E_A=sum(v for (q,r),v in ec.items() if q in A); E_B=sum(v for (q,r),v in ec.items() if q in B)
        EAs[E_A]+=1; EBs[E_B]+=1
        MM=sum(mm.values()); MMs[MM]+=1
        for k,v in ec.items(): e_detail[(k,v)]+=1
        for k,v in mm.items(): mm_detail[(k,v)]+=1
        for k,v in sy.items(): y_detail[(k,v)]+=1
        mms=collections.Counter()
        for (a,b),v in mm.items():
            # classify M pair a in A as XX or YY
            typ='XX' if a[0] in XA else 'YY'
            mms[typ]+=v
        mmsplit[(mms['XX'],mms['YY'])]+=1
    print(' Z dist',dict(sorted(Zs.items())))
    print(' E_A dist',dict(sorted(EAs.items())),' E_B dist',dict(sorted(EBs.items())))
    print(' MM dist',dict(sorted(MMs.items())))
    print(' MM_XX,MM_YY dist',dict(sorted(mmsplit.items())))
    print(' E-pair count value dist:',dict(sorted(collections.Counter(v for (k,v) in e_detail.elements()).items())))
    print(' MM neutral selected count:', sum(1 for _ in []))
    # print a few solutions detailed
    for m in ms[:2]:
        P2,sel,ec,mm,Z,sy=analyse_mask(m)
        print(' sample: Z',Z,'ec',dict(sorted(ec.items())),'mm',dict(sorted(mm.items())),'sy targets',dict(sorted(sy.items())))
