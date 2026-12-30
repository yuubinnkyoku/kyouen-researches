"""Fixed noninteger denominator B=29 extension of integer four-point family."""
from math import gcd,lcm
from fractions import Fraction as F
import json
def check(k0):
 j=29*k0+3;k=5*j;m=k*k+2;d=m*m-m-1;u=m*m+4*m-1
 # η² / (5+2i)
 a,b=(m-1)**2-k*k,2*(m-1)*k
 e,f=5*a+2*b,5*b-2*a
 assert e%29==f%29==0
 e//=29;f//=29
 P=[(e*x-f*y,f*x+e*y) for x,y in [(0,0),(2*m+2,2*m),(-2,2-2*m),(6*m,6)]]
 G=(3*m*d+u,3*d-m*u);A=G[0]**2+G[1]**2;assert gcd(A,29)==1 and d%29==0
 # direct circumcenter from opposite pair P1 and P3
 (x,y),(a,b)=P[1],P[3];D=x*b-y*a
 C=(F((x*x+y*y)*b-(a*a+b*b)*y,2*D),F(x*(a*a+b*b)-a*(x*x+y*y),2*D))
 q=lcm(*(x.denominator for x in C))
 assert q==d and all((x-C[0])**2+(y-C[1])**2==F(A,29) for x,y in P)
 assert 4*q**6 <=27*A*A
 return dict(j=j,q=d,A=A,B=29,points=P if k0==0 else None)
def main():
 vals=[check(k) for k in range(101)]
 print(json.dumps(dict(num_lifts=len(vals),first=vals[0],last=vals[-1]),indent=2))
if __name__=='__main__':main()
