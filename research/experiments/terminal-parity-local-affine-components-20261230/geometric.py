"""Exact small rank<=3 realization checks in the style of existing K0683 (not a new universality result)."""
from fractions import Fraction as F
from itertools import combinations as comb
from math import lcm
import json
from certificate import make,check
from verify import oracle,recognize
def circle(a,b,c):
 x,y=a;s,t=b;u,v=c
 dx,dy=s-x,t-y;ex,ey=u-x,v-y
 dz=s*s+t*t-x*x-y*y;ez=u*u+v*v-x*x-y*y
 A,B,C=dy*ez-dz*ey,dz*ex-dx*ez,dx*ey-dy*ex
 assert A or B or C
 return A,B,C,-A*x-B*y-C*(x*x+y*y)
def on(h,p):
 a,b,c,d=h;x,y=p;return a*x+b*y+c*(x*x+y*y)+d==0
def family(d):
 n=d+2;z=n-1
 return n,[(0,i) for i in range(1,n)]+[(i,j,z) for i,j in comb(range(1,n-1),2)]
def realize(d):
 n,edges=family(d);pts=[(F(i),F(i*i)) for i in range(1,n+1)]
 targets=[]
 for E in edges:
  if len(E)==3:h=circle(*(pts[i] for i in E))
  else:
   (x,y),(p,q)=(pts[i] for i in E);h=(q-y,x-p,0,p*y-x*q)
  targets.append(h)
 expected=[]
 for j,E in enumerate(edges):
  h=targets[j];ids=list(E)
  for _ in range(4-len(E)):
   x,y=pts[E[0]];a,b,c,_d=h
   avoid=[circle(*(pts[i] for i in tri)) for tri in comb(range(len(pts)),3) if not all(i in ids for i in tri)]
   for k in range(1,100000):
    if len(E)==2:
     u,v=pts[E[1]];p=(x+k*(u-x),y+k*(v-y))
    else:
     t=-(a+k*b+2*c*(x+k*y))/(c*(1+k*k));p=(x+t,y+t*k)
    if p in pts or any(on(g,p) for a0,g in enumerate(targets) if a0!=j) or any(on(g,p) for g in avoid):continue
    assert on(h,p);break
   else:raise ValueError('finite search budget')
   ids.append(len(pts));pts.append(p)
  expected.append(tuple(sorted(ids)))
 scale=lcm(*(a.denominator for p in pts for a in p));P=[(int(x*scale),int(y*scale)) for x,y in pts]
 # Independent Leibniz 4x4 determinant via signed permutations, unlike the construction's plane normal.
 from itertools import permutations
 perms=[(p,(-1)**sum(p[i]>p[j] for i,j in comb(range(4),2))) for p in permutations(range(4))]
 R=[(1,x,y,x*x+y*y) for x,y in P];found=[];tests=0
 for inds in comb(range(len(P)),4):
  a,b,c,f=(R[i] for i in inds)
  det=sum(s*a[p[0]]*b[p[1]]*c[p[2]]*f[p[3]] for p,s in perms)
  if not det:found.append(inds)
  tests+=1
 assert set(found)==set(expected)
 res=tuple(sum(1<<i for i in quad if i<n) for quad in found)
 assert all(e.bit_count()>=2 for e in res)
 c=make(n,res);sg,T,count=oracle(n,res);assert recognize(n,res,'struct') is None
 assert c and c['z']==1<<(n-1) and c['b']==1 and check(n,res,c) and sg and len(c['rows'])==d
 return dict(d=d,n=n,points=P,occupied=list(range(n,len(P))),quad_tests=tests,forbidden=len(found),certificate=c,safe_states=count,terminal_sizes=sorted({t.bit_count() for t in T}))
if __name__=='__main__':print(json.dumps([realize(d) for d in (3,5)],indent=2))
