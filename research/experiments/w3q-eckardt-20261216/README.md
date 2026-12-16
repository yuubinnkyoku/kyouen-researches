# The Eckardt census of the 27 lines (round 125)

A smooth cubic surface over `F_q` whose 27 lines are all rational
carries those lines on its `F_q`-rational points.  A point where three
of the lines meet is an *Eckardt point*; a point where two meet is a
double point.  This directory computes that census exactly, from the
line equations, over nine fields.

## The three statements

1. **At most three lines per point.** Every line of the surface through a
   point lies in the tangent plane there, and a plane cubic contains at
   most three lines.  So `m_P`, the number of *other* lines through `P`,
   is at most 2.
2. **Each line meets ten others**, and those ten meetings sit on the
   `q+1` rational points of the line: `sum over P on L of m_P = 10` with
   `m_P <= 2`.  For `q = 2` and `q = 3` that gives `2(q+1) < 10`, so no
   smooth cubic surface over those fields has all 27 lines rational.
   For `q = 4` the bound is `2*5 = 10`, tight at every point of every
   line: the Eckardt points are the whole surface, and there are 45.
3. **The characteristic, not `q`, decides the count.** Characteristic 2
   gives 45 Eckardt points and no double point at both `q = 4` and
   `q = 16`; odd characteristic gives 18 Eckardt points and 81 double
   points at both `q = 7` and `q = 13`.

## The census

| field | q | char | points | lines | lines on surface | Eckardt | double | planes with 3 lines | of those, honest triangles |
|---|---|---|---|---|---|---|---|---|---|
| GF(2) | 2 | 2 | 15 | 35 | 7 | - | - | 0 | - |
| GF(3) | 3 | 3 | 40 | 130 | 13 | - | - | 0 | - |
| GF(4) | 4 | 2 | 85 | 357 | 27 | 45 | 0 | 45 | 0 |
| GF(5) | 5 | 5 | 156 | 806 | 3 | - | - | 1 | - |
| GF(7) | 7 | 7 | 400 | 2850 | 27 | 18 | 81 | 45 | 27 |
| GF(8) | 8 | 2 | 585 | 4745 | 3 | - | - | 1 | - |
| GF(9) | 9 | 3 | 820 | 7462 | 91 | - | - | 0 | - |
| GF(13) | 13 | 13 | 2380 | 31110 | 27 | 18 | 81 | 45 | 27 |
| GF(16) | 16 | 2 | 4369 | 70161 | 27 | 45 | 0 | 45 | 0 |

`GF(9)` is in characteristic 3, where `x^3+y^3+z^3+t^3 = (x+y+z+t)^3`
by the Freshman's dream: the "surface" is a triple plane and its 91
lines are every line of `PG(2,9)`.  `GF(5)` and `GF(8)` have no nontrivial
cube root of unity, so the Fermat cubic carries only the 3 lines of the
`u + v = 0, u' + v' = 0` family.

## The invariants that do not move

Over every field with 27 lines the meeting graph is
`srg(27,10,1,5)`: 27 vertices, degree 10, `lambda = 1` on all 135 edges,
and 45 triangles.  The boards are isomorphic as graphs, with an explicit
isomorphism recorded in the artifact, so the cap polynomial is
`1+27x+216x^2+720x^3+1080x^4+648x^5+72x^6` in every field, as in
`K2520`.  The cap polynomial therefore cannot see the Eckardt structure:
it is the same for a surface all of whose points are Eckardt and for one
with 18.

## The planes are not all triangles

`K2520` reads the 45 tritangent planes as "three lines forming a
triangle".  That is not what happens.  At `q = 4` all 45 planes contain
three *concurrent* lines, so the plane family and the Eckardt family are
the same 45 triples; at `q = 7` and `q = 13` the 18 Eckardt triples sit
properly inside the 45, leaving 27 honest triangles.  The count 45 is
forced by the parameters; which triples they are is not.

## What was tested and what was refuted

- A polarity of `PG(3,q)` preserving the surface would send tritangent
  planes to Eckardt points, which is exactly the coincidence seen in
  characteristic 2.  It does not exist: the space of 4x4 matrices
  carrying the 45 (resp. 18) plane-point pairs has dimension 0 at
  `q = 4, 7, 13`, so the only such matrix is zero.  The solver is
  calibrated in `test_eckardt.py` against the identity and a permutation
  correlation, both of which it recovers.
- The classical upper bound of 18 Eckardt points is a statement in
  characteristic 0.  Characteristic 2 gives 45, so it fails there.

## Independent reimplementation

`research/experiments/w3q-eckardt-independent-20261216/` is a separate
implementation, written from scratch without reading this directory.
It finds the 27 lines three ways (a coefficient test, a point test, and
a hand-written closed form), and reproduces every number here for
`q = 4, 7, 13`, including the decomposition
`261 = 81 + 18 + 162` of the `F_13` surface points into points on one,
two and three of the lines.

## Mutation harness

`10` mutants, `8` killed, `2` survived; the tree was re-checked
clean afterwards: `True`.

- `m-off-by-one` (census.py): killed-gate
- `triple-if-four` (census.py): killed-gate
- `rref-pivot-shifted` (pg3.py): SURVIVED
- `dot-by-integer-sum` (pg3.py): killed-gate
- `no-spectrum-trim` (caps.py): killed-gate
- `cap-is-clique` (caps.py): killed-gate
- `correlation-sign-flipped` (polarity.py): killed-gate
- `star-count-wrong` (run.py): killed-gate
- `d-plus-2t` (run.py): killed-gate
- `ten-meetings-becomes-eleven` (census.py): SURVIVED

## Gates

`113` gates, `0` failed.  Digest `6e57e9db229aaf2f`.

## Files

| file | role |
|---|---|
| `pg3.py` | `GF(p^m)`, `PG(3,q)`, lines as RREF 2x4 matrices, the Fermat form |
| `census.py` | meeting points, multiplicities, triangles, planes through lines |
| `caps.py` | cap spectrum, graph isomorphism |
| `polarity.py` | correlation solver and determinant, for the refuted hypothesis |
| `run.py` | the driver: every gate and `output/model.json` |
| `test_eckardt.py` | 30 calibrations, including positive controls for the solver |
| `mutate.py` | mutation harness |
| `make_readme.py` | regenerates this file from the artifact |
| `output/model.json` | the artifact |
| `output/timing.json` | wall clock, kept out of the artifact so it reproduces |
| `output/mutants.json` | the mutation harness record |
