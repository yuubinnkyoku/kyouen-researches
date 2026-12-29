from itertools import combinations
from functools import cache
from math import gcd,lcm
import json
def run(n,m,h):
 L=lcm(n,m);g=gcd(n,m)
 c=next(i for i in range(0,L,L//n) if (i-h)%(L//m)==0)
 def layer(k,z):
  s=k//g;t=((c-z)//(L//k))%k
  reps=[r for r in range(s) if r<(t-r)%s][:3]
  keep={i for i in range(k) if (2*i-t)%s==0 or min(i%s,(t-i)%s) in reps}
  def states(K):
   return [(sum(1<<x for x in a),{((x+y)*(L//k)+z)%L for x,y in combinations(a,2)}) for d in range(4) for a in combinations(K,d)]
  return states(range(k)),states(sorted(keep)),len(keep)
 A,a,k=layer(n,0);B,b,l=layer(m,h)
 def table(A,B):
  safe={x<<m|y for x,i in A for y,j in B if not i&j};G={}
  for p in sorted(safe,reverse=True):
   S={G[q] for i in range(n+m) if (q:=p|1<<i) in G};v=0
   while v in S:v+=1
   G[p]=v
  return G
 full=table(A,B);small=table(a,b);assert all(full[x]==y for x,y in small.items())
 return [n,m,h,k,l,len(full),len(small),full[0]]
print(json.dumps([run(n,m,h) for n,m in [(8,9),(5,12),(3,16),(8,14)] for h in range(2)]))
