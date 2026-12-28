import sys,os,json,time
sys.path.insert(0,'.')
from lib_residual import analyze, load_masks
A=analyze(); lines=A['lines']; cand=A['cand']; dem=A['dem']
inc=[[] for _ in range(400)]
for j,l in enumerate(cand):
    for p in lines[l]: inc[p].append(j)
pts=[p for p in range(400) if dem[p]>0]
basis={}
for p in pts:
    mask=0
    for j in inc[p]: mask^=(1<<j)
    rh=dem[p]&1
    while mask:
        piv=mask.bit_length()-1
        if piv in basis: bm,br=basis[piv]; mask^=bm; rh^=br
        else: basis[piv]=(mask,rh); break
    else:
        assert not rh
bl=list(basis.values()); print('F2 basis size',len(bl),'rhs1',sum(rh for bm,rh in bl),flush=True)
json.dump([[bm,rh] for bm,rh in bl],open('xor_basis.json','w'))
# candidate vars -> positions: raw line mask bit cand[j]
t=time.time(); masks=load_masks(); bad=0
# map raw line id -> var index
for lab,m in masks:
    vm=0
    for j in range(372):
        if (m>>cand[j])&1: vm |= 1<<j
    for bm,rh in bl:
        if ((vm & bm).bit_count()&1)!=rh: bad+=1; break
print('checked',len(masks),'violating',bad,'dt',round(time.time()-t,1),flush=True)
