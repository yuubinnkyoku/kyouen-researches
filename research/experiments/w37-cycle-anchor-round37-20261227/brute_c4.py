import numpy as np,json,itertools,time
from pathlib import Path
HERE=Path('scratch/cycle-anchor-round37').resolve(); ROOT=HERE.parents[1]
raw=np.fromfile(HERE/'adj_400x7.u64',dtype='<u8').reshape(400,7); bits=[0]*400
for i in range(400):
    for w in range(7): bits[i]|=(int(raw[i,w])<<(64*w))
closure=json.loads((ROOT/'research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())['mask_hex']
def brute(idx):
    m=int(closure[idx],16); vs=[l for l in range(400) if (m>>l)&1]
    nb=[[j for j in range(100) if j!=i and ((bits[vs[i]]>>vs[j])&1)] for i in range(100)]
    nbset=[set(x) for x in nb]
    c4=0
    for a in range(100):
        na=nb[a]
        for ii in range(len(na)):
            b=na[ii]
            for c in na[ii+1:]:
                if c in nbset[b]: continue
                # common neighbors excluding a
                cnt=len(nbset[b]&nbset[c])-1
                c4+=cnt
    return c4
for idx in [0,1,7,9,12,34]:
    t=time.time(); print(idx,brute(idx),'time',round(time.time()-t,2),flush=True)
