# Maker–Breaker on the grid: exact outcomes for `n <= 5`

An `n x n` grid of points, forbidden quadruples = 4 points that are
**cocircular or collinear** (integer test `det[[x^2+y^2, x, y, 1]] == 0`),
Maker and Breaker alternating claims with bias `b`.  This experiment computes
the outcome `W(n,k,b)` for the whole small grid by **exhaustive retrograde
analysis** and cross-checks every small cell with an independently written
minimax.

## Rules (encoded exactly)

* Board: points `(x,y)`, `0 <= x,y < n`; index convention `(x,y) <-> x + n*y`.
* Forbidden quadruples: 4 points with `det[[x^2+y^2,x,y,1]] == 0`
  (4 cocircular or 4 collinear points; 3 collinear + 1 off the line is **not**
  forbidden).
* Maker moves first, claims **1** point per move; Breaker then claims **b**
  points (`b >= 1`), one at a time, from the unclaimed points.
* A Maker move is legal only if his set stays free of every forbidden
  quadruple.  Breaker's stones are pure blockers: they never enter a
  forbidden quadruple and carry no safety constraint.
* Maker wins immediately when `|Maker| = k`.  Maker loses when, at the start
  of his turn, no legal (safe, unclaimed) move exists.  The game is finite
  and draw-free: both masks grow every move, so the board fills.
* `W(n,k,b) in {maker, breaker}`; `k*(n,b)` = largest `k` with `W = maker`.

## Results

### Critical values `k*(n,b)`

| `n` | `b=1` | `b=2` | `b=3` |
|---:|---:|---:|---:|
| 3 | **5** (bounds `[5,5]`*) | **3** | **3** |
| 4 | **6** | **5** | **4** |
| 5 | `>= 4` (`k=5..9` hit the 40M state limit) | not attempted | not attempted |

\* `k*(3,1) = 5 = K_3`: `k = 1..5` are all Maker wins and any `k > K_n` is a
trivial Breaker win (see below), so the upper bound closes without running
`k = 6`.

### Outcome grid (cell = outcome, reachable states)

`n = 3` (14 forbidden quadruples, `K_3 = 5`)

| `k` \ `b` | 1 | 2 | 3 |
|---:|---|---|---|
| 1 | maker, 10 | maker, 10 | maker, 10 |
| 2 | maker, 334 | maker, 1090 | maker, 2098 |
| 3 | maker, 2350 | maker, 4870 | maker, 4450 |
| 4 | maker, 5150 | breaker, 5458 | breaker, 4450 |
| 5 | maker, 5766 | breaker, 5458 | breaker, 4450 |

`n = 4` (194 forbidden quadruples, `K_4 = 7`)

| `k` \ `b` | 1 | 2 | 3 |
|---:|---|---|---|
| 1 | maker, 17 | maker, 17 | maker, 17 |
| 2 | maker, 1937 | maker, 12857 | maker, 52897 |
| 3 | maker, 56537 | maker, 577057 | maker, 1734577 |
| 4 | maker, 574417 | maker, 3761161 | maker, 4174377 |
| 5 | maker, 2158087 | maker, 6243223 | breaker, 4302831 |
| 6 | maker, 3516535 | breaker, 6400047 | breaker, 4302831 |
| 7 | breaker, 3745351 | breaker, 6400047 | breaker, 4302831 |

`n = 5`, `b = 1` (826 forbidden quadruples)

| `k` | outcome | states | status |
|---:|---|---:|---|
| 4 | maker | 19882646 | ok |
| 5..9 | – | 40000001 | `limit` (40M state budget, exit 2) |

Edge counts, `first_moves_winning`, `status` and `brute_checked` per cell are
in `output/results.json`.  The largest completed cell is
`n=4, k=6, b=2`: 6,400,047 states / 36,051,920 edges.

Two structural readings of the grid:

* For `b >= 2` the board fills before Maker can take enough points
  (`k + b(k-1) > n^2`), which alone forces `breaker`; the interesting cells
  are the ones where blocking, not filling, decides (`n=4, k=7, b=1`:
  Maker could in principle take 7 of 16 points and a safe 7-set exists, and
  still loses).
* Winning first moves are listed per Maker cell.  The sharpest case is
  `n=3, k=5, b=1`, where **only the centre (index 4) wins** — the three
  point orbits of the 3x3 grid (centre / edge-centre / corner) are not
  interchangeable here.

## Proof versus computation

| statement | kind |
|---|---|
| `k > K_n` never wins for Maker | **proof**: Maker's set is always safe, so `|Maker| <= K_n < k`; the game is finite and draw-free, so Maker eventually has no move |
| `k <= 3` is a Maker win on `n=3`, `b<=3` | **proof**: any 3 points are safe (a forbidden set has 4 points), and `k + b(k-1) <= 9`, so Maker always reaches `k` moves before the board fills |
| `K_3 = 5`, `K_4 = 7` (safe-set census by size) | exhaustive computation over all `2^9` / `2^16` masks |
| every cell of the grids above | exhaustive computation (finite game, no sampling) |
| `n=5, k=5..9` | **not computed**: state budget exhausted, recorded as `limit` |

Nothing in this directory is a theorem about general `n`; the numbers are
exact for the printed cells only.

## Method

**Go solver (`solver/main.go`, retrograde).**  State =
`(makerMask, breakerMask, sideToMove, breakerClaimsLeft)` packed into one
`uint64` (`2*n^2+5 <= 55` bits for `n <= 5`); the turn is encoded explicitly
even though `breakerClaimsLeft` is recoverable from the two popcounts outside
the board-fill corner cases.  The graph is enumerated breadth-first from the
empty board (dense key array doubles as the work list, open-addressing table
maps key -> id), terminals are labelled on sight
(`|Maker| = k` -> Maker win; Maker to move with no legal claim, or Breaker to
move with an empty board -> Breaker win), then a single queue propagates
labels through **regenerated predecessors** (a Maker-to-move state comes from
Breaker's last claim of the round; a Breaker state with `claimsLeft == b`
comes from a Maker move, otherwise from the previous claim of the same turn),
so no edge list is stored.  Out-degrees are counted during enumeration and
reused as the "pending successors" counters of the propagation.  Illegal
Maker moves are detected through per-point masks of the other three points of
each quadruple containing that point.  The quadruple test is a **Bareiss
fraction-free integer elimination**.

**Python brute (`brute.py`).**  Plain memoized minimax over the same rules,
written from the rules rather than ported: recursion with an early-exit-free
full-graph visit (so its state and edge counts are comparable), Breaker's
claims taken one point at a time, and a **Laplace expansion along the first
row with Sarrus 3x3 minors** for the determinant.  No code, no constant and
no helper is shared with the Go solver.

**Driver (`run_all.py`).**  Builds the Go binary into `%TEMP%\mb_solver.exe`
(never into the repo), runs each cell with `--maxstates 40000000` and a
300 s wall-clock kill, cross-checks where required, and writes
`output/results.json` after **every** cell.

## Verification

* **Go vs Python brute: 27 cells** (`n=3` all `k=1..5`, `b=1..3`; `n=4`
  `k<=4` all `b`) — outcome **and** reachable state count **and** edge count
  asserted equal, 0 mismatches.  Because both engines enumerate the same
  graph, equal counts are a much stronger check than equal outcomes alone.
* **Two independent determinants**: the sorted quadruple lists for `n = 3, 4,
  5` (14 / 194 / 826 quadruples) hash to the same SHA-256 from Bareiss and
  from Laplace/Sarrus.
* **Closed-form state count**: `run_all.py` derives the reachable state count
  combinatorially (Maker-to-move states satisfy `|B| = b*|Maker|` exactly;
  Breaker-to-move states have `|B| = b*|Maker| - claimsLeft`,
  `1 <= claimsLeft <= b`; the board-full corner cases are terminals on the
  side to move) from the safe-set census and asserts it against the solver on
  **all 36 completed `n=3,4` cells** — 0 mismatches.
* **Monotonicity in `k`**: checked for every `(n,b)` among completed cells,
  0 violations (no `maker` cell above a `breaker` cell).
* **`test_brute.py`**: 24 tests — determinant identities and hand geometry
  (unit square, rectangle, 4 collinear, 3+1 not forbidden), quadruple
  membership per board, hand-checked tiny outcomes
  (`n=2, k=4` breaker because the full board *is* a forbidden square;
  `n=2, k=3, b=1` breaker because the board fills with Maker at 2), and two
  hand-counted graphs (`n=3, k=1`: 10 states / 9 edges;
  `n=2, k=3, b=1`: 35 states / 52 edges).

## Reproduce

```sh
python run_all.py                 # builds the solver, runs the grid, writes output/results.json
python -m unittest test_brute     # 24 tests
```

Requirements: Python 3.11+ (standard library only) and Go (path hardcoded as
`C:\Program Files\Go\bin\go.exe` in `run_all.py`).  Full run: **330-375 s**
wall clock on this machine; the slowest cells are `n=4, k=6/7, b=2` (7-8 s)
and the five `n=5` limit cells (~30 s each).  Every per-cell runtime is
printed to stdout.

`output/results.json` contains **no timing field at all**: it is
byte-stable.  Two consecutive full runs produced the same digest.

## Pinned hashes (first 16 hex, as stored)

| file | sha256 (first 16) |
|---|---|
| `solver/main.go` | `fb83d89386de05de` |
| `solver/go.mod` | `eaaf7bc4765d58a6` |
| `brute.py` | `4658855318e2dc92` |
| `run_all.py` | `eaf239560963e882` |
| `test_brute.py` | `db5762913d59b726` |
| `output/results.json` | `a8c6bf221d669ff76dc293cfe9e76751142fffd331198018da9b2a5deb46a32d` |

`sha256(output/results.json)` =
`a8c6bf221d669ff76dc293cfe9e76751142fffd331198018da9b2a5deb46a32d`

## Notes

* `n=5` cells `k=5..9` all stop at exactly 40,000,001 states /
  151,924,229 edges: the enumeration prefix is identical for those `k`
  (divergence only starts at `|Maker| = 5`), so the honest record is
  `status = limit`, not a guessed outcome.  `k*(5,1)` is therefore only
  bounded below by 4 in `results.json`.
* `first_moves_winning = []` on a `limit` cell means "not computed", not
  "no winning move".
* The `n=5` attempt was gated on the `n=4` cells being faster than 60 s each
  (they were: max 7.7 s); `results.json` records that gate plus the largest
  `n=4` state count as evidence.
* Build hygiene: the binary is written to `%TEMP%\mb_solver.exe`;
  `run_all.py` fails if any `.exe` exists inside the experiment directory.
  `__pycache__/` is gitignored.
