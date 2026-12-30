"""Independent audit: direct rational centers of all triples; no shell enumeration."""
from itertools import combinations
from collections import defaultdict,Counter
from fractions import Fraction as F
from math import gcd,lcm
from functools import lru_cache
import json

def det(u,v,w): return (v[0]-u[0])*(w[1]-u[1])-(v[1]-u[1])*(w[0]-u[0])

def center(p,u,v):
    dx,dy=u[0]-p[0],u[1]-p[1]
    ex,ey=v[0]-p[0],v[1]-p[1]
    D=dx*ey-dy*ex
    if not D:return None
    a=u[0]**2+u[1]**2-p[0]**2-p[1]**2
    b=v[0]**2+v[1]**2-p[0]**2-p[1]**2
    c=(F(a*ey-b*dy,2*D),F(dx*b-ex*a,2*D))
    r=(c[0]-p[0])**2+(c[1]-p[1])**2
    return c,r

@lru_cache(maxsize=None)
def common_norm(a,q):
    rem=a; n=1; p=2
    while p*p<=rem:
        if rem%p==0:
            e=0
            while rem%p==0: rem//=p;e+=1
            if p==2 or p%4==3 or q%p==0:
                assert p==2 or p%4==1 or e%2==0
                n*=p**e
        p+=1
    if rem>1 and (rem==2 or rem%4==3 or q%rem==0):
        assert rem==2 or rem%4==1
        n*=rem
    return n

def verify_circles(W,H):
    circles=defaultdict(set); triples=0
    for ps in combinations([(x,y) for x in range(W) for y in range(H)],3):
        cr=center(*ps)
        if not cr:continue
        circles[cr].update(ps);triples+=1
    b3=b4=angular=0; sharp_angular=0; max_m=0; counts=Counter(); nontrivial=0
    for (c,r),points in circles.items():
        m=len(points);max_m=max(max_m,m);q=lcm(c[0].denominator,c[1].denominator)
        A,B=r.numerator,r.denominator
        G=common_norm(A,q);A0=A//G
        assert gcd(A0,q)==1 and A0%2==1
        # odd v2(B) iff strip factors leaves B%2 valuation odd
        v=0;temp=B
        while temp%2==0:v+=1;temp//=2
        kappa=2 if v%2 else 1
        normL=q*q//kappa
        assert q*q%kappa==0
        normLp=normL*(2 if q%2 else 1)
        qp=2*q if q%2 else q;k=qp//2
        assert qp%2==0
        # All actual triples transformed determinants have integral units of k.
        for triple in combinations(points,3):
            D=abs(det(*triple));numer=B*D;den=G*normLp
            assert numer%(den*k)==0,(c,r,triple,q,G,normLp,numer,den,k)
        # exact combined m=3 / m=4 / all-m arcs inequality (pi < 355/113).
        # q' / 2 <= f(m)*A0/normLp; f3=3 sqrt(3)/2.
        assert 4*k*k*normLp**2<=27*A0*A0
        b3+=1
        if m>=4 and qp>2:
            assert 3*k*normLp<=4*A0
            b4+=1
        # f(m) <= 8*pi^3/m^3.
        assert k*normLp*m**3*113**3<=8*A0*355**3
        angular+=1
        if m==3:
            assert 4*k*k*normLp**2<=27*A0*A0
        elif m==4:
            assert k*normLp<=2*A0
        else:
            # Alternating Taylor lower bound on sin(t), t<=2*pi/5.
            # Polynomial increases on [0,sqrt(2)]; 333/106<pi.
            def sin_lower(t): return t-t**3/6
            lower=4*sin_lower(F(333,106*m))**2*sin_lower(F(666,106*m))
            assert F(k*normLp,A0)<=lower
        sharp_angular+=1
        counts[m]+=1
        if q>2 and m>=4: nontrivial+=1
    return {'window':[W,H],'triples':triples,'circles':len(circles),'multiplicity_histogram':dict(sorted(counts.items())),
            'm3':b3,'m4_strict':b4,'angular_rational':angular,'sharp_angular':sharp_angular,'max_m':max_m,'nontrivial_q_gt2_m_ge4':nontrivial}

def main():
    results=[verify_circles(w,h) for w,h in [(5,5),(6,7),(8,8),(10,10)]]
    print(json.dumps({'results':results,'totals':{k:sum(z[k] for z in results) for k in ['triples','circles','m3','m4_strict','angular_rational','sharp_angular']}},indent=2))
if __name__=='__main__':main()
