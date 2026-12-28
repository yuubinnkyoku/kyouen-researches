"""Exact, standard-library-only audit. stdout is deterministic JSON."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from math import comb, gcd
import json

def divide(a,b):
    a=a.copy()
    q=[0]*(len(a)-len(b)+1)
    for j in reversed(range(len(q))):
        q[j]=a[j+len(b)-1]
        for i,v in enumerate(b): a[j+i]-=q[j]*v
    assert not any(a)
    return q

@cache
def phi(n):
    r=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0: r=divide(r,phi(d))
    return r

def nonzero(poly,n):
    a=[0]*n
    for e,c in poly.items(): a[e%n]+=c
    b=phi(n)
    for j in reversed(range(len(a)-len(b)+1)):
        c=a[j+len(b)-1]
        if c:
            for i,v in enumerate(b): a[j+i]-=c*v
    return any(a)

PERMS=[(p,(-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2)))
       for p in permutations(range(4))]
def detzero(es,n):
    # Ellipse (a,b)=(3,2); columns 1, 2x, 2iy, 4(x^2+y^2).
    # Last column's constant 26 subtracts off, leaving 5(z^2+z^-2).
    ans=Counter()
    for p,sgn in PERMS:
        # p[j] = index of row assigned to column j.
        i,j,k=(es[p[t]] for t in (1,2,3))
        for a in (-1,1):
            for b in (-1,1):
                for c in (-1,1): ans[a*i+b*j+2*c*k]+=sgn*b
    return not nonzero(ans,n)

def edge_count(n,r):
    def h(k): return gcd(n,k) if r%gcd(n,k)==0 else 0
    return (n**3-6*n*n+8*n+3*n*h(2)-6*h(4))//24

def maxsafe(n,r):
    forbidden=[sum(1<<x for x in a) for a in combinations(range(n),4) if sum(a)%n==r]
    bylast=[[] for _ in range(n)]
    for m in forbidden: bylast[m.bit_length()-1].append(m)
    best=0
    def visit(m,i):
        nonlocal best
        k=m.bit_count()
        best=max(best,k)
        for j in range(i,n):
            if k+n-j<=best: break
            v=m|1<<j
            if all(v&e!=e for e in bylast[j]): visit(v,j+1)
    visit(0,0)
    return best

def main():
    geometry=0
    for n in range(4,12):
        for rate,shift in [(4,0),(4,1),(4,2),(4,3),(8,1)]:
            order=n*rate
            for h in combinations(range(n),4):
                es=[rate*i+shift for i in h]
                got=detzero(es,order)
                expect=(sum(es)%order==0)
                assert got==expect,(n,rate,shift,h)
                geometry+=1
    countchecks=0
    for n in range(4,51):
        d=Counter(sum(q)%n for q in combinations(range(n),4))
        for r in range(n):
            assert edge_count(n,r)==d[r]
            countchecks+=1
        assert sum(d.values())==comb(n,4)
    caps={}
    for p in (5,7,11,13,17,19,23):
        k=(p+14)//4
        assert all(maxsafe(p,r)==k for r in (0,1))
        caps[p]=k
    print(json.dumps(dict(exact_cyclotomic_determinants=geometry,active_target_counts_checked=countchecks,prime_capacity_bruteforce=caps,n12_phase_edge_counts=[edge_count(12,i) for i in range(4)]),indent=2,sort_keys=True))
if __name__=='__main__': main()
