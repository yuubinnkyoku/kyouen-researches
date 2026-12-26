# Round21 / task-95 report — exact CP-SAT local-neighborhood reoptimization of fixed-Y0 E16/E24 states

**Bottom line: still no E=0 witness and no state with E<16. The overall observed
minimum remains E=16. New here is exact local optimality evidence from OR-Tools
CP-SAT:** all four known E16 masks are proven exact minima (E=16) in their
defect-targeted neighborhoods, and even after freeing up to **68** of their 100
lines (32 lines kept fixed). 17 representative E24 plateau seeds (round19's
new outside-D example, 8 round18 masks, 8 round19 GLS outside-D masks) are each
proven exact minima at E=24 in their touch-line neighborhoods (29–43 freeable
lines). No E≤14 for E16 and no E≤22 for E24 was found in any solved
neighborhood. As a side product the exact reoptimization returned **3 new
distinct E24 plateau masks** not among the 2,937-mask round19 census (two via a
zero-delta 1-line swap, one via a zero-delta 2-line swap), raising the observed
E24 count to at least **2,940**.

No tracked file was edited and no commit was made. Everything new is under
gitignored `scratch/y0-plateau-round21/` (~<1 MB). This is **exact for the
stated restricted neighborhoods only**; it is not a global non-existence proof
(E=0 remains open).

## 1. Inputs, geometry and independent validation

Read-only inputs:

* tracked `research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt`
  (rebuilt in `geom.py`; 400 points, 400 original lines, Y0=100 lines with load 2);
* tracked round19 `w37-y0-escape-round19-20261226/` README/REPORT/results_summary/
  raw TSVs (seeds, GLS E24 census, exact energies, `problem.txt`, `free_to_orig.txt`);
* tracked round18 `w37-y0-local-round18-20261226/` README/results_summary/raw TSVs
  (via round19's validated `seeds_low.tsv` / `seeds_all.tsv`).

`geom.py` cross-checks its rebuilt free ground set bit-for-bit against round19
`problem.txt` and `free_to_orig.txt`: 300 free lines, 8 points per line, 6 free
lines per point, 6,000 intersecting line pairs each sharing exactly one point.
`explore_seeds.py` independently re-evaluated the 36 round18 low seeds
(`{16:6,24:27,26:3}` rows; 4 distinct E16 hexes, 27 distinct E24 hexes) and
2008 distinct round19 GLS E24 VISIT masks; all E values matched.

Every CP-SAT solution is decoded from its 400-bit hex mask back to original
lines and its loads/energy fully recomputed by `geom.eval_mask`; reported E
equals the independent recomputation in all 46 valid solve rows.
`analyze_results.py` rebuilds the round19 E24 census from raw TSVs and
reproduces **exactly 2,937** distinct E24 masks and **4** distinct E16 masks.

Shorthand (local free-line ids 0..299 unless stated; original ids = `free_to_orig[local]`):

* `E16:0` is the first mask in `explore_seeds.json["e16"]` and
  `results_summary.json["E16_proven_optimal"]`, hex
  `0520c404219201888821815802053009442c10209808885241050340c025104848840c80864051500930486180351220c822`;
  `E16:1..3` are the other three distinct E16 masks (full hexes in those files).
* E16 defects: 8 low points (load 1) and 8 high points (load 3); on the four
  masks the supports are the two orientations of the 16-point set
  D = points of original lines 103 and 117.
* "touch lines" of a seed = the selected lines incident to at least one defect
  point. For E16: 28 selected lines (32 defect incidences); for the E24 seeds:
  29–43 selected lines.

## 2. Exact CP-SAT model (`cpsat_local.py`)

OR-Tools CP-SAT 9.15.6755. All loads are integer in 0..6 (each point lies on
6 free lines). Energy is separable convex:

```
E = sum_p (load_p - 2)^2
load_p in {0..6}; ep in [0,16] integer
ep >= 2(a-2)*load_p - (a-2)(a+2)   for a = 0..6
minimize sum_p ep   (or add sum_p ep <= T)
```

At an integer load L the maximum of the seven tangent lines equals (L-2)^2
exactly (attained at a=L). Hence `min sum ep` is the exact minimum E, and
`sum ep <= T` is exactly the decision problem E<=T. No quadratic variables or
approximation are used.

Two neighborhoods around a seed mask S (|S|=100):

1. **fixedF** (defect-targeted large neighborhood, the main attack):
   choose F ⊆ S, |F|=k. Keep `fixed = S\F`; candidate pool
   `C = all 300 free lines not in fixed = F ∪ (free\S)`.
   Variables x_i ∈{0,1}, i∈C; `sum_C x_i = k`;
   `load_p = fixload_p + sum_{i∈C, p∈L_i} x_i`.
   Since readding lines of F is allowed, this represents every 100-line mask
   S' with `S\S' ⊆ F` (actual symmetric difference ≤ k). F = touch or
   touch ∪ n deterministic pseudo-random non-touch selected lines.
2. **exchange** (full k-swap ball): y_i remove selected i∈S; z_j add
   unselected j∉S; `sum y = sum z = t <= k`;
   `load_p = load_S[p] - sum_{i∈inc(p)∩S} y_i + sum_{j∈inc(p)\S} z_j`.
   Exactly all S' with |S\S'|=|S'\S| ≤ k.

Hints set y=z=0 or x=1_F, so the seed itself (E=16 or 24) is always a feasible
incumbent. `OPTIMAL` means CP-SAT closed the dual bound equal to the returned
objective; `INFEASIBLE` is a complete refutation for that model; `FEASIBLE`
is only an incumbent; `UNKNOWN` is inconclusive.

## 3. E16 results — exact local minima at E=16

### 3.1 fixedF with F = all 28 touch lines (k=28)

| seed | objective | status | wall s | E<=14 decision | E=0 decision |
|---|---|---:|---:|---|---|
| E16:0 | 16 | OPTIMAL | 4.61 | INFEASIBLE (1.87 s) | INFEASIBLE (0.23 s) |
| E16:1 | 16 | OPTIMAL | 2.07 | – | INFEASIBLE (0.25 s) |
| E16:2 | 16 | OPTIMAL | 1.71 | – | INFEASIBLE (0.37 s) |
| E16:3 | 16 | OPTIMAL | 1.75 | – | INFEASIBLE (0.41 s) |

For **all four** E16 masks: freeing every selected line that touches any defect
point and optimally rechoosing the same number of lines from the 228-line pool
gives exact minimum **16**, always the original seed mask. In particular no
E=0 completion of this kind exists for any of the four (each refuted in <0.5 s),
and no E≤14 exists either.

### 3.2 E16:0 with progressively more non-touch lines released (F = touch ∪ n extras, k=28+n)

| n extras | k | fixed lines | objective / bound | status | wall s |
|---:|---:|---:|---|---:|---:|
| 2 | 30 | 70 | 16 / 16 | OPTIMAL | 1.21 |
| 4 | 32 | 68 | 16 / 16 | OPTIMAL | 4.06 |
| 8 | 36 | 64 | 16 / 16 | OPTIMAL | 2.11 |
| 16 | 44 | 56 | 16 / 16 | OPTIMAL | 3.42 |
| 24 | 52 | 48 | 16 / 16 | OPTIMAL | 4.51 |
| 32 | 60 | 40 | 16 / 16 | OPTIMAL | 4.19 |
| 40 | 68 | 32 | 16 / 16 | OPTIMAL | 7.67 |
| 48 | 76 | 24 | 16 / 10 | FEASIBLE | 28.17 |
| 56 | 84 | 16 | 16 / 0 | FEASIBLE | 28.18 |
| 64 | 92 | 8 | 16 / 0 | FEASIBLE | 28.24 |
| 72 | 100 | 0 | 16 / 0 | FEASIBLE | 28.27 |

So for E16:0, E=16 is proven exact even when only **32 of the 100 seed lines
are kept fixed** and the other 68 are free (including all 28 touch lines plus
40 random non-touch lines). From k=76 on the 28 s timebox ended with a feasible
E=16 incumbent only; the dual bound was 10 at k=76 and 0 for k=84/92/100.
**k=100 is the full 100-line problem (F=S, fixed empty, candidate pool all 300
lines) and was NOT solved to optimality** — so no global lower bound follows.

### 3.3 E16:0 full exchange ball (any lines may be removed/added, at most k swaps)

| k | objective / bound | status | wall s |
|---:|---|---|---:|
| 3 | 16 / 16 | OPTIMAL | 1.86 |
| 6 | 16 / 16 | OPTIMAL | 12.07 |
| 8 | 16 / 4 | FEASIBLE | 45.42 |
| 10 | 16 / 16 | OPTIMAL | 37.60 |

k=3, 6 and 10 are proven exact local minima (all return the seed), i.e. no
3-, 6- or 10-swap neighbor of E16:0 has E<16. k=8 hit its 45 s budget with
incumbent 16 and dual bound 4, so k=8 is not certified (search is not monotone
in k). Larger full-ball k was not run.

## 4. E24 results — exact plateau minima at 24 and new E24 masks

### 4.1 fixedF F = touch lines, 17 representative seeds

Seeds: round19 report example `8204a0a2…2250` (outside D; GLS find); 8 round18
E24 masks (indices 1,3,4,6,10,17,21,22 in `explore_seeds.json`); 8 deterministically
sampled round19 GLS E24 masks whose defects are all outside D.
k = number of selected lines touching defects, ranges 29–43.

| k | seeds proven | min E (all) | status |
|---:|---:|---:|---|
| 29 | 2 | 24 | OPTIMAL |
| 30 | 2 | 24 | OPTIMAL |
| 31 | 3 | 24 | OPTIMAL |
| 32 | 5 | 24 | OPTIMAL |
| 33 | 3 | 24 | OPTIMAL |
| 36 | 1 | 24 | OPTIMAL |
| 43 | 1 | 24 | OPTIMAL |

**17/17 OPTIMAL at E=24** (best bound 24, objective 24, wall 2.0–70.2 s).
For each of these seeds, no re-selection of the same number of lines from all
228–243 non-fixed lines, when only touch lines may be removed, has E<24.
No E<24 — in particular no E=16 or lower — was found in these neighborhoods.
This extends round19's heuristic observation that sampled E24 states are
0-delta 2-swap plateau points to exact local optimality for 17 seeds.

The decision run "E<=22" on the report example with 2 workers ended UNKNOWN at
50 s, but the independent optimization run on the same model proved OPTIMAL 24
(40 s), so the optimization result is the certificate; the decision-form timeouts
are only a solver-schedule artifact.

### 4.2 Alternate E24 optima returned and 3 new plateau masks

Although the minimum stays 24, CP-SAT's chosen optimum frequently differs from
the seed: 14 of the 17 rows returned a different E24 mask (14 distinct
alternates; 8 differ by one removed + one added line, 6 by two removed + two
added lines — zero-energy plateau moves). 11 alternates are already among the
2,937 round19 E24 masks; **3 are not** (also absent as text from all tracked
round19 and round18 experiment files). All three were independently recomputed
with `hist={1:12,2:376,3:12}` and E=24.

| # | returned hex (100 chars) | found from seed (tag) | removed local→orig | added local→orig | defects outside D |
|---:|---|---|---|---|---|
| 1 | `074088844126480a180d004608c2430060218a0886041645023805108220330911040602452128208a089014c60432008a40` | `e24_r18_17_touch_k30_opt`, round18 E24 | 205→271 | 163→214 | yes |
| 2 | `0d248886013009129015049404c260824040b2019402908608248c2012822181292024034223014108a0900e430131040a04` | `e24_r18_3_touch_k33_opt`, round18 E24 | 48→57 | 294→392 | yes |
| 3 | `0c248886013009129015009404d260824040b2019402908608248c201282218129202403422b014108a0900e430131040a04` | `e24_gls_outD_4_touch_k32_opt`, GLS outside-D seed | 0→1, 147→192 | 79→99, 221→292 | no (touches D) |

Their low/high defect supports and full seeds are in `results_summary.json`
(`E24_new_masks`). Round19 census 2,937 + these 3 ⇒ at least **2,940** distinct
observed E24 masks. They are new *observed* masks relative to the audited
round19 census, not a claim about unobserved states.

### 4.3 E24 exchange ball — inconclusive

On the round19 report example, full exchange k=3,4,5,6 with decision E≤22
(2 workers, 70 s each) all ended **UNKNOWN**: no improving neighbor was found,
but no refutation either. Higher-order small-k search on E24 is therefore open
under this timebox. (For reference E16:0's exchange model needed 1.9–12 s to
prove k=3/6 with 4 workers.)

## 5. Side probe: incidence rank

`rank_probe.py`: both the full 400×400 line-point incidence matrix and the
400×300 free-line incidence matrix have rank **225** over GF(2) and modulo six
large primes (2147483647, 1000000007, 998244353, 1000000009, 1000003, 10007);
kernel dimensions are 175 and 75. Thus there is no simple GF(2) or rational
uniqueness argument excluding a disjoint 2-cover: the code is large and E=0
remains open. (Rank over Q is ≥225; exact Q rank was not computed.)

## 6. Audit and honest limits

* 46 valid CP-SAT rows + 2 harness-error rows. The 2 errors are not solver
  outcomes: the first two fixedF jobs of `stage1.jsonl` hit a pre-fix Python
  set-comprehension `NameError` in the F builder; after fixing it they were
  rerun as `stage1b.jsonl` / `stage2.jsonl` (the valid `stage1.jsonl` rows are
  the E16:0 exchange k8/k10 runs). `analyze_results.py` reports them explicitly.
* Status breakdown of the 46 valid rows: **31 OPTIMAL** (28 fixedF + 3
  exchange), **5 FEASIBLE** (4 fixedF large-k + 1 exchange k=8), **5 INFEASIBLE
  decisions** (4 E0 + 1 E<=14), **5 UNKNOWN decisions** (4 exchange E24 +
  1 fixedF E24); 31+5+5+5 = 46. Exact counts per model/status are in
  `results_summary.json["by_status"]`.
* Every returned mask was decoded from hex and recomputed E/hist independently;
  no E0, no E<16 anywhere; overall minimum over all returned masks is 16.
* Exact claims hold only for the stated neighborhoods, F sets (the `extras`
  subsets are deterministic samples, not all subsets), and seed samples (17 of
  2,937 E24 masks). They do not prove global non-existence; E24 exchange k3–6
  and E16 k≥76/full-problem runs are inconclusive.
* Total solver wall summed over rows ≈1210 s (parallel wall ~few minutes on
  16 cores); 724,596 branches, 100,565 conflicts; largest job 70.7 s.
* No SAT/DRAT/global UNSAT proof was produced; no E0 line list exists.

## 7. Reproduce / files

```powershell
cd scratch/y0-plateau-round21
python geom.py                      # rebuilt geometry + round19 cross-checks
python explore_seeds.py             # validate 36 seeds, defect/touch structure
python rank_probe.py                # GF(2)/mod-p incidence rank (side probe)
# smoke then batches (each reads jobs_*.json; writes JSONL + stdout):
python run_batch.py jobs_smoke.json --out smoke.jsonl --parallel 2
python run_batch.py jobs_stage1.json --out stage1.jsonl --parallel 4   # first 2 fixedF rows pre-fix NameError; valid exchange rows
python run_batch.py jobs_stage1b.json --out stage1b.jsonl --parallel 4
python run_batch.py jobs_stage2.json --out stage2.jsonl --parallel 8
python run_batch.py jobs_stage3.json --out stage3.jsonl --parallel 8
python run_batch.py jobs_e24_batch1.json --out e24_batch1.jsonl --parallel 8
python run_batch.py jobs_e24_batch2.json --out e24_batch2.jsonl --parallel 8
python run_batch.py jobs_largek.json --out largek.jsonl --parallel 6
python analyze_results.py           # independent revalidation -> results.json, analyze_out.txt
```

Files: `geom.py`, `cpsat_local.py` (model + single-run CLI), `run_batch.py`,
`explore_seeds.py/json`, `rank_probe.py/json`, `jobs_*.json`, raw
`smoke/stage1/stage1b/stage2/stage3/e24_batch1/e24_batch2/largek.jsonl`,
`analyze_results.py`, `analyze_out.txt`, `results.json`,
`results_summary.json`, this `REPORT.md`, `README.md`.
No tracked edits, no commits, no E0 witness.
