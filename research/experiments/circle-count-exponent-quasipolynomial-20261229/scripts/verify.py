from collections import Counter
from itertools import product
from math import gcd,lcm,isqrt,prod
import json

PRIMES=[(5,(1,2)),(13,(2,3)),(17,(1,4)),(29,(2,5)),(37,(1,6)),(41,(4,5))]
def mul(a,b,q):return ((a[0]*b[0]-a[1]*b[1])%q,(a[0]*b[1]+a[1]*b[0])%q)
def one(q):return (1%q,0)
def gp(a,k,q):
    z=one(q)
    while k:
        if k&1:z=mul(z,a,q)
        a=mul(a,a,q);k//=2
    return z
def inv(a,q):
    if q==1:return one(q)
    d=pow((a[0]**2+a[1]**2)%q,-1,q)
    return (a[0]*d%q,-a[1]*d%q)
def cycle(a,q):
    z=one(q);H=[]
    while z not in H:
        H.append(z);z=mul(z,a,q)
    assert z==one(q)
    return H
def conv(A,B,q):
    C=Counter()
    for a,x in A.items():
        for b,y in B.items():C[mul(a,b,q)]+=x*y
    return C
def raw_reps(N):
    out=[]
    for x in range(-isqrt(N),isqrt(N)+1):
        y=isqrt(N-x*x)
        if y*y==N-x*x:
            out.extend((x,t) for t in set([y,-y]))
    return out
def baseline(N,q):
    return Counter((x%q,y%q) for x,y in raw_reps(N))
def factor_data(Q,N0,s):
    F=[(p,pi) for p,pi in PRIMES if (Q*N0)%p][:s]
    assert len(F)==s
    data=[]
    for p,(x,y) in F:
        pi=(x%Q,y%Q);bar=(x%Q,-y%Q)
        assert x*x+y*y==p and gcd(p,Q)==1 and N0%p
        g=mul(pi,inv(bar,Q),Q)
        data.append((p,pi,bar,g,cycle(g,Q)))
    E=lcm(*(len(cycle(bar,Q)) for _,_,bar,_,_ in data),*(len(c) for *_,c in data))
    return data,E
def coefficients(Q,N0,data,E,r):
    beta=one(Q);partial=[];full=[]
    for (_,_,bar,g,H),a in zip(data,r):
        beta=mul(beta,gp(bar,a,Q),Q)
        partial.append(Counter(H[j%len(H)] for j in range(a+1)))
        full.append(Counter({h:E//len(H) for h in H}))
    B=Counter()
    for u,v in baseline(N0,Q).items():B[mul(u,beta,Q)]+=v
    s=len(data);C={}
    for flags in product((0,1),repeat=s):
        cur=B
        for j,f in enumerate(flags):cur=conv(cur,full[j] if f else partial[j],Q)
        C[flags]=cur
    H={one(Q)}
    for *_,G in data:H={mul(h,g,Q) for h in H for g in G}
    mass=conv(B,Counter({h:1 for h in H}),Q)
    top=C[(1,)*s]
    assert all(top[w]*len(H)==E**s*mass[w] for w in set(top)|set(mass))
    assert set().union(*(set(c) for c in C.values()))==set(top)
    return C
def evaluate(C,n):
    out=Counter()
    for flags,cs in C.items():
        k=prod(a for f,a in zip(flags,n) if f)
        if k:
            for w,v in cs.items():out[w]+=k*v
    return out
def direct_brute(Q,N0,data,e):
    # Explicit exponent tuples, no cyclic/group-ring compression.
    lists=[]
    for (_,pi,bar,g,H),k in zip(data,e):
        lists.append([mul(gp(pi,j,Q),gp(bar,k-j,Q),Q) for j in range(k+1)])
    out=Counter()
    for x in product(*lists):
        u=one(Q)
        for z in x:u=mul(u,z,Q)
        for a,b in raw_reps(N0):
            out[mul((a%Q,b%Q),u,Q)]+=1
    return out
configs=branches=checks=lattice_checks=singular=coefficient_checks=0;max_E=0
for Q,N0,s in [(q,n,t) for q in (1,2,3,4,5,7,8,13,15,25,65) for n in (1,2,5) for t in (1,2)]+[(3,2,3),(5,1,3),(7,5,3)]:
    data,E=factor_data(Q,N0,s);configs+=1;max_E=max(max_E,E)
    for r in sorted({(0,)*s,tuple(min(1,E-1) for _ in range(s)),tuple(E-1 for _ in range(s))}):
        C=coefficients(Q,N0,data,E,r);branches+=1;coefficient_checks+=len(C)
        for n in sorted({(0,)*s,(1,)*s,(2,)*s,tuple(i%2 for i in range(s))}):
            e=[E*a+b for a,b in zip(n,r)]
            a=evaluate(C,n);b=direct_brute(Q,N0,data,e)
            assert a==b,(Q,N0,e,a,b)
            checks+=1;singular+=gcd(N0,Q)>1
            N=N0*prod(p**k for (p,*_),k in zip(data,e))
            if N<=50000:
                assert a==baseline(N,Q)
                lattice_checks+=1
print(json.dumps(dict(configurations=configs,residue_branches=branches,coefficients_checked=coefficient_checks,exact_exponent_censuses=checks,direct_lattice_censuses=lattice_checks,singular_censuses=singular,max_period=max_E),indent=2))
