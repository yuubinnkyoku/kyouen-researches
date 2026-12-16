# Audit brief — round 114, the critical (sandpile) group of the collinearity graph

You are auditing a research round in a corpus about the geometry and topology of symplectic
and Hermitian generalised quadrangles. Be adversarial: your job is to find what is wrong,
already known, or overstated. Do not be agreeable.

## Setting

Boards (all point graphs, all strongly regular, all connected):

| board    | n  | k  | lambda | mu | group                |
|----------|----|----|--------|----|----------------------|
| doily    | 15 | 6  | 1      | 3  | S_6 = Sp(4,2)        |
| GQ(2,4)  | 27 | 10 | 1      | 5  | PGammaU(4,2) on 27   |
| W(3,3)   | 40 | 12 | 2      | 4  | PSp(4,3)             |
| H(3,4)   | 45 | 12 | 3      | 3  | PGammaU(4,2) on 45   |

`Gamma` is the collinearity graph (adjacent = collinear). The cap complex `Delta` of the
corpus is the clique complex of the *complement* graph, so both graphs matter: `Gamma` and
`Gamma-bar`.

For a connected graph with Laplacian `L = kI - A` and reduced Laplacian `L'` (delete one
row and column), the critical (sandpile) group is `K = coker(L')`, and
`|K| = tau = number of spanning trees`.

## Claim 1 (the theorem of the round)

For a connected `k`-regular graph on `n` vertices with invariant factors
`d_1 | ... | d_{n-1}` of `K`, and every prime `p`:

    #{ i : p | d_i }  =  nullity_{F_p}(A - kI) - 1.

Proof sketch: `rank_p(L) = n - nullity_p(L)` and `L = kI - A`. The all-ones vector is in
`ker(L)` over any field because `A·1 = k·1`, and `Z^n = <1> + Lambda` (sum-zero lattice), so
`nullity_p(L) = 1 + nullity_p(L')`, giving `rank_p(L') = n - 1 - (nullity_p(A - kI) - 1)`.
Finally `dim_{F_p} K/pK = (n-1) - rank_p(L')`, and that dimension counts the invariant
factors divisible by `p`.

Questions: is the statement true as written? Is the proof complete (is `Z^n = <1> + Lambda`
and `L'` representing the restriction a valid step)? Is this a known result, and under what
name? Does it need regularity beyond `L = kI - A`? Does it break for `p` dividing `n`?

## Claim 2 (the framing)

`K` is a function of `Gamma`, hence of `Delta` (the graph is the 1-skeleton of the clique
complex of the complement). The round claims `K` is **not** a function of the homotopy type
of `Delta`, witnessed by `C_4` and `C_5`: both are homotopy circles, `K(C_4) = Z/4`,
`K(C_5) = Z/5`.

Questions: is that a fair witness (is the cycle's clique complex the cycle itself)? Is the
claim "no invariant of the corpus's homology machinery can see `K`" precise, or does it
overreach? Is there a standard name for this distinction that should be cited?

## Claim 3 (the computed values)

| board | graph | order of K | factorisation |
|-------|-------|-----------|----------------|
| doily | Gamma    | 7688671875 | 3^9 · 5^8 |
| doily | Gamma-bar | 518400000000 | 2^14 · 3^4 · 5^8 |
| GQ(2,4) | Gamma | 5129015115539641837921875 | 3^43 · 5^6 |
| GQ(2,4) | Gamma-bar | 1409852939643675077467378286592 | 2^32 · 3^43 |
| W(3,3) | Gamma | 2^81 · 5^23 | |
| W(3,3) | Gamma-bar | 2^66 · 3^39 · 5^23 | |
| H(3,4) | Gamma | 3^62 · 5^23 | |
| H(3,4) | Gamma-bar | 2^64 · 3^62 · 5^23 | |

Invariant factors (nontrivial), e.g.

    doily Gamma   : 5,5,5,15,45,45,45,45
    W(3,3) Gamma  : 10 x7, 40, 160 x15
    H(3,4) Gamma  : 3 x6, 15 x4, 45 x5, 135 x14
    doily Gamma-bar: 2,2,10,10,10,10,60,60,60,60

Questions: is any of this in the literature? Known results on critical groups of strongly
regular graphs, of generalised quadrangle point graphs, of the doily, of the 27 lines of a
cubic surface, of the complement of a line graph? Any structural theorem that predicts the
invariant factors from `(n, k, lambda, mu)`?

## Claim 4 (an observation, no theorem)

The invariant factors are always a small set of repeated values, and each is a divisor of a
product of the two Laplacian eigenvalues `theta_1 = k - r`, `theta_2 = k - s`. Question: is
there a structural reason? `L` satisfies `L(L - theta_1)(L - theta_2) = 0` with squarefree
minimal polynomial; is there a known Smith-form statement for matrices with squarefree
minimal polynomial of degree 3?

## What I want back

1. Any false statement, gap, or overreach, with the smallest counterexample you can give.
2. Prior art, with concrete citations (authors, title, year) where you are confident; say
   "I am unsure" rather than inventing.
3. The one thing you would compute next to make this round stronger.
