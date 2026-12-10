# Round 78: exact integral homology of the cap complexes and the homotopy type of M(W(3,3))

## What was open

Round 66 compressed the cap complexes to small CW models and read their
integral Betti numbers off them by exact elimination over Q, with a mod-p
cross-check at five primes. Round 77 replaced that by the invariant factors of
the Morse differential, but only for the links of `M(W(3,3))`. The board
itself was never diagonalised, so the torsion of `H_*(M;Z)` was unknown above
whatever primes had been tested (p ≤ 97 since round 75).

This matters because of a map that already existed. K2067 built the classifying
map of the primitive generator of `H^2(M;Z)` and computed its degree, `-1`.
A degree-one map between closed oriented n-manifolds has a transfer, so it
induces a *split surjection* on integral homology. A split surjection which is
a map between abstractly isomorphic groups is an isomorphism. So the homotopy
type of `M` was one torsion group away from being determined, and the Betti
numbers could not close it: a `Z/3` in `H_3` is invisible to every `F_p` rank
for `p ≠ 3`.

## What was computed

`cp3.py` reuses round 66's acyclic matching and Schur-signed Morse
differential, and round 77's Smith normal form, and reads the groups:

| complex | faces | critical | H_* |
|:--|--:|--:|:--|
| doily / Δ | 191 | 11 | Z, 0, Z^10 |
| doily / M | 171 | 11 | Z, Z^10 |
| GQ(2,4) / Δ | 2,763 | 55 | Z, Z^26 in degree 4 |
| GQ(2,4) / M | 2,547 | 205 | Z, Z^190 in degree 3 |
| W(3,3) / Δ | 40,054 | 1,216 | Z, Z^89 in degree 3, Z in degrees 4 and 6 |
| W(3,3) / M | 39,964 | 1,132 | Z in degrees 0, 2, 4, 6 |

No torsion in any row. `W(3,3)/M` has the integral homology of `CP^3`.

## Why the result is not just a table

`H_*(M;Z) = H_*(CP^3;Z)` plus the degree-one map plus `π₁(M) = 1` gives
`M ≃ CP^3` by Whitehead. The argument is written out under `theorem` in
`output/cp3.json` next to the computation, so the two tiers stay separate: the
homology is a finite computation over 39,964 faces, the homotopy equivalence is
a proof that consumes it.

## Gates and controls

* Every compressed row must reproduce round 66's critical vector, square to
  zero, satisfy `Σ(-1)^i f_i = Σ(-1)^i β_i`, and reproduce round 62's mod 2
  Betti numbers.
* A second, different acyclic matching of `M(W(3,3))` (`augment_budget=0`,
  `rng_seed=11`, critical vector `[1,0,50,236,467,432,154]` instead of
  `[1,0,48,205,396,359,123]`) must give the same groups. The driver fails if
  the two matchings coincide, so the check cannot go vacuous.
* Five small complexes with hand-derived homology, two of them with torsion
  (`RP²` gives `Z/2`, `RP² ∨ S¹` gives `Z ⊕ Z/2`). The expectations are the
  mathematical values, not values read off a run.
* `H(3,4)` is out of budget (5,310 × 2,334 blocks) and is recorded as skipped.
  Its free ranks already differ from `CP^3`'s, and torsion cannot change a
  rank, so the exclusion is unaffected.

## A correction to round 77

Round 77's `test_torus` fixture was 14 triangles with one facet duplicated and
one edge in four triangles: not a closed surface, and its expected homology had
been read off the run rather than derived. It is replaced by the 3 × 3 grid
torus (9 vertices, 27 edges, 18 triangles, every edge in exactly two) with
`H_* = Z, Z², Z`. `test_cp3.py` pins the defect so the old fixture cannot come
back under that name.

## Reproducing

```
python run.py --write     # ~45 s on this machine, writes output/cp3.json
python -m unittest test_cp3
```

The artifact is canonical JSON with no timings and a seeded construction; two
runs are byte-identical (`sha256 b605915d475b53a43ee4745abbc80aaaeb2d32411463c2af3b4ff3866c1a8cc4`).
