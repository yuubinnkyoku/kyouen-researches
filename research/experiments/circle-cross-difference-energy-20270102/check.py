from collections import Counter
from itertools import combinations
from math import comb
from random import Random

def shell(q,u,v,N,B=15):
    return frozenset((x,y) for x in range(-B,B+1) for y in range(-B,B+1)
                     if (q*x-u)**2+(q*y-v)**2==N)

def antipode(p,q,u,v):
    a,b=2*u-q*p[0],2*v-q*p[1]
    return (a//q,b//q) if a%q==b%q==0 else None

def pairs(A,q,u,v):
    return sum(antipode(p,q,u,v) in A for p in A)//2

def subsets(P):
    return [frozenset(z) for r in range(len(P)+1) for z in combinations(sorted(P),r)]

def direct(A,B):
    return Counter((x-X,y-Y) for x,y in A for X,Y in B)

def verify(A,B,q,u,v):
    d=direct(A,B)
    nz={a:b for a,b in d.items() if a!=(0,0)}
    assert max(nz.values(),default=0)<=2
    C={p for p in A if antipode(p,q,u,v) in B}
    k=len(C); m=pairs(C,q,u,v); t=len(A&B)
    D=comb(k,2)-m
    assert sum(x==2 for x in nz.values())==D
    assert sum(x==1 for x in nz.values())==len(A)*len(B)-t-2*D
    assert sum(x*x for x in d.values())==len(A)*len(B)+t*(t-1)+2*D
    # Direct exact displacement set, not just histogram.
    predicted=set()
    for p,z in combinations(C,2):
        a,b=q*(p[0]+z[0])-2*u,q*(p[1]+z[1])-2*v
        assert a%q==b%q==0
        w=(a//q,b//q)
        if w!=(0,0):
            assert w not in predicted
            predicted.add(w)
    assert predicted=={w for w,r in nz.items() if r==2}
    return max(nz.values(),default=0)<=1

def test_all_cross(q,u,v,N):
    P=shell(q,u,v,N)
    S=subsets(P)
    for A in S:
        for B in S:
            verify(A,B,q,u,v)
    print(f'cross: q={q} center=({u}/{q},{v}/{q}) N={N} n={len(P)} subset_pairs={len(S)**2}')
    return len(S)**2

def check_max(P,q,u,v):
    S=subsets(P); best=0; cnt=0
    for A in S:
        sidon=verify(A,A,q,u,v)
        assert sidon == (pairs(A,q,u,v)<=1)
        if sidon:
            if len(A)>best: best,cnt=len(A),1
            elif len(A)==best: cnt+=1
    m=pairs(P,q,u,v)
    assert (best,cnt)==((len(P)-m+1,m*2**(m-1)) if m else (len(P),1))
    print(f'self: q={q} center=({u}/{q},{v}/{q}) n={len(P)} m={m} subsets={len(S)} max={best} maximizers={cnt} energy={sum(v*v for v in direct(P,P).values())}')

def main():
    total=0
    # One centered, one half-integer centered, one not half-lattice; translated/mixed subsets.
    for args in [(1,0,0,5),(2,1,1,10),(3,1,0,25),(1,3,-2,1)]:
        total+=test_all_cross(*args)
    P=shell(1,0,0,25)
    check_max(P,1,0,0)
    check_max(P-{(5,0),(-4,3),(3,4)},1,0,0)
    check_max(shell(3,1,0,25),3,1,0)
    # Exhaustive full shells within a complete radius window, plus random subpairs.
    rng=Random(20270102); count=0; trial=0
    for q in range(1,6):
        for u in range(q):
            for v in range(q):
                for N in range(1,121):
                    P=shell(q,u,v,N)
                    if not P: continue
                    verify(P,P,q,u,v); count+=1
                    assert pairs(P,q,u,v)==(len(P)//2 if (2*u)%q==(2*v)%q==0 else 0)
                    for _ in range(4):
                        A={p for p in sorted(P) if rng.randrange(2)}
                        B={p for p in sorted(P) if rng.randrange(2)}
                        verify(A,B,q,u,v);trial+=1
    print(f'cross exhaustive={total}; complete shells={count}; random cross checks={trial}; all assertions passed')
if __name__=='__main__': main()
