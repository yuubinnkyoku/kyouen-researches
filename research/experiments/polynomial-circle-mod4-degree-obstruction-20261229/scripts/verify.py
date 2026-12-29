from itertools import combinations_with_replacement,product
from collections import Counter
import json
def mul(a,b):
 r=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]=(r[i+j]+x*y)%4
 return tuple(r)
def rootpoly(roots):
 a=(1,)
 for r in roots:a=mul(a,((-r)%4,1))
 return a
def degree(p):return max((i for i,x in enumerate(p) if x%4),default=-1)
parity_cases=rhs_cases=as_cases=as_success=0
as_degrees=set()
for d in range(4,41):
 for A in range(d+1):
  B=d-A
  H=rootpoly([0]*A+[1]*B);H2=mul(H,H)
  for u,v in product(range(2),repeat=2):
   if (A==0 and u) or (B==0 and v):continue
   rootlist=[0]*(2*A-u)+[2]*u+[1]*(2*B-v)+[3]*v
   R=rootpoly(rootlist);D=degree(tuple((x-y)%4 for x,y in zip(R,H2)))
   assert D==(-1 if u==v==0 else 2*d-2 if u==v==1 else 2*d-1)
   parity_cases+=1
  for h,C in product(range(4),repeat=2):
   X=(h,1);c=C%2;Z=(h+c,1)
   Y=tuple(((H[i] if i<len(H) else 0)+(Z[i] if i<len(Z) else 0))%4 for i in range(d+1))
   Full=list(mul(Y,Y));XX=mul(X,X)
   for i,x in enumerate(XX):Full[i]=(Full[i]+x)%4
   Full[0]=(Full[0]+C)%4
   diff=[(x-y)%4 for x,y in zip(Full,H2)]
   assert degree(diff)==d+1 and diff[d+1]==2
   rhs_cases+=1
  for U,W in product(range(2),repeat=2):
   P=list(H);P[0]^=W;P[1]^=U;P[2]^=1
   v=Counter()
   for j,x in enumerate(P):
    if not x%2:continue
    while j and j%2==0:j//=2
    v[j]^=1
   as_cases+=1
   if not any(v.values()):
    assert d&(d-1)==0
    as_success+=1;as_degrees.add(d)
full={}
for d in (4,5,6):
 S={rootpoly(t) for t in combinations_with_replacement(range(4),2*d) if sum(t)%2==0}
 exc=0;example=None
 for p0 in product(range(4),repeat=d):
  P=p0+(1,)
  nonconstant=any(P[i]%2 and i%2 for i in range(3,d+1))
  base=list(mul(P,P));base[2]=(base[2]+1)%4
  for R in S:
   if tuple(base[d+1:])!=R[d+1:]:continue
   V=(R[d]-base[d])%4
   if any((base[j]+V*P[j]-R[j])%4 for j in range(2,d+1)):continue
   U=(R[1]-base[1]-V*P[1])%4;W=(R[0]-base[0]-V*P[0])%4
   assert not nonconstant and d&(d-1)==0 and V%2
   exc+=1
   if example is None:example=dict(P=P,root_polynomial=R,U=U,V=V,W=W)
 full[d]=dict(root_polynomials=len(S),all_coefficients=4**d,exceptional_congruences=exc,example=example)
print(json.dumps(dict(parity_cases=parity_cases,completed_square_cases=rhs_cases,AS_cases=as_cases,AS_success=as_success,AS_success_degrees=sorted(as_degrees),full_mod4=full),indent=2))
