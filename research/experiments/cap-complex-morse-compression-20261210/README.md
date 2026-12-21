# Round 66 — Morse compression: the cap complex reduced to a small chain complex

Round 65 produced acyclic matchings on the cap complex `Delta` and on the
maximum-cap subcomplex `M` of four quadrangles. On the doily those matchings
are perfect and prove a homotopy type. On the other six complexes they prove
only a critical *count* — an upper bound on how small the complex is.

Round 62 produced Betti numbers over `F_2`. Over `F_2` the rank cannot tell
`Z^2` from `Z + Z/2`, so "the Betti numbers" were never integral homology.

Both gaps meet at the same object. Round 65 knew the critical cells; nobody had
computed the *differential* between them. This round computes it, and the
reason it is cheap is exactly acyclicity.

## The compression

> **Theorem** (Forman's discrete Morse theory). Let `K` be a finite simplicial
> complex with an acyclic matching whose critical cells number `c_i` in
> dimension `i`. Then `K` is homotopy equivalent to a CW complex with `c_i`
> cells in dimension `i`, whose cellular chain complex — the Morse complex — is
> supported on the critical cells. In particular `H_*(K; R) = H_*(Morse; R)`
> for every coefficient ring `R`.

The differential is a sum over signed V-paths, and in general there are
exponentially many of them. Acyclicity is what rules that out. Write
`low[f]` for the cell paired with `f`, and consider the digraph on the `p`-cells
with an edge `x -> low[f]` for every facet `f` of `x` other than `x`'s own
partner cell. A closed V-path *is* a directed cycle of that digraph, up to
relabelling by `low`. So the matching is acyclic exactly when this digraph is
a DAG, and then the total signed weight of V-paths from a cell to every
critical cell of one lower dimension satisfies a linear recurrence that one
reverse-topological sweep evaluates. No path is ever enumerated.

`path_weights` in `compression.py` is that sweep. `_topological_order` raises
if the matching has a cycle, and `boundary_matrices` re-checks acyclicity
globally before it starts: checking only inside the sweep is not enough, since
a dimension with no critical cells is skipped there.

## The sign, which is the one place this can go wrong

Cancelling the pair `(f, tau)` is a Schur complement: every other coface `y`
of `f` has its column replaced by

    col(y)  <-  col(y) - ([f:y] / [f:tau]) col(tau),

so the per-step multiplier is `-[f:y][f:tau]`: the downward incidence times
the *matched* incidence, with a minus. A plausible misreading — "the product
of the incidences along a V-path", taken to mean the downward incidences only —
gives

    x -> f -> low[f] :  weight  [f:x]              (misreading)
                        weight  -[f:x][f:low[f]]   (Schur)

and the misreading is not a small error. It produces a matrix of the right
shape that does *not* square to zero, and its ranks are wrong on five of the
six small rows.

Calibrating this is where the doily `Delta` fails as a test: its Morse complex
has no nonzero differential to square, so `d^2 = 0` holds for any sign there,
and it is the one row where the misreading's ranks are right. Its `M` already
sees the misreading, through `beta_0`. `GQ(2,4)` is where it breaks loudly:
`d^2 = 14` on `Delta` and `12` on `M` under the misreading, `0` on both under
the Schur sign.

The minimal witness is 13 faces — the 2-skeleton of a tetrahedron with one
triangle removed, a contractible disk:

    levels  [[1,2,4,8], [3,5,6,9,10,12], [7,11,14]]
    pairs   (1,5) (2,6) (3,11) (8,12) (10,14)

with critical cells `(1, 1, 1)` and `beta = (1, 0, 0)`. The misreading gives
`d^2 = 2`; the Schur reading gives `d^2 = 0` and rank `d_2 = 1`, which is what
`beta` forces. `test_compression.py` pins both readings.

Two of the gates concern the differential: it must square to zero, and its
Betti numbers must match round 62's. One property that looks like a third gate,
that the compressed differential is supported on critical cells, holds
*by construction* of the recurrence — every key it writes is either critical or
comes from another cell's already-computed weights — so the artifact records it
as an invariant, not as evidence. Presenting it as a check would be a mistake
this round made at first: the naive reading keeps that support too.

## What compresses, and how far

`faces` is the number of faces of the complex, `cells` the number of critical
cells.

| board | complex | faces | cells | ratio | critical vector |
|---|---|---|---|---|---|
| doily | `Delta` | 191 | 11 | 17.4 | (1,0,10,0,0) |
| doily | `M` | 171 | 11 | 15.5 | (1,10,0,0,0) |
| GQ(2,4) | `Delta` | 2,763 | 55 | 50.2 | (1,2,12,12,28,0) |
| GQ(2,4) | `M` | 2,547 | 205 | 12.4 | (1,1,7,196,0,0) |
| W(3,3) | `Delta` | 40,054 | 1,216 | 32.9 | (1,0,43,297,405,354,116) |
| W(3,3) | `M` | 39,964 | 1,132 | 35.3 | (1,0,48,205,396,359,123) |
| H(3,4) | `Delta` | 102,125 | 13,383 | 7.6 | (1,31,422,2334,5310,4144,1141,0,0) |
| H(3,4) | `M` | 71,885 | 5,993 | 12.0 | (1,31,474,3281,1527,582,97,0,0) |

The largest complex is the *least* compressed in relative terms. That is not a
paradox: the critical count grows with the complex, and the matching is a
greedy construction, not an optimiser.

The matching is round 65's. Round 65 stored the pair lists only for its two
perfect matchings, so those two are compared pair for pair against the stored
certificate; for the other six the gate is the critical vector plus the
determinism of `certificate`, and the counts alone do not pin the matching.

## Integral homology

For a chain complex of free abelian groups,

    beta_i(F_p) = beta_i(Z) + t_i(p) + t_{i-1}(p),

where `t_i(p)` counts the summands of `H_i` whose order is divisible by `p`.
So `F_p` ranks can exceed the integral ones, and round 62's numbers were `F_2`
numbers. On the compressed complex the ranks are cheap enough to compute
*exactly over `Q`* (fraction elimination, matrices of at most 5,310 x 2,334,
46 s for the largest block), which settles the integral Betti numbers without
appealing to any prime. The modular ranks are then a separate cross-check.

Every one of the eight complexes gives the same answer:

- `beta_Z` equals round 62's `F_2` Betti numbers, digit for digit, on all
  eight complexes;
- `beta(F_p) = beta_Z` for `p = 2, 3, 5, 7, 11` on all eight, hence there is no
  `p`-torsion in any `H_i` at those primes.

An `F_2` Betti number that was secretly `Z + Z/2` would have shown up as
`beta(F_2) > beta_Z` in the first bullet, and it does not.

That claim needs a control, because a method that never detects torsion would
pass it too. The control is a 6-vertex triangulation of `RP^2` with a 14-pair
acyclic matching whose compressed differential is `Z --0--> Z --2--> Z`: the
same machinery reports `beta_Z = (1,0,0)` but `beta(F_2) = (1,1,1)` and
`torsion_ranks = (0,1,0)`. So the equality on the eight cap complexes is a
finding about them, not an artefact of the method.

The remaining honest caveat: torsion at a prime outside `{2,3,5,7,11}` is not
excluded by this computation, and the Euler characteristic would not notice it
either.

## What the differential does not say

It is tempting to present the ranks of the compressed differential as new
data. They are not. Since `beta_i = c_i - r_i - r_{i+1}` and `r_0 = 0`, the
recurrence

    r_{i+1} = c_i - beta_i - r_i

*determines* every `r_i` from the critical vector and the Betti numbers. The
rank vectors in the artifact are therefore a consistency check — they confirm
that the computed differential realises the Betti numbers in the only way
possible — and not an independent measurement:

| board | complex | ranks of `d_1, d_2, ...` | `beta` |
|---|---|---|---|
| GQ(2,4) | `Delta` | 0, 2, 10, 2, 0 | (1,0,0,0,26,0) |
| GQ(2,4) | `M` | 0, 1, 6, 0, 0 | (1,0,0,190,0,0) |
| W(3,3) | `M` | 0, 0, 47, 158, 237, 122 | (1,0,1,0,1,0,1) |
| H(3,4) | `Delta` | 0, 31, 391, 1943, 2980, 1140, 0, 0 | (1,0,0,0,387,24,1,0,0) |

What *is* independent is the number of nonzero entries (`nnz` in the artifact):
it says which of those ranks are carried by a differential that vanishes
identically. Both doily rows have `nnz = 0` in every degree -- there the
causality runs the other way, `c_i = beta_i` is why every differential must
vanish, and `nnz = 0` is the consequence. On the other six `nnz` is positive in
the middle degrees, so the compression is visible in the model rather than only
in the counts.

A lower bound is worth recording separately: any CW complex homotopy equivalent
to `K` has at least `beta_i` cells in dimension `i`, since cellular homology is
computed from at most `m_i` generators. The Morse model attains that bound
exactly on the doily, where `c_i = beta_i` in every degree, and on none of the
other six.

## Honest limits

- Only the eight complexes of the four boards are compressed. `W(3,4)` is out
  of budget and `H(3,9)` is far out.
- No Morse **cancellation** is implemented. A perfect matching might exist for
  some of the six non-perfect rows; nothing here says it does not. The
  recorded critical vectors remain upper bounds, and `c_i - beta_i` is the size
  of the remaining search.
- The matching is round 65's greedy construction, so the compression ratios
  above measure that construction, not the best possible.
- Torsion at primes outside `{2,3,5,7,11}` is not excluded.

## Reproduction

    python run.py --write        # ~4 min, writes output/morse-complex.json
    python -m unittest test_compression

`run.py` gates every complex: critical vector equals round 65's -- and pair for
pair on the two doily rows, where round 65 stored the pairs -- `d^2 = 0`,
`F_2` Betti numbers equal round 62's, `beta(F_p) = beta_Z`, and the Euler
characteristic of the faces equals that of the Betti numbers. `run.py`'s own
gates raise, so `python -O` cannot switch them off; round 65's module still
uses `assert` internally, which is outside this round's scope. The artifact is
canonical JSON with no timings and the construction is seeded, so it is
deterministic: two consecutive runs are byte-identical, sha256
`d2dc4909fd45c93e83d8fd4183ba160629323c34ee704fcdb71cfadfa62058ac`.

`test_compression.py` has 35 tests and does not rebuild any board larger than
`GQ(2,4)`. Its oracles are a from-scratch dense elimination, a definition-level
recursive V-path walker compared directly against the sweep, the 13-face sign
witness, and the `RP^2` torsion control.
