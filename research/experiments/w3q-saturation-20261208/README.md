# The *smallest* saturated partial ovoid of `W(3,q)`

Rounds 50-52 asked how **large** a saturated (maximal) partial ovoid of `W(3,q)`
can be: that is `mu(q)`, the partial-ovoid number, which K1824 settled at
`q = 2, 3, 5` and left open at `q = 7` (`33 <= mu(7) <= 43`).

This experiment asks the opposite question, which the corpus had only ever
recorded in passing at `q = 2, 3`:

> how **small** can a saturated partial ovoid be?

Write `i(q)` for the minimum size of a maximal partial ovoid. In graph terms it
is the independent domination number of the collinearity graph: the minimum
size of an independent dominating set. Unlike `mu(q)` it has a closed form.

## Results

| `q` | `v` | counting floor | `i(q)` | attained? | minimal maximal caps | closed form `q^2(q^2+1)` |
|---:|---:|---:|---:|---|---:|---:|
| 2 | 15 | 3 | **3** | yes | 20 | 20 |
| 3 | 40 | 4 | **4** | yes | 90 | 90 |
| 5 | 156 | 6 | **6** | yes | 650 | 650 |
| 7 | 400 | 8 | **8** | predicted | 2450 | 2450 |

`i(q) = q + 1` for every prime power `q`, attained exactly `q^2(q^2+1)` times,
and the extremal objects are exactly the point sets of the **non-degenerate
2-spaces**. Both halves are proved (see K1831); the table is the machine check.

The counting floor is the same expression on the *line* side, and there it is
**not** attained:

| `q` | point side `i` | line side `i` | line side attains the floor? |
|---:|---:|---:|---|
| 2 | 3 | 3 | yes (the doily is self-dual) |
| 3 | 4 | **5** | no |
| 5 | 6 | `>= 10` | no (6, 7, 8, 9 all excluded exhaustively) |

At `q = 3` and `q = 5` both sides are `SRG(v, q(q+1), q-1, q+1)`; the two sides
are therefore graphs with identical local data and different `i`. The point-side
law is a *geometric* fact about 2-spaces, not a consequence of the SRG
parameters.

## The saturation spectrum

`Sigma(q) = {|C| : C a maximal partial ovoid of W(3,q)}`.

| `q` | point side | line side |
|---:|---|---|
| 2 | `{3, 5}` = `{20, 6}` | `{3, 5}` = `{20, 6}` |
| 3 | `{4, 7}` = `{90, 2880}` | `{5, 8, 10}` = `{432, 135, 36}` |
| 5 | contains `{6} u {11} u {14..18}`; 7-10, 12, 13 undecided | contains `13..20, 22, 24, 26`; `<= 9` excluded |

For `q = 2, 3` the census is exhaustive, so `Sigma` is complete. The `q = 3`
rows reproduce K1462 (the doily's 20 triangles and 6 ovoids) and K1463 (90
maximal 4-ovoids and 2880 of size 7) exactly, and `36` at the top of the
`q = 3` line side is K1820's spread count. Those are the calibrations.

At `q = 5` the maximum is `mu(5) = 18` (K1824) and the minimum is `6`; greedy
sampling reaches only `14`, and the destroy-and-repair search also stops at
`14`, so local search misses the minimum by eight. The exact decision for
`k = 7..10, 12, 13` on the point side did not finish inside the node cap and is
reported as undecided rather than as evidence.

## Method

`geom.py` (copied from `w3q-maxcap-census-20261208`) builds the board twice, from
the alternating form and from the totally isotropic lines; `sat.py` is the search
library; `run_all.py` recomputes every number in the JSON.

* Lemma 1 (counting): a maximal cap dominates `v - |C|` points, each member
  covers at most `q(q+1)+1` of them, so `|C| >= q+1`.
* Lemma 2 (profile): with `n_t` the number of points outside `C` adjacent to
  exactly `t` members, inclusion-exclusion gives three identities; combined with
  `t <= q+1` they force `n_{q+1} = q+1` and every other `n_t = 0` when
  `|C| = q+1`. `test_sat.py` brute-forces the resulting Diophantine system for
  `q = 2,3,5,7` and finds the solution unique.
* Theorem: such a `C` spans a 2-space (a 3- or 4-dimensional span would leave at
  most one point adjacent to all of `C`), and it is non-degenerate because `C`
  is a cap. Conversely each non-degenerate 2-space is a maximal cap. The polar
  involution `C -> C^perp` pairs them.

Two structural computations support the `q = 5` picture: no hyperplane of
`W(3,5)` contains a cap of size 7, so any cap of size `>= 7` spans the whole
space (and has no point adjacent to all of it); and every non-degenerate
2-space's polar partner is again a maximal 6-cap (650 of 650).

## Verification

* `python test_sat.py` -- 8 tests, 13 s. `is_cap`, `is_maximal`, `all_caps`,
  `caps_of_size`, `find_independent_dominating` (including its `none` verdicts),
  `enumerate_maximal_caps` (with and without the `fix0` reduction) are each
  compared with an exhaustive reference on 100-150 random graphs, and the
  profile identities are checked on every maximal cap of 60 more.
* Every witness quoted in the JSON is re-verified from coordinates
  (`is_cap` and `is_maximal` asserted in `run_all.py`) and its profile identity
  is checked; `run_all.py` fails rather than write a bad witness.
* The `q = 2, 3` censuses reproduce four previously known counts (20, 6, 90,
  2880) and, on the line side, K1820's 36 spreads.

## Reproduce

```sh
python test_sat.py
W3Q_LONG=1 python run_all.py
```

`W3Q_LONG=1` adds the line-side decision at `k = 9` (4.0M nodes, about 2.5 min);
the default run is about 35 s. Both write `output/saturation.json`
byte-identically: sorted keys, fixed xorshift seeds, no wall clock.

`output/saturation.json` sha256: `500e0041cda8580bac3f40505f349314fa652f95b4244eba02a56e27254af608`
(20,524 bytes), identical across two consecutive runs.
