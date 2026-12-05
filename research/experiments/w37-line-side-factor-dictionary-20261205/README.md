# The line side of W(3,7) is a graph-factor problem

W(3,7) has a 4-partition of its 400 points into 2-ovoids. Fix one part `P_i`.
Every totally isotropic line meets `P_i` in exactly 2 points, so each of the 400
lines gives an edge of a graph `G_i` on the 100 points of `P_i`. Every point is on
8 lines, so:

    G_i is 8-regular on 100 vertices with 400 edges,
    and the 400 isotropic lines are in bijection with the edges of G_i.

For a set `Y` of lines, the number of lines of `Y` through a point `p` is the degree
of `p` in the induced edge set. Hence, for every `m`,

    Y is an m-ovoid of the LINE side  <=>  Y induces an m-factor in all four G_i.

So a spread is a simultaneous perfect matching and a 3-cover is a simultaneous
3-factor. The dictionary is verified on the published 3-cover of K1692 (a real,
non-Singer-invariant object): 150 edges, every vertex of degree exactly 3, in all
four graphs.

## Results

* Each `G_i` is 8-regular, not bipartite, and `C25`-symmetric with 4 vertex orbits.
  Its spectrum is exactly the union of the 25 four-by-four Fourier blocks; the
  integer eigenvalues are `{-1, 1, 3, 6, 8}`.
* The four 2-ovoids are **not** all equivalent: the four spectra are exactly two
  distinct values, two each. Spectra are isomorphism invariants, so the four
  2-ovoids do not lie in a single `Sp(4,7)`-orbit.
* **A Singer-invariant spread exists.** 50 lines, every point exactly once, invariant
  under the order-25 element (asserted on the actual lines). This is classical
  (the order `q^2+1 = 50` Singer cycle acts regularly on a spread, and its square has
  order 25 with two orbits), and it means the general claim "the line side has no
  Singer-invariant m-ovoid for any m" is false. K1697's item is scoped to one
  element, and the zeros it reports are a fact about that element.
* Full census for this element, both sides: point `1,0,4,0,6,0,4,0,1`; line
  `1,1,0,0,12,0,0,1,1` for `m = 0..8`. Identical in both symplectic bases.
* The point side has **no twin**. The dictionary eats a partition of the points into
  2-ovoids; the point-side analogue would need four pairwise disjoint line-side
  2-covers, whose existence is exactly the published open case `Q(4,7) m=2`. So the
  point/line asymmetry of K1663 is structural, not a limitation of technique.

## Limits

Nothing here decides Q9.1 or `Q(4,7) m=2`. The necessary condition the dictionary
yields (each `G_i` must have an `m`-factor) is vacuous: every `2k`-regular graph has
a 2-factor. Only two Singer elements were examined, and the classes of order-25
elements in `Sp(4,7)` were not classified.

## Trap worth remembering

The line-side condition is `sum_{k in comb} N[k][j] = m` for every **point** orbit
`j`; the point-side condition is `sum_{j in comb} N[k][j] = m` for every **line**
orbit `k`. The summation index swaps sides. Confusing them makes the line side
reproduce the point-side answer, which is how a spurious "`Q(4,7) m=2` constructed"
nearly got recorded during this work.

## Reproduce

```sh
python factor_dictionary.py
python singer_side_census.py
W37_FORM=fmx python factor_dictionary.py
W37_FORM=fmx python singer_side_census.py
```
