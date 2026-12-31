from collections import Counter
from math import gcd, isqrt

def widths(P,a,b):
    xs=[a*x-b*y for x,y in P]
    ys=[b*x+a*y for x,y in P]
    return max(xs)-min(xs),max(ys)-min(ys)

def divisors(n):
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            yield d
            if d*d != n:yield n//d

def mu(n):
    m=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p;m=-m
            if n%p==0:return 0
        p+=1
    if n>1:m=-m
    return m

def phi(n):
    return sum(gcd(n,b)==1 for b in range(1,n+1))

D=[(-1,0),(0,-1),(1,0),(0,1)]
R=[(0,0),(2,0),(2,1),(0,1)]
F=[(-5,0),(0,-5),(5,0),(0,5),(3,4)]
C=[(3,4),(4,3),(-3,4),(-4,-3),(0,5)]
# All explicitly cyclic; R lies on center (1, .5).
N=120
checks=0
for P in [D,R,F,C]:
    allc=Counter();prim=Counter()
    for a in range(-N,N+1):
        for b in range(-N,N+1):
            if not(a or b):continue
            w,h=widths(P,a,b)
            # restrict to extents <= N (all possible z in this range:
            # for these integer sets there is a difference with length >= 2).
            if w>N or h>N:continue
            allc[w,h]+=1
            if gcd(a,b)==1:prim[w,h]+=1
    for w in range(1,N+1):
        for h in range(1,N+1):
            n=gcd(w,h)
            assert prim[w,h]==sum(mu(d)*allc[w//d,h//d] for d in divisors(n)),(P,w,h)
            checks+=1
    if P==D:
        assert all(w==h and w%2==0 and c==8*phi(w//2) for (w,h),c in prim.items())
        assert len(prim)==N//2
    if P==R:
        ratio_t=Counter()
        for (w,h),c in prim.items():
            g=gcd(w,h)
            ratio_t[(w//g,h//g)]+=1
        assert max(ratio_t.values())==1
    if P==F:
        for a in range(1,N//10+1):
            c=4*sum(mu(d)*(a//(2*d)+a//(3*d)+1) for d in divisors(a))
            assert prim[10*a,10*a]==c,(a,c,prim[10*a,10*a])
    print('shape',P,'cells',N*N,'primitive nonzero extents',len(prim))
# Direct larger-scale closed-form cross-check on the pentagonal degenerate support interval.
for m in range(1,2001):
    direct=4*sum(gcd(m,b)==1 for b in range(-(m//2),m//3+1))
    inv=4*sum(mu(d)*(m//(2*d)+m//(3*d)+1) for d in divisors(m))
    assert inv==direct
print('Möbius identities',checks,'pentagon diagonal m=1..2000')
