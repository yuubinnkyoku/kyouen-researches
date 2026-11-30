# Maximal partial ovoids of W(3,3) — independent count via the dual quadric Q(4,3)

Status: independent finite computation (exact enumeration), not a mathematical proof.

## Model used: the dual of the parabolic quadric Q(4,3)

Work in `F_3^5` with the non-degenerate quadratic form

```
Q(x) = x0*x1 + x2*x3 + x4^2            (mod 3)
B(x,y) = Q(x+y) - Q(x) - Q(y)
       = x0*y1 + x1*y0 + x2*y3 + x3*y2 + 2*x4*y4.
```

* Points of `Q(4,3)`: the 40 isotropic 1-dimensional subspaces `<v>`, `Q(v)=0`.
* Lines of `Q(4,3)`: the 40 totally singular 2-dimensional subspaces (each has 4 points).

The standard duality of generalized quadrangles is `Q(4,3)^D = W(3,3)` (the
`B_2 / C_2` duality). Therefore the board used here is

```
W-points  <->  the 40 lines of Q(4,3)          (totally singular planes in F_3^5)
W-lines   <->  the 40 stars at Q-points        (the 4 lines through a Q-point)
p ~ q     <->  the corresponding Q-lines meet in a Q-point.
```

The verification table below checks directly that this is a `GQ(3,3)`:
40 points, 40 lines, 4 points per line, 4 lines per point, at most one line
through two points, 12 collinear partners per point, point graph
`srg(40,12,2,4)` with `lambda=2`, `mu=4`; the 4 lines through a point
partition its 12 neighbours; the GQ point-line axiom holds.

Model identity certificate (not used for the count): an explicit bijection to
the standard `F_3^4` symplectic collinearity graph was found and every one of
the 1600 adjacency entries was checked (`isomorphic_to_F3_4_symplectic_model:
true` in `result.json`). This pins the board down as `W(3,3)`, not merely as an
abstract `srg(40,12,2,4)`.

The quadric `Q(4,3)` itself is the *dual* quadrangle: its point graph is not
isomorphic to the standard `W(3,3)` graph (`scratch_model_id.py`). Counting
maximal partial ovoids on `Q` itself would count maximal partial *spreads* of
`W(3,3)`, so the dual board is the correct model.

### Why this is independent of the "1-dim subspaces of F_3^4" model

The enumeration board is built from a quadratic form on `F_3^5`; its points
are 2-dimensional totally singular subspaces and its collinearity test is
"the two projective lines intersect". Neither the 40 one-dimensional
subspaces of `F_3^4` nor a 4x4 symplectic matrix nor a 4-vector bilinear form
is used to construct the board or to enumerate its maximal partial ovoids.
The `F_3^4` graph appears only in the final isomorphism certificate.

## Verification table

| quantity | value |
|---|---|
| points | 40 |
| lines | 40 |
| points per line | 4 |
| lines per point | 4 |
| max lines through a point pair | 1 |
| collinear pairs covered by lines | 240 (each exactly once) |
| collinear partners per point | 12 |
| non-collinear partners per point | 27 |
| lambda (adjacent common neighbours) | 2 |
| mu (non-adjacent common neighbours) | 4 |
| point-graph parameters | srg(40,12,2,4) |
| GQ axiom (point off a line) | verified |
| neighbour 4-line partition | verified |
| Q(4,3) form non-degenerate | true |
| Q(4,3) points / lines | 40 / 40 |
| graph isomorphic to F_3^4 model | true (certificate) |

## Enumeration

A partial ovoid of `W(3,3)` is a set of pairwise non-collinear points; a
maximal partial ovoid is a maximal such set. Equivalently, its points are
pairwise disjoint lines of `Q(4,3)` (a maximal partial spread of `Q(4,3)`).

Two independent traversals of the non-collinearity graph were run:

1. bitset DFS that adds points in strictly increasing index order and counts a
   leaf exactly when the common non-collinear candidate set is empty;
2. Bron-Kerbosch with pivoting on the same graph.

Both produced the same counts and the same 2,970 set bitmasks. Every reported
set was checked directly (pairwise non-collinear and maximal). As a further
check, all `C(40,4) = 91,350` 4-subsets were scanned: 9,450 are pairwise
non-collinear and exactly 90 of those are maximal.

Search effort: 40,055 DFS nodes, 0.41 s total (including the model build and
the isomorphism certificate).

## Result

| maximal partial ovoid size | count |
|---:|---:|
| 4 | 90 |
| 7 | 2,880 |
| **total** | **2,970** |

* maximum size: 7
* maximal partial ovoids of size 10 (ovoids): 0
* sizes present: 4 and 7
* parities present: even and odd (`[0, 1]`)
* `all_same_parity`: false

## Cross-check

`../independent_maximal/result.json` (the parent's independent enumeration in
the standard model) reports exactly

```
maximal_by_size = {"4": 90, "7": 2880}, total 2970, max_size 7,
parities_present = [0, 1], all_same_parity = false
```

which matches this alternative-model computation exactly.

## Files

* `altmodel_maximal_ovoids.py` — constructs the dual quadric board, verifies
  the table, enumerates maximal partial ovoids, writes `result.json`.
* `scratch_model_id.py` — model identification: checks that `Q(4,3)` is the
  dual (the dual board, not `Q` itself, is isomorphic to `W(3,3)`).
* `result.json` — machine-readable result.
* `SUMMARY.md` — this file.
