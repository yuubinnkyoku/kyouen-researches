# Exact similarity-type census by Gaussian normalization and a 4-D Ehrhart polytope

## Scope

Let P={p_0,...,p_{k−1}} be any finite distinct **noncollinear** integer lattice template (for a forbidden true-circle quadruple take k=4). A copy is an unordered point set similar to P by an arbitrary Euclidean similarity (including reflection), in integer window {0,...,W−1}×{0,...,H−1}. Scale is positive, not fixed, and the copy need not be a subset of a particular centered circle. We also count direct-similarity copies separately. For a fixed finite list of distinct similarity types the individual counts add, but the number of all types may grow with the window: no all-radii or game-outcome complexity conclusion follows.

## Gaussian normalization

Write z_j=p_j−p_0 in Z[i], g=gcd_G(z_1,...,z_{k−1}) (any associated Gaussian gcd), and h_j=z_j/g, h_0=0. All direct similarities P→integer lattice, with p_0 sent to an integer t, are exactly
    p_j ↦ t + w h_j,   w∈Z[i]−{0}, t∈Z[i].
Indeed a direct similarity has multiplier u∈C−{0}. From all u z_j integral and Gaussian Bézout, u g is integral; conversely w=u g integral makes every image integral. This removes denominators globally and is reversible. For a fixed original squared scale S>0, the number of labelled direct embeddings modulo translations is r_2(S |g|²) if S |g|² is a positive integer, zero otherwise. No requirement that the multiplier be a lattice automorphism.

For each w=a+ib, calculate x/y spans s_x,s_y of w h_j. The number of translations fitting the window is (W−s_x)_+(H−s_y)_+. Hence the total labelled direct count is
    D(W,H)=Σ_{w∈Z[i]−{0}} (W−s_x(w))_+ (H−s_y(w))_+.
The reflected map of the window (x,y)↦(x,H−1−y) gives a bijection between direct and reversing similarities. Let e=|Isom(P)|, e_+=|Isom^+(P)| denote global Euclidean isometries preserving the set P. Any two similarities to the same unordered set differ by a symmetry of P (scale ratio=1 by diameter, and noncollinearity gives unique map). Consequently unordered counts are
    all similarities: 2 D(W,H)/e,  direct only: D(W,H)/e_+.
The symmetries can be counted by fixing an ordered source pair and testing both orientation choices for each ordered target pair, O(k²) candidate maps each tested on k points. The verifier uses the slower independent pairwise-distance permutation count for small k.

## Four variables suffice, quasi-polynomial and complexity

Let h_j=x_j+i y_j. For square n×n define the fixed 4-dimensional rational polytope K in (a,b,c,d) by
    0 ≤ a x_j − b y_j + c ≤ 1,
    0 ≤ b x_j + a y_j + d ≤ 1     for every j.
It is bounded: because h_0=0, c,d belong to [0,1], and a+bi is bounded by any nonzero difference h_j from h_0. It is full-dimensional: a,b near 0, c,d near 1/2 strictly satisfy every inequality. All labelled direct embeddings including collapsed w=0 correspond to the integer points of (n−1)K. Collapsed w=0 contributes n². Thus
    D(n,n) = #((n−1)K ∩ Z⁴) − n².
By classical Ehrhart theory, #((n−1)K ∩ Z⁴) is an exact degree-4 quasipolynomial of n−1 with period dividing the lcm r of vertex denominators, valid also at n=1 (0·K contains the origin). Its leading coefficient is the positive 4-volume, so subtracting n² does not lower the degree. The same holds after multiplying by the symmetry factors. In a fixed aspect family W=a_0 t+1,H=b_0 t+1, use the polytope with respective upper bounds a_0,b_0, subtract WH, and the same proof gives an eventual-free degree-4 quasipolynomial in t for positive integer a_0,b_0.

Enumerate the vertices by solving all four independent boundary equalities and testing remaining inequalities (fixed dimension). Compute r. Five exact integer counts per residual class mod r determine the polynomial via finite differences; on that class all further n are evaluable using 5 terms, not by enumerating a large board. The verifier uses the span formula to compute all small counts up to 7r in O(k r²) arithmetic operations and stores residue coefficients. Building coefficients can still be costly in a large template or large r; r is a period, not claimed minimal. For arbitrary binary-encoded W,H, use the same 4 variables with right-hand sides W−1 and H−1, subtract WH; fixed-dimensional Barvinok lattice-point counting gives a polynomial-time *existence of algorithm* in binary input length, not implemented or benchmarked here. That statement does not require interpolation or a small period. The auxiliary symmetry calculation is also polynomial by the pair test above. Arithmetic asymptotics for preprocessing and bit complexity for the theoretical fixed-dimensional algorithm are kept separate.

This refines the order-of-growth observation in K0153 (fixed similarity types cannot cover the entire set of true-circle quadruples). No scholarly priority claim, standard Ehrhart theory is being applied to the concrete similarity parameterization. Primary references:
- T. McAllister and K. Woods, [The Minimum Period of the Ehrhart Quasi-polynomial of a Rational Polytope](https://arxiv.org/abs/math/0310255), denominator period/divisibility.
- A. Barvinok, [A Polynomial Time Algorithm for Counting Integral Points in Polyhedra When the Dimension Is Fixed](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Barvinok/barvinokpolytime.pdf), Math. Oper. Res. 19 (1994), 769–779, fixed-dimension polynomial-time algorithm.

## Exact verification

Run `python verify.py > audit.json`. 7 templates include a square, 2:1 rectangle, generic chiral noncyclic set, chiral true-circle 4-set, rotated/scaled square, triangle, trapezoid. For 2–5 windows, directly enumerate unordered k-subsets and check all scaled pairwise distance matrices by permutations, including directness by orientation; both counts agree (56 checks). Independent fixed-scale edge enumerator vs square-norm formula 280 checks. Vertices and period bound are exact fractions; 146 held-out evaluations in residue classes match the interpolated quartics. Square counts agree with n²(n²−1)/12. The n=10^12+17 chiral cyclic fixture has period bound12 and unordered count 141203703713305555555798916666669391074074085440, obtained by proved polynomial interpolation, not direct large-window enumeration. No performance benchmark or winning-position claim.
