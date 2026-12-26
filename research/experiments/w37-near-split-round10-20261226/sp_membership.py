import json,random,time,sys
from pathlib import Path
HERE=Path('scratch/neardefect-round10')
H_hex='0x51081092252050062144228068034026114110434030c0482604600682284110608a289100c48201a0a202a1128c10891148'
known=set(int(x,16) for x in json.load(open(HERE/'pseudo1428_masks.json'))['mask_hex'])
import numpy as np
P=np.load('scratch/neardefect-round10/transvections_2400x400.npy')
print('P',P.shape,flush=True)
# verify every row permutation
assert all(sorted(map(int,row))==list(range(400)) for row in P[:20])
cur=sorted(i for i in range(400) if (int(H_hex,16)>>i)&1)
rng=random.Random(20261226)
t0=time.time(); hit=None; steps=500000
for s in range(steps):
    row=P[rng.getrandbits(16)%2400]
    cur=[int(row[x]) for x in cur]
    # cheap exact compare via mask
    m=0
    for l in cur: m|=1<<l
    if m in known:
        hit=s+1; break
el=time.time()-t0
print(json.dumps(dict(steps_done=steps if hit is None else hit, hit_step=hit, elapsed_s=round(el,2), rate=round((steps if hit is None else hit)/el))))

