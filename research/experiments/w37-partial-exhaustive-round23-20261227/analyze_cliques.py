import sys,itertools,time
sys.path.insert(0,'.')
import common
pts,lines,through,pop=common.get_geom()
N=400; full=(1<<N)-1
skew=[0]*N
for a in range(N):
    m=0
    for p in lines[a]:
        for b in through[p]:
            if b!=a: m|=1<<b
    skew[a]=full ^ m ^ (1<<a)
cands=[sorted(l for l in through[p] if l!=0) for p in range(8)]
def getmask(tup):
    mask=skew[0]
    for c in (1,13,19)+tup: mask&=skew[c]
    return mask
def bits(mask):
    while mask:
        b=mask&-mask; yield b.bit_length()-1; mask^=b
def count_cliques(mask,k,cap=10**18):
    if k==1: return mask.bit_count()
    total=0; m=mask
    while m:
        b=m&-m; v=b.bit_length()-1; m^=b
        cand = m & skew[v]
        if cand.bit_count()<k-1: continue
        total += count_cliques(cand,k-1,cap-total)
        if total>=cap: return cap
    return total
for tup in [(25,31,36,43,51),(25,34,42,44,50),(22,29,36,43,50),(28,35,42,49,56),(22,30,37,44,51)]:
    mask=getmask(tup); vs=list(bits(mask)); n=len(vs)
    degs=[(skew[v]&mask).bit_count() for v in vs]
    print('tup',tup,'C12',n,'deg min/max/avg',min(degs),max(degs),round(sum(degs)/n,1),'edges',sum(degs)//2, flush=True)
    for k in range(2,13):
        t=time.time(); c=count_cliques(mask,k,cap=10**7)
        print('  k',k,'count(cap1e7)',c,'time',round(time.time()-t,2), flush=True)
        if c>=10**7: break
