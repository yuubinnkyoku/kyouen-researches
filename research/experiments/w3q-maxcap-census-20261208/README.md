# The family of maximum partial ovoids of W(3,q): census, non-transitivity, intersections

`μ(q)` — the size of the largest partial ovoid of `W(3,q)` — is now exact for
`q = 2, 3, 5` (`K1824`: 5, 7, 18).  This experiment stops asking how *large* the
object is and asks **how many there are and how they sit among themselves**.

For each `q` every cap (partial ovoid) of size exactly `μ(q)` is enumerated
completely by a colouring-bound clique search (`enum_max.c`), and the family is
studied: the count, the count through a fixed point, the pairwise intersection
spectrum, the largest set of pairwise disjoint members, and whether the family
is a single orbit of the geometry group.

## Results (prime `q`)

| q | v | μ(q) | **# maximum caps** | through a point | disjoint packing | packing upper bound |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 15 | 5 | **6** | 2 | 1 | 3 |
| 3 | 40 | 7 | **2,880** | 504 | **5 (exact)** | 5 |
| 5 | 156 | 18 | **910,000** | 105,000 | ≥ 6 | 8 |

`K = μ(q) + 1` returns **0** at all three `q`, so the same enumeration re-proves
`μ(2) ≤ 5`, `μ(3) ≤ 7`, `μ(5) ≤ 18` from above — independently of `K1824`'s
branch and bound.

### Main result: the maximum caps of `W(3,5)` are not a single orbit

The caps are permuted by `PSp(4,5)`, of order

```
|Sp(4,5)| = 5⁴·(5²−1)·(5⁴−1) = 9,360,000 ,   |PSp(4,5)| = 4,680,000 = 2⁶·3²·5⁴·13
```

whereas

```
910,000 = 2⁴·5⁴·7·13 .
```

`7` divides the number of maximum caps but not the group order, so no orbit can
have size `910,000`: **the maximum caps fall into at least two orbits**.  The
ratio is `910,000 / 4,680,000 = 7/36`, so the orbits are constrained further.
At `q = 3` the same test is inconclusive (`2,880 | 25,920`), and at `q = 2` it
is consistent (`6 | 720`) — indeed the six ovoids of the doily are one orbit.

This is a counting argument: it needs no group computation, only an exact count
and the group order.

### `q=3`: the intersection spectrum is the full range

The `2,880` maximum caps of `W(3,3)` meet in every size from `0` to `6`:

| intersection | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| pairs | 1,283,040 | 1,473,120 | 829,440 | 365,760 | 141,120 | 43,200 | 10,080 |

The counts sum to `C(2880,2) = 4,145,760` exactly.  This is the opposite of the
rigid behaviour of spreads (`K1820`/`K1821`: two spreads of `W(3,q)` share
exactly `1` or `q+1` lines, never `0`).  The maximum caps are therefore *not* a
design-like family: they have no two-value intersection law.

### `q=2`: the six ovoids pairwise intersect

Confirmed here as packing number `1`, matching `K1826`'s EKR description of the
doily's ovoids as the six stars in `K(6,2)`.

### `χ(5)` does not move

A 9-colouring of the 156 points needs nine caps with sizes `18 − d_i`,
`Σd_i = 6`, hence **at least three maximum caps**.  `search_cover.py` searched
for structured 9-colourings built from maximum caps (8 maximum + one 12-cap,
7 maximum + two, 6 maximum + three) over the whole census: none found in 30,000
restarts (best disjoint family reached 6).  This is a negative heuristic result,
not a proof; `χ(5) ∈ [9,11]` of `K1826` stands.

## Verification

- `enum_max` against brute force on 200 random graphs and `K = 1..5`: 0 mismatches.
- Calibration against independently known counts: `q=2, K=5 → 6`;
  `q=3, K=7 → 2880` and `q=3, K=4 → 9450` (both `K1463`).
- Pinned recount: caps through a fixed point computed on a **different vertex
  set** (the `125` points non-collinear with a point, `17`-cliques) agrees with
  `N·μ/v` for all three `q`: `2`, `504`, `105,000`.
- `K = μ+1 → 0` at all three `q`.

## Files

| file | role |
|---|---|
| `enum_max.c` | exhaustive `K`-clique enumeration with Tomita colouring bound; `--pin0` for the through-a-point count; `--graph` for the brute-force test |
| `geom.py` | `W(3,q)` collinearity graph in two coordinate models, cross-checked |
| `run_all.py` | deterministic driver; writes `output/census.json` (LF, sorted keys, no timestamps) |
| `test_enum.py` | brute-force validation: 200 random (graph, K) pairs, exits 0 on zero mismatches |
| `search_cover.py` | the 9-colouring attack through maximum caps |
| `output/census.json` | every number in this README |

## Reproduction

```sh
gcc -O2 -o enum_max.exe enum_max.c
python test_enum.py          # validation, 0 mismatches expected
python run_all.py            # writes output/census.json
```

`caps18.bin` (21.8 MB, 910,000 × 24 bytes) is **not committed**; `run_all.py`
regenerates it.  Enumeration times on this machine: `q=5` about 9 minutes,
`q=3` under a second.

## Limits

Prime `q` only (the model is coordinatewise over `F_q`).  The orbit
*decomposition* at `q=5` is not computed — only the non-transitivity, which
follows from divisibility.  The packing numbers at `q=5` are lower bounds from
witness families (≥ 6), not exact.  The 9-colouring search is heuristic.
