"""Compare Gaussian-ideal CRT formulas against direct rational-coordinate enumeration."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd,lcm
import random
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def sub(x,y):return add(x,neg(y))
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x):return(x[0],-x[1])
def norm(x):return x[0]**2+x[1]**2
def sc(s,x):return (s*x[0],s*x[1])
def quot(x,y):
    z=mul(x,conj(y)); n=norm(y); return (round(F(z[0],n)),round(F(z[1],n)))
def div(x,y):
    z=mul(x,conj(y)); n=norm(y)
    assert z[0]%n==z[1]%n==0
    return (z[0]//n,z[1]//n)
def divides(y,x):return all(t%norm(y)==0 for t in mul(x,conj(y)))
def egcd(a,b):
    u,v=(1,0),(0,0)
    while b!=(0,0):
        q=quot(a,b); a,b=b,sub(a,mul(q,b));u,v=v,sub(u,mul(q,v))
    return a,u
def ideal_coset(row,s):
    a,b,c,rev=row
    if rev:a,b,c=map(conj,(a,b,c))
    g,u=egcd(sc(s,a),c)
    if not divides(g,sc(s,b)):return None
    return mul(u,div(sc(-s,b),g)),div(c,g)
def density(rows,ss):
    M=(1,0); cs=[]
    for row,s in zip(rows,ss):
        C=ideal_coset(row,s)
        if C is None:return F(0)
        r,m=C
        for t,n in cs:
            if not divides(egcd(m,n)[0],sub(r,t)):return F(0)
        cs.append(C)
        M=div(mul(M,m),egcd(M,m)[0])
    return F(1,norm(M))
def den(row,z):
    a,b,c,rev=row
    w=mul(add(mul(a,conj(z) if rev else z),b),conj(c))
    n=norm(c)
    return n//gcd(n,w[0],w[1])
def divisors(n):return [d for d in range(1,n+1) if n%d==0]
def primes(n):return [a for a in range(2,n+1) if n%a==0 and all(a%b for b in range(2,int(a**.5)+1))]
def primary(n,p):
    k=1
    while n%p==0:n//=p;k*=p
    return k
def audit():
    rng=random.Random(64666); total=0; cdf_checks=0; pmf_checks=0
    for j in range(90):
        rows=[]
        for i in range(rng.randint(1,4)):
            a=(rng.randint(-3,3),rng.randint(-3,3))
            if a==(0,0):a=(1,0)
            b=(rng.randint(-3,3),rng.randint(-3,3));c=rng.choice([(1,0),(1,1),(2,0),(2,1),(3,0),(2,2)])
            rows.append((a,b,c,bool(rng.getrandbits(1))))
        M=lcm(*(norm(r[2]) for r in rows))
        ct=Counter(tuple(den(r,z) for r in rows) for z in product(range(M),repeat=2))
        total+=M*M
        for i,row in enumerate(rows):
            ds={d[i] for d in ct}
            assert ds=={d for d in divisors(lcm(*ds)) if d%gcd(*ds)==0}
        for ss in set(tuple(rng.choice(divisors(norm(r[2]))) for r in rows) for _ in range(25))|set(ct):
            observed=F(sum(n for d,n in ct.items() if all(s%v==0 for s,v in zip(ss,d))),M*M)
            assert observed==density(rows,ss),(rows,ss,observed)
            cdf_checks+=1
        local={}
        for p in primes(M):
            local[p]=Counter()
            for d,n in ct.items():
                local[p][tuple(primary(v,p) for v in d)]+=n
        for d in product(*(sorted({d[i] for d in ct}) for i in range(len(rows)))):
            predicted=F(1)
            for p in local:
                pv=tuple(primary(v,p) for v in d); m=primary(M,p); s=M//m
                val=F(0)
                choices=[(0,1) if v>1 else (0,) for v in pv]
                for bits in product(*choices):
                    ss=tuple(s*v//p**b for v,b in zip(pv,bits))
                    val+=(-1)**sum(bits)*density(rows,ss)
                assert val==F(local[p][pv],M*M)
                predicted*=val
            assert predicted==F(ct[d],M*M)
            pmf_checks+=1
    print('systems=90 period_points=',total,'cdf_checks=',cdf_checks,'pmf_checks=',pmf_checks)
if __name__=='__main__': audit()
