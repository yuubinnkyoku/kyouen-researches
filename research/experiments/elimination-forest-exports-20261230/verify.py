import sys,json
from functools import cache
from itertools import combinations
from random import Random

def subsets(M):
 x=M
 while True:
  yield x
  if not x:break
  x=(x-1)&M

def eliminate(n,E):
 A=[0]*n
 for u,v in combinations(range(n),2):
  if ((1<<u)|(1<<v)) not in E:A[u]|=1<<v;A[v]|=1<<u
 U=(1<<n)-1;order=[];K={}
 while U:
  def score(v):
   N=A[v]&U; L=[i for i in range(n) if N>>i&1]
   return (sum(not (A[i]>>j&1) for i,j in combinations(L,2)),len(L),v)
  v=min((i for i in range(n) if U>>i&1),key=score)
  K[v]=A[v]&U;order.append(v);U^=1<<v
  for i in range(n):
   if K[v]>>i&1:A[i]|=K[v]^(1<<i)
 rank={v:i for i,v in enumerate(order)}
 children={i:[] for i in range(n+1)}
 for v in order:
  p=min((i for i in range(n) if K[v]>>i&1),key=rank.get,default=n)
  assert p==n or K[v]&~(K[p]|1<<p)==0
  children[p].append(v)
 return K,children,rank

def solve(n,E,check=True):
 legal=lambda x: all(x&e!=e for e in E)
 K,children,rank=eliminate(n,E)
 @cache
 def raw(x):
  s={raw(x|1<<i) for i in range(n) if not x>>i&1 and legal(x|1<<i)}
  return next(i for i in range(n+1) if i not in s)
 @cache
 def raw_tree(v):
  return (1<<v if v<n else 0)|sum(raw_tree(c) for c in children[v])
 N=0; widths=[]; boundary_slots=0; peak=0;live=0
 # SG sets represented by Python integers as nimber bitsets.
 def visit(v):
  nonlocal N,boundary_slots,peak,live
  B=(K[v]|1<<v) if v<n else 0
  cs=sorted(children[v],key=lambda c:raw_tree(c).bit_count(),reverse=True)
  # Heavy child first, before allocating a parent table; only light-edge
  # descent retains an ancestor table.
  first=visit(cs[0]) if cs else {}
  exports={x:0 for x in subsets(B) if legal(x)}
  live+=len(exports);peak=max(peak,live)
  for x,g in first.items():exports[x]|=g
  live-=len(first);del first
  for c in cs[1:]:
   D=visit(c)
   for x,g in D.items():exports[x]|=g
   live-=len(D);del D
  if v<n:
   b=1<<v; vals={}
   for x in sorted((s for s in exports if s&b),reverse=True):
    g=exports[x]
    for i in range(n):
     t=x|1<<i
     if not x>>i&1 and t in vals:g|=1<<vals[t]
    z=0
    while g>>z&1:z+=1
    vals[x]=z;N+=1
    if check:assert z==raw(x)
    exports[x^b]|=1<<z
   # Count both tables at maximum, before deleting owned states.
   peak=max(peak,live+len(vals))
   for x in vals:del exports[x]
   live-=len(vals)
   if check:
    for x,g in exports.items():
     expect=0
     for i in range(n):
      if raw_tree(v)>>i&1 and legal(x|1<<i):expect|=1<<raw(x|1<<i)
     assert g==expect
  boundary_slots+=len(exports)
  return exports
 R=visit(n);assert live==len(R)==1; E0=R[0]; z=0
 while E0>>z&1:z+=1
 if check: assert z==raw(0);assert N+1==raw.cache_info().currsize
 return dict(n=n,states=N+1,width=max((x.bit_count() for x in K.values()),default=0),dense=sum(1<<(x.bit_count()+1) for x in K.values()),boundary_slots=boundary_slots,peak=peak,root=z)
if __name__=='__main__':
 rows=[]
 for l in open(sys.argv[1]).read().splitlines()[1:]:
  _,n,m,*E=map(int,l.split());rows.append(solve(n,E))
 print(json.dumps(rows,indent=2))
 print('sum', {k:sum(x[k] for x in rows) for k in ['states','dense','boundary_slots','peak']})
 r=Random(20261230)
 for n in range(1,10):
  for _ in range(20):
   E=[sum(1<<i for i in c) for k,p in [(2,.4),(3,.12)] for c in combinations(range(n),k) if r.random()<p]
   solve(n,E)
 print('180 random pair/triple games pass')
 # path safe graph, not asserted geometrically realizable
 for n in [10,30,100,300]:
  E=[(1<<i)|(1<<j) for i,j in combinations(range(n),2) if j!=i+1]
  # avoid recursion depth / giant independent raw on large cases
  ans=solve(n,E,check=n<=30)
  assert ans['root']==0 and ans['states']==2*n
  print('path',ans)
