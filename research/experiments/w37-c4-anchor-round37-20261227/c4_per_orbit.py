import json,time,numpy as np
from pathlib import Path
from collections import defaultdict,Counter
ROOT=Path('.').resolve()
raw=np.fromfile('scratch/cycle-anchor-round37/adj_400x7.u64',dtype='<u8').reshape(400,7)
adj=[sum(int(raw[i,w])<<(64*w) for w in range(7)) for i in range(400)]
closure=json.loads((ROOT/'research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())['mask_hex']
rows=(ROOT/'research/experiments/w37-full-known-orbit-round36-20261227/out/union_membership_49191.tsv').read_text().splitlines()
cols=['O1','O2','O3','O4','O5','O6']; by=defaultdict(Counter); vals=defaultdict(list); t0=time.time()
for idx,h in enumerate(closure):
    m=int(h,16); r=rows[idx+1].split('\t'); bits=[int(x) for x in r[2:8]]; orb=cols[bits.index(1)]
    vs=[l for l in range(400) if m>>l&1]
    c4=0
    for i,u in enumerate(vs):
        for v in vs[i+1:]:
            cm=(adj[u]&adj[v]&m).bit_count()
            if not (adj[u]>>v&1):
                c4+=cm*(cm-1)//2
    assert c4%2==0
    c4//=2
    by[orb][c4]+=1; vals[orb].append(c4)
print('elapsed',round(time.time()-t0,2))
for orb in cols:
    print(orb,'hist',dict(by[orb]),'mean',sum(vals[orb])/len(vals[orb]),'range',min(vals[orb]),max(vals[orb]))
sizes={'O1':8643600,'O2':8643600,'O3':8643600,'O4':34574400,'O5':8643600,'O6':34574400}
num=sum(sizes[o]*sum(vals[o]) for o in cols); den=10080*960400
print('total completions estimate (literal-average weighted) =',num/den,'numerator',num)
for o in cols:
    avg=sum(vals[o])/len(vals[o]); print(o,'contribution',sizes[o]*avg/960400)
json.dump({o:{'hist':dict(by[o]),'mean':sum(vals[o])/len(vals[o]),'min':min(vals[o]),'max':max(vals[o])} for o in cols},open('scratch/c4-anchor-round37/c4_per_orbit.json','w'),indent=1)
