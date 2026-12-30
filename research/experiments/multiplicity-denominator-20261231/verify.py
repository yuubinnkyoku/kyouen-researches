"""Exact finite audit of rational centre denominator bounds (Python 3, stdlib only)."""
import json
from math import gcd, isqrt
from collections import defaultdict,Counter
from itertools import combinations
from functools import lru_cache
from hashlib import sha256
def norm(z): return z[0]**2+z[1]**2
def co(z):return (z[0],-z[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def scale(a,u):return (a[0]*u,a[1]*u)
def powg(a,n):
 r=(1,0)
 while n:
  if n&1:r=mul(r,a)
  a=mul(a,a);n//=2
 return r
def div(a,b):
 u,v=mul(a,co(b));d=norm(b);assert u%d==v%d==0
 return u//d,v//d
def divides(b,a):
 u,v=mul(a,co(b));d=norm(b);return u%d==v%d==0
def gg(a,b):
 while b!=(0,0):
  u,v=mul(a,co(b));d=norm(b)
  c=((2*u+d)//(2*d),(2*v+d)//(2*d))
  a,b=b,sub(a,mul(b,c))
 return a
def v2(b):return (b&-b).bit_length()-1
def H(q,kap):
 if q&1:return (q,q)
 if kap==1:return(q,0)
 return (q//2,-q//2)
def ha(q,kap):
 return (1 if q&1 else 2*v2(q)-(kap==2))
@lru_cache(None)
def afree(A,q):
 x=A;r=1;p=2
 while p*p<=x:
  y=1
  while x%p==0:y*=p;x//=p
  if p%4==1 and q%p:r*=y
  p+=1
 if x%4==1 and q%x:r*=x
 return r
def bound(m,q,kap,n):
 D=m*(m-1)//2;S=m*m//4;e=ha(q,kap)
 return norm(H(q,kap))**D*(2 if m%2 and e*D%2 else 1) <= m**m*n**S
def direct():
 """No Gaussian/shell reconstruction: genuine lattice points, centre and radius by elementary arithmetic."""
 counts=Counter();ncent=nclass=0;occ=Counter();denoms=set();nontriv=Counter();best={}
 for q in range(1,19):
  for a in range(q):
   for b in range(a,q):
    if gcd(gcd(a,b),q)!=1: continue
    ncent+=1;rows=Counter((q*x-a)**2+(q*y-b)**2 for x in range(-13,14) for y in range(-13,14))
    for R,mult in rows.items():
     if R==0 or mult<3:continue
     h=gcd(R,q*q);A=R//h;B=q*q//h;kap=1+(v2(B)%2);n=afree(A,q)
     nclass+=1
     if n<A:nontriv['stripped']+=1
     if gcd(A,q)>1:nontriv['gcd_Aq_gt_1']+=1
     if kap==2:nontriv['ramified']+=1
     for m in range(3,mult+1):
      assert bound(m,q,kap,n),(q,a,b,A,B,n,m)
      counts[m]+=1
     occ[mult]+=1
     if mult>=5:
      denoms.add(q)
      if q>best.get('q',0):best=dict(q=q,a=a,b=b,A=A,B=B,points_in_window=mult)
 return dict(centres=ncent,circle_classes=nclass,checks=sum(counts.values()),by_m=counts,occupancy=occ,subcases=nontriv,q_seen_at_least_five=sorted(denoms),max_q_witness=best)
def determinant(M):
 """Fraction-free Gaussian Bareiss elimination, independent of Vandermonde product routine."""
 M=[[v for v in row] for row in M];n=len(M);last=(1,0);sgn=1
 for k in range(n-1):
  if M[k][k]==(0,0):
   idx=next((h for h in range(k+1,n) if M[h][k]!=(0,0)),None)
   if idx is None:return (0,0)
   M[k],M[idx]=M[idx],M[k];sgn*=-1
  pivot=M[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    M[i][j]=div(sub(mul(M[i][j],pivot),mul(M[i][k],M[k][j])),last)
  last=pivot
 return scale(M[-1][-1],sgn)
def cert(points,d):
 G=(0,0)
 for z in points:G=gg(G,z)
 w=[div(z,G) for z in points];m=len(w);n=norm(w[0]);A=norm(points[0])
 assert all(norm(z)==n for z in w)
 q=norm(d)//gcd(*d);kap=1+(v2(norm(d))%2);h=H(q,kap)
 assert afree(A,q)%n==0 and gcd(q,n)==1 and n&1
 assert all(norm(gg(z,h))==1 and divides(h,sub(z,w[0])) for z in w)
 a=(m-1)//2;b=m-1-a;S=m*m//4;D=m*(m-1)//2
 mat=[[powg(co(z),j) for j in range(a,0,-1)]+[(1,0)]+[powg(z,j) for j in range(1,b+1)] for z in w]
 W=determinant(mat);assert W!=(0,0) and divides(powg(h,D),W)
 prod=(1,0);V=(1,0)
 for z in w:prod=mul(prod,powg(z,a))
 for x,y in combinations(w,2):V=mul(V,sub(y,x))
 assert mul(prod,W)==scale(V,n**(a*(a+1)//2))
 if m%2:assert 0 in W
 assert norm(W)<=m**m*n**S and bound(m,q,kap,n)
 return (n<A,afree(A,q)<A,gcd(A,q)>1,kap==2,m)
def determ():
 """Enumerate numerator shells, group by congruence directly. No radius/centre oracle shared with direct()."""
 maxA=12000;shells=defaultdict(list)
 for x in range(-isqrt(maxA),isqrt(maxA)+1):
  for y in range(-isqrt(maxA-x*x),isqrt(maxA-x*x)+1):
   A=x*x+y*y
   if A:shells[A].append((x,y))
 ds=[(1,0),(1,1),(2,0),(2,1),(1,3),(3,0),(3,2),(4,0),(3,3),(4,2),(5,0),(5,1),(4,3),(7,1),(6,0),(6,3)]
 counts=Counter();mcounts=Counter();seen=set()
 for d in ds:
  for A,ps in sorted(shells.items()):
   if len(ps)<3:continue
   rows=defaultdict(list)
   for z in ps:
    if norm(gg(z,d))!=1:continue
    u,v=mul(z,co(d));rows[(u%norm(d),v%norm(d))].append(z)
   for ix,grp in enumerate(rows.values()):
    for m in range(3,min(len(grp),11)+1):
     # Deterministic stratified cap, not claimed an exhaustive sweep.
     key=(d,m)
     if mcounts[key]>=12:continue
     ps2=grp[::len(grp)//m][:m] if ix%2 else grp[-m:]
     stripped,astripped,noncop,ram,k=cert(ps2,d)
     mcounts[key]+=1
     counts['checked']+=1;counts['tuple_stripped']+=stripped;counts['radius_stripped']+=astripped;counts['noncoprime']+=noncop;counts['ramified']+=ram
     seen.add((m,d))
 # Explicitly include nonsquare-free gaussian denominator and common split factors.
 for d,A in [((2,1),5**2*65),((2,1),5**3*13*17),((1,3),5**2*13*17),((4,2),5**2*13*17)]:
  gr=defaultdict(list)
  for z in shells.get(A,[]):
   if norm(gg(z,d))==1:
    u,v=mul(z,co(d));gr[(u%norm(d),v%norm(d))].append(z)
  for g in gr.values():
   if len(g)>=3:
    cert(g[:min(len(g),9)],d);counts['targeted']+=1
 for d,G in [((2,1),mul((2,-1),(3,3))),((1,3),(2,-1)),((4,2),scale((2,-1),3))]:
  q=norm(d)//gcd(*d);grp=[G]
  for h in [1,2,3,4]:
   grp=[mul(z,(1,sg*h*q)) for sg in (1,-1) for z in grp]
  assert len(set(grp))==16 and norm(gg(G,d))==1 and all(divides(d,sub(z,grp[0])) for z in grp)
  for m in range(3,14):
   st,as_,noncop,ram,k=cert(grp[:m],d)
   assert st and as_ and noncop
   counts['explicit_noncoprime']+=1
 return dict(counts=counts,distinct_m_d=len(seen),by_m={m:sum(v for (d0,m0),v in mcounts.items() if m0==m) for m in range(3,12)})
def doubling():
 # Start from K8251 and independently recover centres by bisectors of final integer points.
 def center(p):
  a,b,c=p[:3];u=sub(b,a);v=sub(c,a)
  D=2*(u[0]*v[1]-u[1]*v[0]);U=norm(b)-norm(a);V=norm(c)-norm(a)
  x=U*v[1]-V*u[1];y=u[0]*V-v[0]*U
  g=gcd(gcd(x,y),D)*(1 if D>0 else -1)
  return x//g,y//g,D//g
 def make(j,B):
  k=5*j;m=k*k+2;q=m*m-m-1;u=m*m+4*m-1;G=3*m*q+u,3*q-m*u;E=powg((m-1,k),2)
  if B==29:E=div(E,(5,2))
  out=[mul(E,t) for t in [(0,0),(2*m+2,2*m),(-2,2-2*m),(6*m,6)]]
  C=mul(G,E)
  assert center(out)==(*C,q) and gcd(norm(G),B)==1
  return q,C,norm(G),out
 res={};hs=Counter()
 for B,indices in [(1,list(range(1,31))+[10**6]),(29,[29*i+3 for i in range(31)])]:
  levels=[0]*4;maxbit=0
  for j in indices:
   q,C,A,out=make(j,B)
   for s in range(4):
    assert center(out)==(*C,q) and len(set(out))==4*2**s
    assert all(norm(sub(scale(x,q),C))*B==q*q*A for x in out)
    assert gcd(A,B)==1 and bound(3,q,1+(v2(B)%2),A)
    if len(out)>=5:assert bound(5,q,1+(v2(B)%2),A)
    levels[s]+=1;maxbit=max(maxbit,A.bit_length())
    if s==3:break
    M=len(out)
    for h in range(1,M*M+2):
     new=[sub(x,mul((0,sign*h),sub(scale(x,q),C))) for sign in (1,-1) for x in out]
     if len(set(new))==2*M:break
    else:raise AssertionError
    hs[h]+=1;A*=1+h*h*q*q;out=new
  res[B]=dict(examples_by_doublings=levels,largest_numerator_bits=maxbit)
 return dict(by_B=res,chosen_h_histogram=hs)
if __name__=='__main__':
 print(json.dumps(dict(direct_geometry=direct(),shell_determinants=determ(),lifted_families=doubling()),ensure_ascii=False,sort_keys=True,indent=2))
