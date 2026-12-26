# Round18 task-82 (asym-random18): 297 distinct unseeded random-multistart E0 covers, all 297 positively identified in the known pseudo orbit

**Bottom line.** A fresh C/OpenMP walker (`randwalk2.c`, extended from tracked
round14 `randwalk.c`) sampled independent uniformly random 100-line starts
(no known cover/partial cover seed) with tabu search. Completed runs produced
**298 raw E0 rows and 297 distinct valid 2-covers** (only duplicate: one
immediate revisit inside the round14 pilot). Exact profiles are
**H_A 206, H_B 50, Y0_type 41**; no fourth profile. All 297 masks are valid
100-line/load-2 covers, none is literally in the explicit `known1428` or
`known10080` lists, and every one of **297/297** hit `known10080` under a
random Sp-transvection walk within **12–103,407 steps** of a 2,000,000-step
budget. Independently re-parsed terminal states are **297/297 literally in
known10080** (37/297 also in old known1428). By K3446, known10080 is exactly
the B_pseudo-fixed family inside the known pseudo Sp-orbit, so every hit is a
known-orbit member. **No new profile, no new orbit, no walk-resistant or
asymmetric candidate.** No Aut search was warranted; no tracked file was
edited and no commit was made.

## 1. Inputs and independent checks (`src/export_inputs.py`)

`data/geom.txt`: 400 lines x 8 point indices from tracked `wplane.build(7)`
using the exact `iso_lines` ordering used by tracked `orbit_search.py`.
`data/known10080_hex.txt`: all 10080 masks from tracked round17
`w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`.
`data/known1428_hex.txt`: tracked `among186/pseudo1428_masks.json` (1428
masks, verified subset of 10080). `data/y0_hex.txt`: tracked
`dual_q7_m2.json` solution. Under the exported geometry every one of the
10080 known masks is a valid 2-cover (100 lines, all 400 loads exactly 2);
their Y0 overlap range is 5–51, matching K3446. `make_transvections.py`
(adapted from tracked round17) rebuilt the 2400x400 transvection table
(sha256 `864964c94b0e574b616f2f30a38a2efd46e6e2f4c83568874ebf8989300417b1`).

## 2. Walker and experimental design

Energy is identical to round14: `I(S)=sum_p C(load_p,2)`, `P(S)=2(I-400)`;
`P=0` iff every point has load 2. Tabu uses the exact incremental
`dI=-degS[a]+degS[b]-adj(a,b)` on the full 30,000-swap neighbourhood. Every
reported E0 is double-checked from the selected list inside C and then again
in Python.

New mode **`rtabu`** (random-restart tabu): each OpenMP task runs independent
fresh random starts; a start is stopped at its first E0 hit (recorded and
restarted fresh) or after `cap` seconds. Every attempt is logged (`RESTART`)
for hazard/exposure accounting. We also retained tracked `tabu` and `sa`
behaviour. Parameters were screened in short runs: tenures 2–40, variant 0/1,
restart caps 0–1.5 s, and a randomized-greedy initializer (`gtabu`, sampling
glist=10/30/100 candidate lines by least incremental load; it was weaker and
only contributes 11 exploratory hits).

The main production configuration was `rtabu`, tenure uniform 8–12, variant
0, cap 0.25 s, task budget 1.0 s, 16 OpenMP threads. Three batches of 1536
tasks with disjoint seed ranges (`seed0` 190001, 190501, 190777) completed.

## 3. Counts and rates

| family of runs | tasks x secs | raw E0 rows | distinct | notes |
|---|---|---:|---:|---|
| tracked round14 pilot `tabu` 5 s (seed180001) | 16 x 5 s | 5 | 4 | 4 hitting tasks; one immediate revisit |
| `tabu` 0.5 s probe (seed181001) | 128 x 0.5 s | 4 | 4 | 4 hitting tasks |
| `rtabu` screen 1 (10 tenure/cap configs, 24 tasks x 4 s) | 240 x 4 s | 34 | 34 | includes cap 0/1/2 s and weak long tenures |
| `rtabu` screen 2 (8 cap/tenure configs, 32 tasks x 4 s) | 256 x 4 s | 45 | 45 | cap 0.15–1.5 s; cap 0.25 best observed rate 9/128 core-s |
| `gtabu` greedy-init exploratory configs | 96 x 4 s | 11 | 11 | weaker; included, not in main rate |
| **main A** `rtabu` cap0.25 seed190001 | 1536 x 1 s | 75 | 75 | wall 100.55 s |
| **main B** `rtabu` cap0.25 seed190501 | 1536 x 1 s | 67 | 67 | wall 102.86 s |
| **main C** `rtabu` cap0.25 seed190777 | 1536 x 1 s | 57 | 57 | wall 100.08 s |
| **all included completed runs** | | **298** | **297** | 21 rtabu runs + 2 tabu pilots |

For all 21 completed `rtabu` runs: planned CPU exposure **6592 core-seconds**
(wall sum 452.95 s), **20,691 restarts**, **278 hit restarts**, **43,642,180
tabu steps**, restart hit rate **1.3436%**, **0.04217 hits/core-s**, **6620
steps/core-s**. The three main batches alone: 4608 tasks, 17,891 restarts,
199 hits, restart hit rate 1.112%, 0.04317 hits/core-s. First-hit steps inside
a restart for main batches were 87–2568; elapsed 0.007–0.45 s. Screens showed
early hits are concentrated in the first 0.25 s after a fresh start; longer
uncapped starts hit rarely and long tenures 20–40 gave 0/48 tasks. All hits
were kept distinct; only the round14 pilot revisited a mask.

## 4. Exact profiles and direct membership (`src/classify.py`)

For each distinct mask: popcount 100, load histogram exactly `{2:400}`,
induced line-intersection graph 8-regular with 400 edges, and exact histogram
of common-neighbour counts over all 4550 non-adjacent line pairs. Known
profile definitions (same as round14):
`H_A {0:2356,1:1664,2:456,3:72,4:2}`, `H_B {0:2296,1:1744,2:476,3:32,4:2}`,
`Y0_type {0:2422,1:1592,2:416,3:104,4:16}`.

* Valid: **297/297**. Profiles: **H_A 206, H_B 50, Y0_type 41**, new: **0**.
* Y0 overlap in **[12,40]** (full histogram in `results_summary.json`);
  none is Y0, none Y0-disjoint.
* Literal membership: **0/297** in known10080, **0/297** in known1428, 0 new
  repaired/other sets checked. This is expected for generic Sp-images.

## 5. Membership: 297/297 positive Sp walks (`src/finalize.py`)

`spwalk.exe` (tracked round17 source with target table enlarged HTS 32768)
was run on all 297 distinct sorted masks with target the full explicit
known10080 list: `max_steps=2,000,000`, `seed0=180300`, 16 threads. Walk
applies one uniformly random transvection among 2400 per step to the 100-line
cover; a hit means current mask is literally a known10080 member.

* **297 hits, 0 misses.** Hit steps: min **12**, median **9,224**, mean
  **14,078.1**, p90 **35,942**, max **103,407** (budget never approached).
* `finalize.py` independently reconstructs each terminal printed 100-line
  list: **297/297 terminal masks literally in known10080** (37 also in
  known1428); every terminal has 100 distinct lines.
* **Consequence:** for each sampled hit `H` the walk exhibits
  `g(H)=K in known10080`; round17 K3446 proves every such `K` is a normalizer
  transport of old1428, hence in the known pseudo Sp-orbit. Therefore every
  one of the 297 distinct random-multistart covers is an existing pseudo-orbit
  member (necessarily with known nontrivial stabilizer). No candidate was
  walk-resistant or had a new profile, so no exact Aut computation was run;
  there is no asymmetric candidate to certify.

## 6. Limits

This is bounded heuristic sampling, not enumeration: 297 distinct masks
(298 raw rows), not thousands, constrained by the fixed ~30 min timebox and
shared 16-core machine. Rate screening is descriptive with small counts
(individual configs 0–11 hits); cap 0.25 s deliberately biases toward
early-hit basins, while pilots/screens also sampled longer uncapped starts and
longer tenures. Absence of a new orbit in this sample does not prove
uniqueness or non-existence of asymmetric 2-covers. What is established is
positive: every one of the 297 sampled covers is valid, has a known profile,
and was transported explicitly into the known orbit.

## 7. Reproduction and files

Compile (`gcc -O3 -march=native -funroll-loops -fopenmp`): `src/randwalk2.c`
-> `bin/randwalk2.exe`; `src/spwalk.c` -> `bin/spwalk.exe` (binaries removed
after runs to keep scratch clean). Run `src/export_inputs.py`,
`src/make_transvections.py`, then e.g.
`bin/randwalk2.exe rtabu data/geom.txt logs/main.tsv 1.0 1536 8 12 0 190001 16 0.25`,
then `python src/finalize.py` (which calls `classify.py` and `spwalk.exe`).

* `src/`: `randwalk_r14.c` (read-only copy), `randwalk2.c`, `spwalk.c`
  (HTS32768), `export_inputs.py`, `make_transvections.py`, `tune.py`,
  `tune2.py`, `classify.py`, `finalize.py`.
* `data/`: `geom.txt`, `known10080_hex.txt`, `known1428_hex.txt`, `y0_hex.txt`,
  `transvections.bin`, `mask_meta.json`.
* `out/`: `final_classified.json` (per-mask evidence), `final_hits_hex.txt`,
  `all_hits_rows.jsonl`, `tuning_classified.json`, `combined_classified.json`,
  `transvections_meta.json`.
* `logs/`: raw HIT TSV and RESTART/STAT stderr per run, `spwalk_final_2M.tsv/.err`,
  `tune_summary.txt`, `tune2_summary.txt`, finalize/classify logs.
* `results_summary.json`: machine-readable summary, per-run table, per-mask
  profile and walk terminal evidence.
