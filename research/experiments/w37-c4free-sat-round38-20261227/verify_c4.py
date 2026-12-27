#!/usr/bin/env python3
"""Independent Python verification of adjacency/triangles/C4 tuples/count.
Reads only scratch files, writes c4_verify.json in this scratch dir."""
import json,time
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
t0=time.time()
A=np.fromfile(HERE/'adj_400x7.u64',dtype='<u8').reshape(400,7)
adj=[sum(int(A[i,w])<<(64*w) for w in range(7)) for i in range(400)]
lines=np.load(HERE/'lines400.npy')
through=[[] for _ in range(400)]
for li,L in enumerate(lines):
    for p in L: through[int(p)].append(li)
# independent adjacency from geometry
adj2=[0]*400
for p in range(400):
    t=through[p]
    for l in t: adj2[l]|=sum(1<<q for q in t if q!=l)
assert adj==adj2
assert all(a.bit_count()==56 and (a>>i)&1==0 for i,a in enumerate(adj))
# independent count using opposite nonedge pairs: each C4 has 2 nonedge pairs
nonedges=[(b,c) for b in range(400) for c in range(b+1,400) if not ((adj[b]>>c)&1)]
assert len(nonedges)==68600
events=0; tuples_by_pairs=set()
for b,c in nonedges:
    common=adj[b]&adj[c]
    nb=[]
    x=common
    while x:
        lb=x&-x; v=lb.bit_length()-1; x^=lb; nb.append(v)
    for ii in range(len(nb)):
        a=nb[ii]
        for jj in range(ii+1,len(nb)):
            d=nb[jj]
            if (adj[a]>>d)&1: continue
            events+=1
            # canonical tuple
            tuples_by_pairs.add(tuple(sorted((a,b,c,d))))
assert events==1920800,events
assert len(tuples_by_pairs)==960400,len(tuples_by_pairs)
# read C++ tuples and check exact equality as sets and induced-C4 property
C4=np.fromfile(HERE/'c4_tuples.u16',dtype='<u2').reshape(-1,4)
assert C4.shape==(960400,4)
tuples_cpp=set(map(tuple,C4.tolist()))
assert tuples_cpp==tuples_by_pairs
for t in C4[:2000]:
    a,b,c,d=map(int,t)
    assert len({a,b,c,d})==4 and 0<=a<b<c<d<400
    S=[a,b,c,d]
    degs=[sum(1 for v in S if v!=u and ((adj[u]>>v)&1)) for u in S]
    assert sorted(degs)==[2,2,2,2]
    # connected => C4; exactly 4 edges, 2 nonedges (opposites)
    assert sum(degs)//2==4
# triangle census independently
tris=0
for a in range(400):
    nb=[b for b in range(a+1,400) if (adj[a]>>b)&1]
    for ii,b in enumerate(nb):
        common=adj[a]&adj[b]
        for c in nb[ii+1:]:
            if (common>>c)&1:
                tris+=1
                assert set(map(int,lines[a]))&set(map(int,lines[b]))&set(map(int,lines[c]))
assert tris==22400
out=dict(c4_count_cpp=int(C4.shape[0]),c4_count_python_pairs=len(tuples_by_pairs),
         events=int(events),events_equals_2c4=(events==2*len(tuples_by_pairs)),
         cpp_set_equals_python_set=True,all_tuples_unique=True,
         sampled_induced_check=2000,triangles=tris,nonedges=len(nonedges),
         adj_symmetric_degree56=True,adj_matches_geometry=True,elapsed_s=round(time.time()-t0,3))
(HERE/'c4_verify.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
