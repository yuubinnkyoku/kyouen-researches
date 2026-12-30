"""Exact independent certificate for all pairwise disjoint line intersections."""
from itertools import combinations, permutations
from math import gcd
from functools import reduce
P=[(980,198),(317,943),(-661,750),(-981,-198),(-318,-944),(663,-752)]
def det(rows):
 n=len(rows);total=0
 for p in permutations(range(n)):
  sign=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
  prod=sign
  for i,j in enumerate(p):prod*=rows[i][j]
  total+=prod
 return total
def quad(T):
 return det([[x*x+y*y,x,y,1] for x,y in T])
def poly(T):
 q0,qp,qm=(quad([*T,(t,0)]) for t in [0,1,-1])
 A=(qp+qm-2*q0)//2;B=(qp-qm)//2;C=q0
 assert 2*A==qp+qm-2*q0 and 2*B==qp-qm
 assert quad([*T,(7,0)])==49*A+7*B+C
 h=reduce(gcd,[A,B,C]);return (A//h,B//h,C//h)
polys=[]
for I in combinations(range(len(P)),3):
 T=[P[i] for i in I];assert det([[x,y,1] for x,y in T])
 p=poly(T);a,b,c=p;assert a and b*b-4*a*c>0
 polys.append((I,p))
assert all(quad(Q)!=0 for Q in combinations(P,4))
assert all(y!=0 for x,y in P)
for (I,p),(J,q) in combinations(polys,2):
 a,b,c=p;d,e,f=q;res=det([[a,b,c,0],[0,a,b,c],[d,e,f,0],[0,d,e,f]])
 assert res!=0,(I,J)
print("fixed",P)
print("circles",len(polys),"all discriminants positive; pairwise nonzero resultant checks",len(list(combinations(polys,2))),"critical locations",2*len(polys))
for I,p in polys:
 a,b,c=p;print(I,p,b*b-4*a*c)
