"""Independent integer-lattice image check. Run with check.py as argument."""
from fractions import Fraction
from itertools import combinations
from math import gcd,prod
from random import Random
import runpy,sys,json

def det(a):
    n=len(a)
    if n==0:return 1
    if n==1:return a[0][0]
    if n==2:return a[0][0]*a[1][1]-a[0][1]*a[1][0]
    assert n==3
    return sum((-1)**j*a[0][j]*det([r[:j]+r[j+1:] for r in a[1:]]) for j in range(n))

def lattice(rows,aug):
    mod=[]; mats=[]
    for a,b,u,v,s in rows:
        N=a*a+b*b
        mod.append(N//gcd(N,2*s)) # same modulus; direct from mirror numerator
        mats.append([a,b]+([a*u+b*v] if aug else []))
    P=prod(mod); g=P
    # Expand full-size minors in diagonal columns first: <=3 nondiagnonal columns.
    for n in range(1,min(len(rows),len(mats[0]))+1):
        for I in combinations(range(len(rows)),n):
            h=P//prod(mod[i] for i in I)
            for J in combinations(range(len(mats[0])),n):
                g=gcd(g,h*det([[mats[i][j] for j in J] for i in I]))
    return P,g

def main(path):
    pred=runpy.run_path(path)['predicted']
    dirs=[(a,b) for a in range(1,29) for b in range(-28,29) if gcd(a,b)==1]
    rng=Random(37111); good=bad=0
    for i in range(400):
        x,y=rng.sample(range(-30,30),2); rows=[]
        for _ in range(rng.randint(3,8)):
            a,b=rng.choice(dirs); t=rng.randrange(19)
            u,v=(x+b*t,y-a*t) if i%2 else (rng.randrange(80),rng.randrange(80))
            rows.append((a,b,u,v,rng.choice([1,3,5,13,17,25,65,125])))
        P,g=lattice(rows,False); _,h=lattice(rows,True)
        val=Fraction(g,P) if g==h else Fraction(0)
        assert val==pred(rows)
        pairs=True
        for r in combinations(rows,2):
            pairs &= lattice(r,False)[1]==lattice(r,True)[1]
        assert pairs==bool(val)
        if val:good+=1
        else:bad+=1
    print(json.dumps(dict(families=400,positive=good,inconsistent=bad,
        method="gcd of full-size minors of the column lattice and its RHS-augmented lattice"),indent=2))
if __name__=='__main__': main(sys.argv[1])
