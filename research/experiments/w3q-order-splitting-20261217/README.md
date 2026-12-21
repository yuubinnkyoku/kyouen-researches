# The Smith form of f(A) is arithmetic in Z[x]/(m_A)

Round 120. Generated from `output/splitting.json`; do not edit by hand.

Gates: **900 passed, 0 failed.**

## Theorem (local splitting)

For an integer matrix `A` diagonalisable over `Q` with distinct integer eigenvalues
`lambda_i` of multiplicities `n_i`, and `D = prod_{i<j} (lambda_i - lambda_j)`:

    coker f(A) (x) Z_(p) = (+)_i ( Z / p^{v_p(f(lambda_i))} Z )^{n_i}    for p not dividing D.

So away from the discriminant the p-adic exponents of the invariant factors are read
off from `f` at the eigenvalues, with no Smith form at all.

## Sweep

- cells: 288, covered by the theorem: 237,
  of which non-vacuous: 26
- uncovered cells: 51, disagreements there: 18

## Boards

| board | (s,t) | Laplacian eigenvalues | multiplicities | discriminant | critical group |
|:--|:--|:--|:--|:--|:--|
| doily | (2, 2) | [0, 5, 9] | [1, 9, 5] | -180 = {2: 2, 3: 2, 5: 1} | [5, 5, 5, 15, 45, 45, 45, 45] |
| GQ(2,4) | (2, 4) | [0, 9, 15] | [1, 20, 6] | -810 = {2: 1, 3: 4, 5: 1} | [9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 45, 135, 135, 135, 135, 135] |
| W(3,3) | (3, 3) | [0, 10, 16] | [1, 24, 15] | -960 = {2: 6, 3: 1, 5: 1} | [10, 10, 10, 10, 10, 10, 10, 10, 40, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160, 160] |
| H(3,4) | (4, 2) | [0, 9, 15] | [1, 20, 24] | -810 = {2: 1, 3: 4, 5: 1} | [3, 3, 3, 3, 3, 3, 15, 15, 15, 15, 45, 45, 45, 45, 45, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135, 135] |

Every nonzero Laplacian eigenvalue divides the discriminant, so no prime is ever
off the discriminant: the theorem is vacuous for the critical group of a regular
graph. That is the corollary, not a gap.

## Sharpness

| witness | prime | covered | predicted | actual |
|:--|:--|:--|:--|:--|
| K2 laplacian | 2 | False | [1] | [] |
| doily laplacian | 3 | False | [2, 2, 2, 2, 2] | [1, 2, 2, 2, 2] |
| doily laplacian | 5 | False | [1, 1, 1, 1, 1, 1, 1, 1, 1] | [1, 1, 1, 1, 1, 1, 1, 1] |
<!-- spreads:begin -->

## The spread complex is linear only at q = 2

| q | points | lines | spreads | size | intersections (shared -> pairs) | linear |
|:--|:--|:--|:--|:--|:--|:--|
| 2 | 15 | 15 | 6 | 5 | {'1': 15} | True |
| 3 | 40 | 40 | 36 | 10 | {'1': 360, '4': 270} | False |
| 5 | 156 | 156 | 300 | 26 | {'1': 15600, '6': 29250} | False |

Facets of the spread complex are sets of lines, so linearity asks whether two
spreads share at most one line. They do only at q = 2. The double count
`sum over lines C(m,2) = sum over pairs |S cap T|` makes the failure unconditional.

<!-- spreads:end -->
