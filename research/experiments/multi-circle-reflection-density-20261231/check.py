"""Prime-direction arithmetic versus direct rational mirror coordinate enumeration."""
from math import gcd, lcm
from fractions import Fraction
from itertools import combinations
import random, json

def factor(n):
    d=2
    while d*d<=n:
        if n%d==0:
            e=0
            while n%d==0:
                n//=d;e+=1
            yield d,e
        d+=1
    if n>1: yield n,1

def modulus(row):
    a,b,u,v,s=row
    q=a*a+b*b
    D=q//gcd(q,2)
    return D//gcd(D,s)

def predicted(rows):
    maxima={}
    # Canonical square root mod p, then Hensel lift by direct small digit trial.
    for a,b,u,v,s in rows:
        for p,e in factor(modulus((a,b,u,v,s))):
            assert p%4==1 and gcd(a,p)==gcd(b,p)==1
            r=next(x for x in range(p) if (x*x+1)%p==0)
            sign=1 if (b-a*r)%p==0 else -1
            assert (b-sign*a*r)%p==0
            h=p
            for _ in range(1,e):
                r=next(r+k*h for k in range(p) if ((r+k*h)**2+1)%(p*h)==0)
                h*=p
            residue=(u+sign*r*v)%h
            key=(p,sign)
            if key in maxima:
                old_h,old_r=maxima[key]
                if (residue-old_r)%min(h,old_h): return Fraction(0)
                if old_h>h: continue
            maxima[key]=(h,residue)
    den=1
    for h,_ in maxima.values(): den*=h
    return Fraction(1,den)

def direct(row,x,y):
    a,b,u,v,s=row
    q=a*a+b*b; dot=a*(x-u)+b*(y-v)
    nx=q*x-2*a*dot; ny=q*y-2*b*dot
    return (s*nx)%q==0 and (s*ny)%q==0

def audit(rows):
    L=lcm(*(modulus(row) for row in rows))
    k=len(rows); full=(1<<k)-1
    count=0; pairs=set()
    for x in range(L):
        for y in range(L):
            mask=sum(direct(row,x,y)<<i for i,row in enumerate(rows))
            count+=mask==full
            for i,j in combinations(range(k),2):
                if mask>>i&1 and mask>>j&1: pairs.add((i,j))
    actual=Fraction(count,L*L)
    pred=predicted(rows)
    assert actual==pred,(rows,actual,pred)
    assert bool(actual)==(len(pairs)==k*(k-1)//2),(rows,actual,pairs)
    return L,actual

def main():
    rng=random.Random(8182)
    groups=[[(1,2),(2,1),(1,-2),(3,4),(4,3),(3,-4),(1,1)],
            [(1,2),(2,-1),(2,3),(3,2),(2,-3),(4,7),(7,4),(4,-7)]]
    count=positive=zero=cells=0
    histogram={}
    for group in groups:
        for i in range(60):
            rows=[]
            x0,y0=rng.randrange(-15,16),rng.randrange(-15,16)
            for _ in range(rng.randrange(3,7)):
                a,b=rng.choice(group)
                s=rng.choice([1,1,5,13])
                if i%2==0:
                    t=rng.randrange(-4,5); u=x0+t*b;v=y0-t*a
                else:
                    u,v=rng.randrange(-15,16),rng.randrange(-15,16)
                rows.append((a,b,u,v,s))
            L,density=audit(rows)
            count+=1;positive+=bool(density);zero+=not density;cells+=L*L
            histogram[str(density)]=histogram.get(str(density),0)+1
    # mixed prime exponents and both isotropic directions
    witness=[(3,4,0,0,1),(4,7,0,0,1),(1,-2,0,0,1),(2,3,0,0,1)]
    L,density=audit(witness);count+=1;positive+=bool(density);cells+=L*L
    # Three arbitrary linear congruences lack the reflection restriction.
    sets=[{(x,y) for x in range(5) for y in range(5) if pred(x,y)} for pred in
          [lambda x,y:x==0,lambda x,y:y==0,lambda x,y:(x+y)%5==1]]
    assert all(a&b for a,b in combinations(sets,2)) and not set.intersection(*sets)
    print(json.dumps(dict(cases=count,positive=positive,zero=zero,period_cells=cells,
          random_density_histogram=histogram,mixed_prime_witness=dict(rows=witness,period=L,density=str(density)),
          arbitrary_mod5_pairwise_counterexample=True),sort_keys=True,indent=2))

if __name__=='__main__': main()
