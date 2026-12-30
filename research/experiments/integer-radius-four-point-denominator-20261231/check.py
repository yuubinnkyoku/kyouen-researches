from fractions import Fraction as F
from math import gcd
import json
def mul(u,v): return (u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0])
def norm(x): return sum(t*t for t in x)
def test(j):
 k=5*j;m=k*k+2;d=m*m-m-1
 E=mul((m-1,k),(m-1,k));h=m*m+4*m-1
 G=(3*m*d+h,3*d-m*h); n=norm(G)
 P=[mul(E,t) for t in [(0,0),(2*m+2,2*m),(-2,2-2*m),(6*m,6)]]
 # Recompute true circumcenter using only final vertices.
 (a,b),(c,e)=P[1:3];det=a*e-b*c
 x=F(norm((a,b))*e-norm((c,e))*b,2*det)
 y=F(a*norm((c,e))-c*norm((a,b)),2*det)
 den=x.denominator*y.denominator//gcd(x.denominator,y.denominator)
 assert len(set(P))==4 and den==d and x*x+y*y==n
 assert all((a-x)**2+(b-y)**2==n for a,b in P)
 assert (x*d,y*d)==mul(E,G) and gcd(d,n)==1
 return dict(j=j,q=d,N=n,N_over_q3=float(F(n,d**3)),P=P if j==1 else None)
s=[test(j) for j in range(1,101)]
print(json.dumps(dict(tested=len(s),first=s[0],last=s[-1]),indent=2))
