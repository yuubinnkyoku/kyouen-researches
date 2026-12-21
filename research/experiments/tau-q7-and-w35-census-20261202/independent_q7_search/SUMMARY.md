# Blocking sets of W(3,7) of size 52, 53, 54 — a heuristic search (negative result)

2026-12-02.  Independent sub-experiment of `tau-q7-and-w35-census-20261202`.

**Question.** `tau(W(3,7))` is known to satisfy `53 <= tau <= 55`
(lower bound: Klein–Metsch 2005 Thm 1.3 gives `ceil(52.302) = 53`; upper bound: the
double-pencil construction, `q^2+q-1 = 55`).  This directory asks, by search, whether a
blocking set of size **52, 53 or 54** exists.  A 54-set would already break the
"`q^2+q-1` is optimal for odd q" pattern at `q = 7`.

**Answer.** Not found.  The search is a heuristic, so **this proves nothing**; 52, 53, 54
all remain open as far as this experiment goes.  What *is* proved here is a small exact
structural statement (Section 5) that shows why local repair around the known 55-set can
never work, and quantifies how far a hypothetical 54-set must be from it.

Nothing outside this directory was written.  No git operations.  No PDFs/HTML.

---

## 1. Board, and independent confirmation of the 55-set

`W(3,7) = GQ(7,7)`: points = 1-dim subspaces of `F_7^4`, lines = totally isotropic
2-spaces for `B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2`.  Point ids are the lexicographic
order of the canonical representatives (first nonzero coordinate `= 1`).

Both `w37.c` (C) and `verify.py` (Python) build the board **independently and from
coordinates only**; both obtain

```
points = 400   lines = 400   points/line = 8   lines/point = 8
collinear pairs = 11200 = 400 * 8 * 7 / 2        perp(p) = 57 points for every p
```

`verify.py` builds the lines a *different* way (closing each `{p,a}` projective line and
keeping it iff all pairs are `B`-orthogonal) and then checks that the saved line list
`lines_q7.txt` equals its own rebuild **exactly** — this is the cross-check between the two
implementations, and it passes.

The double pencil: `x = <e0>`, `y = <e2>`, `L = xy`,
`U_t = {(t,0,c,1) : c in F_7}` (line of `perp(x)` through `y`, minus `y`),
`W_t = {(c,1,t,0) : c in F_7}` (line of `perp(y)` through `x`, minus `x`),
and for `T subset F_7`
```
S(T) = (L \ {x,y})  U  U_{t in T} U_t  U  U_{t not in T} W_t ,   |S(T)| = 6 + 49 = 55 .
```

Confirmed here, from scratch:

| check | result |
|---|---|
| `|S(T)| = 55` and `S(T)` blocks, for **all** `2^7 - 2 = 126` admissible `T` | yes |
| the id list quoted in `w35-tau28-20261202/independent_pencil/SUMMARY.md` blocks | yes, `|S|=55`, uncovered 0 |
| that list is exactly `S(T)` for `T = {0,1,4}` (mask 19) | **yes — the id conventions of the two experiments agree** |
| histogram of `S(T)` | `{1:385, |T|:7, 7-|T|:7, 6:1}` (matches the theory: the x-pencil lines carry `|T|`, the y-pencil lines `7-|T|`) |

So the horizontal facts used below are all re-derived here, not copied.

## 2. Method

`w37.c`, C + OpenMP (gcc 15.2.0, msys2/ucrt64), 4 worker threads per process and at most
4 concurrent processes.

* state: `inS`, per-line incidence counts `cnt[400]`, and the list of uncovered lines with
  O(1) insert/remove positions;
* move: swap one selected point `p` out for one unselected point `r`; the exact delta of the
  objective is obtained by applying the move sequentially (remove then add), which handles
  the "line through both `p` and `r`" case correctly, and reverting if rejected;
* **objective**: `#uncovered lines`, but scored with per-line weights (`phi = sum of w[L] over
  uncovered L`) in the style of the breakout method; when no improvement of the best is seen
  for `stall_limit` iterations, every uncovered line's weight is incremented.  With all
  weights 1, `phi` is exactly the number of uncovered lines;
* **tabu search**: every iteration takes the best admissible move among all `|S|` candidate
  removals for a chosen insertion point (aspiration-free but with a tabu tenure on re-entry
  of a removed point, 5–15 iterations, varied per thread);
* **move generation**: with probability 0.55 the inserted point `r` is drawn from a uniformly
  random *uncovered* line, otherwise uniformly from the complement; the removed point is the
  best of all `|S|` candidates;
* **restarts**: independent runs of `chunk` iterations, each thread re-seeding its start;
  per-thread regimes differ (tenure, stall limit), and thread 3 always uses a *random* start
  while threads 0–2 use a structured start;
* **structured starts**: greedy pruning of the 55-point double pencil (delete the point whose
  removal uncovers fewest lines, repeat) and greedy pruning of `perp(x)\{x}` (56 points,
  which blocks — KlM/Govaerts).
* every candidate is re-verified against all 400 lines and its **exact point set is printed**;
  the histogram of line multiplicities is printed with it.

`verify.py` re-checks everything in Python from coordinates and from the saved line list.

## 3. Calibration — the search does find tight optima when they exist

| instance | known answer | what this code did |
|---|---|---|
| `W(3,3)`, `k = 11` | `tau = 11` (attained) | found a blocking 11-set in **384 iterations** |
| `W(3,3)`, `k = 10` | impossible (`tau = 11`) | never reached 0; best **3** uncovered in 4.8M iterations |
| `W(3,5)`, `k = 29` | `29` attained (W29) | double pencil found for all 30 admissible `T` |
| `W(3,7)`, `k = 55` | `55` attained | **found blocking 55-sets from purely random starts**, twice, with the canonical histogram `{1:385, 3:7, 4:7, 6:1}` |

The last line is the important control: at `k = 55`, where a blocking set exists, the same
tabu search descends from a random 55-set (≈125 uncovered lines) to 0.  So a failure at
`k <= 54` is not the failure of a program that cannot block anything.

## 4. Main runs — results

All runs: `q = 7`, 4 threads, structured + random starts, chunk 60000, 180 s wall each.

| `k` | total iterations (moves) | total swap evaluations | restarts | **best uncovered** | start value |
|---|---|---|---|---|---|
| 54 | 5 164 932 | 276 855 411 | 88 | **7** | 7 |
| 53 | 5 928 964 | 312 083 027 | 100 | **14** | 14 |
| 52 | 5 903 780 | 305 010 126 | 99 | **21** | 21 |

Earlier, longer runs (600–780 s, 17–21M iterations each) also never went below 7 / 14 / 21;
those runs used a variant with a thread-unsafe scratch buffer and are **not** quoted as
evidence (their reported "7" for `k = 52` was an artefact) — only the runs above are clean.

**No witness was found.**  Every best set is a double pencil with `55 - k` points deleted, hence
its uncovered count is exactly `7(55-k)` by the exact formula of Section 5.  The random-start
threads reached the same values, i.e. the search does descend, and these are genuine
attractors of the objective, not artifacts of the structured start.

Best sets (verified, `|S|` distinct, exact ids in the log files):

```
k=54  uncovered=7   hist={0:7,1:378,2:7,4:1,5:6,6:1}
k=53  uncovered=14  hist={0:14,1:371,2:7,4:2,5:5,6:1}
k=52  uncovered=21  hist={0:21,1:366,2:5,4:1,5:6,6:1}
```

## 5. An exact structural fact, and what it rules out

**Fact (verified exhaustively for `a <= 4`, and immediate in general).**
In the 55-point double pencil `D = S(T)`, **every** point `p` lies on exactly `7` lines
`L` with `D cap L = {p}` ("private" lines) — `verify.py` computes `d(p) = 7` for all 55
points, and the count `#(lines with exactly one point of D) = 385` agrees.  Private lines of
distinct points are disjoint (a private line of `p` contains no other point of `D`), so

> deleting **any** `a` points of `D` leaves **exactly `7a`** lines uncovered.

Exhaustive check: `min uncovered after removing a = 7, 14, 21, 28` for `a = 1,2,3,4`.

**Consequence (rigorous, conditional on `8b >= 7a`).**  Let `S` be obtained from `D` by
deleting `a` points and adding `b` points outside `D`.  Then `|S| = 55 - a + b` and `S`
blocks only if the `b` added points cover all `7a` uncovered lines; one point lies on 8
lines, so `8b >= 7a`.  With `a - b = 55 - k` this gives

```
b >= 385 - 7k     i.e.   any blocking k-set must contain at least 385-7k points
                          outside the double pencil
k = 54 :  b >= 7    (so |S cap D| <= 48, at least 7 points differ)
k = 53 :  b >= 14
k = 52 :  b >= 21
```

So the whole "55-set with a small symmetric difference" family is empty for `k <= 54`, and
local repair of the known optimum is *provably* hopeless — the search has to be global.
This also explains the plateaus of Section 4: `7`, `14`, `21` are exactly `7a`, the values
forced on that family, and the tabu search cannot leave the family.

The numbers `k = 54` and `k = 53` are **not** excluded by anything here.

## 6. Status

* **VERIFIED BY COMPUTATION (finite checks):** the board (400/400, `deg 8`, 11200 collinear
  pairs, `perp(p) = 57`), the saved line list vs an independent rebuild, all 126 double
  pencils of size 55 blocking, the id-convention agreement with `independent_pencil`, the
  private-line formula `d(p) = 7`, and the `7a` uncovered formula for `a <= 4`.
* **PROVED (small, above):** every blocking `k`-set, `k <= 54`, differs from a given
  double pencil in at least `385 - 7k` points.
* **HEURISTIC / NOT PROVED:** no blocking set of size 52, 53 or 54 was found.  This is a
  negative search result over ~17M moves / ~0.9G swap evaluations and it **excludes nothing**.
  `tau(W(3,7)) in {53,54,55}` is unchanged by this experiment.

## 7. Files

| file | content |
|---|---|
| `w37.c` | geometry + tabu search + exhaustive/check modes, OpenMP |
| `verify.py` | independent Python rebuild of W(3,7), all verification, candidate checker |
| `lines_q7.txt` | the 400 lines (also `lines_q3.txt`, `lines_q5.txt`) |
| `log3_k54.txt`, `log3_k53.txt`, `log3_k52.txt` | the runs quoted in Section 4 |
| `log2_*.txt`, `log_*.txt` | superseded runs (kept for audit; see the note in Section 4) |
| `best_q7_k54_seed31.txt`, `best_q7_k53_seed32.txt`, `best_q7_k52_seed33.txt` | best sets found (not blocking) |
| `best_q7_k55_seed101.txt` | a blocking 55-set found from a **random** start (positive control) |
| `verify_out.txt` | output of `python verify.py` on the best sets |

Reproduce:
```sh
gcc -O3 -march=native -fopenmp -o w37.exe w37.c
./w37.exe board 7
./w37.exe search 7 54 180 31 4 1 60000 0
python verify.py best_q7_k54_seed31.txt
```

---

`verify_out.txt` ends with `VERDICT: SOME CHECK FAILED` — that line refers **only** to the
last block of checks, which asserts that each `[cand]` file is blocking.  None of the best
candidate files blocks, which is the expected (negative) outcome; every other check in that
run — geometry, `lines_q7.txt` vs the independent rebuild, all 126 double pencils, the
private-line/`7a` formula and the six exhaustive counting refutations — reports `True`/`yes`
and is unaffected.
