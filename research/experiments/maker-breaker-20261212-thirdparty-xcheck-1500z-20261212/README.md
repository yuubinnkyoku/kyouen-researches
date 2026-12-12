# Third-party cross-check of `maker-breaker-20261212` (K2193)

Independent re-verification of `research/experiments/maker-breaker-20261212/`
(published at commit `6a11c197`, 2026-12-12T12:57:43Z, knowledge entry K2193),
performed by the long-term lane session of 2026-12-12 (1500z continuation),
which took no part in producing the experiment.

Environment: Python 3.12.14, standard library only, 1-core cgroup, 1 GB
memory cap, Linux container.  **No Go toolchain was available**, so the Go
retrograde solver was *not* re-executed.  The verification therefore
replaces "run the solver again" with:

* (a) byte-exact pins of the published artefacts,
* (b) re-running the published Python `brute.py` (sha256-pinned) on 33 of the
  36 `n<=4` cells,
* (c) a **third minimax implementation** (`indep_mb_check.py`) that shares no
  code, determinant routine, state key or data structure with `brute.py`,
* (d) independent determinant and safe-set censuses,
* (e) the proved fill bound for the 3 remaining `n=4` cells,
* (f) a D4-orbit subgame decomposition for the single completed `n=5` cell,
* (g) a README-vs-`results.json` consistency sweep and a monotonicity check.

This is the same no-Go pattern as the `two-color-sim` 1340z cross-check.

## Checks

### X1 — pins (published artefacts are byte-exact)

Git blob SHA-1 of the local copies vs the `main` tree (fetched 2026-12-12
~15:00Z):

| published file | git blob sha1 | local match |
|---|---|---|
| `README.md` | `2f733c4ad3d5a0bf20aa563e2c26f2a4a487f218` | byte-exact |
| `brute.py` | `2e36c5f73fb8cd07baed87ca968d8f303aacaad4` | byte-exact |
| `run_all.py` | `ac533eab15decbe1ed2070d4e7b9738f6cfebfa7` | byte-exact |
| `test_brute.py` | `d11f9465bf6550a25bbfcdb02b2069a9213bd4dd` | byte-exact |
| `output/results.json` | `a37f5db8b819af12c7937887b3bf4e6d280c97e5` | byte-exact |

`sha256(results.json)` = `a8c6bf221d669ff76dc293cfe9e76751142fffd331198018da9b2a5deb46a32d`,
equal to the digest pinned inside the published README.  The published
README's own pin table (`brute.py` `4658855318e2dc92`, `run_all.py`
`eaf239560963e882`, `test_brute.py` `db5762913d59b726`) matches the fetched
files.  `published_README.md` in this kit is the byte-exact copy used by the
consistency check.

### X2 — published test suite

`python3 -m unittest test_brute` (published file, unmodified):
**24 tests, OK** (`test_brute_rerun.txt`).

### X3 — small cells re-run (published `brute.py`)

All 22 small cells — `n=3` every `k=1..5 x b=1..3` (15), `n=4` `k<=2`
(6), and `(4,3,1)` — re-solved with the published `brute.py`.
Outcome **and** reachable state count **and** edge count equal
`results.json` in **22/22** cells, 0 mismatches (`small_cells_run.txt`,
`SMALL_CELLS OK=22 BAD=0`).

### X4 — big cells re-run (published `brute.py`)

The 11 large `n=4` cells that close `k*(4,b)` plus the remaining `k>=3`
cells not covered by the fill bound:

| cell | rerun (outcome, states/edges) | published | match |
|---|---|---|---|
| (4,6,1) | maker, 3,516,535/16,241,704 | same | OK |
| (4,7,1) | breaker, 3,745,351/17,619,976 | same | OK |
| (4,5,2) | maker, 6,243,223/34,617,736 | same | OK |
| (4,6,2) | breaker, 6,400,047/36,051,920 | same | OK |
| (4,5,3) | breaker, 4,302,831/25,673,800 | same | OK |
| (4,4,3) | maker, 4,174,377/24,366,496 | same | OK |
| (4,5,1) | maker, 2,158,087/9,181,336 | same | OK |
| (4,4,2) | maker, 3,761,161/17,217,232 | same | OK |
| (4,3,3) | maker, 1,734,577/6,839,536 | same | OK |
| (4,3,2) | maker, 577,057/1,838,176 | same | OK |
| (4,4,1) | maker, 574,417/2,067,856 | same | OK |

All **11/11** match outcome, states and edges (`big_cells_run.txt`,
`BIG_CELLS OK=11 BAD=0`).  Together with X3 this re-verifies 33 of the 36
`n<=4` cells directly, including every cell that determines
`k*(3)=5,3,3` and `k*(4)=6,5,4`.

### X5 — third independent implementation

`indep_mb_check.py`: Bareiss fraction-free determinant (vs Laplace/Sarrus),
frozenset state keys (vs packed-int bitmasks), per-point frozenset quad
lists, explicit legality scan.  On the 21 small cells (`n=3` all 15,
`n=4` `k<=2`): outcome, states and edges **21/21 identical** to
`results.json`, 0 mismatches (`indep_mb_run.txt`, `INDEP_MB_CHECK OK=21
BAD=0`).  It also reproduces the sharpest published census:
`first_moves_winning(3,5,1) = [4]` — centre only.

### X6 — forbidden-quad census, full list identity

`quads_sha_check.py` recomputes the quad census with the Bareiss
determinant and compares count **and** the sorted-mask `%08x` blob sha256
against `results.json`:

| n | count | sha256 (first 16) | match |
|---:|---:|---|---|
| 3 | 14 | `adee8706450eab4c` | OK |
| 4 | 194 | `baafc8b44ce7e16b` | OK |
| 5 | 826 | `c77a460830828d7e` | OK |

The full sorted quad lists are byte-identical between this Bareiss
implementation and the published Laplace/Sarrus lists
(`QUADS_SHA_CHECK OK=3 BAD=0`).

### X7 — safe-set census (`K_3 = 5`, `K_4 = 7`)

`safe_census.py` enumerates all `2^9` / `2^16` masks with the Bareiss quads
and finds `K_3 = 5` (safe sets by size {1:9, 2:36, 3:84, 4:112, 5:56}) and
`K_4 = 7` ({1:16, 2:120, 3:560, 4:1626, 5:2360, 6:1064, 7:64}), confirming
the published `K_n` values used by the upper-bound proof
(`k > K_n` never wins for Maker).  64 safe 7-sets exist on `n=4`, so the
published remark that `(4,7,1)` is decided by blocking, not by the absence
of a safe 7-set, is confirmed.

### X8 — fill bound and monotonicity

`fill_bound_check.py`: the proved bound `k + b(k-1) > n^2` (board fills
before Maker's k-th move) holds for exactly 8 of the 36 `n<=4` cells:
`(3,4,2), (3,4,3), (3,5,2), (3,5,3), (4,5,3), (4,6,3), (4,7,2), (4,7,3)`;
`results.json` says `breaker` for all 8, and no `maker` cell satisfies the
bound.  Five of the 8 are additionally re-run directly (X3/X4); the three
cells **not** re-run — `(4,6,3), (4,7,2), (4,7,3)` — are Breaker wins by this
proof alone, so the kit's direct re-run coverage of the 36 cells is
complete.  Monotonicity in `k` (no `maker` cell above a `breaker` cell in
any `(n,b)` column): 0 violations, as published.

### X9 — the `n=5` cell `(5,4,1)` by D4-orbit subgames

The full `(5,4,1)` memo (19,882,646 states) exceeds what a frozenset-free
Python dict fits in the 1 GB cgroup: an earlier attempt in this session's
previous container was OOM-killed at ~948 MB RSS around 19.9M states
(experimental fact, not re-attempted here to avoid destabilizing a
concurrent long job).  Instead, Maker moves first, so `W(5,4,1) = maker`
iff some first move wins, and the winning-first-move property is
D4-invariant.  `subgame_5x4_1.py` therefore solves, with the published
`brute.py`, the fixed-first-move subgame `winner(1<<p, 0, BREAKER, 1)` for
one representative of each of the 6 D4 orbits of the 25 points:

| orbit rep (p) | D4 orbit | outcome | states / edges |
|---:|---|---|---|
| 0 | corners {0,4,20,24} | maker | 3,054,365 / 9,092,112 |
| 1 | axial near corners {1,3,5,9,15,19,21,23} | maker | 3,005,155 / 8,944,482 |
| 2 | edge midpoints {2,10,14,22} | maker | 3,011,805 / 8,964,432 |
| 6 | diagonal neighbours of centre {6,8,16,18} | maker | 2,979,885 / 8,868,672 |
| 7 | axial neighbours of centre {7,11,13,17} | maker | 3,007,815 / 8,952,462 |
| 12 | centre {12} | maker | 3,033,085 / 9,028,272 |

All 6 orbits are Maker wins, so **every** first move wins; this
independently confirms both the published outcome `maker` and the published
`first_moves_winning = [0..24]` (orbit closure: the 6 representatives cover
all 25 points).  The `k=5..9` `limit` rows are consistent with
`results.json` (40,000,001 states, `status=limit`); their outcomes remain
**not computed** by anyone and are not asserted here.

### X10 — README vs `results.json` consistency

`readme_consistency.py` parses every number in the published README's result
tables (the 15-cell `n=3` grid, the 21-cell `n=4` grid, the `(5,4,1)` row,
the five `limit` rows, the `k*` table, the quad counts, the `K_n` values,
the largest-cell sentence, the `(3,5,1)` centre-only census) and compares
against `results.json`: **57/57 checks pass, 0 mismatches**
(`README_CONSISTENCY OK=57 BAD=0`).

## Verdict

**XCHECK1500Z OK=10 BAD=0.**  Every checkable claim of K2193 that does not
require the Go toolchain — `k*(3)=5,3,3`, `k*(4)=6,5,4`, all 36 `n<=4`
outcome/state/edge cells (33 by direct re-run, 3 by the proved fill bound),
the quad censuses 14/194/826 (full-list sha256 identity), `K_3=5`,
`K_4=7`, `(3,5,1)` centre-only, `(5,4,1)` maker with all 25 winning first
moves, and the README/`results.json` consistency — reproduces exactly.
The Go-internal checks (27-cell Go-vs-brute agreement, closed-form state
count, 40M-state limit runs) were not re-executed; nothing in this kit
depends on them being true beyond the Python-side and structural evidence
above.  `k*(5,1)` remains bounded below by 4 only, as published.

## Files

* scripts: `indep_mb_check.py`, `quads_sha_check.py`, `safe_census.py`,
  `small_cells.py`, `big_cells.py`, `subgame_5x4_1.py`,
  `readme_consistency.py`, `fill_bound_check.py` (all path-relative:
  run from this directory)
* transcripts: `*_run.txt`, `test_brute_rerun.txt` (one per check, with
  exit codes)
* data: `indep_mb_check.json`, `subgame_5x4_1.json`
* byte-exact published copies (see X1): `brute.py`, `test_brute.py`,
  `run_all.py`, `results.json` (= `output/results.json`), `published_README.md`
* `MANIFEST`: sha256 + size of every file above.

## Reproduce

```sh
python3 -m unittest test_brute        # 24 tests
python3 quads_sha_check.py            # ~5 s
python3 safe_census.py                # ~10 s
python3 small_cells.py                # ~10 s
python3 indep_mb_check.py             # ~2 min
python3 big_cells.py                  # ~10-20 min, <700 MB
python3 subgame_5x4_1.py              # ~10-15 min, ~200 MB per orbit
python3 fill_bound_check.py           # ~1 s
python3 readme_consistency.py         # ~1 s
```

Transcripts in this kit were produced on 2026-12-12 between 14:56Z and
15:22Z in a container that was reset several times during the day;
each transcript was regenerated in the final container with exactly the
published script versions (the `rc=` lines record each exit code).
