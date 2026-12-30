"""Integer radius-squared: Gaussian shell residue vs direct rational chords."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from math import isqrt, gcd
import json

def shell(N):
    out=set()
    for x in range(-isqrt(N),isqrt(N)+1):
        y=isqrt(N-x*x)
        if x*x+y*y==N: out.update(((x,y),(x,-y)))
    return out

def residue(N):
    S=shell(N); out=defaultdict(set)
    if not S: return {}
    for u in range(1,isqrt(isqrt(2*N))+1):
        for v in range(isqrt(isqrt(2*N)-u*u)+1):
            q=u*u+v*v
            if q%2==0 or gcd(u,v)!=1: continue
            g,h=u*u-v*v,2*u*v
            for x,y in S:
                X,Y=g*x-h*y,g*y+h*x
                a,b=-X%q,-Y%q
                if gcd(gcd(a,b),q)!=1: continue
                out[F(a,q),F(b,q)].add(((a+X)//q,(b+Y)//q))
    return {c:p for c,p in out.items() if len(p)>=2}

def chords(N):
    out=defaultdict(set)
    for x in range(isqrt(4*N)+1):
        for y in range(-isqrt(4*N-x*x),isqrt(4*N-x*x)+1):
            d=x*x+y*y
            if not d or (not x and y<=0): continue
            s=isqrt(d*(4*N-d))
            if s*s!=d*(4*N-d): continue
            for e in {s,-s}:
                a,b=F(x*d-y*e,2*d),F(y*d+x*e,2*d)
                i,j=a//1,b//1
                out[a-i,b-j].update([(-i,-j),(x-i,y-j)])
    return dict(out)

def main():
    total=points=0; ex={}
    for n in list(range(1,251))+[325,425,650,1105]:
        A=residue(n); B=chords(n); assert A==B,(n,len(A),len(B))
        total+=len(A); points+=sum(map(len,A.values()))
        if n in [5,25,65,1105]:
            c=Counter((max(1,__import__('math').lcm(i.denominator,j.denominator)),len(s)) for (i,j),s in A.items())
            ex[n]={f'{q}:{k}':v for (q,k),v in sorted(c.items())}
    # Exact checks of the finite witnesses, no floating-point formulas.
    for e in range(1,21):
        q=5**e; n=(q*q+1)//2; z=((q+1)//2,(q-1)//2)
        assert isqrt(2*n)==q and sum(t*t for t in z)==sum((t-q)**2 for t in z)==n
        assert gcd(gcd(*z),q)==1
    triple_examples=[]
    for j in range(100):
        m=5*(6*j+1); q=(m*m+9)//2
        a=(m**3-m*m+m-81)//4; b=(m**3+9*m*m+81*m+9)//4
        assert gcd(a,q)==1 and q%2
        n=a*a+b*b
        Z=[(q*x-a,q*y-b) for x,y in [(0,0),(m,1),(-9,m)]]
        assert all(x*x+y*y==n for x,y in Z)
        assert 4*q**6<=27*n*n and all((x+a)%q==(y+b)%q==0 for x,y in Z)
        # Construct eta concretely for m=5,35,65 and test the actual
        # ordinary integer points of the output circle (same N, center denominator q).
        if j<3:
            for u in range(1,isqrt(q)+1):
                v=isqrt(q-u*u)
                if u*u+v*v!=q or gcd(u,v)!=1:continue
                g,h=u*u-v*v,2*u*v
                C,D=(g*a-h*b)%q,(h*a+g*b)%q
                if gcd(gcd(C,D),q)!=1:continue
                pts=[((C+g*x-h*y)//q,(D+h*x+g*y)//q) for x,y in Z]
                assert len(set(pts))==3
                assert all((q*x-C)**2+(q*y-D)**2==q*q*n for x,y in pts)
                triple_examples.append(dict(m=m,q=q,N=n,center_numerator=[C,D],points=pts))
                break
            else:raise AssertionError('no primitive denominator realization')
    print(json.dumps(dict(sharp_pairs_checked=20,sharp_triples_checked=100,triple_examples=triple_examples,tested_radii=254,center_classes=total,point_incidences=points,histogram_examples=ex),indent=2))
if __name__=='__main__': main()
