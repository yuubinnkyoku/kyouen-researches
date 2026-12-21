# Round 118 — the two sides of one quadrangle

Round 114 found that `W(3,3)` and `Q(4,3)` are isospectral strongly regular graphs whose
critical groups have the same order `2^81 * 5^23` but different 2-parts. What that round did
not use is that `Q(4,3)`'s point graph **is** `W(3,3)`'s line graph. The isospectral pair is
the point and line side of a *single* quadrangle, seen from the two ends of one incidence
matrix.

That reframing makes the asymmetry question sharp. Round 116 saw the cap complex of a
quadrangle and its dual disagree (`chi = 27` against `365`); round 117 saw the incidence
Smith group agree for a tautological reason. This round asks whether the critical group — a
genuine invariant of the graph, not of the matrix — can tell the two sides apart.

## What is forced and what is not

From round 117, `A A^T = (t+1)I + Adj(point graph)` and `A^T A = (s+1)I + Adj(line graph)`
have equal nonzero spectra, and the two shifts cancel, so the Laplacians are isospectral.

**But a spectrum is a multiset with a cardinality.** The point graph has `v` vertices and the
line graph `b`, so isospectrality is only possible when `v = b`, i.e. when `s = t`. This round
started from the stronger hypothesis "isospectral for every quadrangle" and its own
measurement refuted it: `GQ(2,4)` has 27 points and 45 lines, and the two sides cannot
possibly agree.

The correct statement, and what is gated:

> The point and line Laplacians of a quadrangle are isospectral **iff** `s = t`; consequently
> `|K|` agrees iff `s = t`, and for `s != t` the two spanning-tree counts genuinely differ.

| board | v | b | K point | K line | isospectral | orders equal | groups equal |
|---|---|---|---|---|---|---|---|
| doily | 15 | 15 | 3^9 5^8 | 3^9 5^8 | yes | yes | yes |
| GQ(2,4) | 27 | 45 | 3^43 5^6 | 3^62 5^23 | no | no | no |
| W(3,3) | 40 | 40 | 2^81 5^23 | 2^81 5^23 | yes | yes | no |
| H(3,4) | 45 | 27 | 3^62 5^23 | 3^43 5^6 | no | no | no |

For `s != t` the two sides are a dual pair, so the numbers transpose: `H(3,4)`'s point side
carries exactly `GQ(2,4)`'s line side. That is gated.

## The interesting case

When `s = t` the order is forced, so the only question left is the group structure. The
doily's two sides are **isomorphic** as abelian groups. `W(3,3)`'s are **not**: the order
`2^81 * 5^23` agrees while the 2-parts differ,

- point side 2-part: 2^8, 8, 32^14
- line side 2-part: 2^14, 8, 16^6, 32^8

so `W(3,3)` is the first board in this corpus where the two ends of one incidence matrix
carry non-isomorphic critical groups. Round 114's separation is therefore not a curiosity
about two graphs that happen to share a spectrum: it is the point/line asymmetry of one
quadrangle. Round 116 could not see it (the cap complex lives on one side), and round 117
could not see it by construction (the incidence Smith group is transpose-invariant).

## Calibration

The doily's point graph reproduces Ducey–Hill–Sin's published group exactly,

    (Z/5)^3 + Z/15 + (Z/45)^4

gated on the invariant factors rather than on the order. `W(3,3)`'s `2^81 * 5^23` reproduces
round 114. Small-graph hand checks: `K3` gives `Z/3`, `C4` gives `Z/4`, a path gives the
trivial group, and the characteristic polynomial of `K3`'s Laplacian is `x^3 - 6x^2 + 9x`.

## The incidence graph

`B = [[0, A], [A^T, 0]]` is the adjacency of the bipartite incidence graph, whose spectrum is
`+- sqrt(spec(A A^T))`. Its critical group is a third object, belonging to neither side alone.

| board | vertices | K | first factors |
|---|---|---|---|
| doily | 30 | 3^10 5^8 | 3, 15^5 ... |
| GQ(2,4) | 72 | 3^62 5^6 | 3^6 ... |
| W(3,3) | 80 | 2^83 5^23 | 4^6 ... |
| H(3,4) | 72 | 3^62 5^6 | 3^6 ... |

## Verification

- `run.py` writes `output/duality.json` with 28 gates, 0 failed,
  sha256 `46981cedb8fd8c52`.
- `test_duality.py`: 23 tests, all green.
- `mutate.py`: 15 mutants, 14 caught, 1 equivalent (`connectivity-check-removed`, which is
  shadowed by the length check below it), against a bounded test subset printed in
  `mutation.json` so the bound is never silent. Three earlier survivors were real gaps and
  each cost a test: no same-order non-isospectral pair, the incidence graph's rows never
  pinned, and its adjacency checked in one direction only.
- Two failures during development were real corrections rather than test bugs: the blanket
  isospectrality claim above, and a connectivity check that never fired because the Smith
  form of a zero matrix is the empty list, not a list of zeros.

## Open

- Whether the `s = t` case can be settled for a family, e.g. whether the two sides of
  `W(3,q)` are isomorphic as groups for infinitely many `q`.
- The incidence graph's critical group has no interpretation here.
- Only four boards. `W(3,5)` and `W(3,7)` are the obvious next test.
