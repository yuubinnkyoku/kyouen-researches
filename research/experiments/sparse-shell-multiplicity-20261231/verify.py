"""Exact small-circle and independent shell audits. Python 3.10+ stdlib."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, lcm
from functools import lru_cache
import json


def mul(u, v):
    a, b = u
    c, d = v
    return a*c-b*d, a*d+b*c


def norm(u):
    return u[0]**2+u[1]**2


def conj(u):
    return u[0], -u[1]


def pw(z, e):
    out = (1, 0)
    for _ in range(e):
        out = mul(out, z)
    return out


def divide(u, v):
    x, y = mul(u, conj(v))
    return Q(x, norm(v)), Q(y, norm(v))


def v2(n):
    return (n & -n).bit_length()-1


@lru_cache(None)
def sfactors(n):
    # Small integers from finite geometric window only.
    ans = []
    d = 2
    while d*d <= n:
        k = 0
        while n % d == 0:
            n //= d
            k += 1
        if k and d % 4 == 1:
            ans.append((d, k))
        d = 3 if d == 2 else d+2
    if n % 4 == 1 and n > 1:
        ans.append((n, 1))
    return tuple(ans)


def H2(q, B):
    if q % 2:
        return 2*q*q
    return q*q//(1 << (v2(B) % 2))


@lru_cache(None)
def box(f, k):
    if not f:
        return 1
    (p, e), *rest = f
    return min(p**(e//t)*box(tuple(rest), k//t)
               for t in range(1, min(k, e+1)+1))


def geometry():
    ranks, parity, five = Counter(), Counter(), Counter()
    centres = groups = threshold = better = 0
    witness = {}
    for q in range(1, 17):
        for b in range(q):
            for a in range(b+1):
                if gcd(gcd(a,b),q) != 1:
                    continue
                centres += 1
                mult = Counter((q*x-a)**2+(q*y-b)**2
                               for x,y in product(range(-11,12),repeat=2))
                for N, n in mult.items():
                    if not N or n<2:
                        continue
                    t = Q(N,q*q)
                    A, B = t.numerator, t.denominator
                    f = tuple((p,e) for p,e in sfactors(A) if q%p)
                    F = 1
                    for p,e in f:
                        F *= p**e
                    h = H2(q,B)
                    groups += 1
                    for m in range(2, n+1):
                        threshold += 1
                        bound = 4*box(f,m-1)
                        assert h <= bound, (q,a,b,A,B,m,h,bound)
                        ranks[len(f)] += 1
                        par = 'odd' if q%2 else 'even_k'+str(1<<(v2(B)%2))
                        parity[par] += 1
                        if m>=5 and len(f)<=2:
                            assert h*h<=16*F
                            five[len(f)] += 1
                            if m>=(witness.get('m',0)):
                                witness = dict(q=q,a=a,b=b,A=A,B=B,m=m,F=F,H2=h,bound=bound)
                        # Strict improvements over non-parity K8253 determinant H^2 bound.
                        if bound**(m*(m-1)//2) < m**m * F**(m*m//4):
                            better += 1
    return dict(centres=centres,window_classes=groups,thresholds=threshold,
                thresholds_by_rank=dict(ranks),thresholds_by_parity=dict(parity),
                m_ge_5_rank_le_2=dict(five),strictly_improves_basic_determinant=better,
                example=witness)


def center(P):
    (a,b),(x,y),(s,t) = P[:3]
    u,v=x-a,y-b
    r,z=s-a,t-b
    k=(x*x+y*y-a*a-b*b)/2
    h=(s*s+t*t-a*a-b*b)/2
    det=u*z-v*r
    assert det
    return (k*z-v*h)/det,(u*h-r*k)/det


@lru_cache(None)
def all5(e):
    # Independent of picked family exponents: enumerate *all* shells at 5^e
    # through integer recurrence X_{n+1}=((2+i)X_n) union ((2-i)X_n).
    if not e:
        return frozenset(((1,0),(-1,0),(0,1),(0,-1)))
    return frozenset(mul(v,w) for v in all5(e-1) for w in ((2,1),(2,-1)))


def audit_family():
    # Cross-check shell recurrence by coordinate scanning at tractable sizes.
    coord_n=0
    for e in range(10):
        N=5**e; shell=set()
        for a in range(-isqrt(N),isqrt(N)+1):
            b=isqrt(N-a*a)
            if a*a+b*b==N:
                shell.update(((a,b),(a,-b)))
        assert shell == all5(e)
        coord_n+=len(shell)
    branches=Counter(); exact=Counter(); cert=Counter()
    best={}; counters=Counter()
    for L in range(1,21):
        U=pw((2,1),L); a,b=U
        for M in range(1,9):
            m=M+1
            A=5**(M*L)
            for kind in ('even_k1','odd','even_k2'):
                V=conj(U) if kind=='even_k1' else mul((0,1),conj(U))
                d0=2*abs(b) if kind=='even_k1' else abs(a-b)
                D=(d0,d0) if kind=='even_k2' else (d0,0)
                B=norm(D); q=2*d0 if kind=='even_k2' else d0
                assert q%2 == (kind=='odd') and gcd(A,B)==1
                W=[mul(pw(U,j),pw(V,M-j)) for j in range(m)]
                w0=W[0]
                def fromshell(w):
                    return divide((w[0]-w0[0],w[1]-w0[1]),D)
                P=[fromshell(w) for w in W]
                assert len(set(P))==m and all(x.denominator==y.denominator==1 for x,y in P)
                C=divide((-w0[0],-w0[1]),D)
                assert lcm(C[0].denominator,C[1].denominator)==q
                if m>=3:
                    assert center(P)==C
                    counters['centres_recovered_from_three_points']+=1
                assert all((x-C[0])**2+(y-C[1])**2==Q(A,B) for x,y in P)
                shell=all5(M*L)
                assert len(shell)==4*(M*L+1)
                # Divisibility in Z[i] via dot/cross products, independent
                # of constructively chosen W. Counts global multiplicity.
                count=0; dx,dy=D
                for X,Y in shell:
                    x,y=X-w0[0],Y-w0[1]
                    if (x*dx+y*dy)%B==0 and (y*dx-x*dy)%B==0:
                        count+=1
                assert count>=m and H2(q,B)<=4*5**(M*L//(count-1))
                branches[kind]+=1
                if count==m: exact[kind]+=1
                if H2(q,B) > 4*5**(M*L//m):
                    assert count==m
                    cert[kind]+=1
                frac=Q(q*q,5**L)
                if kind not in best or frac>best[kind][0]:
                    best[kind]=(frac,L,q)
    return dict(cases_by_branch=dict(branches),exact_m_by_full_shell=dict(exact),
                exact_m_certified_by_bound=dict(cert),large_exact_checks=dict(counters),
                cartesian_scan_shell_points=coord_n, best_squared_ratio={
                    k:dict(ratio=str(v[0]),L=v[1],q=v[2]) for k,v in best.items()})

if __name__ == '__main__':
    print(json.dumps(dict(window=geometry(),sharpness=audit_family()),indent=2,sort_keys=True))
