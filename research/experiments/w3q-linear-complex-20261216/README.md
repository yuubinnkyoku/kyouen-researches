# Round 119 — why the collinearity complex is a wedge of circles

Round 116 computed `H_1(Lambda) = Z^(s^2 t^2)` and `H_n = 0` for `n >= 2` by Smith normal
form, and reached a collapse to a graph by a greedy search, board by board.  For `W(3,7)` it
reported `b_1 = 2401` from the Euler formula alone, because 102,400 faces put both the
collapse and the `F_2` elimination out of budget.  The question here is whether the shape of
`Lambda` follows from the incidence structure alone, so that no Smith form and no search is
needed at any parameter.

It does, and the reason is one line of structure: the facets of `Lambda` are its lines, and
two lines share at most one point.

## The criterion

Call a finite complex **linear** when its facets meet pairwise in at most one vertex.  That
is the same as saying every edge lies in at most one facet.  Then:

- A face of degree `d >= 2` contains an edge, so it lies in at most one facet.  Hence
  `C_d = sum over facets F of C_d(F)` and the boundary `d_d` is **block diagonal** for
  `d >= 2`.  Each block is one simplex, so `H_d = 0` for `d >= 2`.
- `C_0` is shared, so the block argument stops one degree short.  Order the facets instead.
  A new facet meets the earlier union in a set of vertices that is **discrete**: two of its
  points joined by an edge of the earlier union would put that edge in another facet, and
  then the two facets would share two vertices.  Mayer-Vietoris for such a gluing adds only
  a free summand, and van Kampen turns the same step into `X` being homotopy equivalent to a
  graph.  The rank is then read off directly: `b_1 = sum (r_i - 1) + (b_0 - 1)`, where `b_0`
  is the component count of the union -- a later facet can merge two earlier components, so
  the correction is not the number of empty steps.

Consequently a connected linear complex is homotopy equivalent to a wedge of `b_1` circles,
and its `H_1` is free.

## The boards

Every `Lambda` below is linear, its facets are exactly its lines, and both the gluing count
and the Levi graph give `b_1 = s^2 t^2`.

| board | s | t | f-vector | facets | max share | linear | gluing b1 | Levi b1 | chi | skeleton b1 |
|---|---|---|---|---|---|---|---|---|---|---|
| doily | 2 | 2 | (15, 45, 15) | 15 | 1 | True | 16 | 16 | -15 | 31 |
| GQ(2,4) | 2 | 4 | (27, 135, 45) | 45 | 1 | True | 64 | 64 | -63 | 109 |
| W(3,3) | 3 | 3 | (40, 240, 160, 40) | 40 | 1 | True | 81 | 81 | -80 | 201 |
| H(3,4) | 4 | 2 | (45, 270, 270, 135, 27) | 27 | 1 | True | 64 | 64 | -63 | 226 |
| W(3,4) | 4 | 4 | (85, 850, 850, 425, 85) | 85 | 1 | True | 256 | 256 | -255 | 766 |

The exact integral homology agrees, and there is no torsion anywhere:

| board | H_0 | H_1 | H_2 | H_3 | H_4 |
|---|---|---|---|---|---|
| GQ(2,4) | Z^1 | Z^64 | 0 | - | - |
| H(3,4) | Z^1 | Z^64 | 0 | 0 | 0 |
| W(3,3) | Z^1 | Z^81 | 0 | 0 | - |
| doily | Z^1 | Z^16 | 0 | - | - |

For `H(3,4)` this reproduces, without a search, what round 116 reached by removing 594 of 747
faces: the criterion applies because its lines share at most one point, and the exact
computation confirms `H_1 = Z^64` with nothing above.

The criterion reads the lines and nothing else, so the family `W(3,q)` costs seconds even
where the face enumeration does not:

| board | points | lines | max share | linear | gluing b1 | Levi b1 | chi |
|---|---|---|---|---|---|---|---|
| W(3,2) | 15 | 15 | 1 | True | 16 | 16 | -15 |
| W(3,3) | 40 | 40 | 1 | True | 81 | 81 | -80 |
| W(3,5) | 156 | 156 | 1 | True | 625 | 625 | -624 |
| W(3,7) | 400 | 400 | 1 | True | 2401 | 2401 | -2400 |

The last row closes round 116's extrapolation: `b_1 = 2401` was reported there from `chi`
alone, and here it is both the gluing count and the Levi count on the actual line list.

`b_1 = s^2 t^2` is not a measurement of the geometry.  It is the Euler characteristic of a
complex with no homology above degree one, together with the two-line count
`chi = |V| + sum over lines (1 - |line|) = 1 - s^2 t^2`; the Levi graph already gives it as
`|E| - |V| + 1`.  Tits' chamber count is the reason the number is what it is.  Round 116's
nine Smith forms were computing a value that counting fixes.

## What the criterion does *not* say

On the cap complex it never applies:

| board | f-vector | maximal caps | max share | pairs >= 2 | linear |
|---|---|---|---|---|---|
| GQ(2,4) | (27, 216, 720, 1080, 648, 72) | 288 | 4 | 11520 | False |
| H(3,4) | (45, 720, 5280, 19080, 34200, 29280, 11520, 1800, 200) | 4736 | 6 | 3247440 | False |
| W(3,3) | (40, 540, 3240, 9450, 13824, 10080, 2880) | 2970 | 6 | 1438560 | False |
| doily | (15, 60, 80, 30, 6) | 26 | 2 | 60 | False |

The defect is `2, 4, 6, 6` rather than `1`, so no freeness is inherited.  That is a
statement about where the criterion is *available*, not an explanation of torsion: linearity
is sufficient and never necessary, and the corpus's cap-side torsion remains unattributed.

The hypothesis is sharp, and the failure modes are different:

| complex | f-vector | facets | max share | linear | H_1 | gluing b1 | Levi b1 |
|---|---|---|---|---|---|---|---|
| bowtie | (5, 4, 1) | 2 | 0 | True | 0 | 0 | 0 |
| cycle3 | (3, 3) | 3 | 1 | True | Z^1 | 1 | 1 |
| edge | (2, 1) | 1 | 0 | True | 0 | 0 | 0 |
| hollow | (4, 6, 4) | 4 | 2 | False | 0 | - | - |
| necklace | (6, 9, 3) | 3 | 1 | True | Z^1 | 1 | 1 |
| point | (1) | 1 | 0 | True | 0 | 0 | 0 |
| rp2 | (6, 15, 10) | 10 | 2 | False | 0 + Z/2 | - | - |
| solid3 | (4, 6, 4, 1) | 1 | 0 | True | 0 | 0 | 0 |
| triangle | (3, 3, 1) | 1 | 0 | True | 0 | 0 | 0 |

- Weakening "at most one" to "at most two" lets `H_2` appear: the hollow tetrahedron has
  defect `2` and `H_2 = Z`.
- The same weakening lets torsion appear: the six-vertex triangulation of `RP^2` has every
  edge in exactly two triangles and `H_1 = Z/2`.
- Linear complexes have unbounded `b_1`: a graph is linear by definition, and `K_5` gives
  `b_1 = 6`.  Nothing follows from the criterion about the *size* of `H_1` except through
  `chi`.
- `X` is homotopy equivalent to *some* graph, but it does not collapse onto its own
  1-skeleton: three triangles in a cycle have `b_1 = 1` while their 1-skeleton has
  `b_1 = 4`.

## Two things that are false, and are recorded as such

**The chain-level shortcut.** Distinct `d`-faces do *not* have disjoint `(d-1)`-faces.  Inside
one facet they share faces freely, so the claim fails as soon as a facet has four vertices;
a single 3-simplex has `ker d_2 = Z`.  The disjoint-support argument survives only on boards
whose lines have at most three points:

| board | s | disjoint supports for d >= 2 |
|---|---|---|
| GQ(2,4) | 2 | True |
| H(3,4) | 4 | False |
| W(3,3) | 3 | False |
| W(3,4) | 4 | False |
| doily | 2 | True |

**The clique-complex reading of the incidence graph.** The identity `X ~ Inc` holds for the
*union* of the hyperedges' simplices, not for the clique complex.  The facet list
`{xy, xz, yz}` has union `C_3` with `b_1 = 1`, matching its Levi graph
`b_1 = 1`, while its clique complex is the solid triangle with `b_1 = 0`.
A generalized quadrangle is conformal -- three pairwise collinear points lie on a line -- so
the two readings coincide there, which is exactly the hypothesis the identity hides.

## Attribution

Nothing here is new.  The statement is folklore: a corollary of the good-cover (Borsuk-Leray)
nerve theorem with Mayer-Vietoris gluing.  The nearest explicit published special case is
Goyal-Shukla-Singh on clique complexes of line graphs (arXiv:2009.12130, 2021);
Adamaszek, *Small flag complexes with torsion* (Canad. Math. Bull. 57, 2014) shows flagness
alone does not prevent torsion, so linearity is doing the work; Dowker's theorem (1952) gives
the *dual* complex rather than the incidence graph.  "Linear hypergraph" and its Levi graph are
Berge's terms.  The draft of this round proposed a disjoint-support proof, which is false, and
both external auditors and the computation caught it; `brief.md` records the order in which
that happened.

## Cost

509 gates, 0 failed, artifact byte-identical across runs.  28 tests, 0.7 s.
20 mutants, 20 caught, 0 survived.

## Files

- `linear.py` — facets, the defect profile, the gluing profile, the Levi graph, exact
  integral homology, and the diagnostics that record what is false.
- `run.py` — the driver: 5 boards, the cap side, four family boards, 60
  randomised linear hypergraphs, the controls, and every gate.
- `test_linear.py` — 28 tests, including the recomputation check that keeps the artifact tests
  honest.
- `report.py` — emits this file from the artifact, so no number here is transcribed by hand.
- `mutate.py` — the mutation harness.
- `brief.md` — what was proposed, what the auditors found, and in what order.
- `output/linear.json` — the artifact.
