from itertools import permutations,combinations,product
from collections import Counter
# All directions have norm 5. Sparse determinant expansion groups monomials.
U=[(5,0),(-5,0),(0,5),(0,-5),(3,4),(-3,4)]
def zero(P):
 d=Counter()
 for p in permutations(range(4)):
  e=[0]*4; v=(-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
  for (k,(x,y)),j in zip(P,p):
   e[k]+=(1,1,2,0)[j];v*=(x,y,25,1)[j]
  d[tuple(e)]+=v
 return not any(d.values())
def parallel(a,b):return a[0]*b[1]==a[1]*b[0]
for groups in [(2,1,1),(1,1,1,1)]:
 count=bad=0
 for T in product(*(combinations(U,k) for k in groups)):
  P=[(i,u) for i,X in enumerate(T) for u in X]
  z=zero(P);assert z==all(parallel(P[0][1],u) for _,u in P)
  count+=1;bad+=z
 print(groups,count,bad)
