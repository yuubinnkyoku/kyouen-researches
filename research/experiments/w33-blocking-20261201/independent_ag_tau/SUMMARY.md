# τ(AG(2,q)) for q = 2,3,4,5 — independent exact computation

Date: 2026-12-01.
Scope: this directory only. No existing file was modified or deleted, and no `git`
command was run.

Definitions (as in the task): points are the `q²` points of `AG(2,q)`; lines are the
`q²+q` lines of `q` points each; a **blocking set** meets every line; `tau` is the
minimum size of a blocking set. A line by itself is *not* blocking (its parallels
miss it). `max_no_line` is the maximum size of a point set containing no whole line.

## 1. Method (exact, from scratch)

* `q = 2,3,4`: exhaustive enumeration of **all** `2^(q²)` subsets (16, 512, 65,536),
  with no pruning — a complete proof for these boards.
* `q = 5`: exhaustive enumeration of all `C(25,8) = 1,081,575` 8-subsets: **none is
  blocking**. Since a blocking set would survive adding points, no set of size ≤ 8
  blocks, so `tau ≥ 9` (complete proof). Then exhaustive enumeration of all
  `C(25,9) = 2,042,975` 9-subsets, counting and classifying every minimum blocking
  set. A 9-set exists (two intersecting lines), so `tau = 9`.
* Fields: `GF(p)` for `p = 2,3,5`; `GF(4) = GF(2)[a]/(a²+a+1)` with explicit
  addition/multiplication tables.
* Per-board sanity checks (all pass): the board has `q²+q` distinct lines, every
  point lies on `q+1` lines, every pair of points lies on exactly one line, and two
  distinct lines meet in at most one point.
* Total runtime of the exact search: **2.251 s** (stdlib Python only).
  Structural post-processing of the q=5 solution set is a separate short pass.

## 2. Results

| q | points | lines | tau | 2q−1 | holds | # minimum blocking sets | max_no_line | runtime |
|---:|---:|---:|---:|---:|:---:|---:|---:|---:|
| 2 | 4 | 6 | **3** | 3 | yes | **4** | 1 | 0.00 s |
| 3 | 9 | 12 | **5** | 5 | yes | **54** | 4 | 0.001 s |
| 4 | 16 | 20 | **7** | 7 | yes | **1,120** | 9 | 0.19 s |
| 5 | 25 | 30 | **9** | 9 | yes | **28,375** | 16 | 1.21 s |

The pattern `tau = 2q−1` holds for all four values.

## 3. Structure of the minimum blocking sets

### 3.1 The line-containing minimum sets (all q)

Let `q ≥ 3` and let `S` be a minimum blocking set of size `2q−1` containing a line `L`.
Since `L` has `q` points, `S` has exactly `q−1` points off `L`. Each of the `q−1`
lines parallel to `L` other than `L` must be met, and `|S ∩ L'| ≥ 1` for each such
`L'`; hence

```
S = L  ∪  { exactly one point on each of the q−1 lines parallel to L }.
```

Conversely every set of this form blocks: lines parallel to `L` hit the chosen
points and all other lines meet `L`. Therefore the number of minimum blocking sets
that contain a line is, for `q ≥ 3`,

```
(q²+q)·q^(q−1) − [ C(q²+q, 2) − (q+1)·C(q,2) ]
```

(the second term removes the double counting of unions of two intersecting lines,
which are exactly the minimum sets containing two lines; for `q ≥ 3` a `2q−1` set
contains at most two lines). Checked against the enumeration:

| q | formula | enumeration (line-containing) |
|---:|---:|---:|
| 3 | 12·9 − (66−12) = 54 | 54 |
| 4 | 20·64 − (190−30) = 1,120 | 1,120 |
| 5 | 30·625 − (435−60) = 18,375 | 18,375 |

Explicitly, by number of lines contained:

| q | exactly 1 line | exactly 2 lines (union of two intersecting lines) | line-free | total |
|---:|---:|---:|---:|---:|
| 2 | 0 | 4 (these sets contain 3 lines) | 0 | 4 |
| 3 | 0 | 54 | 0 | 54 |
| 4 | 960 | 160 | 0 | 1,120 |
| 5 | 18,000 | 375 | 10,000 | 28,375 |

For `q = 2` every 3-subset is blocking (its complement is one point), and every
3-subset contains all 3 of its pairwise lines, so the `q ≥ 3` double-counting formula
does not apply; the direct count is `C(4,3) = 4`.

### 3.2 The q = 5 surprise: 10,000 minimum sets contain no line

The exhaustive 9-subset enumeration gives 28,375 = 18,375 line-containing **+ 10,000
line-free** minimum blocking sets. The line-free ones have these invariants (computed
in `analyze_q5.py`, `ag2q5_structure.json`):

* line-intersection profiles (numbers of lines meeting the set in 1, 2, 3, 4 points):
  * `(16,6,6,2)` — 6,000 sets,
  * `(15,9,3,3)` — 4,000 sets;
* 400 translation classes (every translation orbit has size 25);
* **24 affine orbits** under `AGL(2,5)` (sizes 800, 675, 650, 625, 600, 550, 550,
  500, 450, 425, 425, 375, 375, 350, 350, 325, 300, 300, 275, 250, 250, 225, 200,
  175; sum 10,000).

So for q = 5 there is no single short shape description of all extremal sets — but
each is easy to state concretely. One example (verified independently with a separate
line generator: all 30 lines are met, no line is contained):

```
{(0,0), (0,1), (0,2), (1,0), (1,1), (1,3), (2,0), (3,0), (4,4)}
```

with line-intersection multiset
`1×16, 2×6, 3×6, 4×2` (30 lines, 54 incidences).

Note also that "two lines minus a point" (2q−2 points) is *not* a blocking set: the
lines through the removed point miss it entirely. The correct basic equality shape is
"a line plus one point on each parallel" (which may or may not be a union of two
lines); at q = 5 additional line-free equality shapes appear.

## 4. Maximum sets containing no line

Complementation is a bijection

```
S contains no line  ⟺  P \ S meets every line (is blocking),
```

so `max_no_line = q² − tau` exactly, and the number of maximum no-line sets equals
the number of minimum blocking sets. Values: `1, 4, 9, 16` for `q = 2,3,4,5`
(= `q² − tau`). For `q = 3,4` this was verified by direct exhaustive enumeration of
all subsets (counts 54 and 1,120). For `q = 5`, 16 is attained (complements of the
28,375 blocking 9-sets) and no 17-set can be line-free, because its 8-point complement
would then be a blocking 8-set — excluded exhaustively. Hence `max_no_line = 16` with
exactly 28,375 extremal sets.

## 5. Comparison with the repository records

`research/experiments/w33-blocking-20261201/independent_table/TABLE.md` records
`tau(AG(2,3)) = 5`, `tau(AG(2,4)) = 7`, `tau(AG(2,5)) = 9`, with
`#extremal = 54 / 1,120 / 28,375`. All six numbers are reproduced **exactly** by this
independent computation. In particular the q=5 count 28,375 is correct; the
line-containing subset of it is 18,375 and the remaining 10,000 are the line-free
minimum sets found here. The table's AG(2,2) row is a gap ("s=1 never computed");
this computation fills it: `tau(AG(2,2)) = 3`, four minimum sets, `max_no_line = 1`.

## 6. Is `tau = 2q−1` a known theorem?

Yes. The lower bound is the Jamison / Brouwer–Schrijver theorem: every blocking set
of `AG(2,q)` has at least `2q−1` points (Jamison 1977; Brouwer–Schrijver 1978), for
every prime power `q`; see e.g. Theorem 1.2 in
<https://arxiv.org/pdf/1804.09511> ("A blocking set of AG(2,q) has size at least
2q−1"). Two intersecting lines give `2q−1` points and block every line, so
`tau(AG(2,q)) = 2q−1` for all `q`. The pattern does not fail for small `q`; `q = 2`
is no exception (`2q−1 = 3`, and indeed all 3-subsets of the 4-point plane block).

One caveat for the *classification* of extremal sets: "equality iff union of two
lines" is false. At `q = 4`, 960 of the 1,120 extremal sets contain exactly one line;
at `q = 5`, 10,000 extremal sets contain no line (24 affine orbits). What is true is
the structural description of §3.1 for extremal sets that contain a line.

## 7. Files and reproduction

| file | role |
|---|---|
| `ag2_tau_exact.py` | exact search: tau, counts, line-count histograms, max_no_line |
| `analyze_q5.py` | structural analysis of the q=5 minimum sets (profiles, translation/affine orbits) |
| `ag2_tau_raw.json` | full raw output, including all minimum-set masks |
| `ag2_tau_compact.json` | compact output (counts, histograms, runtimes) |
| `ag2q5_structure.json` | q=5 line-free profiles, orbit sizes, representatives |
| `result.json` | machine-readable result table with the required keys |
| `SUMMARY.md` | this report |

Reproduce with (from this directory):

```
python ag2_tau_exact.py
python analyze_q5.py
```
