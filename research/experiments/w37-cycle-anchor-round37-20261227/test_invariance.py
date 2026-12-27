import numpy as np,json,random
from pathlib import Path
HERE=Path('scratch/cycle-anchor-round37').resolve(); ROOT=HERE.parents[1]
raw=np.fromfile(HERE/'adj_400x7.u64',dtype='<u8').reshape(400,7); bits=[0]*400
for i in range(400):
    for w in range(7): bits[i]|=(int(raw[i,w])<<(64*w))
def c4_trace(m):
    vs=[l for l in range(400) if (m>>l)&1]
    index={v:i for i,v in enumerate(vs)}
    A=np.zeros((100,100),dtype=np.int64)
    for i,v in enumerate(vs):
        x=bits[v]
        for j,u in enumerate(vs):
            if i!=j and ((x>>u)&1): A[i,j]=1
    # common neighbors matrix C=A@A.T; sum C(C_uv,2)/2 over u<v
    C=A@A.T
    tot=0
    for i in range(100):
        for j in range(i+1,100):
            tot+=C[i,j]*(C[i,j]-1)//2
    assert tot%2==0
    return tot//2
closure=json.loads((ROOT/'research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())['mask_hex']
union=(ROOT/'research/experiments/w37-full-known-orbit-round36-20261227/out/union_membership_49191.tsv').read_text().splitlines()
cols=['O1','O2','O3','O4','O5','O6']
P=np.fromfile(ROOT/'research/experiments/w37-cegar-asym-round19-20261226/out/transvections.bin',dtype='<u2').reshape(2400,400)
def image(m,r):
    out=0
    for l in range(400):
        if (m>>l)&1: out|=1<<int(P[r,l])
    return out
rng=random.Random(7)
for idx in [0,1,2,5,9,12]:
    m=int(closure[idx],16); row=union[idx+1].split('\t'); bits0=[int(x) for x in row[2:8]]; orb=cols[bits0.index(1)]
    vals=[c4_trace(m)]
    for k in range(3):
        m=image(m,rng.randrange(2400)); vals.append(c4_trace(m))
    print(idx,orb,'chain c4 around a PSp walk:',vals,flush=True)
