import sys,itertools,time
from collections import Counter
sys.path.insert(0,'.')
import common
pts,lines,through,pop=common.get_geom()
N=400; full=(1<<N)-1
skew=[0]*N; adj=[0]*N
for a in range(N):
    m=0
    for p in lines[a]:
        for b in through[p]:
            if b!=a: m|=1<<b
    adj[a]=m; skew[a]=full^m^(1<<a)
assert all(x.bit_count()==343 for x in skew) and all(x.bit_count()==56 for x in adj)
def bits(mask):
    while mask:
        b=mask&-mask; yield b.bit_length()-1; mask^=b
cands=[sorted(l for l in through[p] if l!=0) for p in range(8)]
Pc=list(bits(skew[0])); assert len(Pc)==343
t=time.time()
hC=Counter(); htop=Counter(); hdist=Counter(); hmx=Counter(); hmin=Counter()
examples={}
feas=0
for tup in itertools.product(*cands[3:]):
    crossers=(1,13,19)+tup
    cm=0; C12=skew[0]
    for c in crossers: cm|=1<<c; C12&=skew[c]
    rc=[0]*9
    for l in Pc:
        r=(adj[l]&cm).bit_count(); rc[r]+=1
    # upper bound top19 sum
    ub=0; need=19
    for r in range(8,-1,-1):
        take=min(need,rc[r]); ub+=take*r; need-=take
    hC[C12.bit_count()]+=1; htop[ub]+=1; hmx[max(i for i in range(9) if rc[i])]+=1
    key=(tuple(rc),C12.bit_count())
    hdist[tuple(rc)]+=1
    if ub>=56:
        feas+=1
        if ub not in examples: examples[ub]=(tup,C12.bit_count(),tuple(rc))
print('time',time.time()-t)
print('C12 dist',sorted(hC.items()))
print('ub top19 sum dist',sorted(htop.items()))
print('tuples with top19sum>=56:',feas)
print('examples by ub',[(k,v) for k,v in sorted(examples.items())])
