# Independent search for a 3-ovoid of W(3,7) = GQ(7,7)

**Result: NO 3-ovoid found. All 272 distinct m=3 seeds end at exactly the same
nonzero penalty F = 32, and every one of the 282 saved best configurations
(272 seeds plus 10 early probe reruns) is a "star defect": all 400 lines have
exactly 3 points except the 8 lines through one single point. No seed ever
reached F = 24, 16, 8 or 0.**

This is a clean computational failure. It is consistent with (and supports)
the Bamberg–Law–Penttila conjecture that 3-ovoids of W(3,q) do not exist in
larger characteristic; it is **not** a proof.

| item | value |
|---|---|
| points | 400 |
| lines | 400 |
| points per line / lines per point | 8 / 8 |
| collinear pairs | 11200 |
| target m | 3 (size 150) |
| found | no |
| best penalty | **32** |
| distinct seeds tried (m=3) | 272 |
| distinct seeds tried (m=5) | 64 |
| seeds solved | 0 |
| total tabu steps | 985,125,312 |
| CPU time | 1991.7 s |
| wall clock (16 cores) | ≈ 150 s |
| best-penalty distribution (m=3) | min = median = max = 32 |
| best-penalty distribution (m=5) | min = median = max = 32 |

## Board (independently rebuilt)

`board.py` builds W(3,7) from scratch: points are the 400 one-dimensional
subspaces of F_7^4 (normalised, first nonzero coordinate = 1, sorted
lexicographically); lines are the 400 totally isotropic 2-spaces for
`B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 7)`. It verifies

- 400 points, 400 lines, every line 8 points, every point 8 lines;
- 11200 collinear pairs = 400·56/2 (SRG(400,56,6,8));
- distinct lines, and every pair of distinct lines meets in at most one point.

`board.json` and `board_data_m3.h` are produced by this script.

## Method

With `x in {0,1}^400` the indicator of the candidate set and
`z = 2x - 1 in {+1,-1}^400`, a line has `c_L` points of the set iff
`sum_{p in L} z_p = 2 c_L - 8`. For target `m` put `tau = 2m - 8` and

```
F(z) = sum_L (sum_{p in L} z_p - tau)^2 = 4 * sum_L (c_L - m)^2 >= 0.
```

`F = 0` iff every line has exactly `m` points. Unit flips of `z` change each
incident line sum by `-2 z_p`, giving move gain
`d[p] = 4 (8 - z_p u[p])` with `u[p] = sum_{L in PL[p]} (s_L - tau)`;
flipping `p` touches only the 64 points on the 8 lines through `p`, so a step
is O(64 + 400) in C. The search (`search.c`, gcc -O2) uses steepest
non-tabu descent with random tie-breaking, tabu tenure 8–24, aspiration
(a tabu move is allowed if it would beat the global best), and a random
4–16-point kick after 30 000 stagnant steps. A second campaign used
tenure/kick parameters (stag 5 000, kicks 10–50).

The penalty is always a multiple of 8 (each `s_L + 2` is even and the sum of
the 400 line sums is `8 sum z`). The possible values below 32 are therefore
0, 8, 16, 24 — none was ever seen.

### Exact spectral identity (used for interpretation)

Let `A` be the collinearity graph (SRG(400,56,6,8), spectrum 56¹ 6²²⁴ (−8)¹⁷⁵)
and `w_6` the projection of the indicator `x` onto the 6-eigenspace. Then
exactly

```
F = (16/25) * (|S| - 150)^2 + 56 * ||w_6||^2 .
```

So `F = 0` forces `|S| = 150` **and** `w_6 = 0`. Numerically verified on the
saved configurations (e.g. `|S| = 149`: `||w_6||^2 = 0.56`, `F = 32.0`).
For a hypothetical 3-ovoid this also forces the two-intersection property
with respect to the 400 perp-planes: `|S ∩ p^⊥| = 17` for the 150 points
`p ∈ S` and `24` for the 250 points `p ∉ S` (sum 150·17 + 250·24 = 8550 =
150·57).

## Search campaigns

All runs used 16 parallel processes on 16 cores; each seed is an independent
random initial `z`. Every returned configuration was recomputed from scratch
by `analyze.py`/`finalize.py` with an independent Python incidence rebuild.

| campaign | m | seeds | step cap / seed | total steps | CPU s | outcome |
|---|---|---|---|---|---|---|
| phase 1 | 3 | 208 (seeds 0–207) | 3 000 000 (5 s cap) | 506,991,808 | 1036.5 | all F = 32 |
| phase 2 | 3 | 64 (seeds 2000–2063) | 8 000 000 (10 s cap), kicks 10–50 | 344,012,800 | 640.3 | all F = 32 |
| m=5 check | 5 | 64 (seeds 3000–3063) | 3 000 000 (5 s cap) | 134,120,704 | 314.8 | all F = 32 |

Every seed found its final best within the first ~9 000 tabu steps and never
improved over the remaining millions of steps. Best-penalty distribution for
both targets: **32 / 32 / 32** (min/median/max); seeds solved: **0**.

The m=5 run is the complementary target (`tau = +2`): the complement of a
5-ovoid is a 3-ovoid, and `F_5(z) = F_3(-z)`, so it is a robustness check
rather than independent evidence. All 64 m=5 results have F = 32, and their
complements are exactly the m=3 near-misses (checked 64/64).

## Structure of the near-misses

All 282 saved m=3 best configurations have F = 32 and one of exactly two
shapes. In both, **all 400 lines contain 3 points except 8 lines through one
single point `p`** — the failure is perfectly localised, never spread out.

| type | count | size | bad lines | star point | line histogram | perp-plane histogram |
|---|---|---|---|---|---|---|
| A | 256 | 151 | 8 lines with 4 | `p ∉ S`, `|S ∩ p^⊥| = 32` | {3: 392, 4: 8} | {17: 119, 18: 32, 24: 224, 25: 24, 32: 1} |
| B | 26 | 149 | 8 lines with 2 | `p ∈ S`, `|S ∩ p^⊥| = 9` | {2: 8, 3: 392} | {9: 1, 16: 8, 17: 140, 23: 48, 24: 203} |

Type A is 151 points with the 8 lines through an **external** point all
overfull by one; type B is 149 points with the 8 lines through an **internal**
point all underfull by one. In both cases the 8 bad lines are concurrent at
that point (verified for every saved configuration: 282/282).

Local minimality (checked on representatives):

- every one of the 400 single flips strictly increases F (minimum increase 24);
- every one of the 79 800 two-point flips strictly increases F (minimum increase 52).

So these are strong local minima, and no single- or two-flip escape exists.

## Secondary strategy: exact DFS with propagation

`dfs.c` implements an exact DFS on the 0/1 incidence system (propagation:
`ones[L] == m` forces the rest of `L` to 0, `zeros[L] == 8−m` forces the rest
to 1; branching on the line with fewest completions), with point 0 fixed in
`S` by point-transitivity of Sp(4,7). Run for m=3 with a 60 s / 20 M-node cap:
7,471,104 nodes, maximum depth 40, **aborted by the cap**, no solution and no
refutation. This is honestly inconclusive.

Important process note: an earlier version of this DFS "refuted" m=3 in 260
nodes. That was a bug — on a conflicting assignment it returned before
incrementing all eight line counters, so `restore()` over-decremented them.
The bug was exposed by an m=4 sanity test (the same code wrongly refuted
m=4, where solutions are known); it was fixed, after which the DFS follows a
known 4-ovoid hint to completion in 34 nodes. The reported DFS run is the
corrected one. The buggy 260-node "refutation" is discarded and must not be
cited.

## Verification and sanity checks

- The board itself is rebuilt and verified independently in `board.py`.
- Every near-miss penalty/histogram/size is recomputed by `analyze.py` from
  `board.json`; nothing is read back from the search program's internal state.
- The same tabu search finds 4-ovoids of this board: `sol_m4_chk_0.txt` is
  200 points meeting every line in exactly 4 (verified from scratch).
- The corrected DFS, given a known 4-ovoid containing point 0 as a hint,
  reproduces it (result 1, size 200), validating propagation.

## Interpretation and caveats

- **This is evidence, not proof.** Randomised local search cannot prove
  nonexistence; a tiny basin of attraction for a solution cannot be excluded.
  What is established empirically is strong: 272 independent random starts,
  ~851 million tabu steps, and 282 recomputed best configurations, all at
  exactly F = 32, all of the same two localised star-defect types, with no
  state below 32 ever reached (not even F = 24).
- The two near-miss types are precisely one point away from the "size
  bookkeeping" of a solution: type A has 151 points (8 overfull lines),
  type B has 149 points (8 underfull lines); both would need |S| = 150 and
  `w_6 = 0`. The search landscape appears to have a gap: the smallest
  nonzero penalty found is 32, i.e. `||w_6||^2 = 14/25` and line sums
  `{2,4}` on exactly 8 concurrent lines.
- The m=5 target is exactly equivalent to m=3 by complementation, so its
  failure adds no independent statistical weight; it confirms the symmetry.
- If a 3-ovoid did exist, the exact checks a candidate would have to pass are:
  150 points, all 400 lines exactly 3, plane histogram {17: 150, 24: 250},
  and `w_6 = 0`.

## Files

| file | content |
|---|---|
| `board.py` | independent W(3,7) construction + verification, writes `board.json`, `board_data_m3.h` |
| `search.c` | tabu search (`search.exe m seed0 seed1 maxsteps secs tag [stag] [kmin] [kmax]`) |
| `dfs.c` | exact DFS with propagation (`dfs.exe maxnodes secs [solfile] [m] [hintfile]`) |
| `analyze.py` | recomputes penalty/histograms from `board.json` + saved `bestz_*.bin` |
| `structural_check.py` | star-point concurrency and 1-/2-flip local minimality |
| `finalize.py` | aggregation, complement check, writes `result.json` |
| `result.json` | machine-readable result |
| `phase1_seeds.txt`, `phase2_seeds.txt`, `m5_seeds.txt` | one line per seed (penalty, best step, steps, seconds, size) |
| `bestz_m*.bin` | saved best `z` per seed (seed, F, step, size, 400 bits) |
| `sol_m4_chk_0.txt` | 4-ovoid sanity solution |

Reproduce with

```
python board.py
gcc -O2 -march=native -o search.exe search.c
.\search.exe 3 0 208 3000000 5 p1 30000 4 16
gcc -O2 -march=native -o dfs.exe dfs.c
python finalize.py
```

## Honest bottom line

No 3-ovoid of W(3,7) was found. The best penalty is 32, reached by every one
of 272 independent seeds (and 64 m=5 seeds), always as a single-point
8-line star defect, and these are strict 1- and 2-flip local minima. This
supports the Bamberg–Law–Penttila conjecture for q = 7 but does not prove it.
