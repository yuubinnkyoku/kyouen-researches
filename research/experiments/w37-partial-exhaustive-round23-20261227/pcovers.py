import sys,itertools,time
from collections import Counter
sys.path.insert(0,'.')
import common
pts,lines,through,pop=common.get_geom()
N=400; full=(1<<N)-1
skew=[0]*N; adj=[0]*N; pm=[0]*N
for a in range(N):
    m=0; pmm=0
    for p in lines[a]:
        pmm|=1<<p
        for b in through[p]:
            if b!=a: m|=1<<b
    adj[a]=m; skew[a]=full^m^(1<<a); pm[a]=pmm
cands=[sorted(l for l in through[p] if l!=0) for p in range(8)]
def cover_stats(crossers, cap=2000000, verbose=True):
    cm=0; Z0=0
    C12=skew[0]
    for c in crossers:
        cm|=1<<c; C12&=skew[c]
        Z0 |= pm[c] & ~((1<<8)-1)   # off line0 pts of crosser (line0 pts are 0..7)
    z0=[i for i in range(400) if (Z0>>i)&1]; assert len(z0)==56
    Pc=[l for l in range(N) if (skew[0]>>l)&1]
    cov=[0]*N
    for l in Pc: cov[l]=pm[l]&Z0
    r=[x.bit_count() for x in cov]
    # candidate lines through each Z0 point with r>0
    candq={q:[l for l in range(N) if (cov[l]>>q)&1] for q in z0}
    assert all(1<=len(v)<=8 for v in candq.values()), [len(v) for v in candq.values()]
    nodes=0; covers=Counter(); covers_by_k=Counter(); stop=False
    # order columns static by number of candidates
    cols=sorted(z0,key=lambda q:len(candq[q]))
    def dfs(covered, avail, sel, k):
        nonlocal nodes,stop
        nodes+=1
        if nodes>cap: stop=True; return
        if covered==Z0:
            covers_by_k[k]+=1
            return
        # choose uncovered point with fewest currently available candidates
        best=None; bestcand=None
        for q in cols:
            if (covered>>q)&1: continue
            cs=[l for l in candq[q] if (avail>>l)&1]
            if not cs: return
            if bestcand is None or len(cs)<len(bestcand):
                best=q; bestcand=cs
                if len(cs)==1: break
        if not bestcand: return
        for l in bestcand:
            if k>=19: break
            # cov[l] disjoint covered guaranteed? l may cover already covered point -> then l adjacent to selected? Not necessarily: covered point q' on l means selected line through q' meets l=q' -> not skew, so avail excludes; good
            dfs(covered|cov[l], avail & skew[l], sel+[l], k+1)
            if stop: return
    t=time.time()
    dfs(0, full, [], 0)
    if verbose:
        print('crossers',crossers,'C12',C12.bit_count(),'Z0',len(z0),'nodes',nodes,'stop',stop,'time',round(time.time()-t,2))
        print(' covers_by_k',dict(sorted(covers_by_k.items())))
    return dict(crossers=crossers,nodes=nodes,stop=stop,covers_by_k=dict(covers_by_k),time=time.time()-t)
import json
if __name__=='__main__':
    for tup in [(25,31,36,43,51),(22,29,36,43,51),(28,35,42,49,56),(22,30,41,49,52)]:
        cover_stats((1,13,19)+tup,cap=200000)

