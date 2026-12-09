# Round 66 — Morse compression: the cap complex reduced to a small chain complex

Round 65 produced acyclic matchings on the cap complex `Delta` and on the
maximum-cap subcomplex `M` of four quadrangles. On the doily those matchings
are perfect and prove a homotopy type. On the other six complexes they prove
only a critical *count* — an upper bound on how small the complex is.

Round 62 produced Betti numbers over `F_2`. Over `F_2` the rank cannot tell
`Z^2` from `Z + Z/2`, so "the Betti numbers" were never integral homology.

Both gaps are the same gap. Round 65 knew the critical cells; nobody had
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

`path_weights` in `compression.py` is that sweep; `_topological_order` raises
if the matching has a cycle, because such a matching is not a Morse function
and compresses nothing.

## The sign, which is the one place this can go wrong

Cancelling the pair `(f, tau)` is a Schur complement: every other coface `y`
of `f` has its column replaced by

    col(y)  <-  col(y) - ([f:y] / [f:tau]) col(tau),

so the per-step multiplier is `-[f:y][f:tau]`: the downward incidence times
the *matched* incidence, with a minus. A reading of "the signed product of the
incidences along a V-path" that multiplies only the downward incidences gets

    x -> f -> low[f] :  weight  [f:x]        (wrong)
                        weight  -[f:x][f:low[f]]  (right)

and the wrong one is not a small error. On the doily it is invisible: the
doily's Morse complex has no nonzero differential to square, so `d^2 = 0`
holds for any sign. On `GQ(2,4)` the naive reading gives `d^2 = 12` and `14`
on `M` and `Delta`; the Schur reading gives `0` on both. It also keeps the
cochain complex supported on critical cells, which the naive reading does not.

The minimal witness is 13 faces — the 2-skeleton of a tetrahedron with one
triangle removed, a contractible disk:

    levels  [[1,2,4,8], [3,5,6,9,10,12], [7,11,14]]
    pairs   (1,5) (2,6) (3,11) (8,12) (10,14)

with critical cells `(1, 1, 1)` and `beta = (1, 0, 0)`. The naive reading gives
`d^2 = 2`; the Schur reading gives `d^2 = 0` and rank `d_2 = 1`, which is what
`beta` forces. `test_compression.py` pins both readings.

Two other gates run on every complex before it enters the artifact: the
differential must square to zero, and it must be supported on critical cells
(the off-critical mass must be zero). Both are properties of a genuine
compression and neither is automatic.

## What compresses, and how far

`faces` is the number of faces of the complex, `cells` the number of critical
cells. The matching is round 65's, reproduced exactly — the driver asserts it.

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

## Integral homology

For a chain complex of free abelian groups,

    beta_i(F_p) = beta_i(Z) + t_i(p) + t_{i-1}(p),

where `t_i(p)` is the number of `Z/p` summands in `H_i`. So `F_p` ranks can
exceed the integral ones, and round 62's numbers were `F_2` numbers. On the
compressed complex the ranks are cheap enough to compute exactly over `Q`
(fraction elimination on matrices of at most 5,310 x 2,334, 46 s for the
largest block), which settles the integral Betti numbers outright.

Every one of the eight complexes gives the same answer:

- `beta_Z` equals round 62's `F_2` Betti numbers, digit for digit, on all
  eight complexes;
- `beta(F_p) = beta_Z` for `p = 2, 3, 5, 7, 11` on all eight, hence there is no
  `p`-torsion in any `H_i` at those primes.

An `F_2` Betti number that was secretly `Z + Z/2` would have shown up as
`beta(F_2) > beta_Z` in the first bullet, and it does not. The remaining
honest caveat: torsion at a prime outside `{2,3,5,7,11}` is not excluded by
this computation, and the Euler characteristic would not notice it either.

## What the differential says

The ranks of the compressed differential are new data — round 62 had only the
Betti numbers, which are their alternating combination with the cell counts.

| board | complex | ranks of `d_1, d_2, ...` | `beta` |
|---|---|---|---|
| GQ(2,4) | `Delta` | 0, 2, 10, 2, 0 | (1,0,0,0,26,0) |
| GQ(2,4) | `M` | 0, 1, 6, 0, 0 | (1,0,0,190,0,0) |
| W(3,3) | `M` | 0, 0, 47, 158, 237, 122 | (1,0,1,0,1,0,1) |
| H(3,4) | `Delta` | 0, 31, 391, 1943, 2980, 1140, 0, 0 | (1,0,0,0,387,24,1,0,0) |

For `GQ(2,4)`, `M` has `196` critical 3-cells and `beta_3 = 190`, so 6 of them
must be killed by 2-cells; the model shows the killing is done by `d_3` of
rank exactly 6 with `d_2` of rank 1. On `H(3,4)`, `Delta` has `5,310` critical
4-cells and `beta_4 = 387`, and the differential kills `4,923` of them — the
compression preserves the topology but not the smallness.

A lower bound follows and is worth recording separately from any theorem about
the minimum: any CW complex homotopy equivalent to `K` has at least `beta_i`
cells in dimension `i`, since cellular homology is computed from at most
`m_i` generators. The Morse model attains that bound exactly on the doily,
where `c_i = beta_i` in every degree, and on none of the other six.

## Honest limits

- Only the eight complexes of the four boards are compressed. `W(3,4)` is out
  of budget and `H(3,9)` is far out.
- No Morse **cancellation** is implemented. A perfect matching might exist for
  some of the six non-perfect rows; nothing here says it does not. The
  recorded critical vectors remain upper bounds, and the gap `c_i - beta_i`
  is the size of the remaining search.
- The matching is round 65's greedy construction, so the compression ratios
  above measure that construction, not the best possible.
- Torsion at primes outside `{2,3,5,7,11}` is not excluded.

## Reproduction

    python run.py --write        # ~4 min, writes output/morse-complex.json
    python -m unittest test_compression

`run.py` gates every complex: critical vector equals round 65's, `d^2 = 0`,
zero off-critical mass, `F_2` Betti numbers equal round 62's, and the Euler
characteristic of the faces equals that of the Betti numbers. The artifact is
canonical JSON and is byte-identical on rerun (two consecutive runs, same
digest): sha256 `e7d69bd35c7db89a4ccef3f28719f11677b5c0f3b27f04764eddee62c173faa1`.
The artifact carries no timings, for exactly that reason.

`test_compression.py` has 27 tests and does not rebuild any board larger than
`GQ(2,4)`. Its oracles are a from-scratch dense elimination, a definition-level
recursive V-path walker without memoisation, and the 13-face sign witness.
