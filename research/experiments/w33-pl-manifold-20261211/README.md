# Round 79: `M(W(3,3))` is a PL 6-manifold

## What was open

Round 78 (K2095) proved that `M(W(3,3))` is homotopy equivalent to `CP^3`, and
round 77 (K2090) that it is a **topological** 6-manifold, by a chain of
classification theorems (Perelman in dimension 3, Freedman in 4, the topological
Poincaré theorem in 5). Both rounds were explicit that the *triangulation* was
not known to be PL: the links were only known to be homotopy spheres, and a
homotopy sphere of dimension 4 need not be a PL 4-sphere.

## What this round shows

Every one of the 37,084 nonempty links of `M(W(3,3))` is a PL sphere of its
dimension. Hence `M` is a combinatorial, and therefore PL, 6-manifold.

The certificate is uniform and contains no classification theorem:

* delete one facet from the link — what is left is a compact PL manifold with
  boundary;
* collapse it to a point by elementary collapses;
* a compact PL manifold with boundary that collapses to a point is a PL ball
  (Whitehead), so the link is that ball plus one cone on its boundary, i.e. a
  sphere.

A collapse is a finite, checkable object, and the whole round is 693,320 of them.
No homology is computed: round 77's integral homology enters only as a
cross-check, through the Euler characteristic that a sphere of each dimension
must have.

| dim | vertices | multiplicity | `f` | χ | first facet choice worked |
|--:|--:|--:|:--|--:|--:|
| 0 | 2 | 10,080 | `(2)` | 2 | direct |
| 1 | 4 | 8,640 | `(4,4)` | 0 | direct |
| 1 | 5 | 5,184 | `(5,5)` | 0 | direct |
| 2 | 6 | 2,880 | `(6,12,8)` | 2 | 2,880/2,880 |
| 2 | 8 | 6,480 | `(8,18,12)` | 2 | 6,480/6,480 |
| 3 | 8 | 360 | `(8,24,32,16)` | 0 | 360/360 |
| 3 | 12 | 2,880 | `(12,45,66,33)` | 0 | 2,871/2,880 |
| 4 | 18 | 540 | `(18,104,256,280,112)` | 2 | 512/540 |
| 5 | 27 | 40 | `(27,243,936,1728,1512,504)` | 0 | 11/40 |

The multiplicities are K2090's, and the gate fails the run if any of them moves.
The last column is why the search is not decoration: for the 5-dimensional vertex
links the first facet choice works 11 times out of 40.

## Files

* `pl.py` — face algebra, link extraction through a coface index, the collapse
  engine, purity/connectivity/Euler checks.
* `run.py` — the driver. `uv run --locked python run.py --write` writes
  `output/pl.json`; without `--write` it prints the table and the digest. The
  artifact is canonical JSON with no timings, so two runs are byte-identical.
* `test_pl.py` — 17 tests: the engine on a simplex, on `dS^3`, on `dS^4`, on the
  3×3 grid torus, on a genuine 4-ball; the negative control (the torus must fail
  the sphere certificate, or "every link passed" would mean nothing); one vertex
  link recomputed from scratch; the artifact hash pin.

## What is not claimed

Neither PL homeomorphism with `CP^3` nor smoothability. K2095 gives a homotopy
equivalence; upgrading it to a PL homeomorphism is a surgery structure-set
question. The collapse criterion is also one-directional: a PL sphere whose
complement of a facet is a non-collapsible ball (Bing's house is such a 3-ball)
would fail the test, so a failure would have proved nothing. All 37,084 pass.
