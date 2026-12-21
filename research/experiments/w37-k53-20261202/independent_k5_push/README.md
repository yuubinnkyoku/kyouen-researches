# K(5) for W(3,7): a verified 249-point 5-safe set (K(5) >= 249)

Session 2026-12-02. Dir `research/experiments/w37-k53-20261202/independent_k5_push/`.
Board (read only): `research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt`.
Starting witness (read only): `research/experiments/w37-k53-20261202/independent_ladder37/witnesses.json`
(`s5_set_run`, 243 points; re-verified here, line histogram `{4: 56, 5: 344}`).

## 0. Verdict

| item | status |
|---|---|
| **K(5) >= 249** for W(3,7): explicit 249-point set with `|S cap L| <= 5` on all 400 lines | **VERIFIED** (two independent solutions, `tabu_n249_seed1/2.json` + `*_verify.json`) |
| line histogram of both 249-sets | `{4: 8, 5: 392}` (forced shape, see §2) |
| 250-point 5-safe set (5-ovoid) | **NOT FOUND** |
| 150-point 3-ovoid | **NOT FOUND** (consistent with the BLP conjecture: no 3-ovoid of W(3,q) for q > 5) |
| `tau_3` = min size of a 3-fold blocking set | `150 <= tau_3 <= 151` (151 **VERIFIED** by complementing the 249-sets; 150 = the LP/counting bound) |
| K(5) = 249 | **NOT PROVED** — it is exactly equivalent to "no 3-ovoid of W(3,7) exists" (§3) |

Improvement over the previous witness: **243 -> 249** (+6), ceiling 250 not reached.

A failure to reach 250 in this run is **heuristic only**: no non-existence proof is claimed.

## 1. Board convention (the trap in this task)

The 400 rows of `w37_board.txt` **are the 400 lines** (8 point labels each). The correct
per-line count of a point set `S` is

    c_L = |S cap L| = bincount over the INVERTED point->lines table  INC[p] = {L : p in L}

i.e. `np.bincount(INC[S].ravel())`. Using the raw rows as if the *entries* were line labels
(`np.bincount(L[S].ravel())`) is wrong and gives nonsense (for the 243 witness: histogram
`{2:14, 3:52, 4:98, 5:109, 6:74, 7:45, 8:8}`, max 8). The board's incidence matrix is not
symmetric, so the two computations differ. `verify.py` recomputes the counts a third way,
straight from the raw text rows, and cross-checks the inverted table.

Structure re-verified from the raw file: 400 rows x 8 distinct labels, every label occurs in
exactly 8 rows, 11200 collinear point pairs and every one of them lies on exactly one row
(so `sum_L c_L = 8|S|` for every `S`).

## 2. The counting identity and the forced histogram

For any `S`, `sum_L c_L = 8|S|`, hence identically

    sum_L (5 - c_L) = 2000 - 8|S|.

So a 5-safe n-set (`c_L <= 5`) must have exactly `2000 - 8n` units of line deficit:

* n = 250: 0 -> every line exactly 5 (a 5-ovoid);
* n = 249: 8 -> eight 4-lines and 392 5-lines is the minimum-deviation shape, and it is what
  both solutions realize (a 249-set with, say, one 1-line would have the same deficit sum but
  is a different, more degenerate shape; none was found);
* n = 243: 56 -> this is exactly the old witness `{4: 56, 5: 344}`.

Equivalently, for a fixed n, `E(S) = sum_L |c_L - 5| = (2000 - 8n) + 2 * sum_L max(0, c_L - 5)`,
so minimising `E` at fixed size is **exactly** minimising the excess `sum max(0, c_L - 5)`;
`E = 2000 - 8n` on the nose means the set is 5-safe.

## 3. Dual view: the remaining 1 point is the 3-ovoid question

`S` is 5-safe iff its complement `B` meets every line in `>= 3` points (a 3-fold blocking set),
and `K(5) = 400 - tau_3`. The complements of the two 249-sets are **151-point 3-fold blocking
sets** with line histogram `{3: 392, 4: 8}` (VERIFIED, `*_verify.json`, field
`complement_is_3fold_blocking`). Counting gives `8|B| >= 3*400 = 1200`, i.e. `tau_3 >= 150`
(the LP bound is 150, attained fractionally by `y = 3/8` everywhere). Hence

    150 <= tau_3 <= 151,   and K(5) = 249  <=>  tau_3 = 151  <=>  no 3-ovoid of W(3,7).

So the whole remaining gap is exactly BLP Question 9.1 at q = 7 (they *conjecture* no 3-ovoid
for q > 5; a 3-ovoid does exist for q = 5). A 250-point 5-ovoid would produce a 150-point
3-ovoid.

## 4. Sharp structural handle for the 250 step (used as the targeted search filter)

If `S` is 5-safe and `S + {q}` is 5-safe, then every one of the 8 lines through `q` must already
have `|S cap L| = 4` (a 5-line would become a 6-line). For a 249-set the histogram is
`{4: 8, 5: 392}`, therefore

> a 249-set extends to a 250-set **iff its eight 4-point lines are concurrent at a point q
> that is NOT in S** (then `S + {q}` is a 5-ovoid).

In **all 38** 249-sets obtained here (2 main + 36 harvested by `harvest249.py` from random starts,
seeds 11-18, 100-114, 200-214) the eight 4-point lines *are* concurrent — 38/38, every one with a
single common point — and that centre always lies **inside** S (e.g. points 328, 153, 338, 151,
282, 152, 64, 393, 137, 32, ...). So none of them extends; every outside point lies on exactly
7 five-lines. Empirically the deficient pencil is *forced* to be concurrent and its centre is
forced into S — which would give `K(5) = 249` exactly. That is an observation over 38/38
solutions, **not** a proof; if it were proved, 250 would be impossible. Data:
`harvest249_*.json` and `witness_k5_249.json` (`harvest_249_concurrency`).

## 5. Search actually run

`tabu.py`: fixed-size tabu search over swaps (p in S, q not in S), energy `E = sum |c_L - 5|`,
exact O(1) deltas, the whole neighbourhood evaluated as one numpy expression
(`D = drem_sum[p] + dadd_sum[q] - 2*[c_{pq} == 5]`, the subtraction because a swapped pair on a
common 5-line leaves that line unchanged). Verified against `k5core.stats` and re-checked by
`verify.py`. Runs of n = 249 hit the target `E = 8` in 2786 and 3672 iterations (~4 s), from
different seeds and different perturbations of the 243 witness; 8 further random-start runs
(harvest) also reached `E = 8`. n = 250 runs never went below **`E = 14`** (4 independent runs,
several restarts each; `E` is even here, and the best state has histogram
`{4: 7, 5: 386, 6: 7}`, `tabu_n250_seed6.json`). That is the exact mirror of the
"14 defective lines" barrier the earlier 3-ovoid (m = 3) CSP search reported from the dual side
(7 lines with 4 and 7 with 2 on 150 points): complementing our 250-point near-miss gives
`8 - c` = `{2: 7, 3: 386, 4: 7}` on 150 points, i.e. literally the same object. Two independent
searches (packing 5 points per line at n = 250 vs covering 3 points per line at 150) therefore
hit the same wall, as they must.

Audit note: an earlier n=250 run (file `tabu_n250_seed1.json`, deleted) reported a bogus
`E = 0`: its restart perturbation could duplicate a point, so the state was a 250-entry
*multiset* with 247 distinct points. `tabu.py` now asserts `len(set(points)) == n` and recomputes
`E` from scratch before reporting, and every result quoted here passed that check plus the
independent raw-text verifier. The two 249 results predate the bug and are unaffected
(they terminated before any restart and were re-verified from the raw board).

## 6. Files

| file | content |
|---|---|
| `k5core.py` | board parse, point->lines table, count/statistics helpers |
| `tabu.py` | fixed-size tabu search (n, seed, iters, optional seed file) |
| `verify.py` | **independent** verifier: raw-text parse, raw row-wise counts, pair uniqueness, complement check |
| `harvest249.py` | generates many 249-sets and applies the 250-extension criterion of §4 |
| `ilp_cover.py` | HiGHS ILP `min sum y, A y >= 3` (min 3-fold blocking set) and the packing dual |
| `tabu_n249_seed{1,2}.json` | the two 249-point witnesses (`points` list) |
| `tabu_n249_seed{1,2}_verify.json` | their independent verification reports |
| `witness_k5_249.json` | **consolidated deliverable**: both 249-sets, the independent verification reports, the 151-point 3-fold-blocking complements, the n=250 near-miss and the harvest statistics |
| `tabu_n250_seed6.json` | best n=250 near-miss (250 points, `{4:7, 5:386, 6:7}`, `E = 14`, not 5-safe) |
| `seed243.json`, `seed249plus1.json` | initial point sets used |
| `harvest249_*.json` | harvested 249-sets with concurrency/extension data |

Reproduce:

```sh
python tabu.py 249 1 150000 seed243.json 6     # finds a 249-set in seconds
python verify.py tabu_n249_seed1.json           # independent check against the raw board
```

## 7. Status of the claims

* `K(5) >= 249`: **rigorous**, conditional only on the board file being the line set of W(3,7)
  (400 lines of 8 points, every point on 8 lines, 11200 collinear pairs on unique lines — all
  re-checked from the raw text by `verify.py`). An explicit 249-point set is in the JSON.
* `K(5) <= 249` (i.e. `tau_3 >= 151`, no 3-ovoid): **not proved**; the searches here (tabu, and
  the HiGHS ILP) are heuristic/computational evidence only.
* The rigid shape `{4: 8, 5: 392}` for any minimum-deviation 249-set and the extension
  criterion of §4 are elementary proofs, written out above.
