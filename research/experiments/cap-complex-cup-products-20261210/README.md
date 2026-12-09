# Round 67 — the cohomology ring: the maximum-cap complex of W(3,3) is not a wedge of spheres

Five rounds of this lane computed homology, then Betti numbers, then a homotopy
type on two boards. Every "is this complex a wedge of spheres?" answer rested
on *cell counts*, and cell counts cannot see attaching maps. Round 65 recorded
the standard warning in the abstract: `S^2` with a 4-cell attached by the Hopf
map has Betti `(1,0,1,0,1)` and is not `S^2 v S^4`.

Round 67 replaces the count with a *ring*.

## The criterion

> **In a wedge of spheres, every cup product of two positive-degree classes
> vanishes.**

Proof: let `X = v_i S^{d_i}` and let `a` have positive degree. Then
`a = pi_j^*(a_j)` for the collapse map onto one summand, so
`a u b = pi_j^*(a_j) u b`, and `a_j u (pi_j)_* b` lies in `H^{2 d_j}(S^{d_j})`,
which is zero because `2 d_j > d_j`.

So

    a non-zero cup product   =>   X is not homotopy equivalent to a wedge of spheres

and this is **decisive in one direction only**. Vanishing products are
consistent with a wedge and prove nothing. Every row of the artifact says which
direction it is in, and so does every sentence below.

## The product

The Alexander-Whitney cochain product

    (a u b)(v_0 ... v_n) = a(v_0 ... v_p) * b(v_p ... v_n),   n = p + q

satisfies the Leibniz rule exactly over `F_2`, so it descends to cohomology and
is independent of the cocycle representatives. Over `F_2` there are no signs to
get wrong, which is the whole reason for working there.

Implementation: cochains are bitmasks over the faces of one dimension; `delta_p`
is a list of bitmask columns; kernel, image and reduction are bitmask Gaussian
elimination. A product is a cochain, and its class is tested by reducing it
modulo the coboundaries of degree `p+q`. `cohomology.py` has no other linear
algebra.

Validation is on spaces whose rings are known, plus one structural identity:

| fixture | `beta` | product | expected | got |
|---|---|---|---|---|
| `T^2` (3x3 torus) | (1,2,1) | `H^1 x H^1 -> H^2` | determinant pairing, rank 2 | 2 |
| `RP^2` (6 vertices) | (1,1,1) | `H^1 x H^1 -> H^2` | `a^2 != 0`, rank 1 | 1 |
| `S^1 v S^2` | (1,1,1) | `H^1 x H^1 -> H^2` | live pair, forced 0 | 0 |
| `S^2` | (1,0,1) | — | no live pair | — |

The third row is the important one: a *live* pair whose product must vanish, so
the machinery can return zero as well as non-zero. And `TestLeibniz` checks
`delta(a u b) = delta a u b + a u delta b` on random cochains of four
complexes, which is what would fail if the split convention were wrong.

## Where the criterion bites: three pairs out of eight complexes

A pair `(p,q)` can only be non-zero if `H^{p+q}` is. Six of the eight complexes
have no pair with `beta_p, beta_q, beta_{p+q}` all positive, so their rings are
trivially consistent with a wedge — by *deduction*, not by computation, and the
artifact labels those rows `"computed": false` with the reason.

| board | complex | `beta` | live pairs | rank |
|---|---|---|---|---|
| doily | `Delta` | (1,0,10,0,0) | none | — |
| doily | `M` | (1,10,0,0,0) | none | — |
| GQ(2,4) | `Delta` | (1,0,0,0,26,0) | none | — |
| GQ(2,4) | `M` | (1,0,0,190,0,0) | none | — |
| W(3,3) | `Delta` | (1,0,0,89,1,0,1) | `H^3 x H^3 -> H^6`, 89x89 | **0** |
| W(3,3) | `M` | (1,0,1,0,1,0,1) | `H^2 x H^2 -> H^4` | **1** |
| | | | `H^2 x H^4 -> H^6` | **1** |
| H(3,4) | `Delta` | (1,0,0,0,387,24,1,0,0) | none | — |
| H(3,4) | `M` | (1,0,0,1796,0,0,0,0,0) | none | — |

The Betti numbers in this table are recomputed here over `F_2`, on the full
simplicial complex, independently of rounds 62 and 66, and agree with both.

## The result

**`M(W(3,3))` is not homotopy equivalent to a wedge of spheres.** Its single
degree-2 class `a` satisfies `a u a != 0` in `H^4` and `a u a^2 != 0` in `H^6`,
so with `beta = (1,0,1,0,1,0,1)` its mod-2 cohomology ring is

    H^*(M(W(3,3)); F_2)  =  F_2[a]/(a^3),   |a| = 2.

Its homology is that of `S^2 v S^4 v S^6`, and its homotopy type is not. This
is the concrete realisation, on a board, of the abstract Hopf warning from
round 65: the Betti vector of a wedge is not a wedge.

Note which complex it is. `Delta` — 40,054 faces, 89 classes in `H^3` — has a
*vanishing* product form; the smaller `M` with one class per even degree is the
twisted one. So the maximum-cap subcomplex is more twisted than the complex
that contains it, and no argument from the inclusion `M ⊂ Delta` could have
predicted either answer.

## An incidental coincidence worth recording

`ker delta_3` for `W(3,3)/Delta` is 2,828-dimensional, and 90 of its basis
elements are single faces. A weight-1 cocycle is a face with no coface, i.e. a
**maximal** cap: there are exactly 90 maximal 4-caps, matching round 60's
trapped count `90/9450` for `W(3,3)` at `tau = 4`. The trapping phenomenon is
visible in the cochain complex as `H^0` of the "no coface" structure, which is
a second, independent way to count those caps.

## Honest limits

- The criterion is one-directional. Seven rows read "consistent with a wedge",
  and six of those are vacuous by degree, so they are *not* evidence for a
  wedge. Only `W(3,3)/M` is decided, and it is decided negatively.
- `H(3,4)` has no live pair in either complex, so nothing is known about its
  ring: its products land in degrees 8 and above, where cohomology vanishes.
  Deciding whether `Delta(H(3,4))` is a wedge needs a different invariant
  (Massey products, or integral Steenrod operations), not this one.
- Everything is over `F_2`. The criterion holds over any field, but the odd
  primary structure is not computed.
- No compression is used: cup products are not natural under a homotopy
  equivalence without carrying a chain-level comparison, and the elimination
  turned out to be cheap (0.5 s for `beta` of a 40,054-face complex, 87 s for
  the 89x89 product matrix). The largest single cost is that one matrix.

## Reproduction

    python run.py --write        # ~2 min, writes output/cohomology-ring.json
    python -m unittest test_cohomology

`run.py` gates every complex: the `F_2` Betti numbers computed here equal round
62's, and every product matrix has shape `beta_p x beta_q`. Every gate raises;
none is an `assert`. The artifact is canonical JSON with no timings and the
construction is seeded, so two consecutive runs are byte-identical: sha256
`df327be16a5f00bbdb6a0760386315472f5c665e219c094f0d9351f9c666b66d`.

`test_cohomology.py` has 20 tests. Its oracles are a from-scratch dense
elimination, the Leibniz rule on random cochains, and four fixtures with known
rings including one live-but-zero control.
