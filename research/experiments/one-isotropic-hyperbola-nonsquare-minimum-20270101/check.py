"""Audit external triple circle count by independent lifted-plane enumeration."""
from itertools import combinations
from math import comb
from collections import Counter
def audit(p):
  F=range(p); nz=range(1,p); n=p-1; sq={x*x%p for x in nz}
  def chi(x): return 0 if x%p==0 else (1 if x%p in sq else -1)
  def lift(x,y): return (x,y,x*y%p)
  cases=trip=0; extrema=Counter()
  for k in nz:
    if k in sq: continue
    pts=[lift(t,(t+k*pow(t,-1,p))%p) for t in nz]
    counts=[[0]*p for _ in F]
    for A,B,C in combinations(pts,3):
      d,e,f=[(v-u)%p for u,v in zip(A,B)]
      g,h,i=[(v-u)%p for u,v in zip(A,C)]
      l,m,o=(e*i-f*h)%p,(f*g-d*i)%p,(d*h-e*g)%p
      assert o  # three hyperbola points cannot be collinear
      c=sum(a*b for a,b in zip(A,(l,m,o)))%p
      for x in F:
        den=(m+o*x)%p; num=(c-l*x)%p
        if den: counts[x][num*pow(den,-1,p)%p]+=1
        elif not num:
          for y in F: counts[x][y]+=1
    trip+=comb(n,3)
    for r in F:
      for s in F:
        if (r*(s-r)-k)%p==0: continue
        cases+=1; lam=(r-s)*pow(k,-1,p)%p
        J=1+chi(s*s-4*k)
        A0=n-(lam!=0)-(r!=0); B0=n-(r!=0)-(r!=0 and (r*s-k)%p!=0)
        T=n*n-A0-B0+p*J
        a=sum((lam*x*x+2*x-r)%p==0 for x in nz)
        b=sum((x*x-2*r*x+r*s-k)%p==0 for x in nz)
        E=n-a-b+p*((s*s-4*k)%p==0)
        H=sum((lam*x**3+3*x*x-3*r*x+r*s-k)%p==0 for x in nz)
        assert T-3*E+2*H==6*counts[r][s],(p,k,r,s,T,E,H,counts[r][s])
        if (s*s-4*k)%p==0:
          exceptional=r in {0,s,s*pow(4,-1,p)%p}
          assert 6*counts[r][s]==(p-4)*(p-5)+6*(not exceptional)
        if p>=13 and k in sq:
          eq=(s*s-4*k)%p==0 and r in {0,s,s*pow(4,-1,p)%p}
          assert 6*counts[r][s]>=(p-4)*(p-5)
          assert (6*counts[r][s]==(p-4)*(p-5))==eq
        if p>=13: assert counts[r][s]>0
        if r==0:
          rs=1+chi(k); eq=(s*s-4*k)%p==0
          assert n*n-5*n+4*(s!=0)+p*J+3*rs-3*p*eq+2*H==6*counts[r][s]
          if s==0: assert H==1+chi(3*k)
          if k in sq:
            assert (6*counts[r][s]==(p-4)*(p-5))==eq
            assert 6*counts[r][s]>=(p-4)*(p-5)
          if eq: assert H==2
    expected=(n*(p-6)+5)//6
    for r in F:
      for s in F:
        if (r*(s-r)-k)%p==0: continue
        H=sum(((r-s)*pow(k,-1,p)*x**3+3*x*x-3*r*x+r*s-k)%p==0 for x in nz)
        correction=10-4*(r==s)-6*(r==0)-4*((r*s-k)%p==0)+p*(1+chi(s*s-4*k))+2*H
        assert 6*counts[r][s]==n*(p-6)+correction
        minimizer=(r==0 and (s==0 or (p%12==5 and chi(s*s-4*k)==-1 and H==0)))
        assert (counts[r][s]==expected)==minimizer
    best=min(counts[r][s] for r in F for s in F if (r*(s-r)-k)%p)
    m=sum(counts[r][s]==best for r in F for s in F if (r*(s-r)-k)%p)
    assert m==(1 if p%12==1 else (p+4)//3)
    extrema[(best,m)]+=1
  print(p,'external cases',cases,'triple planes',trip,'global minimum histogram (min N, number attaining):',dict(extrema),flush=True)
if __name__=='__main__':
  for p in [5,13,17,29,37]: audit(p)
