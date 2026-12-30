from itertools import combinations,product,permutations
from math import gcd,isqrt
from functools import reduce
from fractions import Fraction as F

def det(rows):
 n=len(rows)
 return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*prod(rows[i][p[i]] for i in range(n)) for p in permutations(range(n)))
from math import prod
def norm(v):
 d=reduce(gcd,v)
 if not d:return tuple(v)
 v=tuple(x//d for x in v)
 return v if next(x for x in v if x)>0 else tuple(-x for x in v)
def cross(u,v):
 a,b,c=u;d,e,f=v;return norm((b*f-c*e,c*d-a*f,a*e-b*d))
def dot(u,v):return sum(a*b for a,b in zip(u,v))
def coeff(q):return norm(tuple(det([[1,x,y,z(x,y)] for x,y in q]) for z in (lambda x,y:x*x,lambda x,y:2*x*y,lambda x,y:y*y)))
def verify(Q,vs,G):
 a,b,c=G;D=a*c-b*b
 # Explicit rational square Gram up to scale: A=[[a,b],[0,sqrt(D)]]; A^T A=aG.
 A=((a,b),(0,isqrt(D)))
 got=set()
 for q,v in Q:
  d=det([[1,X,Y,X*X+Y*Y] for x,y in q for X,Y in [(A[0][0]*x+A[0][1]*y,A[1][1]*y)]])
  assert (d==0)==(dot(v,G)==0)
  if v!=(0,0,0) and d==0:got.add(v)
 assert got=={v for v in vs if dot(v,G)==0}
 return frozenset(got)
for n in [2,3]:
 Q=[(q,coeff(q)) for q in combinations(product(range(n),repeat=2),4)]
 vs=sorted({v for q,v in Q if any(v)})
 rank2=set(); pos=0; rejected=0
 for G in {cross(u,v) for u,v in combinations(vs,2)}:
  a,b,c=G;D=a*c-b*b
  if a<=0 or D<=0:continue
  pos+=1
  if isqrt(D)**2!=D:rejected+=1;continue
  pattern=verify(Q,vs,G)
  assert len(pattern)>=2
  rank2.add(pattern)
 observed=set()
 for A in product(range(-2,3),repeat=4):
  a,b,c,d=A
  if a*d==b*c:continue
  G=norm((a*a+c*c,a*b+c*d,b*b+d*d))
  P=frozenset(v for v in vs if dot(v,G)==0)
  if P in observed:continue
  assert verify(Q,vs,G)==P
  if len(P)>=2:assert P in rank2
  observed.add(P)
 print(n,'h',len(vs),'positive_rank2',pos,'square_obstructed',rejected,'realizable_rank2',len(rank2),'smallA_rank1',sum(len(p)==1 for p in observed),'smallA_observed',len(observed))
# Exhaustive rank-one predicate via intersecting diagonal pairs and Gaussian norm.
def vec(a,b):return tuple(x-y for x,y in zip(a,b))
def det2(u,v):return u[0]*v[1]-u[1]*v[0]
def ratio(q):
 for i in range(1,4):
  p,r=q[0],q[i];s,t=[q[j] for j in range(1,4) if j!=i]
  u,v,w=vec(r,p),vec(t,s),vec(s,p);D=det2(u,v)
  if not D:continue
  x,y=F(det2(w,v),D),F(det2(w,u),D)
  if 0<x<1 and 0<y<1:
   # p,r = -x*u,(1-x)*u and s,t = -y*v,(1-y)*v
   return y*(1-y)/(x*(1-x))
 return None
def norm_pred(r):
 if r is None:return False
 z=r.numerator*r.denominator
 p=2
 while p*p<=z:
  e=0
  while z%p==0:z//=p;e+=1
  if p%4==3 and e%2:return False
  p+=1
 return z%4!=3
Q=[(q,coeff(q)) for q in combinations(product(range(3),repeat=2),4)]
by={}
for q,v in Q:
 if not any(v):continue
 by.setdefault(v,set()).add(norm_pred(ratio(q)))
assert all(len(s)==1 for s in by.values())
possible={v for v,s in by.items() if True in s}
small={next(iter(p)) for p in observed if len(p)==1}
assert small<=possible
print('3x3 rank1_predicate',len(possible),'smallA_missing',len(possible-small),'complete_pattern_count',1+len(possible)+len(rank2))
