#!/usr/bin/env python3
"""Independent validation of a full 400-line selection for C4-free 2-cover."""
import json, sys, hashlib
from pathlib import Path
import numpy as np
H=Path(__file__).resolve().parent
lines=np.load(H/'lines400.npy').astype(int)
C4=np.fromfile(H/'c4_tuples.u16',dtype='<u2').reshape(-1,4).astype(int)
A64=np.fromfile(H/'adj_400x7.u64',dtype='<u8').reshape(400,7)
adj=[sum(int(A64[i,w])<<(64*w) for w in range(7)) for i in range(400)]
through=[[] for _ in range(400)]
for li,L in enumerate(lines):
    for p in L: through[int(p)].append(li)

def validate(lines_sel):
    ls=sorted(set(int(x) for x in lines_sel))
    out=dict(n=len(ls),distinct=(len(ls)==len(set(lines_sel))),size100=(len(ls)==100))
    loads=[0]*400
    for l in ls:
        for p in lines[l]: loads[int(p)]+=1
    from collections import Counter
    c=Counter(loads)
    out['loads']={int(k):int(v) for k,v in sorted(c.items())}
    out['loads_exact2']=(c=={2:400})
    sel=np.zeros(400,dtype=bool); sel[ls]=True
    c4mask=sel[C4].all(axis=1)
    out['c4_selected']=int(c4mask.sum())
    out['c4_free']=(out['c4_selected']==0)
    out['triangle_free']=True
    for p,t in enumerate(through):
        if sum(sel[x] for x in t)>2: out['triangle_free']=False
    # induced degree in selected graph
    degs=sorted(sum((adj[l]>>m)&1 for m in ls) for l in ls)
    out['induced_degree_hist']={int(k):int(v) for k,v in sorted(Counter(degs).items())}
    # induced C5 count: enumerate 5-cycles? expensive; skip count or quick only if needed
    # anchored check
    for a in [0,7,301,58,8]:
        if not sel[a]: out['anchors_present']=False; break
    else: out['anchors_present']=True
    mask=sum(1<<l for l in ls)
    out['mask_hex']=f'{mask:0100x}'
    out['mask_le_hex']=mask.to_bytes(50,'little').hex()
    out['sha256']=hashlib.sha256(json.dumps(ls).encode()).hexdigest()
    out['valid']=bool(out['distinct'] and out['size100'] and out['loads_exact2'] and out['c4_free'] and out['triangle_free'] and out['anchors_present'])
    out['lines']=ls
    return out

if __name__=='__main__':
    if len(sys.argv)>1 and len(sys.argv[1])==100:
        m=int(sys.argv[1],16); ls=[i for i in range(400) if (m>>i)&1]
    else:
        data=json.loads(Path(sys.argv[1]).read_text()); ls=data.get('lines',data.get('selected_lines'))
    r=validate(ls)
    print(json.dumps({k:v for k,v in r.items() if k!='lines'},indent=1))
