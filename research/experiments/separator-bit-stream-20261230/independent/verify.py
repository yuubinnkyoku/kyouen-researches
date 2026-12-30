import json,sys
from functools import cache
from itertools import combinations

def audit(n,E):
 full=(1<<n)-1;adj=[0]*n
 for a,b in combinations(range(n),2):
  if (1<<a|1<<b) not in E:adj[a]|=1<<b;adj[b]|=1<<a
 def legal(s):return not any(s&e==e for e in E)
 values={}
 def sg(s):
  if s in values:return values[s]
  a={sg(s|1<<v) for v in range(n) if not s>>v&1 and legal(s|1<<v)};g=0
  while g in a:g+=1
  values[s]=g;return g
 root=sg(0);states=list(values)
 def comp(U):
  out=[]
  while U:
   C=0;front=U&-U
   while front:
    C|=front;U&=~front
    N=0
    for i in range(n):
     if front>>i&1:N|=adj[i]
    front=N&U
   out.append(C)
  return out
 def cnt(S,K,comps):
  b=sum(s&~K==0 for s in S)
  ext=[sum(bool(s&C) and s&~(K|C)==0 for s in S) for C in comps]
  assert b+sum(ext)==len(S)
  return b,max(ext,default=0)
 candidates=[]
 for K in sorted(set(adj)):
  comps=comp(full&~K)
  if len(comps)<2:continue
  b=max((K|C).bit_count() for C in comps);dense=sum(1<<(K|C).bit_count() for C in comps)
  candidates.append((K,comps,b,dense))
 assert candidates
 def select(rank):
  s=states if rank is None else [x for x in states if x.bit_count()<=rank]
  return min(candidates,key=lambda c: (sum(cnt(s,c[0],c[1])),c[2],c[3],c[0]))
 def validate(c):
  K,comps,_,_=c;B=[s for s in states if s&~K==0];was={s:False for s in B};witness={}
  for C in comps:
   D={}
   for s in sorted((s for s in states if s&C and s&~(K|C)==0),key=int.bit_count,reverse=True):
    options=[s|1<<i for i in range(n) if not s>>i&1 and (K|C)>>i&1 and legal(s|1<<i)]
    D[s]=any(not D[t] for t in options);assert D[s]==bool(values[s])
   for s in B:
    for v in range(n):
     if C>>v&1 and legal(s|1<<v) and not D[s|1<<v]:was[s]=True;witness[s]=v;break
  assert all(legal(s|1<<v) and not values[s|1<<v] for s,v in witness.items())
  boundary={}
  for s in sorted(B,key=int.bit_count,reverse=True):
   boundary[s]=was[s] or any(not boundary[s|1<<i] for i in range(n) if K>>i&1 and not s>>i&1 and legal(s|1<<i))
   assert boundary[s]==bool(values[s])
  b,ext=cnt(states,K,comps)
  return dict(peak=b+ext,boundary=b,ext=ext,witness=len(witness),K=K)
 dense=min(candidates,key=lambda c:(c[2],c[3],c[0]))
 return dict(n=n,raw=len(states),dense=validate(dense),pair=validate(select(2)),triple=validate(select(3)),oracle=validate(select(None)),root=root)
if __name__=='__main__':
 cases=[list(map(int,x.split())) for x in open(sys.argv[1]).read().splitlines()[1:]]
 rows=[]
 for suite,n,m,*E in cases:assert len(E)==m;rows.append(dict(suite=suite,**audit(n,E)))
 out=dict(rows=rows,raw=sum(x['raw'] for x in rows),peak={a:sum(x[a]['peak'] for x in rows) for a in ('dense','pair','triple','oracle')},boundary_oracle=sum(x['oracle']['boundary'] for x in rows),witness_oracle=sum(x['oracle']['witness'] for x in rows))
 print(json.dumps(out,indent=2))
