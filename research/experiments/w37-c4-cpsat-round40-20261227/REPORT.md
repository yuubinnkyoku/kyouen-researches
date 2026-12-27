# Round40 OR-Tools CP-SAT anchored-C4 all-solutions attempt

## Bottom line (honest)

**NO completeness and NO exact count.** CP-SAT `enumerate_all_solutions=True`
produced only a small partial sample: **24 distinct valid full covers** (Y0 plus
23 non-Y0 models), from 44 valid single-worker emissions. Every emitted model
passes independent validation (100 distinct lines, contains the anchored induced
C4, every point load exactly 2, residual demands exact). No run reached
`OPTIMAL` on the free enumeration problem; every nonempty run ended `FEASIBLE`
at its time limit, and every no-hint short run ended `UNKNOWN`. Thus 37296 was
neither confirmed nor refuted. No excess count was observed (24 << 37296).
These 24 were not orbit-classified in this task, so no claim is made about
membership in the six known orbits.

Scratch only; no tracked edits/commits. Directory total ~72 KB (limit 300 MB).
Work interval 05:56–06:38 JST, within the 55-minute timebox; stopped on lead's
"finalize now" message at 06:35.

## Model and controls

Built clean-room in `cpsat_enum.py` from tracked
`research/experiments/w37-c4-anchor-round37-20261227/anchor_stats.json`
(anchor `[0,7,329,16]`), re-verifying it from the 400x8 line incidence table:

- 372 candidate lines, choose 96, residual point demand histogram `{0:4,1:24,2:372}`, sum 768.
- 396 linear point equalities `sum_{candidate through p} x_j == d_p`; plus the
  mathematically redundant total `sum x_j == 96` in the default model.
- Full covers are anchor 4 bits OR selected candidates; independent callback
  recomputes 400 point loads from full lines and checks bitcount/anchor/distinctness.
- Hints: tracked Y0 residual indices, 96 ones and 276 zeros.

Controls:

| Control | Result |
|---|---|
| Fix every variable to Y0 residual | `OPTIMAL`, 0.013 s, model equals Y0; validates |
| Plain `Solve` with Y0 hint, 8 workers, 30 s | `UNKNOWN`, 0 models |
| Plain `Solve` with Y0 hint, 1 worker, lin-level 0, 15 s | `UNKNOWN`, 0 models; blocking mode first solve `OPTIMAL` 0.048 s returned Y0 |
| Enumeration, default, Y0 hint, 1 worker | first model Y0 at 0.23–0.62 s, then stalls; in probe100 second at 22.39 s, still only 2 at 30 s |
| Enumeration with `FIXED_SEARCH`, Y0 hint, max-first or reverse order, presolve on/off | 1 model (Y0) in 25 s; status `FEASIBLE` |
| `linearization_level=0`, probing 0, off presolve + fixed search | branch throughput rose to ~199k branches/25 s (vs ~2.6k), LP iterations 0, but still only Y0 in 25 s |
| No hint, fixed/auto low value, 25 s | 0 models, `UNKNOWN` |
| `enumerate_all_solutions=True` with 8 workers | **UNSOUND for counting**: emitted the same Y0 6 times in 5.064 s, 0 unique new, reported branches 0, status `FEASIBLE`. OR-Tools does not reject it here. Excluded from counts. |

The multi-worker artifact (`enum_multi8_check.tsv`) is retained only as negative
evidence; single-worker enumeration is required.

## Completed bounded single-worker runs

All statuses below are `FEASIBLE` unless stated; none is complete. Time in seconds.
Rows with 1 model and Y0 hint mostly found Y0 only. Table gives the informative runs.

| tag | strategy / hint | limit | emitted | distinct | non-Y0 | times of distinct models |
|---|---|---:|---:|---:|---:|---|
| `long_auto_lin_hint` | default / Y0 | 150 | 2 | 2 | 1 | 0.617 (Y0), 24.206 |
| `long_auto_lin_nohint` | default / none | 150 | 2 | 2 | 2 | 128.366, 141.904 |
| `long_pseudo_lin` | PSEUDO_COST lin1 / Y0 | 120 | 3 | 3 | 2 | 0.435 (Y0), 63.123, 106.231 |
| `long_quickrestart_lin` | QUICK_RESTART lin1 / Y0 | 150 | 2 | 2 | 1 | 0.519 (Y0), 100.245 |
| `probe100` | default / Y0 | 30 | 2 | 2 | 1 | 0.482 (Y0), 22.393 |
| fixed-search/Y0 probes (6 nonempty) | FIXED_SEARCH variants | 10–25 | 1 each (Y0 only) | 1 | 0 | 0.16–0.52 |
| HINT/LP/RANDOMIZED/PORTFOLIO probes | Y0 | 15 | 1 each (Y0 only) | 1 | 0 | 0.47–0.61 |

22 completed single-worker runs: 44 valid emissions, 7 distinct models
(Y0 + 6 non-Y0), 970.417 s summed solve time. Per-run solve rate varied about
0.013–0.025 models/s in the longer mixed-hint runs; no-hint default took
128 s to its first model in one seed. Some short runs emitted zero or only Y0.

## Eight-run partial fleet (stopped on lead's order, no clean summaries)

Launched ~06:21, stopped ~06:35; each ran ~850 s wall (estimate; partial TSVs
are line-complete and independently audited). All single-worker, lin1/probing0,
`AUTO` means default search.

| tag | config | valid emissions | distinct in run | includes Y0 | elapsed of last model (s) |
|---|---|---:|---:|---|---:|
| `fleet_auto_hint_s25` | AUTO, hint Y0, seed25 | 4 | 4 | yes | 788.165 |
| `fleet_auto_nohint_s3` | AUTO, no hint, seed3 | 3 | 3 | no | 667.979 |
| `fleet_auto_nohint_s4` | AUTO, no hint, seed4 | 0 | 0 | no | — |
| `fleet_pseudo_hint_s21` | PSEUDO_COST, hint Y0, seed21 | 5 | 5 | yes | 796.571 |
| `fleet_pseudo_nohint_s22` | PSEUDO_COST, no hint, seed22 | 0 | 0 | no | — |
| `fleet_quick_hint_s23` | QUICK_RESTART, hint Y0, seed23 | 2 | 2 | yes | 691.780 |
| `fleet_quick_nohint_s24` | QUICK_RESTART, no hint, seed24 | 1 | 1 | no | 152.155 |
| `fleet_rand_nohint_s26` | RANDOMIZED, no hint, seed26 | 5 | 5 | no | 677.009 |

Fleet totals: 20 valid emissions, 17 distinct new non-Y0 models (three Y0
repeats across hinted runs). It found 17 of the union's 23 non-Y0 models.
Approx fleet compute 8 x 850 s = 6800 s. Observed rates per run were low and
seed/config dependent: best sustained was randomized/no-hint seed26 with 5
distinct in ~677 s (~0.0074/s); pseudo-hint s21 had 4 non-Y0 in ~797 s
(~0.0050/s); AUTO no-hint s3 had 3 in ~668 s (~0.0045/s); two of eight fleet
runs had emitted nothing by the stop. Earlier `long_pseudo_lin` reached 3
distinct (2 non-Y0) in 120 s (~0.025/s), but this was not sustained long.

## Independent audit (`verify_union.py` -> `union_audit.json`, `union_models.tsv`)

- Single-worker rows audited: 44/44 valid, 0 invalid, no duplicates within any
  single-worker run. Includes all short probes, long runs, and fleet partials.
- Cross-run union: **24 distinct valid models** = Y0 (emitted 20 times across
  hinted runs) + **23 distinct non-Y0**. 44 emissions = 24 distinct + 20 repeats.
- Each model: 100 distinct lines, anchored C4 contained, all 400 point loads
  exactly 2, residual count exactly d over 372 candidates. Hex is canonical
  100-bit line mask, 100 lowercase hex digits.
- Completed 22 runs: 7 distinct (= Y0 +6 non-Y0) / 970.417 s = 0.00721 total
  unique/s, 0.00618 non-Y0/s. (Includes many Y0-only short probes.)
- Including approximate fleet time: 24 / ~7770.4 s = **~0.00309 unique/s**,
  23 / ~7770.4 s = **~0.00296 non-Y0/s**. This is a single-core-equivalent
  aggregate under a loaded 8-core/16-thread host, not a rigorous bound; no
  strategy showed sustained speed near the ~0.12 models/s needed to finish
  37296 in an hour. Extrapolating the aggregate is only illustrative (~140 days
  single-core-equivalent), not a proof about CP-SAT asymptotics.
- No excess count; no completeness; cannot assert count == or != 37296.
  Any exact total requires another route (CDCL incremental, #DPLL/canonical
  augmentation, etc.); plain CP-SAT all-solutions is not practically competitive
  on this residual model within the timebox.

## Re-run / artifacts

Run from repo root with `python` (OR-Tools 9.15.6755). Example:
`python scratch/c4-cpsat-round40/cpsat_enum.py --mode enum --tag mytag --hint none --workers 1 --time 120 --max_solutions 3000 --log-every 1 --seed 3`
then `python scratch/c4-cpsat-round40/verify_union.py`.
Important files in `scratch/c4-cpsat-round40/`:
- `cpsat_enum.py` — model, controls, enumeration/blocking variants;
- `verify_union.py` — independent validation/dedup audit;
- `union_models.tsv`, `union_audit.json` — 24-model union and metrics;
- `enum_*.summary.json`, `enum_*.tsv` — per-run status, times, full hex models;
- `verbose_fix.log`, `verbose_fix_lin0.log`, `block_*`, `solve_*`, `fix_*` — controls;
- `results.json` — compact machine-readable headline.
