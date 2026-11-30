# Independent dual check: self-duality of the doily Kyouen game

Experiment: `research/experiments/gq22-spread-blocking-20261201/independent_dual/`
Date: 2026-12-01

## Question

The primal board is the doily GQ(2,2):

- points: the 15 pairs `{i,j}` from `{1,...,6}`;
- lines: the 15 partitions of `{1,...,6}` into three pairs;
- a line consists of its three pairs; two points are collinear iff the pairs are disjoint.

For `s in {1,2}`, a set `S` of points is safe iff `|S ∩ L| <= s` for every line `L`.
The game is normal play: add one point at a time while staying safe; the player
who cannot move loses; Grundy values are `g(S) = mex{ g(S ∪ {x}) : S ∪ {x} safe }`.

The dual board reverses the incidence:

- points: the 15 primal lines;
- blocks: for each primal point `p`, the three primal lines containing `p`;
- `S'` is safe iff `|S' ∩ B'| <= s` for every block `B'`.

Question: do the two boards have the same Grundy spectrum, and is there an
explicit incidence-preserving bijection (duality) between the two point sets?

## Geometry verification

Both boards were built from scratch and cross-checked (see `solve.py`):

| check | primal | dual |
|---|---|---|
| number of points | 15 | 15 |
| number of lines/blocks | 15 | 15 |
| every block size 3 | yes | yes |
| every point on 3 blocks | yes | yes |
| any two points on at most one block | yes | yes |
| any two lines meet in at most one point | yes | yes |
| collinearity graph degree | 6 | 6 |
| triangles of collinearity graph | 15 = all lines | 15 = all pencils |

The incidence matrix of the dual is exactly the transpose of the primal one:
`p` is on primal line `l` iff dual point `l` is in the block of `p`.
On both sides the collinearity graph has exactly 15 triangles, and they are
precisely the 15 lines/pencils. This is what makes the games comparable: an
isomorphism of collinearity graphs automatically maps lines to blocks.

## Method

`2^15 = 32768` subsets were considered. Safety was computed for every subset,
then Grundy values were computed in descending mask order (each option
`mask | bit` is numerically larger, so its value is already known). The
spectrum was independently recomputed with recursive memoisation (`lru_cache`)
by `verify.py`, using a different generation of the 15 line partitions; all
tables matched. The whole computation took about 0.2 s.

Notation:

- `N[k]` = number of safe subsets of size `k` (all positions, including empty);
- `M[k][g]` = number of safe subsets of size `k` with Grundy value `g`;
- "maximal safe size distribution" below means the number of
  inclusion-maximal safe sets of each size (a safe set is maximal iff no
  further point can be added); the maximum safe size itself is reported too.

## s = 1

### Safe-set size distribution and Grundy table

Both boards:

| k | N[k] | M[k][0] | M[k][1] |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 1 | 15 | 15 | 0 |
| 2 | 60 | 0 | 60 |
| 3 | 80 | 80 | 0 |
| 4 | 30 | 0 | 30 |
| 5 | 6 | 6 | 0 |
| 6..15 | 0 | 0 | 0 |

- total positions: **192**
- maximum safe size: **5** (the six spreads, i.e. the six maximum
  pairwise-intersecting families of pairs; each is a star of five pairs
  through one element)
- maximum Grundy: **1**
- Grundy distribution: `{0: 101, 1: 91}`
- inclusion-maximal safe sets by size: `{3: 20, 5: 6}` (total 26)
- `N[5] = 6` maximum-size safe sets

Because every maximal safe set has odd size (3 or 5), the game is a parity
game here: all even-size positions have Grundy 1 and all odd-size positions
have Grundy 0, including `g(empty) = 1`.

## s = 2

### Safe-set size distribution and Grundy table

Both boards:

| k | N[k] | M[k][0] | M[k][1] | M[k][2] | M[k][3] |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 15 | 0 | 15 | 0 | 0 |
| 2 | 105 | 105 | 0 | 0 | 0 |
| 3 | 440 | 0 | 440 | 0 | 0 |
| 4 | 1185 | 1185 | 0 | 0 | 0 |
| 5 | 2058 | 0 | 1338 | 720 | 0 |
| 6 | 2215 | 1075 | 180 | 0 | 960 |
| 7 | 1380 | 300 | 840 | 240 | 0 |
| 8 | 465 | 330 | 135 | 0 | 0 |
| 9 | 75 | 15 | 60 | 0 | 0 |
| 10 | 6 | 6 | 0 | 0 | 0 |
| 11..15 | 0 | 0 | 0 | 0 | 0 |

- total positions: **7945**
- maximum safe size: **10** (the six complements of spreads; every line then
  contains exactly two selected points)
- maximum Grundy: **3**
- Grundy distribution: `{0: 3017, 1: 3008, 2: 960, 3: 960}`
- inclusion-maximal safe sets by size: `{6: 10, 8: 60, 9: 15, 10: 6}`
  (total 91)
- `N[10] = 6` maximum-size safe sets

The empty position has Grundy 0, so the second player wins from the empty
board for `s = 2` (in contrast to `s = 1`, where `g(empty) = 1`).

## Comparison verdicts

For both `s`, the primal and dual tables coincide entry by entry; the
comparison was done before any graph-isomorphism argument was used.

| comparison | s = 1 | s = 2 |
|---|---|---|
| `N[k]` identical | yes | yes |
| `M[k][g]` identical | **yes** | **yes** |
| maximum safe size identical | yes (5) | yes (10) |
| maximum Grundy identical | yes (1) | yes (3) |
| total positions identical | yes (192) | yes (7945) |
| Grundy distribution identical | yes | yes |
| inclusion-maximal size distribution identical | yes `{3:20, 5:6}` | yes `{6:10, 8:60, 9:15, 10:6}` |

**Verdict s = 1: the `M[k][g]` tables are IDENTICAL; the maximal safe size
distributions are IDENTICAL; max Grundy = 1 on both sides.**

**Verdict s = 2: the `M[k][g]` tables are IDENTICAL; the maximal safe size
distributions are IDENTICAL; max Grundy = 3 on both sides.**

So the Kyouen spectrum on GQ(2,2) is self-dual for both `s = 1` and `s = 2`.

## Explicit duality

A backtracking search on the two collinearity graphs found an isomorphism in
16 DFS nodes (about 0.001 s). The resulting bijection
`f: primal point -> primal line (= dual point)` is:

| primal point | dual point (primal line) |
|---|---|
| 1-2 | 12\|34\|56 |
| 1-3 | 13\|26\|45 |
| 1-4 | 14\|25\|36 |
| 1-5 | 15\|23\|46 |
| 1-6 | 16\|24\|35 |
| 2-3 | 15\|24\|36 |
| 2-4 | 16\|23\|45 |
| 2-5 | 14\|26\|35 |
| 2-6 | 13\|25\|46 |
| 3-4 | 12\|35\|46 |
| 3-5 | 16\|25\|34 |
| 3-6 | 14\|23\|56 |
| 4-5 | 13\|24\|56 |
| 4-6 | 15\|26\|34 |
| 5-6 | 12\|36\|45 |

Checks performed directly on the mapping:

- it is a bijection between the 15 primal points and the 15 dual points;
- two primal points are disjoint (collinear) iff their images are primal
  lines that meet (dual-collinear);
- the image of each of the 15 primal lines is exactly one of the 15 dual
  blocks; every dual block is hit exactly once;
- incidence is preserved: `p` is on primal line `l` iff `f(p)` belongs to the
  dual block corresponding to `l`;
- moreover `f` is an order-2 polarity: for every primal line `l`, if `f(l)`
  is the block at primal point `q`, then `f(q) = l`. Hence the inverse
  bijection is induced by `f` itself.

**Attempt succeeded: yes.** The doily is self-dual, and the table above is an
explicit incidence-preserving bijection (in fact a polarity) witnessing it.
The corresponding inverse map, line -> primal point, is recorded in
`result.json` under `duality.line_to_block_point`.
The identical spectra are therefore not a coincidence of two unrelated
hypergraphs: the boards are isomorphic, and the computation confirms the
isomorphism down to every `M[k][g]` entry.

## Files

- `solve.py` — builds both boards, verifies the incidence axioms, computes
  both spectra, searches for and verifies the explicit duality, writes
  `result.json`.
- `verify.py` — independent rebuild (different line generation) plus
  recursive memoised Grundy computation; checks `result.json`, the duality,
  and the polarity condition. Output: `ALL CROSS-CHECKS PASS`.
- `result.json` — machine-readable results: top-level `"s1"` and `"s2"`,
  each containing `"primal"`, `"dual"`, and boolean `"identical"`, plus the
  geometry and duality sections.

Runtime: about 0.2 s for the main run; no external libraries were used.
