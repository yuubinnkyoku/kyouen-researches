import sys,json
from functools import cache
from itertools import combinations

def audit(n,edges):
 full=(1<<n)-1
 adj=[0]*n
 for a,b in combinations(range(n),2):
  if (1<<a|1<<b) not in edges:adj[a]|=1<<b;adj[b]|=1<<a
 left=full;order=[];forward=[]
 while left:
  v=min((v for v in range(n) if left>>v&1),key=lambda v:((adj[v]&left).bit_count(),v))
  order.append(v);left^=1<<v;forward.append(adj[v]&left)
 offsets=[];cap=1
 for F in forward:offsets.append(cap);cap+=1<<F.bit_count()
 def index(S):
  if not S:return 0
  k=next(k for k,v in enumerate(order) if S>>v&1)
  cats=[x for x in range(n) if forward[k]>>x&1]
  assert S&~(forward[k]|1<<order[k])==0
  return offsets[k]+sum((S>>x&1)<<i for i,x in enumerate(cats))
 D=[None]*cap; buckets=[[] for _ in range(n+1)];buckets[0].append(0)
 for k,v in enumerate(order):
  F=forward[k];S=F
  while True:
   T=S|1<<v
   if not any(T&e==e for e in edges):buckets[T.bit_count()].append(T)
   if not S:break
   S=(S-1)&F
 def mex(vals):
  g=0
  while g in vals:g+=1
  return g
 @cache
 def raw(S):return mex({raw(S|1<<v) for v in range(n) if not S>>v&1 and not any((S|1<<v)&e==e for e in edges)})
 for row in reversed(buckets):
  for S in row:
   children={D[index(S|1<<v)] for v in range(n) if not S>>v&1 and not any((S|1<<v)&e==e for e in edges)}
   assert None not in children
   D[index(S)]=mex(children);assert D[index(S)]==raw(S)
 assert sum(v is not None for v in D)==raw.cache_info().currsize
 return dict(n=n,deg=max((x.bit_count() for x in forward),default=0),cap=cap,dense=1<<n,safe=raw.cache_info().currsize,root=D[0])
if __name__=='__main__':
 data=[list(map(int,x.split())) for x in open(sys.argv[1]).read().splitlines()[1:]]
 rows=[]
 for suite,n,m,*edges in data:
  assert len(edges)==m;rows.append(dict(suite=suite,**audit(n,edges)))
 print(json.dumps(rows,indent=2))
