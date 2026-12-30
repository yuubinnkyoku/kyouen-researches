"""Exact rational witness audits. Python 3 + SymPy. No network or game search."""
import json, random
from itertools import combinations
from fractions import Fraction as F
from math import comb
from sympy import Poly, symbols, QQ
T=symbols("t")
G=Poly(1+T*T,T,domain=QQ)
def poly(x,y=0): return Poly(x+y*T,T,domain=QQ)
def add(z,w):return (z[0]+w[0],z[1]+w[1])
def sub(z,w):return (z[0]-w[0],z[1]-w[1])
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def cj(z):return z[0],-z[1]
def nn(z):return z[0]**2+z[1]**2
def num(A,B):
    C,D=add(A,B),sub(B,A)
    return poly(C[0],-D[1]),poly(C[1],D[0])
def ev(P,u):return add(P[0],mul(P[1],u))
def det(z):
    a,b,c=[sub(x,z[3]) for x in z[:3]]
    return (
      (b[0]*c[1]-b[1]*c[0])*nn(a)+(c[0]*a[1]-c[1]*a[0])*nn(b)+(a[0]*b[1]-a[1]*b[0])*nn(c))
def sign_area(z):
    a,b=sub(z[0],z[2]),sub(z[1],z[2]);return a[0]*b[1]-a[1]*b[0]
def rootpoly(Z):
    a,b,c,d=Z
    return mul(mul(sub(a,c),sub(b,d)), cj(mul(sub(a,d),sub(b,c))))[1]
def rot(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)
def audit(P,types):
    N=[num(a,b) for a,b in P]; pol=[]; hist={}; cert=[]; detchecks=0; tchecks=0
    assert all(nn(sub(a,c))!=nn(sub(b,d)) for (a,b),(c,d) in combinations(P,2))
    for q in combinations(range(len(P)),4):
        Z=[N[i] for i in q];p=rootpoly(Z)
        assert not p.is_zero and p.degree()==4
        assert det([ev(P[i],(-1,0)) for i in q])!=0
        for t in map(F,[-9,-3,-1,0,1,2,7]):
            d=det([ev(P[i],rot(t)) for i in q])
            assert abs(d*(1+t*t)**2)==abs(p.eval(t))
            detchecks+=1
        while p.rem(G).is_zero: p=p.exquo(G)
        _,p=p.clear_denoms(convert=True); p=p.primitive()[1]
        k=sum(types[i] for i in q) if types else None
        expect=4 if k is None or k==2 else (2 if k in (1,3) else 0)
        assert p.degree()==expect and p.count_roots()==expect
        assert p.gcd(p.diff()).degree()==0
        for tr in combinations(q,3):
            a,b,c=[N[i] for i in tr]
            # oriented area numerator equals Im of conj(z_a-z_c)*(z_b-z_c)
            ar=mul(cj(sub(a,c)),sub(b,c))[1]
            assert p.gcd(ar).degree()==0
            tchecks+=1
        cert.append(dict(labels=list(q),primitive_high_to_low=[str(c) for c in p.all_coeffs()]))
        pol.append(p);hist[str(k)]=hist.get(str(k),[0,0])
        hist[str(k)][0]+=1;hist[str(k)][1]+=expect
    assert all(f.gcd(g).degree()==0 for f,g in combinations(pol,2))
    return dict(points=len(P),quartets=len(pol),group_B_count_to_quartets_roots=hist,
                distinct_events=sum(x[1] for x in hist.values()),
                pairwise_gcds=comb(len(pol),2),direct_determinants=detchecks,
                triple_area_gcds=tchecks,polynomials=cert,
                coordinates=[[[str(v) for v in ab] for ab in p] for p in P])
def main():
    rng=random.Random(56001)
    def noise():return F(rng.randrange(-500,501),10**16)
    def pert(p):return add(p,(noise(),noise()))
    P=[]
    for j in (1,2,4,7,13,18,23):
        s=F(j,10);x=(1-s*s)/(1+s*s); y=2*s/(1+s*s)
        P.append((pert((x,0)),pert((y,0))))
    A=audit(P,None)
    Q=[]
    for k in (0,1):
        for j in (1,3,7,11):
            s=F(j,200); x=2*s/(1+s*s);y=2*s*s/(1+s*s)
            Q.append(((k,0),pert((x,y) if k==0 else (y,x))))
    B=audit(Q,[0]*4+[1]*4)
    print(json.dumps(dict(individual_centres=A,two_centres=B),indent=2))
if __name__=='__main__':main()
