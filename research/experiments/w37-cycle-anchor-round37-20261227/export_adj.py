import sys, json
from pathlib import Path
import numpy as np
HERE=Path('scratch/cycle-anchor-round37').resolve()
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'research/experiments/w37-global-spreads-round30-20261227'))
from geom30 import build
geo=build(); through=geo['through']; lines=geo['lines']
adj=[0]*400
for p in range(400):
    th=through[p]
    for l in th:
        adj[l] |= sum(1<<q for q in th if q!=l)
A=np.array([[(adj[i]>>j)&1 for j in range(400)] for i in range(400)],dtype=np.int64)
np.save(HERE/'adj400.npy',A)
# also dump adjacency bits 7 u64 per line
out=np.zeros((400,7),dtype='<u8')
for i in range(400):
    for w in range(7): out[i,w]=(adj[i]>>(64*w))&((1<<64)-1)
out.tofile(HERE/'adj_400x7.u64')
# copy generators read-only
import shutil
shutil.copyfile(ROOT/'research/experiments/w37-full-known-orbit-round36-20261227/out/generators_5x400.u16',HERE/'generators_5x400.u16')
print('dumped adjacency',A.sum(), 'deg',A.sum(axis=1).min(),A.sum(axis=1).max())
