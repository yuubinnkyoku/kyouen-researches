# W(3,9): larger structured regions + line-free local search

Experiment: `research/experiments/w37-k53-20261202/independent_w39_regions/`
Date: 2026-12-02. Independent rebuild of W(3,9) (does not reuse the sibling's `w39.npz`).
Target: does **any** structured region of W(3,9) contain a blocking set of size 86, 87 or 88?

Known: `86 <= tau(W(3,9)) <= 89` (Klein–Metsch 2005 Thm 1.3; double-pencil construction).
Sibling experiment (`../independent_w39/report.md`): every pencil-union region up to 415
points has exact optimum 89 (or 90), never below.

## 1. Model — rebuilt and verified

`w39lib.py`: `F_9 = F_3[t]/(t^2+1)` (encoded `e = a0 + 3*a1`), `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`,
points = 1-dim subspaces, lines = totally isotropic 2-spaces.  All checks pass
(`build_checks.json`):

| check | result |
|---|---|
| points / lines | 820 / 820 |
| points per line | {10} |
| lines per point | {10} |
| degree of collinearity graph | {90} |
| `lam` / `mu` (common neighbours) | {8} / {10} → srg(820,90,8,10) |
| `B(x,x)` for all 820 points | 0 (alternating) |
| `|perp(x)|` | {91} for all x |

Runtime 5.8 s.  `w39.npz` (13 KB) stores points and lines.

## 2. Region geometry — the pencil-union family saturates at 739 points

For `x_1..x_m` on a line `l` (`l` has 10 points), `R_m = perp(x_1) u ... u perp(x_m)`:

| m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| `|R_m|` | 91 | 172 | 253 | 334 | 415 | 496 | 577 | 658 | **739** | **820 = V** |

So `|R_m| = 91 + 81(m-1)`, and the family does **not** give arbitrarily large proper regions:
`m = 9` is the largest proper one (739 = 90.1 % of the space), and `m = 10` is the whole space.
Structurally (verified numerically):

* `V \ R_9 = perp(x_10) \ l`, exactly 81 points;
* `V \ R_8 = (perp(x_9) u perp(x_10)) \ l`, exactly 162 points.

Both complements are **line-free**, so `R_9` and `R_8` do meet every line — they are not
infeasible for trivial reasons.  (An earlier run of the same script reported "infeasible" for
`R_9`; that was a bug in my forcing loop — a line whose points in `R` are *all forced* is
covered, not infeasible.  Fixed in `ilpreg.py`; the corrected run is the one reported below.)

## 3. Two formulations; the packing (line-free) LP is much stronger

`cover`: min `|S|`, `S ⊆ R`, `S` meets all 820 lines.
`pack`: max `|C|`, `C ⊇ V\R`, `C` line-free (i.e. for each line, not all of `L ∩ R` in `C`).
Both have the same integer optimum (`|S| = |R| - |C ∩ R|`), but **different LP relaxations**.

Measured LP relaxations (`solve_pack(..., lp_only)`), reported as the implied bound on `|S|`:

| region | `|R|` | pack LP: max `|C|` | implied `|S| >=` |
|---|---|---|---|
| double plane (m=2) | 172 | **731** | **89** |
| 5 collinear pencils | 415 | 734 | 86 |
| 9 collinear pencils | 739 | 738 | 82 |
| whole space | 820 | 738 | 82 |

Two consequences:

1. For the double plane the packing LP is **tight**: LP bound 731 = integer optimum, so
   `min = 89` in that region is proved by the LP alone (no branching). This corroborates the
   sibling's exact 89 from a different formulation.
2. `|C| <= 738` everywhere is just the counting bound (`q^2+1 = 82`), so no LP here can
   exclude 86/87/88 — the gap has to be closed by the integer programme.

Independent reproduction of a sibling datum: a **non-collinear** double plane `perp(x) u perp(y)`
(`B(x,y) != 0`) has exact minimum **90**, not 89 — observed here while seeding (random pairs
`x,y` gave 90; only collinear pairs gave 89).

## 4. Line-free local search (the "complement" formulation)

`lns_lf.py`: `|C|` fixed; objective = number of lines fully inside `C`; moves are swaps
`p out, q in` with an exact O(1) delta (`-loss(p) + gain(q) + [cnt(line(p,q)) = 10]`), tabu
tenure, periodic kicks.  Seed: the exact 89-point double-plane optimum from a fresh ILP, so
`C` = its 731-point complement, plus extra points to reach the target size.
`|C| = 732` ⇔ `|S| = 88`; `|C| = 733` ⇔ `|S| = 87`.

| k = `|C|` | seed | iterations | best #violated lines | result |
|---|---|---|---|---|
| 732 | 21 | 73 198 | **9** | no line-free set of size 732 found |
| 732 | 23 | 73 418 | **9** | same |
| 733 | 22 | 60 832 | **18** | no line-free set of size 733 found |

* 207 448 scored swaps in 1200 s; every configuration is scored exactly against all 820 lines.
* The deficit is exactly `9j` for `j = 1,2` extra points, i.e. every point just added to the
  731-set completes exactly 9 lines. That matches the sibling's symmetric observation
  (deleting `j` points from the 89-set uncovers `9j` lines) and is consistent with each point of
  the double-pencil optimum owning 9 private lines.
* **No blocking set of size 86, 87 or 88 was found.** As the sibling showed, this search is not
  strong enough for its failure to count as evidence; the run size here is ~3.5× theirs at the
  decisive `k = 732`, still with best 9.

## 5. Exact regional ILP on the 739-point region (time-limited)

`R_9` (739 points, the largest proper pencil-union region) in the **covering** formulation:
only 1 point is forced, 738 free variables, 810 lines left after forcing.
HiGHS, 600 s, `mip_gap = 0` requested, dual bound 82:

| region | `|R|` | forced | integer feasible | verified blocking? | dual bound | gap | status |
|---|---|---|---|---|---|---|---|---|
| `R_9` = 9 collinear pencils | 739 | 1 | **95** | yes (all 820 lines) | 82 | 13.8 % | time limit |

So the region *is* feasible (a blocking set exists inside it, found at size 95), but 600 s of
HiGHS is nowhere near 89 here: the dual bound is only the counting bound 82 and its own
heuristic solution (95) is worse than the known 89. No sign of 86–88.

Two further exact runs (packing formulation on `R_9`, packing on the whole space, 900 s limits)
were **still inside HiGHS after 22 minutes, i.e. `scipy.optimize.milp` did not honour
`time_limit=900`**. That is a concrete operational finding: do not rely on `time_limit` for
wall-clock budgeting with this solver/version — run the solve in a subprocess and kill it.
Those two runs produced no output file and **are inconclusive**; they neither confirm nor
exclude anything. Logs: `log_pack_global.txt`, `log_pack_lp9.txt` (header line only).

What *is* established exactly in this experiment: the model, the region sizes, the LP bounds,
the tightness of the packing LP at the double plane, and the 739-point region's feasibility.

## 6. Honest bottom line

* No blocking set of size 86–88 was found anywhere, and no region is decided at ≤ 88.
* The pencil-union family **cannot** be enlarged past 739 points without becoming the whole
  space, so "enlarge the region further" stops being a structured idea at 739 points / 90 % of
  the space. The interesting remaining exact target is that one region (`R_9`) and the whole
  space, both of which outran this time budget.
* The new positive fact: the **packing / line-free formulation has a much better LP** than the
  covering one in structured regions (tight at 731 for the double plane; 86 and 82 bounds at
  415 / 739 points). It is the right formulation for anyone continuing this line.
* `tau(W(3,9)) in [86, 89]` is unchanged. Nothing here breaks the `q^2+q-1` pattern at q = 9.

## Files

| file | content |
|---|---|
| `w39lib.py`, `w39.npz`, `build_checks.json` | independent model build + all structural checks |
| `ilpreg.py` | region builder + covering/packing ILP (forcing, LP mode) |
| `lns_lf.py` | line-free local search with exact incremental scoring |
| `out_lf*.json`, `log_lf*.txt` | the three line-free runs |
| `out_cover_lp9.json` (stale, from the buggy run) | superseded — see §2 note |
| `log_pack_global.txt`, `log_pack_lp9.txt`, `log_cover_lp9.txt` | time-limited ILP logs |
| `make_summary.py`, `summary.json` | machine-readable roll-up |
