# General-position radial embedding of bipartite graphs

For a finite simple bipartite graph (G=(L,R,E)), select distinct prime radii (r_j>0) for (j\in R) and distinct positive rational parameters (t_i) for (i\in L). Put (u_i=((1-t_i^2)/(1+t_i^2),2t_i/(1+t_i^2))) and (P_{ij}=r_j u_i) for each edge. All unit directions lie in the open upper half-plane, and distinct directions are nonparallel. We prove that parameters can be chosen so that four distinct board points lie on a generalized circle (genuine circle or line) exactly when their edges have one common left vertex, one common right vertex, or form a four-cycle.

## Four-point classification

Classify by multiplicities of left vertices.
* (4): the four points lie on one ray. (3,1): three points fix their line through the origin, and the fourth is on a nonparallel ray, so no generalized circle contains all.
* (2,2): no collinearity. A genuine circle equation `|P|² + D x + E y + F=0` restricted to each ray is a quadratic in radius; the product of the two radii is its constant F. Conversely equal products permit solving two independent linear equations for D,E that set the two sums of roots, giving a genuine circle since it contains distinct real points. Prime factorization makes products equal exactly for identical unordered radius pairs, i.e. a four-cycle.
* (2,1,1): fix the doubled ray and one singleton ray, distinct. Three points determine a genuine circle, not origin-centered because two distinct radii occur. The remaining point moves along another origin-centered circle, which intersects this circle in at most two points. Choose its direction away from finitely many values.
* (1,1,1,1): equal radii give a common origin-centered circle. Otherwise choose one point to vary whose radius differs from at least one of the fixed three. Their unique generalized circle differs from the varying point's origin-centered circle. Again at most two intersections. In each case choose directions distinct.

For any nonforced quadruple, its generalized-circle determinant therefore is a nonzero polynomial after clearing denominators. Each row becomes `[r_j²(1+t_i²), r_j(1−t_i²),2r_j t_i,1+t_i²]`; total degree at most 8. Multiply all nonforced determinant polynomials and all differences t_i−t_j. The resulting nonzero polynomial has total degree (D\le 8\binom{|E|}{4}+\binom{|L|}{2}). A nonzero multivariate polynomial of total degree ≤D cannot vanish on all of `{1,…,D+1}^{|L|}`, by induction on variables and the univariate root bound. Hence positive integer parameters can be chosen avoiding every unwanted event simultaneously. Common multiplication by the LCM of rational denominators yields distinct integer points with the same incidences.

## Consequences

A line containing q≥5 points has all four-subsets collinear, hence all in one direction; the same-radius and four-cycle patterns are genuine circles, not lines. A genuine circle contains at most two points of a ray. If it contains ≥5 and a repeated direction then a 2+1+1 quadruple occurs, impossible. Otherwise all directions distinct and every four-subset must have equal radius, hence all share one right vertex. Thus for q≥5 the forbidden q-sets are exactly q-edge stars, and the game is edge selection with degrees at most q−1 on both sides. For q=4, avoid four-cycles as well as degree-4 stars. The maximum size for q≥5 is bipartite b-matching, with r=q−1, source-to-left and right-to-sink capacities r and each graph edge capacity one; by max-flow/min-cut it equals `min_{U⊆L,V⊆R} r(|L\U|+|V|)+e(U,R\V)`. The forbidden four-edge count is `sum_v C(deg(v),4)+sum_{i<i'} C(|N(i)∩N(i')|,2)`, disjoint patterns.

This concerns arbitrary finite integer partial point boards, not full square lattices. No Grundy or winning-strategy formula is claimed. The proof is distinct from the higher-dimensional two-layer pattern in K0715.

## Reproduction

`python3 scripts/verify.py | diff - output/audit.json`
`sha256sum -c MANIFEST-sha256`

The script enumerates all four-point sets on 16 complete bipartite grids with 2–5 directions/radii, checks the exact integer determinant, compares incidence counts, and checks every five-set by its four-subsets. Every three distinct points define a unique generalized circle, so this is a valid five-point test. All subgraphs inherit the tested incidence property. Finite tests support but do not replace the general proof.
