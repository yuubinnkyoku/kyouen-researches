# The Fermat cubic's 27 lines: what the 18 + 27 split actually is

Round 126. Round 125 established *that* the 45 tritangent planes of the Fermat
cubic `x0^3+x1^3+x2^3+x3^3 = 0` are all concurrent in characteristic 2 and only
18 of them are in odd characteristic, and that no polarity explains the
coincidence. This round answers *what the 18 and the 27 are* and *why the
characteristic decides*.

**What is not new here.** The counts themselves are published: Hirschfeld
(1985) and Huybrechts, *The Geometry of Cubic Hypersurfaces* (CUP 2023) §3.8
state that 45 is attained in characteristic 2 and 18 is the bound otherwise;
Dolgachev--Duncan arXiv:1712.01167 Table 5 has the rows `C18` and `C45` and
states the per-line profile ("exactly 2 points of the Eckardt set if p != 2,
exactly 5 if p = 2"); their Lemma 5.3 says all 45 points of the surface over
F4 are Eckardt, and their §5 says 18 of the 45 tritangent planes are of the
form `x_i + e x_j = 0`. Kadyrsizova--Kenkel--Page--Singh--Smith--Vraciu--Witt
arXiv:2007.12018 Cor. 5.2 is the same statement in disguise: in
characteristic 2, being triangle-free is equivalent to not being Frobenius
split, and the only such smooth cubic surface is the Fermat one. What this
round adds is the identification of the remaining 27 planes, the criterion that
reduces the question to `1 = -1`, and a machine check of the transitivity that
the criterion relies on.

## The split

A tritangent plane is classified by how many of its four coefficients vanish.

| zero coefficients | count | shape | prior art |
|---|---|---|---|
| 2 | 18 | `{x_i = z x_j}`, `z^3 = -1` (6 pairs x 3 roots) | Dolgachev--Duncan §5 |
| 0 | 27 | the 27 classes of `mu_3^4 / mu_3` | this round |
| 1, 3, 4 | 0 | never occurs | -- |

The 18 are Eckardt with no computation: the section of `{x_i = z x_j}` is
`x_k^3 + x_l^3 = 0`, and its three lines all pass through the coordinate point
`x_i = z, x_j = 1`, the other two coordinates zero. The 27 are a single orbit,
because `x_i -> c_i x_i` with `c_i^3 = 1` preserves `F` and the stabiliser of
`{x0+x1+x2+x3 = 0}` is only the scalars. Their three lines do come from the
three different pairings, which is what makes the criterion below apply.

## The criterion

Write each line by its twists: `{x0 = z x1, x2 = z' x3}`, `{x0 = e x2, x1 = e' x3}`,
`{x0 = t x3, x1 = t' x2}`. The first two meet at `[z e' : e' : z' : 1]`, the
first and third at `[t : t' z' : z' : 1]`, and those coincide exactly when

```
t = z e'   and   t' z' = e'
```

The representative plane `{x0+x1+x2+x3 = 0}` meets the surface in
`{x_a + x_b = 0, x_c + x_d = 0}`, whose twists are all `s = -1`. Substituting
gives `s = s^2`, that is `s = 1`, that is **`-1 = 1`**. So the representative
plane is Eckardt exactly in characteristic 2, and the orbit carries that to all
27. The criterion is checked against the enumerated concurrence on all 27
diagonal planes of all eight fields, not only on the representative.

## The census

| field | q | char | lines | tritangent | 0 coefficients | 2 coefficients | Eckardt | double | points on lines | per line |
|---|---|---|---|---|---|---|---|---|---|---|
| GF(4) | 4 | 2 | 27 | 45 | 27 | 18 | 45 | 0 | 45 | 2^5 |
| GF(16) | 16 | 2 | 27 | 45 | 27 | 18 | 45 | 0 | 369 | 0^12 2^5 |
| GF(64) | 64 | 2 | 27 | 45 | 27 | 18 | 45 | 0 | 1665 | 0^60 2^5 |
| GF(7) | 7 | 7 | 27 | 45 | 27 | 18 | 18 | 81 | 99 | 1^6 2^2 |
| GF(13) | 13 | 13 | 27 | 45 | 27 | 18 | 18 | 81 | 261 | 0^6 1^6 2^2 |
| GF(19) | 19 | 19 | 27 | 45 | 27 | 18 | 18 | 81 | 423 | 0^12 1^6 2^2 |
| GF(25) | 25 | 5 | 27 | 45 | 27 | 18 | 18 | 81 | 585 | 0^18 1^6 2^2 |

The totals `27q - 63` and `27q - 90` are not independent measurements: each of
the 135 intersecting pairs sits at one point, so `double + 3*tritangent = 135`,
which forces `double = 81` once `tritangent = 18`, and the totals follow from
`27(q+1) - double - 2*tritangent`. What is measured is whether the tritangent
count is 45 or 18, and whether a line carries five triple points or two.

## Where only three lines are rational

`3` does not divide `q - 1` makes `-1` have a single cube root, so the surface
carries 3 lines instead of 27. The same criterion applies, because the twists
are still all `s = -1`.

| field | q | char | lines | tritangent | kind | Eckardt | double | points on lines | #X |
|---|---|---|---|---|---|---|---|---|---|
| GF(5) | 5 | 5 | 3 | 1 | triangle | 0 | 3 | 15 | 31 |
| GF(8) | 8 | 2 | 3 | 1 | concurrent | 1 | 0 | 25 | 73 |
| GF(11) | 11 | 11 | 3 | 1 | triangle | 0 | 3 | 33 | 133 |

## How much of the surface the lines see

| field | q | char | #X = q²+7q+1 | 27 lines cover | uncovered | (q−4)(q−16) or (q−7)(q−13) |
|---|---|---|---|---|---|---|
| GF(4) | 4 | 2 | 45 | 45 | 0 | 0 |
| GF(16) | 16 | 2 | 369 | 369 | 0 | 0 |
| GF(64) | 64 | 2 | 4545 | 1665 | 2880 | (64−4)(64−16) |
| GF(7) | 7 | 7 | 99 | 99 | 0 | 0 |
| GF(13) | 13 | 13 | 261 | 261 | 0 | 0 |
| GF(19) | 19 | 19 | 495 | 423 | 72 | (19−7)(19−13) |
| GF(25) | 25 | 5 | 801 | 585 | 216 | (25−7)(25−13) |

`#X = q^2 + 7q + 1` holds exactly when all 27 lines are rational: their classes
then span the Picard lattice of rank 7 and Frobenius acts on each by `q`, so
Lefschetz gives `1 + 7q + q^2`. It fails at `q = 5` (31), `q = 8` (73) and
`q = 11` (133), which is what makes the formula a test of rationality rather
than a coincidence. The uncovered count factors as `(q-4)(q-16)` in
characteristic 2 and `(q-7)(q-13)` otherwise, so the 27 lines cover the whole
surface at exactly `q = 4, 16, 7, 13` — the four fields rounds 123--125
happened to use.

## The cap polynomial cannot see any of this

The meeting graph is `srg(27,10,1,5)` in all eight fields, and its cap
polynomial is `[1, 27, 216, 720, 1080, 648, 72]` in all of them, reproducing
K1865's 648 five-caps and K1867's 216 maximal ones. The skeleton that differs
is invisible to it.

## Verification

- 159 gates, 8 failed. The driver asserts that the gate count is
  what it expects, so a gate that silently stops running fails the run.
- 18 tests (`python -B -m unittest test_skeleton`).
- 8 mutants, 7 killed, 1 survived (surface-points-normalisation is equivalent by construction: the affine solution count is 1 mod q-1, so total // (q-1) equals (total - 1) // (q-1) for q >= 4).
- `output/model.json` is byte-reproducible, digest `e992426a`
  (`sha256sum output/model.json`).
- Calibration: the closed-form 27 lines agree with an exhaustive scan of every
  line of `PG(3,q)` for `q <= 11`; the cap polynomial reproduces two published
  numbers; the twist criterion is compared with the enumeration on every
  diagonal plane.
- Degenerations are gated rather than skipped: at `q = 2` the form is
  `x+y+z+t` and the zero set is a plane with 7 lines; at `q = 3` and `q = 9`
  it is `(x0+x1+x2+x3)^3`, a triple plane with 13 and 91 lines.

## Files

| file | role |
|---|---|
| `pg3.py` | GF(p^m), PG(3,q), lines as RREF 2x4 matrices, the Fermat form. Copied from round 125, with its "6 q^4 lines" comment corrected to `(q^2+1)(q^2+q+1)` |
| `census.py` | point multiplicities, triangles, and the plane through two meeting lines. Copied from round 125 |
| `skeleton.py` | the edge/diagonal split, concurrent-or-triangle, per-line profiles, cap polynomial, the surface point count |
| `theory.py` | twists, the intersection formulas, the criterion, the 18 edge covectors, the 27-class orbit, the representative plane's vertices |
| `run.py` | the driver: 13 fields, 159 gates, writes `output/model.json` |
| `test_skeleton.py` | 18 tests, calibration-first |
| `mutate.py` | 8 mutants, snapshot/restore with verification, per-mutant timeout |
| `make_readme.py` | this file, generated from `output/model.json` |
| `output/model.json` | the artifact |
| `output/mutants.json` | the mutation results |

## Reproduce

```sh
cd research/experiments/w3q-fermat-eckardt-char-20261216
python -B run.py                              # 159 gates, ~18 s
python -B -m unittest test_skeleton           # 18 tests
python -B mutate.py                           # 8 mutants
python -B make_readme.py                      # rewrite this README
```
