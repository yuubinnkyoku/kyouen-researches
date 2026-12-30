from itertools import combinations,product,count
from math import gcd,isqrt
import json
def norm(v):
 d=gcd(*v) or 1
 if next((x for x in v if x),1)<0:d=-d
 return tuple(x//d for x in v)
def cross(u,v):
 a,b,c=u;x,y,z=v
 return norm((b*z-c*y,c*x-a*z,a*y-b*x))
def coeff(q):
 (x,y),*r=q
 (a,b),(c,d),(e,f)=[(s-x,t-y) for s,t in r]
 w=(c*f-d*e,e*b-f*a,a*d-b*c)
 return norm(tuple(sum(k*z for k,z in zip(w,col)) for col in [(a*a,c*c,e*e),(2*a*b,2*c*d,2*e*f),(b*b,d*d,f*f)]))
for n in range(2,6):
 V=sorted(set(map(coeff,combinations(product(range(n),repeat=2),4)))-{(0,0,0)})
 pats={}
 def pattern(G):return tuple(i for i,(a,b,c) in enumerate(V) if a*G[0]+b*G[1]+c*G[2]==0)
 def save(G,P):
  x,y,z=norm(G);d=isqrt(x*z-y*y);assert d and d*d==x*z-y*y
  A=(x,y,0,d)
  assert pattern((x*x,x*y,y*y+d*d))==P
  pats[P]=A
 for t in count():
  G=(1,t,t*t+1)
  if not pattern(G):save(G,());break
 for i,(a,b,c) in enumerate(V):
  swap=not a
  if swap:a,c=c,a
  D=b*b-4*a*c
  if D<=0:continue
  rs=next(((r,isqrt(D-r*r)) for r in range(isqrt(D)+1) if D-r*r>0 and isqrt(D-r*r)**2==D-r*r),None)
  if not rs:continue
  r,s=rs
  for t in count():
   if a:
    h=t*t+1;v=r*(1-t*t)-2*s*t-b*h
    G=norm((-b*v-2*a*c*h,a*v,2*a*a*h))
    if swap:G=G[::-1]
   else:G=((t+1)**2,0,1)
   if G[0]*G[2]>G[1]**2 and pattern(G)==(i,):save(G,(i,));break
 for G in {cross(u,v) for u,v in combinations(V,2)}:
  x,y,z=G;D=x*z-y*y
  if x>0 and D>0 and isqrt(D)**2==D:save(G,pattern(G))
 print(n,len(V),len(pats),max(max(map(abs,A)) for A in pats.values()))
 json.dump(dict(classes=V,patterns=[(P,A) for P,A in sorted(pats.items())]),open(f'witness{n}.json','w'))
