from itertools import combinations,permutations
from collections import Counter
U=[(5,0),(0,5),(-5,0),(3,4),(-3,4),(0,-5)]
per=[(p,(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])) for p in permutations(range(4))]
def go(L):
 P=[(i,u) for i in range(L) for u in U[:4+i%3]]
 polys=[]
 for Q in combinations(P,4):
  d=Counter()
  for perm,v in per:
   e=[0]*L
   for (i,(x,y)),j in zip(Q,perm):
    e[i]+=(1,1,2,0)[j];v*=(x,y,25,1)[j]
   d[tuple(e)]+=v
  polys.append({k:v for k,v in d.items() if v})
 ds=[p for p in polys if p];R=[]
 for i in range(L):
  for r in range(1,L+4*len(polys)+1):
   if r in R:continue
   nd=[]
   for p in ds:
    t=Counter()
    for e,v in p.items():t[e[1:]]+=v*r**e[0]
    t={k:v for k,v in t.items() if v}
    if not t:break
    nd.append(t)
   else:R.append(r);ds=nd;break
  else:raise ValueError
 for Q,p in zip(combinations(P,4),polys):
  rows=[(R[i]*x,R[i]*y,25*R[i]**2,1) for i,(x,y) in Q]
  from math import prod
  det=sum(s*prod(row[j] for row,j in zip(rows,perm)) for perm,s in per)
  assert bool(det)==bool(p)
 print(R,len(polys),sum(not p for p in polys))
for L in [3,4,5]:go(L)
