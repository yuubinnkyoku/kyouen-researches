"""Independent coordinate enumeration, vs Gaussian gcd/Bezout prediction."""
from fractions import Fraction
from math import gcd,lcm
from itertools import product
import random

Z=(0,0); ONE=(1,0)
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return add(x,neg(y))
def cj(x): return (x[0],-x[1])
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def norm(x): return x[0]**2+x[1]**2
def quo(x,y):
    z=mul(x,cj(y)); d=norm(y)
    return tuple(round(Fraction(t,d)) for t in z)
def div(x,y):
    z=mul(x,cj(y)); d=norm(y)
    assert all(t%d==0 for t in z)
    return tuple(t//d for t in z)
def divides(x,y): return all(t%norm(x)==0 for t in mul(y,cj(x)))
def egcd(a,b):
    x,y=ONE,Z
    while b!=Z:
        q=quo(a,b); a,b=b,sub(a,mul(q,b)); x,y=y,sub(x,mul(q,y))
    return a,x
def predicted(maps):
    residues=[]
    for a,b,c,s,rev in maps:
        if rev: a,b,c=cj(a),cj(b),cj(c)
        aa,bb=mul((s,0),a),mul((-s,0),b)
        g=egcd(aa,c)[0]
        if not divides(g,bb): return Fraction(0)
        m=div(c,g); ar,br=div(aa,g),div(bb,g)
        u,v=egcd(ar,m)
        assert norm(u)==1
        residues.append((mul(mul(v,cj(u)),br),m))
    M=ONE
    for i,(r,m) in enumerate(residues):
        for q,n in residues[:i]:
            if not divides(egcd(m,n)[0],sub(r,q)): return Fraction(0)
        M=mul(div(M,egcd(M,m)[0]),m)
    return Fraction(1,norm(M))
def direct(maps):
    L=lcm(*(norm(c) for _,_,c,_,_ in maps)); count=0
    for x,y in product(range(L),repeat=2):
        for (a0,a1),(b0,b1),(c0,c1),s,rev in maps:
            yy=-y if rev else y
            w0=a0*x-a1*yy+b0; w1=a0*yy+a1*x+b1
            n=c0*c0+c1*c1
            if s*(w0*c0+w1*c1)%n or s*(w1*c0-w0*c1)%n: break
        else: count+=1
    return Fraction(count,L*L),L*L
def main():
    rng=random.Random(20270101)
    pool=[(1,1),(2,0),(2,1),(2,-1),(3,0),(3,1),(3,-1),(4,0),(4,1),(4,-1),(5,0),(3,2),(3,-2),(5,2)]
    checks=points=zero=0
    while checks<350:
        maps=[((rng.randint(-4,4),rng.randint(-4,4)),(rng.randint(-4,4),rng.randint(-4,4)),rng.choice(pool),rng.randint(1,8),rng.randrange(2)) for _ in range(rng.randint(1,5))]
        if any(a==Z for a,b,c,s,r in maps) or lcm(*(norm(c) for a,b,c,s,r in maps))>100: continue
        exact,n=direct(maps); pred=predicted(maps)
        assert exact==pred,(maps,exact,pred)
        checks+=1; points+=n; zero+=pred==0
    # Relation between same/conjugate Gaussian prime directions of denominator 5.
    R=((2,1),Z,(2,-1),1,0); Q=((2,-1),Z,(2,1),1,0)
    T=((2,1),(1,0),(2,-1),1,0)
    for maps,expect in [([R],Fraction(1,5)),([R,R],Fraction(1,5)),([R,Q],Fraction(1,25)),([R,T],Fraction(0))]:
        actual,n=direct(maps); assert actual==predicted(maps)==expect
        checks+=1;points+=n;zero+=actual==0
    print(f"seed=20270101 groups={checks} residue_points={points} incompatible={zero} all_exact=True")
if __name__=="__main__": main()

def valuation(z,p):
    if z==Z:return 10**9
    e=0
    while divides(p,z):z=div(z,p);e+=1
    return e
def single_audit():
    # Explicit Gaussian prime factors; inert, ramified and split test families.
    gps=[((1,1),2,2),((2,1),5,1),((2,-1),5,1),((3,0),3,1),((3,2),13,1),((3,-2),13,1),((4,1),17,1),((4,-1),17,1),((5,2),29,1)]
    rng=random.Random(8673);checks=0
    for c in [(1,1),(2,0),(2,1),(2,-1),(3,0),(3,1),(3,-1),(4,0),(4,1),(4,-1),(5,0),(3,2),(3,-2),(5,2)]:
        factors=[(pi,p,h,valuation(c,pi)) for pi,p,h in gps if divides(pi,c)]
        from math import prod
        assert prod(norm(pi)**C for pi,p,h,C in factors)==norm(c)
        for _ in range(15):
            a=(rng.randint(-5,5),rng.randint(-5,5));b=(rng.randint(-5,5),rng.randint(-5,5))
            if a==Z:a=ONE
            dmin=dmax=1
            for p in {p for pi,p,h,C in factors}:
                lo=hi=0
                for pi,pp,h,C in factors:
                    if pp!=p:continue
                    A,B=valuation(a,pi),valuation(b,pi)
                    if B<A:lo=max(lo,(max(0,C-B)+h-1)//h)
                    hi=max(hi,(max(0,C-min(A,B))+h-1)//h)
                dmin*=p**lo;dmax*=p**hi
            N=norm(c); ds=set()
            for x,y in product(range(N),repeat=2):
                u=mul(add(mul(a,(x,y)),b),cj(c));ds.add(N//gcd(N,*u))
            assert ds=={s for s in range(1,dmax+1) if s%dmin==0 and dmax%s==0}
            for s in range(1,N+1):
                if N%s:continue
                F=Fraction(1)
                for pi,p,h,C in factors:
                    A,B=valuation(a,pi),valuation(b,pi)
                    e=0;t=s
                    while t%p==0:t//=p;e+=1
                    F*=int(h*e>=max(0,C-B)) if B<A else Fraction(1,norm(pi)**max(0,C-A-h*e))
                assert F==direct([(a,b,c,s,0)])[0]
                checks+=1
    print(f"single_maps=210 local_thresholds={checks} support_exact=True")
if __name__=="__main__":single_audit()
