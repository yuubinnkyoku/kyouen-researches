# W(3,7): blocking sets of size 52–55 — is q²+q−1 = 55 optimal?

Experiment date 2026-12-02. Directory `research/experiments/w37-small-blocking-20261202/`.
Question: for the symplectic quadrangle W(3,7) (400 points, 400 lines, 8 points/line) is
τ(W(3,7)) = q²+q−1 = 55, or can a blocking set of size 53 or 54 exist?
Klein–Metsch 2005 (Thm 1.3, q odd) gives |B| ≥ 52.35, i.e. τ ≥ 53, so τ ∈ {53, 54, 55}.

## 1. The geometry (verified)

`build_w37.py` builds W(3,7) from the coordinates: points = 1-dim subspaces of F₇⁴,
B(x,y) = x₀y₁−x₁y₀+x₂y₃−x₃y₂, lines = totally isotropic 2-spaces. Verified numerically
(`verify_w37.json`):

| invariant | value |
|---|---|
| points / lines | 400 / 400 |
| points per line, lines per point | 8, 8 |
| collinear pairs, each on exactly 1 line | 11200 = C(400,2)·56/… = 400·56/2 |
| common neighbours of adjacent pairs (λ) | **6** (all 11200 pairs) |
| common neighbours of non-adjacent pairs (μ) | 8 (all 68600 pairs) |

So the collinearity graph is **srg(400, 56, 6, 8)**. Note: the task statement said
srg(400,56,8,8); the correct W(3,q) parameters are srg(v, q(q+1), q−1, q+1), i.e. λ = q−1 = 6
(two collinear points share exactly the other 6 points of the unique line through them),
μ = q+1 = 8. The computer verification agrees with λ = 6, μ = 8.

## 2. Local search for sizes 52, 53, 54 (and 55)

`ls_blocking.c` (C, OpenMP, 16 threads, one process): 1-swap tabu search on the number of
uncovered lines, greedy moves toward maximal gain, targeted moves on random uncovered lines,
tabu tenure 10–34, restarts with kick, sound symmetry break (point 0 forced into the set —
PGSp(4,7) is transitive on points). ≈3–5 M iterations per thread per budget.

**Sanity check of the search** (it must reproduce known values): for W(3,3) it finds a
verified 11-point blocking set at k=11 and none at k=10 (τ = 11); for W(3,5) a verified
29-point set at k=29 and none at k=28 (τ = 29). Both were independently re-verified.

| k | best #uncovered lines, run A (300 s, weak params) | best #uncovered lines, run B (240 s, improved) | witness |
|---|---|---|---|
| 52 | 21 | – | none |
| 53 | 14 | 14 | none |
| 54 | 7 | 7 | none |
| 55 | 0 | 0 | **yes, verified** (55 points) |

Run A found 55-point blocking sets as well (`res_w37_k55.txt`, rows with 0 uncovered).
**No blocking set of size 52, 53 or 54 was found in ≈10⁸ single-swap steps per budget.**
This is *heuristic evidence only* — a failed search proves nothing.

## 3. ILP checks (scipy.optimize.milp / HiGHS, exact B&B, MIP gap 0)

| restricted problem | candidates | optimum | k−1 | verdict |
|---|---|---|---|---|
| two-pencil `perp(x) ∪ perp(y)`, **collinear** pair x,y | 106 | **55** | k ≤ 54 **INFEASIBLE**, k ≤ 55 feasible | matching argument confirmed exactly |
| two-pencil `perp(x) ∪ perp(y)`, **non-collinear** pair | 106 | **56** | k ≤ 55 **INFEASIBLE**, k ≤ 56 feasible | as predicted |
| single pencil `perp(x)` | 57 | 56 | – | see remark |

The two-pencil restriction is well posed: every line of W(3,7) meets `perp(x)` (for a line L
with x ∉ L the functional B(x,·)|_L is a nonzero linear functional on a 2-space, so its
kernel is a point of L ∩ perp(x)), hence every line meets `perp(x) ∪ perp(y)`. All ILP answers
above are exact (no time limit was hit). `k ≤ 54` **infeasible for the collinear two-pencil**
is the exact statement "no 54-set contained in perp(x) ∪ perp(y) blocks W(3,7)".

Remark on the single pencil: `perp(x) \ {x}` (56 points) is itself a blocking set — every line
through x is contained in perp(x), and every line not through x meets perp(x) in exactly one
point — and the ILP shows 56 is optimal there. This is why the plain pencil gives 56, while
the *union of two* pencils (collinear) drops to q²+q−1 = 55.

**Global ILP** (400 binary variables, 400 covering constraints, point 0 forced): HiGHS did not
close it — after 60 s: best integer solution 57, LP/dual bound 50, gap 12.3 % (`status 1`,
time limit). So the exact global optimum was **not** established by ILP in the available time;
the LP relaxation value is only 50 (= 400/8), which is what makes the B&B expensive.

## 4. The double-pencil construction — a reconstruction attempt that failed

I tried to rebuild the quoted construction literally ("q−1 points of xy\{x,y}, then for each of
the q other lines through x take a whole side") as
`(xy \ {x,y}) ∪ ⋃_{r ∋ x, r ≠ xy} (r \ {x})`, size 6 + 7·7 = 55.
**This set does not block**: exactly the 7 lines through y other than xy are missed
(`dbg.py`-style check, recorded in `verify_w37.json`'s companion run). The reason is a
GQ-vs-plane confusion: a line L ∌ x meets a pencil in exactly **one** point (not one point on
each of the q+1 lines through x), so lines through y are disjoint from all lines through x
except xy. I did **not** recover the precise published double-pencil description; instead the
55-point sets reported below were obtained by ILP localisation and by local search, and
verified directly. The upper bound τ ≤ 55 is therefore established by explicit witnesses, not
by reproducing the published construction.

## 5. Verified witnesses (independent verifier)

`verify_witness.py` rebuilds the geometry from the point *coordinates* only (lines regenerated
as spans of orthogonal pairs, no reuse of `build_w37.py`'s line list) and checks every line.

| file | q | size | result |
|---|---|---|---|
| `witness_k55_ilp_twopencil.json` | 7 | 55 | **VERIFIED BLOCKING SET** (ILP optimum of the collinear two-pencil) |
| `witness_k55_localsearch.json` | 7 | 55 | **VERIFIED BLOCKING SET** (local search, k=55) |
| `witness_q5_k29_localsearch.json` | 5 | 29 | **VERIFIED BLOCKING SET** (τ(W(3,5)) = 29, validates the pipeline) |
| `witness_q3_k11_localsearch.json` | 3 | 11 | **VERIFIED BLOCKING SET** (τ(W(3,3)) = 11, validates the pipeline) |

## 6. Verdict — what is proved and what is not

* **Proved (explicit witnesses, exhaustive line check):** τ(W(3,7)) ≤ 55. Also, no blocking set
  of size ≤ 54 lies inside `perp(x) ∪ perp(y)` for a collinear pair (exact ILP); the analogous
  bound for a non-collinear pair is 56.
* **Proved (literature, Klein–Metsch 2005):** τ(W(3,7)) ≥ 53.
* **Heuristic only:** that sizes 53 and 54 do not exist. The local search (≈10⁸ swap steps per
  budget, many restarts, several independent parameter sets) never got below 7 uncovered lines
  at k = 54 and never below 14 at k = 53, while it finds k = 55 witnesses repeatedly and
  quickly. The global ILP did not close (dual bound 50 only). **So this experiment does not
  settle whether τ(W(3,7)) is 53, 54 or 55; it gives strong heuristic support for 55 and a
  verified upper bound of 55.**

Conclusion: 53 ≤ τ(W(3,7)) ≤ 55, with the q²+q−1 pattern confirmed *attained* at q = 7 and
*not refuted* (no 54-set found), but not proved optimal.

## 7. Files

| file | role |
|---|---|
| `build_w37.py` | builds W(3,7), writes `w37.json`, `w37_lines.txt` |
| `build_wq.py` | same for q = 3, 5 (sanity targets) |
| `verify_w37.json` | all geometric invariants (srg parameters, pair counts) |
| `ls_blocking.c` | tabu local search (C + OpenMP) |
| `ls_w37.log`, `ls_w37b.log` | iteration/restart counts of the two runs |
| `res_w37_k*.txt`, `res2_w37_k*.txt` | every improving state: `uncovered iter points…` |
| `milp_blocking.py`, `milp_results_two.json`, `milp_results_pencil.json`, `milp_results_global.json` | ILP runs |
| `verify_witness.py`, `witness_*.json`, `verify_witness_*.json` | independent verification |
| `results.json` | machine-readable summary |
| `res_q3_*`, `res_q5_*`, `val_q5_*`, `w3_lines.txt`, `w5_lines.txt` | sanity runs for q = 3, 5 |

Reproduce: `python build_w37.py` → `gcc -O3 -march=native -fopenmp -o ls ls_blocking.c -lm`
→ `./ls w37_lines.txt res 300 52 53 54 55` → `python milp_blocking.py two` →
`python verify_witness.py`. (The compiled binary and `__pycache__` are removed before hand-off.)
