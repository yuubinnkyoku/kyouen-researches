# Independent derivation — GQ(2,4), caps, and the srg(40,12,2,4) pair

Everything below was computed from explicit forms in this directory, with exact integer /
finite-field arithmetic (Python 3.12.13, sympy 1.14.0). No table was hard-coded.
Scratch directory only; no git writes.

## Files

| file | content |
|---|---|
| `util_fields.py` | GF(4), GF(16), GF(25) arithmetic + field self-tests |
| `step1_gq24.py` | GQ(2,4) built two ways; strong-regularity verification; isomorphism |
| `step2_indep.py` | independence polynomial of the 27-vertex graph (two algorithms) |
| `step3_factor.py` | factorisation over Q, exact root counts, roots, log-concavity |
| `step4_srg40.py` | W(3,3) and Q(4,3); srg verification; cap counts |
| `step5_caps_check.py` | ovoid/line-intersection structure of the caps |
| `step6_consistency.py` | third counting route via (k-1)-cap extensions |
| `gq24_routeA_edges.txt`, `gq24_routeB_edges.txt` | the 135 edges of the two models |
| `step*_out.txt`, `irreducibility_check.txt` | captured output |

## 1. The point graph of GQ(2,4)

**Route A (primary): the dual of the Hermitian variety H(3,4) = GQ(4,2).**
Ambient space F_4^4 with the Hermitian form h(x,y) = sum_i conj(x_i) y_i, conj = x -> x^2.
* isotropic points: 45 = (q^2+1)(q^3+1) with q=2  (each line 5 points, each point 3 lines,
  27*5 = 45*3 = 135 incidences);
* lines = totally isotropic 2-dim F_4-subspaces: 27 = (q+1)(q^3+1);
* dual graph: vertices = the 27 lines, adjacent iff the lines meet.
Verified: n=27, 10-regular, lambda=1, mu=5, the exact identity
A^2 = kI + lambda A + mu(J-I-A) checked entrywise, spectrum 10^1, 1^20, (-5)^6;
45 triangles (= the 45 dual lines = points of H(3,4)), 5 through each vertex, every edge in
exactly one triangle.  => srg(27,10,1,5) = GQ(2,4) point graph.

**Route B (independent cross-check): the 27 lines of the Fermat cubic
x1^3+x2^3+x3^3+x4^3 = 0 over F_25 (char 5, char != 3 => smooth).**
All lines of PG(3,25) were enumerated in RREF (407526 of them, matching
((q^4-1)(q^3-1))/((q^2-1)(q-1))); exactly 27 lie on the cubic, and F was re-verified to
vanish at all 26 F_25-points of each.  The surface has 801 = q^2+7q+1 F_25-points.
Meeting test = rank over F_25 of the stacked generators < 4; cross-checked (i) against an
explicit 4x4 determinant on all 351 pairs and (ii) against the closed-form prediction on the
nine lines {x1 = a x2, x3 = b x4}, a^3 = b^3 = 1.

* meeting graph: 135 edges, 16-regular? no -> 10-regular, lambda=1, mu=5, spectrum
  10^1,1^20,(-5)^6, 45 tritangent planes (triangles), 5 per line, every edge in one
  => srg(27,10,1,5);
* skewness graph = its complement: srg(27,16,10,8) (the Schlafli graph), spectrum
  16^1, 4^6, (-2)^20.

An explicit isomorphism Route A -> Route B was found and verified on all 729 vertex pairs.

## 2. Independence polynomial of the GQ(2,4) point graph

Z(x) = 1 + 27x + 216x^2 + 720x^3 + 1080x^4 + 648x^5 + 72x^6

c_1..c_6 = **27, 216, 720, 1080, 648, 72**  (and c_7 = 0, so alpha = 6).

Cross-checks:
* c_1 = 27 = n  (agree);
* c_2 = 216 = C(27,2) - 135 = 351 - 135  (agree; 135 edges);
* two algorithms (bitset DFS over the complement, and a brute-force scan of all k-subsets)
  agree for every k, on both the Route A and the Route B graph;
* c_3 = 720 also reproduced by the inclusion-exclusion identity
  C(n,3) - m(n-2) + sum_v C(d_v,2) - #triangles;
* a third route (step6: summing (k-1)-cap extensions, k*c_k = sum of extensions) reproduces
  every c_k.
* alpha = 6 confirmed by exhaustive enumeration (no 7-cap).  There are 72 six-caps and
  **none of them is an ovoid**: every 6-cap misses exactly 15 of the 45 lines (a cap can
  never meet a line twice).  This agrees with the classical fact that GQ(2,4) has no ovoid.

## 3. Factorisation, roots, log-concavity

* Irreducible over Q (sympy factor_list; independently certified by irreducibility mod
  7, 11, 17, 29, 31, 37).  Squarefree.  Monic form:
  x^6 + 9x^5 + 15x^4 + 10x^3 + 3x^2 + (3/8)x + 1/72.
* **All six roots are real and negative.**  Exact Sturm count over Q: 6 roots in
  (-oo,0), 0 in (0,oo), 0 zero roots.  Z(-x) has signs + - + - + - + (6 sign changes), so
  all roots of Z are negative.

Roots to 12 significant digits (each certified against an exact rational isolating
interval of width < 1e-13; high-precision values agree to 40+ digits between
mpmath.polyroots and sympy.nroots):

    -7.07010605793
    -0.659700293884
    -0.617077595241
    -0.393181709258
    -0.197924163256
    -0.0620101804346

Exact symmetric-function checks: sum = -9 = -c_5/c_6, product = 1/72 = c_0/c_6,
sum of reciprocals = -27 = -c_1/c_0.

* **Log-concavity: strictly log-concave, no failing or tight index.**
  k=1: 729 > 216; k=2: 46656 > 19440; k=3: 518400 > 233280; k=4: 1166400 > 466560;
  k=5: 419904 > 77760.  Ratios c_{k+1}/c_k = 27, 8, 10/3, 3/2, 3/5, 1/9 are strictly
  decreasing.  Newton's inequalities also hold (consistent with all roots being real).

## 4. W(3,3) and Q(4,3)

* W(3,3): the 40 points of PG(3,3), symplectic form B = x1y2 - x2y1 + x3y4 - x4y3,
  adjacent iff B = 0.
* Q(4,3): the 40 points of x1^2+...+x5^2 = 0 in PG(4,3), adjacent iff sum x_i y_i = 0.
* Both verified: n = 40, 12-regular, lambda = 2, mu = 4, A^2 identity exact,
  spectrum 12^1, 2^24, (-4)^15; 40 lines (4-cliques), no 5-clique, 4 lines per point,
  every edge on exactly one line (GQ(3,3) axioms).

Cap counts (exhaustive enumeration; brute force over all k-subsets agrees for k <= 6;
(k-1)-cap extension identity agrees for every k):

| k | W(3,3) | Q(4,3) |
|---|---|---|
| 1 | 40 | 40 |
| 2 | 540 | 540 |
| 3 | 3240 | 3240 |
| 4 | 9450 | 9450 |
| 5 | 13824 | 13824 |
| 6 | **10080** | **10800** |
| 7 | 2880 | 5400 |
| 8 | 0 | 1755 |
| 9 | 0 | 360 |
| 10 | 0 | 36 |

**Least k at which the two independence polynomials differ: k = 6.**
W(3,3): c_6 = 10080; Q(4,3): c_6 = 10800.

Consequences / cross-checks:
* alpha(W(3,3)) = 7, alpha(Q(4,3)) = 10 (both by exhaustive enumeration and by an
  independent branch-and-bound).  This matches Thas' theorem that W(3,q) has no ovoid for
  q odd; indeed all 36 ten-caps of Q(4,3) are ovoids (each meets all 40 lines exactly once),
  while W(3,3) has none.  The difference at k = 6 is therefore the first visible sign of
  that geometric asymmetry.
* Since a cap count is an isomorphism invariant, W(3,3) and Q(4,3) are not isomorphic.

## Discrepancies / corrections hit on the way (none smoothed over)

1. My initial labelling was **backwards**: the Schlafli graph srg(27,16,10,8) is the
   *skewness* graph of the 27 lines; the GQ(2,4) point graph is the *meeting* graph
   (= its complement).  The computation caught this (a first run produced the parameters
   in the opposite order); `step1_gq24.py` now asserts the corrected, verified labels.
   Note the same slip appears in the task wording ("the 27 lines ... with adjacency =
   skewness"): skewness gives the Schlafli graph itself, meeting gives its complement.
2. First version of the F_25 rank routine eliminated by *adding* instead of subtracting
   (harmless in char 2, wrong in char 5); it produced a wrong 84-edge meeting graph.  Fixed
   and now cross-checked against an explicit determinant on all 351 pairs.
3. `mpmath.polyroots` takes coefficients in **descending** order; passing the ascending
   list silently solves the reversed polynomial (roots = reciprocals).  The residual check
   |Z(root)| = 6.3e8 exposed it; after the fix the residual is 1e-59.
4. An internal helper counted edges with an extra factor 1/2, making c_2 and c_3 look wrong
   until fixed (they were right).
5. GQ(2,4) has no ovoid: its 72 six-caps each miss 15 of the 45 lines.  An early draft
   comment asserting "each ovoid meets every line once" was deleted rather than kept.
