# Pencil census of 29-point blocking sets in W(3,5)

**Scope.** `W(3,5) = GQ(5,5)` (symplectic polar space): 156 points / 156 lines, 6 points per
line, 6 lines per point, 2340 collinear pairs. Input board:
`research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt` (first line
`156 156`, then 156 lines of 6 point ids). Points are rebuilt from scratch from the field
arithmetic by a verbatim copy of the logic in that directory's `board.py`
(`points = sorted canonical reps of 1-dim subspaces of F_5^4`,
`B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 mod 5`, lines = spans of collinear pairs);
`board.txt` is only read and is matched exactly (`board_txt_matches_rebuild: true`).
No file outside this directory is written; nothing is committed.

## 1. Structural verification (`pencil_geometry.py` → `structure_check.json`)

Board: `v = 156`, `b = 156`, 6 lines per point, 2340 collinear pairs, `B(p,q) = 0` iff
`p ~ q` (all pairs), `|perp(x)| = 31` for every point, and `board.txt` equals the rebuild.

`perp(x)` is a 3-dim subspace of `F_5^4`, i.e. a genuine **PG(2,5)**: 31 points and 31 plane
lines (2-dim subspaces of `perp(x)`). Exactly **6** of those plane lines are totally
isotropic board lines — namely the 6 board lines through `x`; the other 25 are not board
lines. (All 806 lines of PG(3,5) are enumerated; "plane line" below always means one of
these 31 per point.) This is the only point where the naive reading "plane line = board
line" fails: the 5 groups through `y` are plane lines of `P_x` that are *not* board lines.

Verified for **all 2340 collinear pairs** (`0` failures, `0` pairs with an unforced point):

| claim | result |
|---|---|
| `P_x cap P_y = L` (6 points) | true for 2340/2340 |
| `|P_x u P_y| = 56` | seen value `{56}` only |
| `U = P_x \ L`, `W = P_y \ L` | `|U| = |W| = 25` everywhere |
| 5 plane lines of `P_x` through `y` other than `L`, minus `{y}` | 5 groups of 5, partition `U` |
| 5 plane lines of `P_y` through `x` other than `L`, minus `{x}` | 5 groups of 5, partition `W` |
| matching `B(u,w) = 0  <=>  u in U_t, w in W_t` | perfect `5 x 5` matching (5 copies of `K_{5,5}`), both directions |
| `L \ {x,y}` forced | each of the 4 points has >= 1 board line through it meeting `P_x u P_y` only in itself |
| every `S(T)`, `1 <= |T| <= 4` | 29 points, meets all 156 lines (all 30 `T` on 50 fully checked pairs, and exhaustively in §2) |
| `(L\{x,y}) u U` (29 points) | does **not** block, so the vertex-cover condition is really needed |

Minimum-size argument (numerical facts, classical proof): the `U`-`W` zero graph is 5 disjoint
`K_{5,5}`, so it has 25 disjoint edges (verified: 125 edges, and the 25 pairs
`(u_i, w_i)` are collinear) and every vertex cover has size >= 25; the 4 points of
`L \ {x,y}` are forced; hence `|S| >= 29`, attained by every `S(T)`. Also verified for the
sample pair: every edge line `uw` meets `P_x u P_y` exactly in `{u,w}`
(`edge_lines_meet_pencil_only_at_ends: true`), which is what makes the cover condition
necessary.

## 2. Exact census (`census_29.py` → `census_summary.json`, `census_sets.json`)

For all 2340 collinear pairs and all 30 admissible `T` (`1 <= |T| <= 4`, labels aligned with
the polar matching), `S(T)` was built and checked directly against all 156 line masks:

```
triples built                                  70200
bad sizes (|S| != 29)                              0
bad blocking (some line missed)                    0
distinct 29-point blocking sets produced       50700
```

* plain distinct sets (modulo nothing): **50700**;
* `50700 = 46800 + 3900`, and `46800*1 + 3900*6 = 70200` (every triple accounted for);
* per pair the 30 sets are pairwise distinct (`30` for 2340/2340 pairs);
* multiplicity distribution (number of `(x,y,T)` giving the same set):
  `{1: 46800, 6: 3900}`; the number of distinct collinear pairs per set is the same
  `{1: 46800, 6: 3900}` (for a fixed pair, `T` is recoverable from `S`, so the two agree);
* containment cross-check (200 sampled sets): the pairs `(x,y)` with `S subset P_x u P_y`
  are exactly the recorded producing pairs — so yes, every distinct set lies in some
  `perp(x) u perp(y)`, and the recorded pair list is complete.

### The two classes (only two line histograms occur)

| class | #sets | line histogram | `E` = #collinear pairs in `S` | multiplicity |
|---|---|---|---|---|
| A | 46800 | `{1: 145, 2: 5, 3: 5, 4: 1}` | 26 | 1 |
| B | 3900 | `{1: 150, 4: 6}` | 36 | 6 |

Class A is exactly the expected profile (`E = 26`, histogram `{1:145, 2:5, 3:5, 4:1}`), and it
covers 46800 of the 50700 sets (92.3%), each arising from exactly one `(x,y,T)`.
Class B is a genuine second family and **differs from the expected profile**:
`E = 36` with histogram `{1:150, 4:6}` (six 4-fold lines, 150 lines with exactly one point;
`150 + 6*4 = 174 = 29*6` in both classes).

Class B has a completely uniform description (all 3900 sets, `class_analysis.json`):

* the six 4-fold lines are **concurrent** in a single point `p`, and `p` is **not** in `S`;
* the 24 points of `S` on those six lines sit 4 per line, and `S` has exactly 5 further
  points off their union (`24 + 5 = 29`);
* the six producing collinear pairs form a **star**: one common point `x`, six partners
  `y_1..y_6`, one on each of the 6 lines through `x` — and `x` is exactly the concurrency
  point `p` of the heavy lines;
* each of the six pairs contributes exactly one `T`, so the multiplicity is exactly 6;
* the `3900 = 156 * 25` sets split **uniformly** over the 156 possible concurrency points:
  every point is the concurrency point of exactly 25 class-B sets.

There is no set with multiplicity 2, 3, 4, 5 (or > 6), so no "double-pencil" member in the
literal sense occurs in this family; the only repeated sets are the class-B 6-fold ones.

### Cross-check against the sibling run

The 29-point witness of `w35-close-k1-tau-20261201/independent_tau` (the list in `board.py`)
**is produced** by the construction: it is a class-A set (histogram
`{1:145, 2:5, 3:5, 4:1}`, `E = 26`) with multiplicity 1, produced by the single collinear
pair `(77, 146)`.

## 3. Files

| file | content |
|---|---|
| `pencil_geometry.py` | board rebuild (verbatim board.py logic) + all-2340-pair structure verification; writes `structure_check.json` |
| `structure_check.json` | board checks, per-pair aggregate verification, sample-pair detail |
| `census_29.py` | the 70200-set census, direct 156-line check, dedup, class histograms; writes `census_summary.json` + `census_sets.json` |
| `census_summary.json` | exact counts, multiplicity/histogram/E distributions, witness + containment checks |
| `census_sets.json` | all 50700 distinct sets: point-id lists (board.txt ordering), line histogram, `E`, multiplicity, producing pairs (`156*x + y`) and `T`s (14.8 MB) |
| `class_analysis.py` | separates the classes, verifies the class-B concurrence/star structure; writes `class_analysis.json` |
| `class_analysis.json` | per-class counts and the class-B structural invariants |
| `SUMMARY.md` | this file |

Reproduce (from the repo root, ~60 s total):

```sh
python research/experiments/w35-tau28-20261202/independent_pencil_census/pencil_geometry.py
python research/experiments/w35-tau28-20261202/independent_pencil_census/census_29.py
python research/experiments/w35-tau28-20261202/independent_pencil_census/class_analysis.py
```

## 4. Statement of what is proved here vs. computed

* **Computed (exhaustive, exact):** the structure table of §1 over all 2340 pairs, the
  70200-set census of §2, both classes, and the class-B invariants. These are finite
  computations, not a classification of *all* 29-point blocking sets of the board.
* **Used, not re-derived:** the theorem that a blocking set inside `P_x u P_y` is exactly a
  vertex cover of the `U`-`W` graph and that the minimum sets are the `S(T)`. Its two
  ingredients were verified numerically (5 disjoint `K_{5,5}` blocks with the polar
  matching; `L\{x,y}` forced with private lines).
* **Not claimed:** minimality of 29 for the whole board (`tau`) is untouched here; only
  that these 50700 sets are 29-point blocking sets and are all the 29-point blocking sets
  arising from this pencil construction.
