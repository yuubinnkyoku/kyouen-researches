import sys, time, itertools, random
from collections import Counter
sys.path.insert(0, '.')
import common
pts, lines, through, pop = common.get_geom()
N=400
# verify normalization data
print('line0', lines[0])
print('line1', lines[1], 'inter', set(lines[0])&set(lines[1]))
print('line13', lines[13], 'inter', set(lines[0])&set(lines[13]), 'with line1', set(lines[13])&set(lines[1]))
print('line19', lines[19], 'inter', set(lines[0])&set(lines[19]), 'with 1/13', set(lines[19])&set(lines[1]), set(lines[19])&set(lines[13]))
print('pencil pt0', sorted(through[0]))
print('pencil pts', [(p, sorted(through[p])) for p in range(8)])
# skew masks
full=(1<<N)-1
skew=[0]*N
for a in range(N):
    # build adj from point pairs
    m=0
    for p in lines[a]:
        for b in through[p]:
            if b!=a: m|=1<<b
    skew[a]=full ^ m ^ (1<<a)
print('skew sizes', set(x.bit_count() for x in skew))
# crosser candidate sets at points 3..7 = lines meeting line0 at p, excluding line0
cands=[]
for p in range(8):
    cs=sorted(l for l in through[p] if l!=0)
    cands.append(cs)
    print('p',p,'candidates',cs if p<3 else (len(cs),cs[0],cs[-1]))
# check all candidates at p3..7 skew to 1,13,19 and each other across points
for p in range(3,8):
    for l in cands[p]:
        assert (skew[l]>>1)&1 and (skew[l]>>13)&1 and (skew[l]>>19)&1, (p,l)
for p in range(3,8):
    for q in range(p+1,8):
        for l in cands[p]:
            for m in cands[q]:
                assert (skew[l]>>m)&1, (p,q,l,m)
print('candidate crossers verified pairwise skew + to fixed 1,13,19')
# distribution of C12 counts
t=time.time()
h=Counter(); mx=0; mn=999
examples={}
for tup in itertools.product(*cands[3:]):
    mask=skew[0]
    for c in (1,13,19)+tup: mask &= skew[c]
    k=mask.bit_count()
    h[k]+=1
    if k<mn: mn=k
    if k>mx: mx=k; ex=(tup,k)
    if k not in examples: examples[k]=tup
print('time',time.time()-t)
print('C12 count distribution', sorted(h.items()))
print('min',mn,'max',mx,ex)

