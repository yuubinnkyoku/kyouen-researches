import itertools, collections, json, time, sys
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
lines=np.load(HERE/'lines400.npy')
A=np.fromfile(HERE/'adj_400x7.u64',dtype='<u8').reshape(400,7)
adj=[sum(int(A[i,w])<<(64*w) for w in range(7)) for i in range(400)]
ANCHOR=[0,7,301,58,8]
SAT=[0,103,260,8,1]
ANCHOR_SET=set(ANCHOR); SAT_SET=set(SAT)
ALLOWED=[l for l in range(400) if l not in ANCHOR_SET and not (set(map(int,lines[l]))&SAT_SET)]
E=[[l for l in ALLOWED if ((adj[a]>>l)&1) and all(not ((adj[ANCHOR[j]]>>l)&1) for j in range(5) if j!=i)] for i,a in enumerate(ANCHOR)]
UNION_E=set().union(*map(set,E))
MULTI=[l for l in ALLOWED if l not in UNION_E and any((adj[a]>>l)&1 for a in ANCHOR)]
F0=[l for l in ALLOWED if all(not ((adj[a]>>l)&1) for a in ANCHOR)]
assert len(UNION_E)==155 and len(MULTI)==25 and len(F0)==185 and len(ALLOWED)==365
assert set(UNION_E)|set(MULTI)|set(F0)==set(ALLOWED)
assert set(UNION_E)&set(MULTI)==set() and set(UNION_E)&set(F0)==set() and set(MULTI)&set(F0)==set()
# E partition by anchor point; list groups
GROUPS=[]; CLiques={}
for i,a in enumerate(ANCHOR):
 d=collections.defaultdict(list)
 for l in E[i]:
  inter=set(map(int,lines[a]))&set(map(int,lines[l])); assert len(inter)==1
  p=inter.pop(); assert p not in SAT_SET
  d[p].append(l)
 for p,v in sorted(d.items()):
  v=sorted(v); assert len(v) in (5,6)
  GROUPS.append(dict(i=i,p=p,size=len(v),members=v))
 CLiques[i]=dict(d)
assert len(GROUPS)==30
# adjacency list of line indices calc
nbr=[[j for j in range(400) if j!=i and ((adj[i]>>j)&1)] for i in range(400)]
common=[None]*400
for i in range(400):
 ci=adj[i]
 common[i]=[j for j in range(i+1,400) if not ((ci>>j)&1) and (ci.bit_count()>0)]
# Better common neighbors bit intersection
def common_nbrs(a,b): return [x for x in range(400) if x!=a and x!=b and ((adj[a]>>x)&1) and ((adj[b]>>x)&1)]

def all_c4():
 t=time.time(); seen=set()
 for a in range(400):
  for b in range(a+1,400):
   if (adj[a]>>b)&1: continue
   c=adj[a]&adj[b]
   ns=[]
   while c:
    lsb=c&-c; ns.append(lsb.bit_length()-1); c-=lsb
   assert len(ns)==8
   for u,v in itertools.combinations(ns,2):
    quad=tuple(sorted((a,b,u,v)))
    seen.add(quad)
 print('c4 generated',len(seen),'time',round(time.time()-t,2),flush=True)
 return sorted(seen)

def c4_induced_in(V):
 """all 4-subsets of V inducing C4; V sorted list; returns tuples."""
 V=list(V); vset=set(V); out=[]
 # generate via opposite pairs in V and common neighbors in V
 for ia,a in enumerate(V):
  for b in V[ia+1:]:
   if (adj[a]>>b)&1: continue
   c=adj[a]&adj[b]
   ns=[]
   while c:
    lsb=c&-c; ns.append(lsb.bit_length()-1); c-=lsb
   # keep u<v both in V maybe ns sorted; each quad counted twice
   ns=[u for u in ns if u in vset]
   for u,v in itertools.combinations(ns,2):
    out.append(tuple(sorted((a,b,u,v))))
 assert len(out)%2==0
 uniq=sorted(set(out))
 assert len(uniq)==len(out)//2
 return uniq

def load_vector(P):
 loads=[0]*400
 for l in P:
  for p in lines[l]: loads[int(p)]+=1
 return loads

def c4count_in(P):
 S=set(P); cnt=0
 for a,b in itertools.combinations(P,2):
  if (adj[a]>>b)&1: continue
  ns=[u for u in S if u!=a and u!=b and ((adj[a]>>u)&1) and ((adj[b]>>u)&1)]
  cnt+=len(ns)*(len(ns)-1)//2
 return cnt

def verify_cover(P, verbose=False):
 P=list(map(int,P)); ok=True; errs=[]
 if len(P)!=100 or len(set(P))!=100: ok=False; errs.append('not100distinct')
 if not set(P)>=ANCHOR_SET: ok=False; errs.append('anchor_missing')
 loads=load_vector(P)
 if any(x!=2 for x in loads): ok=False; errs.append('loads_not2 '+str(dict(collections.Counter(loads))))
 # c4 via opposite pair
 c4=c4count_in(P)
 if c4: ok=False; errs.append('c4='+str(c4))
 # triangles (concurrent triples)
 tri=0
 for l in P:
  for p in lines[l]:
   sel=[x for x in P if p in lines[x]]
   if len(sel)>2: tri+=1; break
 if tri: ok=False; errs.append('load>2')
 # outside known six automatic if C4-free: known C4 counts 412,292,342>0
 return ok,dict(errs=errs,c4=c4,loads=dict(collections.Counter(loads)))
