# W(3,7): K(1) via maximum-clique branch and bound on the point stabiliser

**Status: NOT closed by this method.** Certified bounds are unchanged:

```
33 <= K(1)(W(3,7)) <= 43          (alpha(H) in [32, 42])
```

* lower bound 33: explicit 33-point partial ovoid, verified two independent ways
  (below) and re-found by every search here — alpha(H) >= 32;
* upper bound 43: Tallini (literature), unchanged.  The branch and bound did
  **not** complete on any formulation: 1.06e9 nodes on the 343-vertex form and
  8.3e8 nodes on the reduced 252-vertex form, no certificate.

What *is* new and reusable here:

1. a fast, validated maximum-clique solver (`mcq.c`, ~350 lines, bitsets +
   colouring) that reproduces `K(1) = 5, 7, 18` for q = 2,3,5 exactly;
2. a **second symmetry reduction** `alpha(H) = max(6, 2 + alpha(H''))` with
   `H''` on **252** vertices (from 343), verified computationally for q = 5 and
   q = 7 and validated on q = 5 (it reproduces 17 exactly, 62x cheaper than the
   direct search);
3. a measured diagnosis of why the instance resists: clique-cover/colouring
   bounds are 49-56 at the root (and the LP is 49) against a true value of 32,
   i.e. the integrality gap is ~1.5x, and the reduced form still has a root
   colour bound of 47 against 30.

Directory: `research/experiments/w37-k53-20261202/independent_k1_clique/`.
No git commit/push. Everything is reproducible from the files here.

## 0. Reduction, re-verified from scratch

`build.py` (written for this experiment, independent of `independent_k1/`)
rebuilds W(3,7) from coordinates: points = the 400 one-dimensional subspaces of
`F_7^4`; two points are collinear iff `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2 = 0`
(every point of PG(3,7) is isotropic for a symplectic form, so all 400 1-spaces
are points of W(3,7) = (q+1)(q^2+1), q = 7).

| check | value |
|---|---|
| points / lines | 400 / 400 |
| points per line / lines per point | 8 / 8 |
| collinear pairs | 11200 = 400*56/2 |
| collinearity graph | 56-regular `srg(400,56,6,8)` |
| board file `tau-q7-and-w35-census-20261202/w37_board.txt` | **identical line list and identical point indices** (line by line) |
| `Sp(4,7)` transitivity | orbit of point 0 under the 400 transvections `x -> x + B(x,v)v` is **400/400** in 3 BFS passes; every transvection matrix satisfies `M^T J M = J` |

Hence `K(1) = 1 + alpha(H)`, `H` = induced graph on the `400 - 57 = 343` points
not collinear with `p0 = (0,0,0,1)` = board point 0 (`perp(p0)` = 57 points
including `p0`). `H` is **48-regular with 8232 edges** (all 343 vertices checked).

### 0b. Structure of H (re-derived independently; used for checks and symmetry)

`H` is the chart `x2 != 0`; write a point as `(t,u) = (x3/x2, (x0/x2, x1/x2))`.
Then

```
(t,u) ~ (s,v)  <=>  t - s + w(u,v) = 0,     w(u,v) = u1 v2 - u2 v1 .
```

`build.py` checks this formula reproduces the H-adjacency at every one of the 343
vertices (0 mismatches) and that

* the 49 **fibres** `{u} x F_7` are independent 7-sets;
* every pair of fibres is joined by a **perfect matching** `t -> t + w(u,v)`
  (all 1176 fibre pairs checked);
* `H = Cay(H_3(F_7), S)` with `S = {(0,w) : w != 0}`; left translations are
  automorphisms, so `H` is **vertex-transitive**.

Vertex-transitivity gives, for *every* vertex `v` of `H`,

```
alpha(H) = 1 + alpha(H - N_H[v]) = 1 + omega(G[N_G(v)]),     G = complement(H),
```

because some maximum independent set contains `v`. Implemented as `--fix v`
(force `v` into the clique); it cost 8.4x fewer nodes on the q = 5 control.

### 0c. Second-level reduction (new)

`H' := H - N_H[v0] = {t != 0}` has `q^2(q-1) = 294` points. `Aut(H)` contains
`(t,u) -> (det(A) t, A u)` for every `A` in `GL(2,q)` (since
`w(Au,Av) = det(A) w(u,v)`); this group fixes `v0` and is transitive on
`{t != 0, u != 0}` (orbit of `v1 = (1,e1)` = 288 points). Hence for an
independent set `I` of `H'`:

* either `I` lies in `{u = 0}`, which is `q-1 = 6` pairwise non-adjacent points,
* or `I` contains a point with `u != 0`, which an automorphism moves to `v1`,
  so `|I| <= 1 + alpha(H'')` where `H'' = H' - N_{H'}[v1]` (**252** points).

```
alpha(H) = max(q-1, 2 + alpha(H'')) = max(6, 2 + alpha(H'')).
```

`check_reduction.py` verifies this for q = 5 and q = 7: 480 / 2016 matrices `A`,
0 permutation failures, 0 adjacency failures (144000 / 604800 pair checks, plus
the basis identity `w(Ae1,Ae2) = det(A)` for every `A`), and the orbit of `v1`
is exactly `{t!=0, u!=0}` (96 and 288 points). `gen_sub.py` writes `H''`.

**Validation on q = 5**: direct B&B gives `alpha(H_5) = 17` (3.08M nodes);
`alpha(H''_5) = 15` (49,538 nodes, 0.23 s) and `max(4, 2+15) = 17` — the chain
reproduces the known `K(1) = 18` and is 62x cheaper than the direct run.

## 1. Solver

`mcq.c`: Tomita-style maximum-clique branch and bound on `G = complement(H)`,
64-bit bitset adjacency (6 words at n = 343), greedy sequential colouring as the
upper bound (MCQ colour-numbering order), decision mode (`--k K`: prove
`omega < K`, incumbent seeded with `K-1`), exact mode (`--maxclique`),
`--fix v`, `--perm`, node counter, CPU-time limit. Single-process throughput
~250k-350k nodes/s at n = 343 (six processes on a shared 16-core host).

Controls, one process each, complete (`completed: true`):

| q | H | root colour bound | alpha(H) | K(1) | nodes | time | expected |
|---|---|---|---|---|---|---|---|
| 2 | 8 v, 3-regular | 4 | **4** | **5** | 1 | 0.00 s | 5 |
| 3 | 27 v, 8-regular | 12 | **6** | **7** | 124 | 0.00 s | 7 |
| 5 | 125 v, 24-regular | 30 | **17** | **18** | 3,076,196 | 11.7 s | 18 (K1477) |
| 5, `--fix` | 125 v | - | 17 | 18 | 364,644 | 1.5 s | 18 |
| 5, `H''` (80 v) | - | 23 | **15** | (4 -> 17) | 49,538 | 0.23 s | 15 |

So the whole pipeline (board -> H -> G -> B&B -> certificate) is validated
against the three known values and against the reduction chain on q = 5.

## 2. Direct attack on q = 7 (343 vertices): does not close

Root colour bound on `G`: **56** with the natural labelling, **49** with a
fibre-grouped labelling (`H_q7_fib.txt`; the 49 fibres are 7-cliques of `G`, so
the greedy colouring uses exactly 49 colours = the clique-cover/LP optimum).
LP and Hoffman also give 49, Tallini 43: the root bound is far above the true
value, so everything rests on branching.

700 s per run, six processes:

| run | labelling | mode | nodes | certificate |
|---|---|---|---|---|
| A | natural | `--k 33` | 151,745,536 | no |
| D | natural | `--fix 0 --k 33` | 76,598,272 | no |
| E | natural | `--fix 1 --k 33` | 159,898,624 | no |
| F | natural | `--fix 2 --k 33` | 203,894,784 | no |
| G | fibre | `--k 33` | 217,147,392 | no |
| H | fibre | `--fix 0 --k 33` | 251,675,648 | no |

1.06e9 nodes, no 33-clique found and no run finished. (`--fix` runs print
`certified_bound` = best+1 in `mcq.exe` — an off-by-one in the printf only; the
correct reading is that they certify nothing because `completed: false`.)
Two further runs with random relabellings (B, C) were abandoned after ~2.5 min
because their root colour bound was 86 instead of 56; their logs are empty.

## 3. Reduced attack on `H''` (252 vertices): finds 30, does not certify

`H_q7_sub.txt` (252 vertices, 4445 edges), exact mode, 4 processes, 500-600 s:

| run | labelling | nodes | best found | certificate |
|---|---|---|---|---|
| I | natural | 252,701,696 | **30** | no |
| J | random | 134,313,984 | **30** | no |
| K | fibre-grouped | 204,632,064 | **30** | no |
| L | random | 243,308,544 | **30** | no |

All four find an independent 30-set of `H''` (i.e. 32 in `H`, 33 points in
W(3,7)) in the first seconds, and all four then exhaust the time limit without
proving `alpha(H'') <= 30`. Root colour bound of `H''`: **47** against `alpha =
30` — the same ~1.5x gap as at the top level, which is why the reduction alone
does not close it.  Total across the ten completed q = 7 runs: **1.90e9 nodes**.

Status of the bounds, stated honestly:

```
alpha(H) >= 32          (witness below; also alpha(H'') >= 30, chain 0c)
alpha(H) <= 42          (Tallini, unchanged; no improvement certified here)
K(1) in [33, 43]
```

## 4. Witness (lower bound), verified three times

A **32**-clique of `G` = independent 32-set of `H` = a **33**-point partial ovoid
of W(3,7) containing `p0` (`witness_q7.txt`; found by greedy + B&B).

1. **coordinates** (`verify.py`, no shared code with the solver): 33 nonzero
   vectors, `B(x,y) != 0` for all 528 pairs;
2. **board file alone**: every one of the 400 lines of `w37_board.txt` contains
   at most one witness point; line histogram `{0: 136, 1: 264}`, 0 bad lines;
3. **solver input graph** (`check_witness_in_H.py`): 0 H-edges inside the 32
   witness vertices, `H` confirmed 48-regular with 8232 edges.

Witness (H labels): `337 338 339 330 332 318 308 300 272 280 261 235 251 228 244
213 189 164 154 150 143 137 224 102 90 83 56 48 36 22 21 11` plus `p0` (board
point 0). Full data in `witness_q7_verify.json`.

## 5. What would close it

The instance is not hard because of size (343, or 252 vertices) but because every
cheap bound is ~50% too large; the MILP attempt in `independent_k1/` saw the same
(dual bound 45 vs incumbent 32 after 1100 s). Concrete options:

* **fibre DP**: 49 fibres `T_u` in `2^{F_7}` with the pairwise constraint
  `(T_u + w(u,v)) ∩ T_v = {}`; a bespoke B&B whose bound is
  `sum_u (7 - |forbidden_u|)` (forbidden sets accumulate as fibres are fixed)
  avoids the clique-cover gap, but its root bound is trivial, so it needs a
  hybrid with the line constraints;
* **LP/cut B&B** on `H''` with the 7-clique (line) rows and odd-cycle/Lovasz
  cuts (root LP is ~47 -> 36-ish on `H''`);
* **further symmetry stages**: after fixing `v0` and normalising `v1`, the
  residual stabiliser is the unipotent group `[[1,s],[0,1]]` (7 elements), whose
  orbits on `H''` are indexed by `(t, u2)` (36+6 classes) — a 3rd case split is
  possible but no longer free;
* a **max-clique solver with MCS re-colouring / MaxSAT-style reasoning**, which
  typically buys 20-40% on dense instances (not enough for a 1.5x gap).

## 6. Files

| file | content |
|---|---|
| `build.py`, `build.log` | board/H builder, srg + transitivity + chart/fibre checks, `H_q*.txt`, `info_q*.json` |
| `mcq.c` | maximum-clique B&B (bitsets, colouring bound, `--k`, `--fix`, `--perm`, `--time`) |
| `H_q{2,3,5,7}.txt` | H edge lists (solver input) |
| `gen_fib.py`, `gen_fib_q5.py`, `H_q7_fib.txt`, `H_q5_fib.txt` | fibre-grouped relabellings (root bound 49 / 25 instead of 56 / 30) |
| `gen_sub.py`, `gen_sub_fib.py`, `H_q7_sub.txt`, `H_q7_sub_fib.txt`, `sub_map_q7.json` | the 252-vertex `H''` |
| `check_reduction.py`, `reduction_check.json` | verification of the 0c reduction (q = 5, 7) |
| `witness_q7.txt`, `verify.py`, `witness_q7_verify.json`, `check_witness_in_H.py` | witness + the three verifications |
| `run_*.log`, `run_*.log.err` | every q = 7 run (JSON line + stderr/clique) |
| `controls.log` | q = 2,3,5 controls, q = 5 reduction validation |

Environment: Python 3.12.13, gcc 15 (msys2 ucrt64), Windows, 16-core host shared
with other agents. Runs are single-threaded; six in parallel.
