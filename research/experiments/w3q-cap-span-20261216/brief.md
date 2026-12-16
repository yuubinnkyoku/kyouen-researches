# Round 121 brief — caps as Gram matrices, and why the cap complex is not a linear space

Audit this adversarially. Break the statements, find prior art, and tell me which of the four
claims below is already published. Do not be polite about the framing.

## Setting

A generalized quadrangle `GQ(s,t)`: every two points lie on at most one line, every line has
`s+1` points, `t+1` lines through a point. The four boards in this corpus:

| board | points | `(s,t)` |
|:--|--:|:--|
| doily | 15 | `(2,2)` |
| `GQ(2,4)` | 27 | `(2,4)` |
| `W(3,3)` | 40 | `(3,3)` |
| `H(3,4)` | 45 | `(4,2)` |

The **cap complex** `Delta` is the flag/clique complex of the *non*-collinearity graph: its
faces are **caps** (sets of points no two of which are collinear). The **collinearity complex**
`Lambda` is the clique complex of the collinearity graph, whose facets are the lines.

Round 119 proved `Lambda ~ wedge_{s^2 t^2} S^1` and, more to the point, *why*: two lines of a
`GQ` meet in at most one point, hence for `d >= 2` the boundary `d_d` is block diagonal (each
face of degree `>= 2` contains an edge, and an edge determines at most one facet), hence
`H_d = 0` for `d >= 2` and `H_1` is free. That argument needs "facets pairwise meet in at most
one point". This round asks what the cap side does instead.

## Claim 1 (Rank Lemma)

Let `V` be a 4-dimensional vector space over `F_q` carrying a non-degenerate alternating form
`<.,.>`, and let the points be the 1-spaces of `V` with `p ~ q  <=>  <p,q> != 0`. Then a set
`S` of points is a cap **iff** its Gram matrix `G_S = (<s_i,s_j>)` has all off-diagonal entries
non-zero. Write `U = span S`, `R = rad(U) = U cap U^perp`. Then

    rank(G_S) = dim(U/R)      (necessarily 0, 2 or 4)

and the reduction `S -> PG(U/R)` is **injective**. Consequences:

1. If `|S| >= q+2` then `span S = V`.
2. A cap spanning a 3-space with 1-dimensional radical is exactly "choose `k` of the `q+1`
   fibres of `PG(U) \ PG(R) -> PG(U/R)` and one point in each": `C(q+1,k) * q^k` of them per
   3-space, for `k >= 2`.

Is claim 1 correct as stated? Is the injectivity claim true, or does it fail when two vectors
differ by an element of the radical? Check the `k = 2` case and the `q = 2` case by hand.

## Claim 2 (closed-form low-degree f-vector)

Granting claim 1, the faces of `Delta(W(3,q))` split by the **span** of their vertex set, and
the strata `dim U = 2` and `dim U = 3` have closed counts, so the low-degree entries of the
f-vector are explicit functions of `q` and no face enumeration is needed. Which degrees does
this actually cover? I expect `k <= q+1` to be reachable by summing over subspaces but I have
not proved that the `dim U = 4` stratum is negligible below `q+1`.

Check against the published cap spectra: doily `[15,60,80,30,6]`, `W(3,3)`
`[40,540,3240,9450,13824,10080,2880]`, `H(3,4)` `[45,720,5280,19080,34200,29280,11520,1800,200]`,
`GQ(2,4)` `[27,216,720,1080,648,72]`. These are the numbers of caps of size `1..k`. Note the
`W(3,3)` and `H(3,4)` boards are **not** both symplectic; `H(3,4)` is Hermitian, and in a
non-degenerate 2-dimensional Hermitian space two distinct isotropic points *can* be orthogonal,
so my "all pairs" step may fail there. I intend to claim the symplectic family and only
*measure* the Hermitian one.

## Claim 3 (the facet-intersection obstruction)

For `Lambda` all facet intersections have size `0` or `1`. For `Delta` I expect the maximal
caps to meet in many points. I will measure the full histogram, on all four boards, of
`|X cap Y|` over pairs of maximal caps. The claim I want to make is narrow and factual:

> The round-119 hypothesis fails on the cap side in a way that is measured, not asserted, and
> no cap analogue of the block-diagonal argument can exist because the facets are not a linear
> hypergraph.

Is that a real statement or a tautology dressed up? What is the cheapest counterexample?

## Claim 4 (torsion)

The cap complexes carry torsion (a `Z/5` and nine `Z/2` in `H(3,4)`-related degrees, per the
corpus) while `Lambda` is free. I want to say the *reason* is that the cap complex's facets are
**not** a linear hypergraph, so `d_d` cannot be block diagonal. Is that an explanation or a
restatement? If it is a restatement, say so and say what an explanation would have to consist
of. I am not going to claim I have explained the torsion.

## Prior art I need checked

* is the complex of caps / partial ovoids of a polar space a named object with known homology?
* "the clique complex of the orthogonality graph", "non-orthogonality graph", "symplectic
  graph" — is `Delta` one of these, and is its topology known?
* does anyone state the Rank Lemma (`rank` of the Gram matrix of a cap equals the rank of the
  span modulo its radical) in the finite-geometry literature? I expect it is folklore at best.
* `q^2 - q + 1` partial-ovoid bounds, and any theorem on caps spanning a 3-space.

## What I do not want

Do not re-derive `Lambda`'s homology (round 119). Do not tell me caps are "independent sets of
the collinearity graph" — I know, that is the definition. Do not tell me the answer is
"compute the Smith normal form" — that is what the corpus has been doing for twenty rounds and
the point of this round is to find structure that does not require it.
