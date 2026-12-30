"""Independent determinant and rational centre audit of the four-point family."""
from fractions import Fraction
from math import gcd,lcm
import random,json
def det3(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def check(j):
    k=5*j;m=k*k+2;d=m*m-m-1
    e=(m-1)**2-k*k;f=2*(m-1)*k
    pts=[(e*x-f*y,f*x+e*y) for x,y in [(0,0),(2*m+2,2*m),(-2,2-2*m),(6*m,6)]]
    v=[(x,y,x*x+y*y) for x,y in pts[1:]]
    assert det3(*v)==0
    # use the last two determinant rows instead of the first two used by agent.
    a,b=v[1],v[2];D=a[0]*b[1]-a[1]*b[0]
    C=(Fraction(a[2]*b[1]-a[1]*b[2],2*D),Fraction(a[0]*b[2]-a[2]*b[0],2*D))
    q=lcm(*(x.denominator for x in C));N=sum(x*x for x in C)
    assert q==d and N.denominator==1 and gcd(q,int(N))==1
    assert all((x-C[0])**2+(y-C[1])**2==N for x,y in pts)
    assert 4*q**6 <= 27*N*N
    return q,int(N)
def main():
    rng=random.Random(20261231);js=sorted(set(range(101,201))|{rng.randrange(1000,10**6) for _ in range(80)}|{10**9})
    for j in js: q,n=check(j)
    print(json.dumps(dict(checked=len(js),max_j=js[-1],last_q=str(q),last_N=str(n)),indent=2))
if __name__=='__main__':main()
