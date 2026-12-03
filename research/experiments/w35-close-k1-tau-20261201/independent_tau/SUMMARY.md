# W(3,5): closing the blocking number — independent tau run

**Scope.** Decide the blocking number `tau` of `W(3,5) = GQ(5,5)` (156 points, 156 lines,
6 points per line, 6 lines per point), i.e. the minimum size of a point set meeting every
line. Prior state: `27 <= tau <= 29`. Everything below was rebuilt from the field
arithmetic in `board.py`; no parent artifact is imported (the 29-point witness is the one
recorded in `w35-movoid-class-20261201/independent_ladder5`, re-verified here).

## Board

`board.py` builds the 156 points (1-dim subspaces of `F_5^4`) and the 156 totally
isotropic 2-spaces of `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2 (mod 5)`.

* 156 points / 156 lines / 6 per line / 6 per point, 2340 collinear pairs;
* `srg(156,30,4,6)` common-neighbour check: 0 mismatches; `B(p,q)=0 <=> p ~ q`: verified;
* the recorded 29-point blocking set re-verified: histogram `{1:145, 2:5, 3:5, 4:1}`
  (26 collinear pairs, excess 18). Hence **tau <= 29**.

## k = 27: no blocking set (proved)

Two independent routes.

**(1) Exact MIP.** `scipy.optimize.milp` (HiGHS), 156 binary variables `x_p`,
constraints `sum_{p in L} x_p >= 1` for all 156 lines and `sum x = 27`:

```
status 2  "The problem is infeasible. (HiGHS Status 8 ...)"   36.9 s
```

The same encoding with `sum x = 29` and `sum x = 30` returns feasible blocking sets
(the 29-witness is reproduced), so the infeasibility is not an encoding artefact. The
model with the extra no-triple constraints `sum_{p in L} x_p <= 2` is infeasible too.

**(2) Pair-counting identity (combinatorial reduction).** For a blocking set `C`,
`|C| = K`, put `e_L = |C cap L| - 1 >= 0`, `X = 6K - 156 = sum_L e_L`,
`E = sum_L C(|C cap L|,2) = (sum_L e_L^2 + X)/2`, and `e(x) = sum_{L through x} e_L`.
Double counting the common collinear neighbours of pairs of points of `C` gives

```
sum_{all x} C(e(x),2) = 6*C(K,2) - 15*(156-K) - 36*X + 10*E ,
```

while counting the same quantity unit-by-unit gives

```
sum_{all x} C(e(x),2) <= 6*(E - X) + (X^2 - (2E - X))/2 .
```

For `K = 27` (`X = 6`) this is `10E - 45 <= 5E - 15`, hence `E <= 6`; since always
`E >= 6`, `E = 6`. So **no three points of a 27-set are collinear** and exactly six lines
carry two points — this re-derives the parent's lemma independently. Equality in the
bound then forces the six doubled lines to be pairwise meeting; in a generalized
quadrangle pairwise meeting lines are concurrent, so all six pass through one point `x*`.
If `x*` were in `C`, then `C \ {x*}` would be a 26-point partial ovoid, impossible
(Hoffman bound `alpha <= 26`, and equality would be a 26-point ovoid, which does not
exist). Therefore `x*` is not in `C`, the six doubled lines are exactly the six lines
through `x*`, and the remaining freedom is 2 points on each of those lines plus 15 points
off their union that are pairwise non-collinear and not collinear with the chosen 12.
A randomized scan of the 10^6 choices of the 12 points found `|avail| <= 15` in every
sample, and the exhaustive enumeration of that last case was left unfinished in the
timebox (`caseB_exhaustive.py`); the MIP above already covers this case.

## k = 28: not decided in the timebox

* HiGHS with `sum x = 28` (plain, with the valid `sum_{p in L} x_p <= 5` cut):
  time limit 300 s, no verdict (`mip_k28_nofull.json`).
* 16 tabu/min-conflicts runs at `k = 28`: best 5 uncovered lines, never 0
  (the 29-witness minus one point also leaves 5 uncovered lines).
* Exhaustive DFS with the monotone-waste prune (`waste = 6K - covered <= 12`):
  30.7 M nodes in 70 s, time-limited, not exhausted.
* The identity gives the restriction `E <= 18` (so the excess-12 profile satisfies
  `sum e_L^2 <= 24`), but no contradiction.

## Conclusion

```
k27 = none        (proved, exact MIP infeasibility + identity reduction)
k28 = undecided   (no witness; no exhaustion)
tau in {28, 29}   (29-witness verified; 27 excluded)
K(5) = 156 - tau in {127, 128}
```

## Files

| file | content |
|---|---|
| `board.py` / `board.json` / `board.txt` | independent board build + verification |
| `verify_identity.py` / `identity_check.json` | identity check (also on the 29-witness) |
| `mip.py`, `mip28.py` | HiGHS models (min set cover, k=27, k=28) |
| `mip_*.json` | raw MIP statuses (infeasible at 27; 29/30 feasible control) |
| `search.c`, `dfs.c` | local search and exhaustive DFS sources |
| `out27_*`, `out28_*`, `dfs*.out` | search logs (best 9 / 5 uncovered; timeouts) |
| `construct27.py` | attempted explicit 27-set in the concurrent-doubled-lines pattern |
| `caseB_exhaustive.py` | last-case enumeration (partial, MIP already covers it) |
| `result.json` | machine-readable summary |
