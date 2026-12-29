"""Two concentric polygons, coprime orders; compare SG on every safe subset."""
from functools import lru_cache
from itertools import combinations,product
import math,json
def run(n,m,h):
 L=n*m
 def masks(k):
  return [sum(1<<i for i in v) for a in range(4) for v in combinations(range(k),a)]
 layers=[masks(k) for k in (n,m)]
 # direct chord normal arithmetic modulo pi, without orbit compression
 def labels(s,k,mult,shift):
  return {(mult*(i+j)+shift)%L for i,j in combinations([a for a in range(k) if s>>a&1],2)}
 la=[{s:labels(s,k,L//k,z) for s in layer} for layer,k,z in zip(layers,(n,m),(0,h))]
 safe={(a,b) for a,b in product(*layers) if la[0][a].isdisjoint(la[1][b])}
 def mex(x):
  v=0
  while v in x:v+=1
  return v
 g={}
 for a,b in sorted(safe,key=lambda p:-sum(i.bit_count() for i in p)):
  g[a,b]=mex({g[k] for i in range(n+m) if (k:=((a|1<<i,b) if i<n else (a,b|1<<(i-n)))) in g})
 c=next(j for j in range(0,L,m) if (j-h)%n==0)
 def key(k,s,t):
  fix=sum(1<<i for i in range(k) if (2*i-t)%k==0)
  pairs=[(i,(t-i)%k) for i in range(k) if i<(t-i)%k]
  ds=sum(bool(s>>i&1 and s>>j&1) for i,j in pairs)
  f=(s&fix).bit_count()
  return (f,s.bit_count()-f-2*ds,ds), (fix.bit_count(),len(pairs))
 def succ(p,cap):
  f,u,d=p;F,P=cap
  if f+u+2*d>=3:return
  if f<F:yield f+1,u,d
  if u+d<P:yield f,u+1,d
  if u:yield f,u-1,d+1
 cap=[key(k,0,t)[1] for k,t in [(n,c//m),(m,(c-h)//n)]]
 @lru_cache(None)
 def Q(a,b):
  return mex({Q(v,b) for v in succ(a,cap[0]) if not v[2]*b[2]}|{Q(a,v) for v in succ(b,cap[1]) if not v[2]*a[2]})
 A={s:key(n,s,c//m)[0] for s in layers[0]};B={s:key(m,s,(c-h)//n)[0] for s in layers[1]}
 assert all(Q(A[a],B[b])==v for (a,b),v in g.items())
 return [n,m,h,len(g),Q.cache_info().currsize,g[0,0]]
print(json.dumps([run(n,m,h) for n,m in combinations(range(3,10),2) if math.gcd(n,m)==1 for h in range(2)]))
