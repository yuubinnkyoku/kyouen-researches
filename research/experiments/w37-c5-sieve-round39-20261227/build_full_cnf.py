import sys,time,json,collections
from pathlib import Path
sys.path.insert(0,'scratch/c5-sieve-round39'); import common
HERE=Path('scratch/c5-sieve-round39').resolve()
t0=time.time()
V=common.ANCHOR+[l for i in range(5) for l in common.E[i]]+common.F0
c4=common.c4_induced_in(V); print('c4 candidates',len(c4),'t',round(time.time()-t0,2),flush=True)
# save
import numpy as np
np.save(HERE/'c4_candidates.npy',np.array(c4,dtype=np.uint16))
free=[l for i in range(5) for l in common.E[i]]+common.F0
assert len(free)==340 and len(set(free))==340
vmap={l:i+1 for i,l in enumerate(free)}
aset=set(common.ANCHOR)
clauses=[]; kinds=collections.Counter()
# groups exactly one
for g in common.GROUPS:
 ids=[vmap[l] for l in g['members']]
 for i in range(len(ids)):
  for j in range(i+1,len(ids)): clauses.append([-ids[i],-ids[j]]); kinds['group_amo']+=1
 clauses.append(ids); kinds['group_alo']+=1
# Q point exact2
anchor_pts=set()
for a in common.ANCHOR: anchor_pts.update(map(int,common.lines[a]))
Qpts=[p for p in range(400) if p not in anchor_pts]
assert len(Qpts)==365
ds=collections.Counter()
for p in Qpts:
 inc=[vmap[l] for l in free if p in common.lines[l]]
 ds[len(inc)]+=1
 for i in range(len(inc)):
  for j in range(i+1,len(inc)):
   for k in range(j+1,len(inc)): clauses.append([-inc[i],-inc[j],-inc[k]]); kinds['q_amo2']+=1
 # at least 2: for each omitted variable, clause of all others
 for omit in range(len(inc)):
  clauses.append([inc[j] for j in range(len(inc)) if j!=omit]); kinds['q_alo2']+=1
# C4 clauses simplified: anchor true removed
for quad in c4:
 lits=[-vmap[l] for l in quad if l not in aset]
 if len(lits)==0: raise RuntimeError('anchor-only c4')
 # all free vars correspond allowed; no fixed0 in quad
 clauses.append(lits); kinds['c4']+=1
print('Q incident degrees',dict(sorted(ds.items())),'kinds',kinds,'total clauses',len(clauses),'t',round(time.time()-t0,2),flush=True)
path=HERE/'cnf_full_anchor.cnf'
with open(path,'w',encoding='ascii',newline='\n') as f:
 f.write(f'p cnf {len(free)} {len(clauses)}\n')
 buf=[]; n=0
 for cl in clauses:
  buf.append(' '.join(map(str,cl))+' 0\n'); n+=1
  if len(buf)>=20000: f.write(''.join(buf)); buf.clear()
 if buf:f.write(''.join(buf))
assert n==len(clauses)
meta=dict(nvars=len(free),nclauses=len(clauses),kinds=dict(kinds),q_degrees=dict(sorted(ds.items())),bytes=path.stat().st_size,elapsed=round(time.time()-t0,2),free_lines=free,c4_count=len(c4))
(HERE/'full_cnf_meta.json').write_text(json.dumps(meta,indent=2)+'\n')
print('wrote',path,path.stat().st_size,flush=True)
