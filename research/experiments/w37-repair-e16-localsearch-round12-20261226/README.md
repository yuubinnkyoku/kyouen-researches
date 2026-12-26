# repair-e16-localsearch-round12 (task-52, scratch only)

Local-search repair of round11's 156 verified E=16 near-halves (`H0`, 100 lines
inside a 200-line m4 cover C, loads `{1:16,2:368,3:16}`, P=D=32) over **all 400**
W(3,7) isotropic lines, targeting a valid 2-cover (`P=Σ(load−2)²=0`, 100 distinct
lines, every point load 2). No tracked file edited, no commit. See `REPORT.md` for
results; `results_summary.json` is the machine-readable summary.

**Result in one line:** 186 distinct valid 2-covers found (profiles H_A 136 / H_B 30 /
Y0_type 20 — all known), 0 new profiles, and 186/186 are Sp-transports of the known
1428 pseudo-involution family (direct members 0/186; random transvection walks all
hit known1428 within 2,000,000 steps, max 827,518). None new orbit, none asymmetric.

## Files

* `export_data.py` → `geom.txt` (400×8 point lists from tracked `wplane.build(7)`),
  `candidates_E16.json`, `cands_E16.txt` (priority order: gen2 NEW_ONLY first).
* `explore.py` → `landscape_explore.json`: shows H0 is a strict 1-swap local minimum
  for all 156 (best ΔP=+8, 288 ties; greedy 0 steps).
* `repair_ls.c` / `repair_ls.exe`: 16-thread OpenMP full-neighbourhood tabu search
  (`tabu` mode) + random-swap simulated annealing (`sa` mode, unused). Fixed |S|=100,
  swap moves, O(1) ΔI via `degS`; every TASK best set recomputed exactly; every
  FOUND line is a complete 100-line P=0 witness.
* `pilot1.tsv`, `pilot1_found.json`, `pilot1.err`: 8 candidates × 2 restarts × 25 s
  (seed 20261226) → 8 valid covers.
* `mass1.tsv`, `mass1_found.json`, `mass1_tasks.json`, `mass1.err`: all 156 candidates
  × 2 restarts × 20 s (seed 2026122701, 312 tasks, 268.32 s) → 178 valid covers.
* `all_found.json`: 186 found records (8 pilot + 178 mass; mask-disjoint), with
  source, cid, run, iters, elapsed, H.
* `validate_covers.py` (+ `all_validation.txt`): independent wplane-geometry
  verification of all 186, exact skew histogram, overlaps with Y0 / C / H0;
  writes `validated_covers.json`.
* `reconstruct_known1428.py` (+ `.log`) → `pseudo1428_masks.json`: 1428 known
  B_pseudo-invariant masks reconstructed from tracked `pseudo_full_240.log`
  (H_A 586, H_B 428, Y0_type 414; all verified).
* `build_transvections.py` (+ `.log`) → `transvections_2400x400.npy`,
  `transvections.bin` (raw uint16 2400×400; built via tracked `orbit_search.py`).
* `prep_membership.py` → `known1428_hex.txt`, `covers_hex.txt`,
  `unique_covers_index.json`: direct membership 0/186.
* `spwalk.c` / `spwalk.exe`: random symplectic-transvection walk with exact 128-bit
  hash-table membership test against known1428. `spwalk_all.tsv` (+ `.err`):
  186/186 hit, min 47, median 68,301.5, max 827,518 steps within 2M budget.
  `orbit_membership.json`: per-cover hit step, profile, overlaps.
* `control_hex.txt`, `spwalk_control.tsv` (+ `.err`): 12 random non-cover 100-line
  sets, 2M steps each → 0 hits (detector negative control).
* `spwalk_test.tsv`/`.err` (3 known1428 seeds as unit test), `test_known3_hex.txt`.
* `summarize.py` → `results_summary.json`: all aggregate numbers, group yield,
  profile/overlap tables, orbit evidence, limits.
* `test_tabu.*`, `cands_test3.txt`: initial 3-candidate smoke test of `repair_ls`.

## Reproduction

See REPORT.md §7. Only Python defaults (numpy/scipy/ortools not required beyond
numpy), gcc 15.2 and tracked assets are used. Scratch size is a few MB.
