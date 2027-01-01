# Saturation and extremal external point counts for a one-isotropic hyperbola

Setup: split prime p≡1 mod 4, t ranges over Fp*, k≠0, C(t)=(t,t+k/t). N(r,s) counts unordered distinct triples on C that together with external P=(r,s) have zero generalized circle determinant. K8262 classifies the host; K8266 concerns a *different* host, an isotropic parabola. The following is a direct affine calculation; no literature priority or integer lattice solver consequence claimed.

Let n=p−1, λ=(r−s)/k, and I denote the indicator. External is equivalent to r(s−r)≠k. For a triple x,y,z, let Ei be its elementary symmetric functions. The lifted plane through three distinct points is a circle uv+B u+C v+D=0 (never an affine line: a line intersects this hyperbola in at most two). Restriction gives t³+(B+C)t²+(k+D)t+Ck=0, so C=−E3/k, D=E2−k, B=−E1−C. Substituting P gives E2+λE3−rE1+rs−k=0. This equation extends symmetrically to ordered triples with repetitions for counting purposes.

With x,y given, write zA=B where A=x+y+λxy−r and B=k−rs+r(x+y)−xy. For x,y≠0, the zeros of A number A0=n−I(λ≠0)−I(r≠0), using y=(r−x)/(1+λx); excluded pole and numerator root cannot coincide because 1+λr≠0. Similarly B0=n−I(r≠0)−I(r≠0 and rs≠k), using y=(k−rs+rx)/(x−r); its exceptional denominator and numerator cannot coincide. Simultaneous zeros mean xy=k, x+y=s because the linear system in elementary symmetric functions has nonzero determinant 1+λr. Their number is J=1+χ(s²−4k). By inclusion/exclusion the number T of ordered triples is n²−A0−B0+pJ. With x=y the numbers of roots (nonzero) for A,B become a=# roots of λx²+2x−r, b=# roots of x²−2rx+rs−k. Both vanish exactly if s²=4k at x=s/2. Thus E=n−a−b+p I(s²=4k) on that diagonal. Full diagonal H counts nonzero roots of λx³+3x²−3rx+rs−k. Answer N=(T−3E+2H)/6. Only fixed-degree gcd with X^p−X via modular powering needed; O(log p) field operations.

If s²≠4k, T≥n²−2n and E≤n, hence 6N≥(p−1)(p−6). If s²=4k, k is square, and exterior implies r≠s/2. Then a=2−I(r=0)−I(r=s), b=2−I(r=s/4) by nonzero square discriminants (the λ=0 case is linear). The H polynomial factors (x−s/2)²(λx+4r/s−1), including the case λ=0. Its two roots coalesce only at r=s/2, which is excluded. Its other root is at infinity or zero when r=s or s/4, respectively; consequently H=2−I(r=s)−I(r=s/4). Substitution shows 6N=(p−4)(p−5)+6−6 I(r∈{0,s,s/4}). When p≥13 these three points are distinct, and off-branch lower bound exceeds (p−4)(p−5) by 2p−14>0. Thus for square k the exact global minimum is (p−4)(p−5)/6 at six points. For nonsquare k no branch exists. In particular **any k is saturated for p≥13**. p=5 can extend as validated, and exact general nonsquare minimum is not asserted.

Checker independently enumerates all distinct triples, their normals in lifted (u,v,uv)-space and intersections of their plane with each vertical P-line, rather than using the cubic to generate matches. All parameters k, external points and test primes are covered. It also checks all-extremizer equivalence, positive saturation, origin simplification and singular branch counts. See check.py, output.txt.

## Independent original-coordinate audit

`independent.cpp` converts the split coordinates to x,y with a square root i of −1, taking x=(u+v)/2, y=(u−v)/(2i), and computes determinants in original (x,y,x²+y²) coordinates, not the lifted-plane intersection generator. All k for p=5,13,17 and a square and a nonsquare k each for p=29,37,41 (k=1 and respectively 2,2,3) were tested. For all 13,910 external cases it compares the actual count of triples with the formula and checks the minimum and equality characterization for square k at p≥13, and lower bound for nonsquare k. Total direct checks: 59,649,072. Independently the Python checker uses all k for p=5,13,17,29,37 (77,088 external cases, 360,384 triple planes).

```sh
python check.py
g++ -O3 -std=c++17 independent.cpp -o /tmp/hyperbola-audit
/tmp/hyperbola-audit
```

The formula is for a fixed finite-field affine conic; the cubic-root calculation yields the count, not an enumeration of all offending triples. These results do not assert a global extremal theorem for arbitrary configurations, integer lifts, or a game outcome.
