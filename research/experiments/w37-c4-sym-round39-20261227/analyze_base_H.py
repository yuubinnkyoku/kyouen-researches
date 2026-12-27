import json, collections, numpy as np
st=json.load(open('anchor_stats.json')); cand=st['cand']; j={l:i for i,l in enumerate(cand)}
Hc=np.fromfile('Hcand_144x372.u16',dtype='<u2').reshape(144,372)
rows=[l.strip().split('\t') for l in open('base_out.tsv') if l.strip()]
def residual(hx):
    m=int(hx,16); return frozenset(j[l] for l in cand if (m>>l)&1)
orbit_sizes=collections.Counter(); orbits=collections.defaultdict(list); stab_hist=collections.Counter()
for idx,row in enumerate(rows):
    S=residual(row[1])
    stab=[h for h in range(144) if all(int(Hc[h,x]) in S for x in S)]
    os=144//len(stab); orbit_sizes[os]+=1; stab_hist[len(stab)]+=1
    canon=min(tuple(sorted(int(Hc[h,x]) for x in S)) for h in range(144))
    orbits[canon].append(idx)
print('raw solutions',len(rows))
print('orbit size distribution',dict(orbit_sizes))
print('stabilizer order distribution',dict(stab_hist))
print('distinct H-orbits',len(orbits),'multiplicity hist',dict(collections.Counter(len(v) for v in orbits.values())))
raw_covered=sum(144//next(s for s in [0]) if False else 0 for _ in [])
# weight of each distinct orbit from representative stabilizer
weights=[]
for canon,idxs in orbits.items():
    S=residual(rows[idxs[0]][1]); stab=sum(1 for h in range(144) if all(int(Hc[h,x]) in S for x in S)); weights.append(144//stab)
print('raw solutions in union of seen H-orbits',sum(weights))
print('H-orbits with >1 emitted member',sum(1 for v in orbits.values() if len(v)>1))
