# Exact minimum for nonsquare k

For split prime p≡1 mod4, p≥13, and k nonsquare, let C(t)=(t,t+k/t), t∈Fp*. For each P=(r,s) external to C, let N(P) count distinct unordered triples from C that form a zero generalized circle determinant with P. Then

min N = ceil((p−1)(p−6)/6).

If p≡1 mod12 the only minimizer is (0,0). If p≡5 mod12 the minimizers comprise (0,0) and precisely those (0,s) with s≠0, χ(s²−4k)=−1 and −s x³/k+3x²−k irreducible over Fp. There are exactly (p+4)/3 minimizers in this latter case. The characterization is computable by fixed-degree gcd with X^p−X using O(log p) field operations.

## Proof

Write n=p−1, λ=(r−s)/k. The previously derived general incidence formula follows by restricting uv+B u+C v+D=0 to C(t) and applying Vieta; the three roots x,y,z satisfy E2+λE3−rE1+rs−k=0. Here Ei are elementary symmetric polynomials. Every three distinct points on the hyperbola are noncollinear, so no generalized line case is omitted.

For the ordered triple count including repetitions, solve z(x+y+λxy−r)=k−rs+r(x+y)−xy. In nonzero x,y the vanishing counts of the two sides' coefficients are A0=n−[λ≠0]−[r≠0], B0=n−[r≠0]−[r≠0 and rs≠k]; their simultaneous vanishing is exactly xy=k, x+y=s, having J=1+χ(s²−4k) solutions. The external point condition is 1+λr≠0. Therefore T=n²−A0−B0+pJ. On the diagonal x=y, the root counts of A and B there are a=#nonzero roots of λx²+2x−r, b=#nonzero roots of x²−2rx+rs−k. Both vanish together only when s²=4k, impossible for nonsquare k. The diagonal count is E=n−a−b and full diagonal H=#nonzero roots of λx³+3x²−3rx+rs−k. Inclusion-exclusion yields 6N=T−3E+2H.

The discriminants of the two quadratic polynomials are 4(1+λr) and 4k(1+λr), with opposite nonzero quadratic characters. If both polynomials are quadratic, there are therefore exactly two roots altogether before excluding zero. If λ=0, the first is linear, so there is one fewer root. Additionally zero is a root of the first iff r=0 and of the second iff rs=k. Thus

a+b=2−[r=s]−[r=0]−[rs=k].

Combining counts gives exact identity

6N=(p−1)(p−6)+10−4[r=s]−6[r=0]−4[rs=k]+pJ+2H.

J∈{0,2}. For nonsquare k, r=s and rs=k are mutually exclusive, as are r=0 and rs=k. So the correction is nonnegative: at (0,0) it is 2H, at r=0,s≠0 it is 4+pJ+2H, and elsewhere it is at least 6. At origin, J=0 because −1 is square, and H=1+χ(3k). By quadratic reciprocity χ(3)=1 for p≡1 mod12, −1 for p≡5 mod12. Thus correction at origin is respectively 0 or 4, exactly the amount required to round the lower bound to an integer. The equality characterization follows immediately. In the second case p≡5 mod12, at r=0,s≠0 H=0 is equivalent to irreducibility because the nonzero constant term precludes root zero.

For the number in the second case, let D=s²−4k. Counting (s−y)(s+y)=4k gives sum χ(D)=−1, and D is never zero. Thus there are (p−1)/2 values of s with D square and (p+1)/2 with D nonsquare; origin is of the latter type. For s≠0 the polynomial F_s=−s x³/k+3x²−k has nonzero discriminant −27D. Since χ(−27)=−1 here, F_s has exactly one root for D square (Frobenius acts on its three distinct roots as a transposition); for D nonsquare it has zero or three roots (Frobenius acts as identity or 3-cycle). Across all s, every x≠0 is a root for exactly one s=k(3x²−k)/x³: total H=p−1. Origin contributes two roots, so nonzero s contribute p−3. The D-square cases contribute (p−1)/2. There are consequently (p−5)/6 nonzero D-nonsquare s with H=3, and (p−1)/2−(p−5)/6=(p+1)/3 with H=0. Add the origin.

## Independent audit

check.py independently enumerates lifted-plane intersections, from distinct triples (u,v,uv) rather than constructing the cubic's roots, then compares with the general count and this exact correction and equality characterization. The audit also includes p=5 as a small check without needing it in the stated theorem. This is a finite-field incidence result; not a claim about integer grid capacity or game complexity.

Independent root audit: independent.cpp evaluates the lifted 4-point determinant in original orthogonal coordinates (not the cubic count) for one nonsquare k per prime p=13,17,29,37,41,53. For each it checks the exact formula, equality characterization, and number of minimizers for every external point. Reproduce: `g++ -O3 -std=c++17 independent.cpp -o /tmp/kyouen65-check && /tmp/kyouen65-check`. Every nonzero nonsquare parameter is equivalent under u,v → a u,a v, k→a²k; the theorem is proved for all k directly. See independent-output.txt. The earlier general formula is recorded in [the preceding item](../../knowledge/items/K8368-one-isotropic-hyperbola-external-incidences.md); its identifier clashes with a separate legacy item, so we deliberately use an unambiguous path, not a relation target.
