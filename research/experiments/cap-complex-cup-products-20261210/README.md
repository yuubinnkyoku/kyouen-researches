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

Proof: `H^*(v_i S^{d_i}) = prod_i H^*(S^{d_i})` as a ring, so write
`a = sum_i pi_i^*(a_i)` and `b = sum_i pi_i^*(b_i)` with `pi_i` the collapse onto
the `i`-th summand. Then

    a u b = sum_i pi_i^*(a_i u b_i),

and each `a_i u b_i` lies in `H^{|a_i| + |b_i|}(S^{d_i})`, which is zero unless
`|a_i| + |b_i| = d_i`; but a positive-degree class on `S^{d_i}` has degree `d_i`,
so `|a_i| = |b_i| = d_i` whenever both are non-zero, and `2 d_i > d_i`.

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

A product is an **element** of `H^{p+q}`, not a yes/no answer, and two different
pairs of classes can land on the same class. So `product_matrix` returns one row
per pair `(i,j)` of basis classes and one column per class of the target: the
row is the coordinate vector of `[a_i u b_j]` in `cohomology_basis(p+q)`, and
`rank_of_rows` of the whole thing is the rank of the product map
`H^p (x) H^q -> H^{p+q}`.

This is worth stating because the first version of this module got it wrong. It
ranked the *non-vanishing pattern* — one row per class of `H^p`, one column per
class of `H^q`, a bit wherever the product happened to be non-zero. That object
is not the matrix of anything linear, and its rank is not an invariant of the
ring. On the torus, where `H^1 x H^1 -> H^2` is the determinant pairing onto a
one-dimensional space, the pattern matrix has rank 2 while the map has rank 1.
Every published row of this round survived the correction — the targets there
are all one-dimensional, so the two notions coincide — but the calibration did
not, and that is how the defect was found.

## Calibration

Validation is on spaces whose rings are known, plus three structural identities:

| fixture | `beta` | product | expected | got |
|---|---|---|---|---|
| `T^2` (3x3 torus) | (1,2,1) | `H^1 x H^1 -> H^2` | determinant pairing, map rank 1 | 1 (2 non-zero pairs) |
| `RP^2` (6 vertices) | (1,1,1) | `H^1 x H^1 -> H^2` | `a^2 != 0`, rank 1 | 1 |
| `S^1 v S^2` | (1,1,1) | `H^1 x H^1 -> H^2` | live pair, forced 0 | 0 |
| `S^2` | (1,0,1) | — | no live pair | — |
| `T^2 v S^3` | (1,2,1,1) | `H^1 x H^2 -> H^3` | asymmetric, forced 0 | 0 |
| `T^2` disjoint `T^2` | (2,4,2) | `H^1 x H^1 -> H^2` | map rank 2 (pattern 4) | 2 |

The third row is the important one: a *live* pair whose product must vanish, so
the machinery can return zero as well as non-zero. The fifth row is the only
asymmetric live pair available in a fixture this size, and it is a zero by hand
(`u u uv = 0` in the exterior algebra of the torus); a zero there pins the
enumeration and the sizing, not a non-zero answer.

Three identities do the load-bearing work:

- `TestLeibniz` checks `delta(a u b) = delta a u b + a u delta b` on random
  cochains of four complexes.
- `TestAlexanderWhitneyFormula` expands the formula by hand on a single
  simplex, including its asymmetry: `(a u b)(012) = a(01) b(12)`, so the split
  is after the `p`-th vertex and the two arguments are not interchangeable.
- **`TestSubdivision` checks the plumbing.** Barycentric subdivision is a
  homeomorphism and the ring is a homotopy invariant, so every product rank must
  be unchanged; but the cells of the subdivision are chains in the face poset, so
  their vertex counts have nothing to do with the vertex counts of the cells they
  refine. That makes it a real check on face lookup, indexing and the coface
  machinery against a different cell structure.

  It is *not* a check on the split rule, and an earlier version of this file said
  it was (and said it had exposed the pattern-versus-map defect, which it had
  not). Two injections into a copy of the tree refute that. Restoring the old
  pattern-matrix `product_matrix` leaves `TestSubdivision` green and fails
  exactly the three torus fixtures (`T^2`, `T^2 v S^3`, `T^2` disjoint `T^2`). Swapping the split to compute `b u a` also leaves it
  green, and fails only `TestAlexanderWhitneyFormula`. The reason is structural:
  an `n`-face has exactly two splits of the required sizes, `(p, q)` and
  `(q, p)`, and they differ only by swapping the two arguments, which over `F_2`
  is the same product — so no rank-level or verdict-level test can separate them.
  Only the cochain-level test can, and that is why it exists.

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

    H^*(M(W(3,3)); F_2)  =  F_2[a]/(a^4),   |a| = 2.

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
trapped count `90/9450` for `W(3,3)` at `tau = 4`. That is a definitional
identity and a cross-implementation check of two different round-60 and
round-67 code paths — not an independent discovery, and not a statement about
`H^0` of anything.

## The integral question: no 2-torsion is detected

Everything above is over `F_2`, which leaves open whether the ring statement
rests on 2-torsion. The Bockstein of the coefficient sequence
`0 -> Z/2 -> Z/4 -> Z/2 -> 0` settles that at the resolution of `Sq^1`, and it
is cheap: `(1/2) delta_Z(z~) mod 2` for the 0/1 lift `z~` of a mod 2 cocycle, so
one integer coboundary per class and a halving — no integral linear algebra, and
no Smith normal form.

On all eight complexes, all **2,538** positive-degree classes have a vanishing
Bockstein. Two kinds are counted separately: 2,536 classes in degrees where
`Sq^1` could conceivably be non-zero, computed one at a time, and the two
top-degree classes (`H^6` of `W(3,3)/Delta` and of `W(3,3)/M`), whose `Sq^1`
lands in `H^7 = 0` and vanishes without being computed. `H^0` is excluded
throughout: its Bockstein is zero because the unit class lifts. So no class is
detected as 2-torsion, and the mod 2 ring above is the reduction of integral
classes wherever `Sq^1` can tell.

The calibration is two-sided, which is the only reason a zero result means
anything: `RP^2` has `H^1(;Z) = Z/2` and its Bockstein is non-zero — in fact
`Sq^1 a = a^2`, which the tests check as cochains and not merely as a verdict —
while the torus, `S^2`, `S^1 v S^2` and `T^2 v S^3` have torsion-free
cohomology and an identically zero Bockstein.

Limits: this probes 2-torsion only. Odd torsion is invisible to `Sq^1`, and
vanishing is necessary, not sufficient, for the integral cohomology to be
torsion-free.

## Why the Massey family cannot help next

The standard next invariant after the cup product is the Massey product family,
and on these eight complexes it is provably vacuous. A triple Massey product
`<x,y,z>` of classes of degrees `p, q, r > 0` lives in `H^{p+q+r-1}`. Running
over the artifact's Betti vectors, for every one of the eight complexes and
**every** triple of positive degrees with `beta > 0` in all three, either
`p+q+r-1` exceeds the dimension or that cohomology group vanishes. All eight
complexes, all triples, no exceptions.

So no triple Massey product on these complexes can be non-zero, whether or not
it is defined: if it is defined, its value lies in a group that is zero.

For lengths `n >= 4` a Massey product lives in `sum deg - (n - 2)`, which for a
minimum positive degree `d0 >= 2` is at least `3 d0 - 1` and grows with `n`, so
on seven of the eight complexes the same count covers every length. The eighth is
`W(3,3)/M`, where `d0 = 2` and the `n = 3` target `H^5` is zero while an `n = 4`
target can be `H^6`; there the conclusion needs a different argument, and has
one. A Massey product is defined only if its consecutive pair products vanish,
and in `M` the pair `(a^i, a^j)` vanishes exactly when `i + j > 6`, i.e. when
`i + j >= 8` (the vanishing degrees 8, 10, 12 are the admissible sums). So in a
defining system every consecutive pair sums to at least 8, and summing over the
`n - 1` consecutive pairs gives `2 sum deg - d_1 - d_n >= 8(n-1)`; with every
degree at least 2 that forces `sum deg >= 4n - 2`, hence a target degree of at
least `3n >= 9 > 6 = dim M`. Note the trap: individual degrees *can* be 2 (the
sequence `2, 6, 2, 6` is admissible), so the argument is about pairwise sums and
not about the degrees themselves. Either way the Massey family is dead here, and a refinement of
these verdicts has to come from something else — higher Steenrod operations, odd
primary coefficients, or the group action.

## Honest limits

- The criterion is one-directional, and vanishing products are weak: *every*
  suspension has vanishing cup products, and `Sigma RP^2` is a suspension whose
  `H_2` is `Z/2`, so it is not a wedge of spheres either. Seven rows read
  "consistent with a wedge", six of them vacuously by degree, and they are
  *not* evidence for a wedge. Only `W(3,3)/M` is decided, negatively.
- `H(3,4)` has no live pair in either complex, so nothing is known about its
  ring: in `Delta` the products land in degrees 8 and above (`beta_8 = 0`), in
  `M` the only product lands in degree 6 (`beta_6 = 0`). Deciding whether
  `Delta(H(3,4))` is a wedge needs a different invariant, and by the section
  above it cannot be a triple Massey product.
- Everything is over `F_2`. The criterion holds over any field, but the odd
  primary structure is not computed; the Bockstein section rules out hidden
  2-torsion and says nothing about odd torsion.
- The asymmetric calibration is a *zero*. There is no fixture in this round
  whose asymmetric product is known to be non-zero by hand, and the artifact has
  exactly one non-zero row with `p != q` (`W(3,3)/M`, `H^2 x H^4 -> H^6`); it is a
  1x1 matrix, so it exercises a non-vanishing test and not a rank computation.
- No compression is used: cup products are not natural under a homotopy
  equivalence without carrying a chain-level comparison, and the elimination
  turned out to be cheap (0.5 s for `beta` of a 40,054-face complex, 146 s for
  the 89x89 product matrix). The largest single cost is that one matrix.

## Reproduction

    python run.py --write        # ~2.5 min, output/cohomology-ring.json
    python bockstein.py --write  # ~20 s, output/bockstein.json
    python -m unittest test_cohomology

`run.py` gates every complex: the `F_2` Betti numbers computed here equal round
62's, read from the round 66 artifact's `betti_mod["2"]` (it used to read
`betti_z`, the integral numbers — equal on all eight complexes today, but not
what the elimination computes); the number of classes found in each degree equals the Betti number, so
every matrix shape is measured rather than transcribed; and no product may leave
the target basis. `cohomology.py` raises `RuntimeError` on every one of its own
gates — it holds no `assert` — but this is a statement about *this* module only:
round 62's `morse.py` still uses `assert`, and `Delta` and `M` differ by only
part of their face sets, so the `EXPECTED_F` gate there does real work.

The artifact is canonical JSON with no timings and the construction is seeded,
so two consecutive runs are byte-identical: sha256
`fceafe1458be282a4d95fd7e3d2146eed3108db448acd2084d0bca7dd3494be9`.

The Bockstein artifact is canonical JSON as well, sha256
`464a855a154fa5d2c71b6b8f7cb5a62eb8b28a8cea8ef20066cb0215dccfba6e`.

`test_cohomology.py` has 36 tests. Its oracles are a from-scratch dense
elimination on the transpose (for `dim ker = f_p - rank`), the Leibniz rule on
random cochains, the hand-expanded formula, subdivision invariance, the
Bockstein on a space with 2-torsion and on five without, and six fixtures with
known rings including two live-but-zero controls — one of them a disjoint union
whose product target has dimension 2, the only regime where the
map-versus-pattern correction changes the number.
