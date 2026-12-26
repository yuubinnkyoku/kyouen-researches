# a22-trade-round23 — a=22 nonpartial compact pattern elimination (task-102, round23)

Scratch-only task. All new files are under `scratch/a22-trade-round23/`; **no commits, no tracked edits**.
Core scripts (`common.py`, `structure.py`, `pattern_model.py`, `run_compact_suite.py`,
`audit_compact.py`, `regress_tracked.py`, `aggregate_results.py`) are byte-identical copies of tracked
`research/experiments/w37-a21-trade-round22-20261227` (SHA-256 recorded in
`output/results_summary.json`). New helpers: `run_pooled.py` (persistent 16-process pool driver),
`finalize_round23.py` (final aggregation/reporting), `aggregate_round23.py` (earlier general aggregator).

## Bottom line

* **a=22 nonpartial compact CP-SAT: all 1050/1050 cases resolved INFEASIBLE.**
  * **Primary tag `c120_w1_p16`**: 210 Gamma-degree patterns × 5 H8-orbit R-pair reps = 1050 cases,
    16 persistent worker processes (spawn pool), OR-Tools imported once and W(3,7) geometry loaded once per
    worker, fresh `CpModel`/`ctx`/`CpSolver` per case; workers=1, internal limit 120 s, seed `2026122620`,
    n2 upper **22** (tracked round9 `pattern_bounds.json["22"].max_n2=22`; n2 in 1..22, not fixed).
    Full first pass finished in **508.33 s** (8.47 min): **1049 INFEASIBLE + 1 UNKNOWN** (`D1111` rep `(2,3)`,
    solve 119.976 s at the 120 s internal limit; no FOUND/FEASIBLE/OPTIMAL/WORKER_ERROR/anomaly).
    A same-protocol retry of only `D1111_23` also ended UNKNOWN at 120.031 s.
  * **Resolution tag `c600_w4_p4`**: sole UNKNOWN `D1111_23` rerun with the same encoding, seed
    `2026122620`, n2_upper=22, but workers=4 and internal limit 600 s → **INFEASIBLE**, solve **84.508 s**,
    build 2.578 s, conflicts 549, branches 38532 (wall 87.093 s; pool wall 112.19 s).
  * **Pilot evidence at the exact primary protocol**: `c120_w1_p16_pilot` (24-case evenly spaced sample,
    16 persistent workers, w1/120 s) was 24/24 INFEASIBLE and already proved `D1111_23` INFEASIBLE at
    w1/120 s in **99.058 s**. The primary UNKNOWN is therefore a wall-clock flake, not an unsolved model.
  * **Combined**: 1049 primary c120 INFEASIBLE + `D1111_23` c600_w4_p4 INFEASIBLE = **1050/1050 resolved
    INFEASIBLE, 0 unresolved**. This is not a single-pass 1050/1050 c120 result; state it as
    "c120 first pass 1049 INFEASIBLE + 1 UNKNOWN, that case resolved INFEASIBLE at w4/600 (also proved
    INFEASIBLE at w1/120 in the pilot)".
* **Fresh a=22 audit PASS**: brute tuple enumeration = 210 patterns; S distribution
  `{4:1,5:4,6:10,7:20,8:35,9:56,10:84}`; max entry 7, max pair sum 8; 84 zero-`none` boundary patterns at
  S=10 accepted for both sides; 2100 count checks; 1050/1050 pattern×rep geometry/universe checks pass;
  wall 9.49 s (`output/a22/audit_compact.json`).
* **Tracked a18/a19 regression PASS**: 75/75 and 175/175 stats/patterns/counts/universes/geometry exact.
* **Serialization smoke PASS**: `pattern_model.py --a 22 --pattern D1111 --rep 2,3 --timeout 2` wrote a
  complete `UNKNOWN` record (a=22, n2_upper=22, fixed_n2=null, 974 vars, 14127 constraints, nP=nN=294,
  shared=196, OTHER=20, MAX_DEG=7, EDGE_SUM=8, MAX_S=10). Pooled and resolution records match the main
  probe on all encoding fields (`encoding_probe_equal_main_pool_resolution=true`).
* **Raw/summary cross-check PASS** (copied `aggregate_results.summarize_a` plus independent checks):
  1049 first-pass raw + 1 retry raw = 1050 primary raw, summary rows 1050, `summary_matches_raw=true`,
  errors=[], extra=[], missing=[], all protocol metadata checks pass (1049 INF + 1 UNKNOWN).
  Resolution raw/summary independently checked (no protocol errors, identical model sizes).
* **Conditional consequence**: **a=22 nonpartial (n2=1..22) excluded computationally**, conditional on the
  tracked H8 normalization certificate, tracked round9 `a≤23 ⇒ k_p≤2` and a22 `n2≤22` bounds, the derived
  Gamma-degree/class-count necessary-condition reduction, its independent audit PASS, OR-Tools CP-SAT
  exactness, primary summary/raw cross-check, and the w4/600 resolution of the single UNKNOWN.
  **Conditional nonpartial lower bound a≥23** (a20 tracked round21, a21 tracked round22, a22 here).
  **General all-trades computational lower bound remains a≥20**: partial-spread a=20, a=21 and a=22
  (n2=0) are still OPEN (tracked round9 partial_a20/partialL_a20, partial_a21/partialL_a21,
  partial_a22/partialL_a22 all UNKNOWN at 90 s/180 s; not rerun here). a=23 nonpartial/partial untouched.
  Rigorous combinatorial lower bound a≥15 unchanged.

## Files

Scripts: `common.py`, `structure.py`, `pattern_model.py`, `run_compact_suite.py`, `audit_compact.py`,
`regress_tracked.py`, `aggregate_results.py` (byte-identical tracked copies), `run_pooled.py`,
`finalize_round23.py`, `aggregate_round23.py`.

Outputs under `output/`:
* `results_summary.json` (top-level task-102 consolidated result), `a22/results_summary.json` (a22 detail).
* `a22/audit_compact.json`, `a22_audit_stdout.log`, `a22_audit_stderr.log` — fresh a22 audit.
* `regression_tracked_a18_a19.json`, `regress_stdout.log`, `regress_stderr.log` — tracked regression.
* `a22/cpsat/c120_w1_p16/` — 1050 primary raw JSONs; `a22/cpsat/c120_w1_p16_summary.json` — final primary
  summary (1049 original INF rows + retried `D1111_23` UNKNOWN); `a22/pool_c120_w1_p16.log` — both attempts.
* `a22/retry/attempt1/` — archived original first-pass `D1111_23.json` (UNKNOWN, solve 119.976) and
  first-pass summary (`total_wall_s=508.33`, 1049 INF + 1 UNKNOWN) and original log.
* `a22/retry/attempt2/` — archived second UNKNOWN raw/summary/log copy of the same-protocol retry.
* `a22/cpsat/c600_w4_p4/D1111_23.json`, `a22/cpsat/c600_w4_p4_summary.json` — resolution run.
* `output/pilot/` — pilot tag `c120_w1_p16_pilot` (24/24 INF incl. `D1111_23` 99.058 s) and
  `pilot_smoke`; excluded from official suite.
* `a22/probes/smoke_a22_D1111_23.json` — serialization smoke.
* `a22/per_case.tsv` (1050 rows: primary status/solve + resolved_by/status/solve), `a22/report_tables.txt`.
* `finalize_stdout.log`, `finalize_stderr.log` (empty), `pool_stdout.log`, `pool_stderr.log` (empty),
  `pool_retry_stdout.log`, `pool_retry_stderr.log`, `resolve_w4_stdout.log`, `resolve_w4_stderr.log`.
* `initial_git_status.txt`, `initial_git_diff_stat.txt` — pre-work snapshot of unrelated tracked tree state.

## Reproduce

From repo root, PowerShell, `PYTHONDONTWRITEBYTECODE=1`:
```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python -B scratch/a22-trade-round23/audit_compact.py --a 22
python -B scratch/a22-trade-round23/regress_tracked.py
python -B scratch/a22-trade-round23/pattern_model.py --a 22 --pattern D1111 --rep 2,3 --workers 1 --seconds 2 --seed 2026122620 --n2-upper 22 --out scratch/a22-trade-round23/output/a22/probes/smoke_a22_D1111_23.json
python -B scratch/a22-trade-round23/run_pooled.py --a 22 --tag c120_w1_p16 --timeout 120 --workers 1 --parallel 16 --seed 2026122620 --n2-upper 22
python -B scratch/a22-trade-round23/run_pooled.py --a 22 --tag c600_w4_p4 --timeout 600 --workers 4 --parallel 4 --seed 2026122620 --n2-upper 22 --only-case D1111:2,3
python -B scratch/a22-trade-round23/finalize_round23.py
```
See `REPORT.md` for protocol, evidence, limitations and exact conditional statements.
