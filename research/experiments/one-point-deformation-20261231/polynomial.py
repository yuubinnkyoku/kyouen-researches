"""Independent exact Sturm root counts for Chebyshev replay of the sharp example."""
from itertools import combinations
from math import prod
import sympy as S
from sharp import P, poly
z=S.Symbol('z')
ps=[poly(T) for T in combinations(P,3)]
# p(t)=(2000*T_d(t),0), |t|<=1.
# The exact sign test places both roots of each quadratic in (-2000,2000).
for a,b,c in ps:
 q=S.Poly(a*z*z+b*z+c,z)
 assert q.count_roots(-2000,2000)==2
for d in range(1,7):
 X=2000*S.chebyshevt(d,z)
 Q=[S.Poly(a*X*X+b*X+c,z) for a,b,c in ps]
 assert all(q.degree()==2*d and q.count_roots(-1,1)==2*d for q in Q)
 # The polynomials for different triples cannot share roots: if they did then X
 # would be a common root of the original quadratics. Also check their exact gcd.
 assert all(S.gcd(p,q).degree()==0 for p,q in combinations(Q,2))
 print(f"d={d} polynomial root audits={len(Q)} pair gcds={len(list(combinations(Q,2)))} distinct parameter exceptions={2*d*len(Q)}")
