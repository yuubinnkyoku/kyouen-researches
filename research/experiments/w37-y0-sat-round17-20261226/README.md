# scratch/y0-sat-round17 — fixed-Y0 disjoint 2-cover: dedicated longer SAT portfolio (round17)

Gitignored scratch only. **No tracked edits, no commits, no pushed files.**
Only this NEW directory `scratch/y0-sat-round17/` was written (total ~0.34 MB, far below 200 MB).
References read-only: tracked `research/experiments/w37-y0-sat-round16-20261226/` (scripts/data copied byte-identically where noted) and tracked round15.

**Outcome: UNKNOWN / bounded wall-clock timeout. No SAT model, no UNSAT certificate/proof, no witness.**
The final dedicated run (tag `r17`) started 2026-12-26 20:00:52 JST with a 790 s wall budget and was externally killed at 20:14:02–03 JST (elapsed 790.81 s). All **16 active single-thread CaDiCaL195 workers** returned no result before the deadline and were recorded `TIMEOUT` (UNKNOWN, not UNSAT): **all 15 plain point-0 cube partition jobs + full-instance `sb2_cad195_pp_default`**. The 8 queued symmetry-broken backup arms were `NOT_STARTED`. See `REPORT.md` and `final_summary.json`.

Earlier in the same round, attempt1 was aborted at 234.88 s by a launcher telemetry `PermissionError` (all 16 workers were still killed cleanly, no solver result); attempt2 ran briefly and was stopped to reset the hard deadline to 20:14. Both are archived under `attempt1_r17_aborted/` and `attempt2_deadline_reset/`; the bug was fixed before the final run. Details in `REPORT.md` §4.

## 1. Problem and instance

Exact residual problem unchanged from round15/16, rebuilt only from tracked audited inputs:

- `Y0` = 100 isotropic lines of `W(3,7)`; every point on exactly 2 `Y0` lines.
- 300 free lines; every point on 6 free lines; every plane `p^perp` has 6 free + 2 `Y0` lines.
- Find `Z` = 100 free lines such that every point lies on exactly 2 of them (`Y0 ∪ Z` is a 200-line m=4 cover, i.e. a line-side 2-cover disjoint from `Y0`).
- Compact direct CNF for `Z`: **300 variables**, each of 800 rows (400 points + 400 planes) is exactly-2-of-6 (20 negative triples + 6 positive 5-clauses = 26 clauses). **point+plane: 20,800 clauses**. A point-0 cube adds 6 unit clauses (+6 literal per pair) = **20,806 clauses**, still 300 variables. Full-instance SB2 adds 480 prefix auxiliaries + 2,820 lex-leader clauses = **780 variables / 23,620 clauses**.

`instance.json`, `solve_one.py`, `stab_analysis.json` are byte-identical copies from tracked round16 (`instance.json` SHA-256 prefix `91226E9C26B3C7B1…`, identical to tracked round15 too). The round16 independent audit of the encodings and of the exact stabilizer symmetry break is referenced, not redone here.

## 2. Hardware and actual host contention

`Get-CimInstance Win32_Processor`: **AMD Ryzen 7 5800HS, 8 physical cores / 16 logical processors**. The round17 plan expected little contention, but other round17 teammates ran CPU-heavy work during the first half of our window:

| time (JST) | observation |
|---|---|
| 19:55:51 (attempt1) | total host **15.93 / 16 logical CPU-s busy (99.6%)**; 4 multithreaded `python` a17 jobs (PIDs 30944/30968/7932/29900) used ~7.45 cores; `quotient_search` workers also active. Our 16 workers averaged only **0.311 CPU-s per wall-s**. |
| 19:58:34 (between attempts) | other workloads alone used 12.78 logical CPU-s/s: a17 python PID 30944 3.78 cores, **eight `quotient_search` processes at 0.92–0.96 cores each** (bfixed scratch), plus desktop/OS. |
| 20:02:57 (final run) | our 16 workers together held **6.53 logical CPU-s/s** (794.3 CPU-s / 121.7 s); seven `quotient_search` processes still running. |
| 20:06:47 (final run) | our workers together held **9.17 logical CPU-s/s** (3,239.5 CPU-s / 353.3 s); `quotient_search` had exited; only one other ~83 MB python process noted. |
| 20:14:02 (final kill) | over the full final run our 16 workers averaged **0.667 CPU-s per wall-s each** (aggregate **10.67 logical CPU-s/s**); per-worker CPU 503.64–545.47 s. |

The host was therefore **not** exclusively ours for roughly the first 5 minutes; throughput improved substantially once a17 and bfixed workers exited. Sampled CPU seconds count per-logical-processor time, so 16 hyperthreaded workers can aggregate above 8 CPU-s/s.

## 3. Portfolio actually launched (final run, tag `r17`)

Config: `configs_r17.json` (24 jobs: 16 active slots + 8 queued). `max_parallel=16`, wall **790 s**, started **20:00:52.3 JST**, deadline **20:14:02.3 JST**, all 16 slots filled at +0.6 s. `run_portfolio.py` is the fixed version described in §4; `solve_one.py` is byte-identical to round16.

**Active (16):**

- **All 15 plain point-0 cubes** `cube195_p0_ab`, `(a,b)` over all 15 pairs of the six free lines through point 0: CaDiCaL195, point+plane CNF, no SB, no permutations/configure. They form a complete disjoint partition of all assignments (every solution chooses exactly one pair at point0), so UNSAT of all 15 would decide the residual negatively; none finished, so no UNSAT conclusion follows. **No cube uses SB** (SB is not valid inside a non-G-invariant cube).
- **`sb2_cad195_pp_default`** as the 16th active slot: full-instance CaDiCaL195, point+plane, exact lex-min SB2 on 32 bits / two regular free-line orbits under the 15 nonidentity elements of `Stab(Y0)` (480 aux vars, 2,820 SB clauses), unmodified default solver configuration. It is equisatisfiable with the full residual formula and needs no reconstruction.

**Queued, never started (8):** `sb2_cad195_pp_seeded`, `sb2_cad195_pp_seeded2`, `sb2_cad195_pp_rnd3`, `sb3_cad195_pp_default`, `sb2_cad195_po_default`, `sb2_cad300_pp_default`, `sb2_glucose42_pp_rnd`, `sb2_maplechrono_pp_rnd` — stable round16 arms (the crashing cadical300+configure+randomization arm was deliberately omitted). They would launch only in a slot freed by an early-finishing cube; no cube ever finished.

## 4. External kill and launcher hardening

- Each worker is an independent single-thread subprocess (Python/PySAT CaDiCaL195); `run_portfolio.py` polls every 0.2 s, updates `active_pids_r17.txt`/`status_r17.json`, samples per-process Win32 user+kernel CPU and working set via `GetProcessTimes`/`GetProcessMemoryInfo` every 10 s, and samples again immediately before kill at deadline. Workers then receive `proc.kill()`, are waited, and a `results/<id>.json` timeout record is written (`status: TIMEOUT`, sample).
- `watchdog_r17.py` is an independent guardian process: it exits normally on launcher `done_r17.flag`; if the launcher disappears or hangs past deadline+12 s it terminates every PID in the launcher's active list. Final log shows `DONE_FLAG_NORMAL`; no watchdog action needed.
- **Attempt1 bug (fixed):** at 19:58:12 the launcher itself raised `PermissionError: [WinError 5]` replacing `status_r17.json.tmp -> status_r17.json` while an external status read briefly held the destination open. Exception handler `finally` sampled and killed all 16 workers at 19:58:12–14 (elapsed 234.88 s; all `KILLED_LAUNCHER_FINALLY`, no solver result; watchdog rc 0). Fix: `atomic_write` now retries the replace with a unique temp name and falls back to a direct in-place write; telemetry `write_status` is additionally wrapped so it can never abort the portfolio. Final run had `launcher_error: null`.
- **Deadline reset:** attempted relaunch at 19:59:31 with wall 1050 s was stopped at 20:00:44 via `taskkill /PID launcher /T /F` (launcher+watchdog+16 workers; verified none remained) so the final run could obey the lead's 20:14 JST hard deadline. Final launch at 20:00:52 with wall 790 s ended 20:14:02–03.

## 5. Commands (PowerShell, from repo root)

```powershell
cd scratch/y0-sat-round17
python make_configs_r17.py                         # writes configs_r17.json (24 jobs)
python -m py_compile run_portfolio.py watchdog_r17.py finalize_r17.py verify_witness_r17.py
python solve_one.py --config configs_r17.json --id cube195_p0_01 --budget 2000 --out calib/cube195_p0_01_b2000.json
python solve_one.py --config configs_r17.json --id sb2_cad195_pp_default --budget 2000 --out calib/sb2_cad195_pp_default_b2000.json
python run_portfolio.py --config configs_r17.json --wall 790 --max-parallel 16 --tag r17 --sample-every 10 --heartbeat 30
python verify_witness_r17.py                       # independent geometry check; witness_count 0 here
python finalize_r17.py                             # writes final_summary.json
```

Calibration (2,000-conflict budget): cube `BUDGET_EXHAUSTED`, 2,002 conflicts, 0.325 s solve wall; SB2 default `BUDGET_EXHAUSTED`, 2,001 conflicts, 0.329 s solve wall — both start normally. A 6 s dry run with 2 workers exercised launcher sampling/timeout records/watchdog (`dryrun/`).

## 6. Files

- Source: `solve_one.py` (byte-identical round16 copy), `run_portfolio.py` (fixed launcher), `watchdog_r17.py`, `make_configs_r17.py`, `finalize_r17.py`, `verify_witness_r17.py`, `instance.json`, `stab_analysis.json`, `build_audit_r16_reference.json`.
- Final run: `configs_r17.json`, `launcher_r17.out`, `launcher_meta_r17.json`, `status_r17.json`, `summary_r17.json`, `results/*.json` (16 TIMEOUT records), `logs/*.out|err` (all 0 bytes; PySAT emits stats only at return), `watchdog_r17.log`, `active_pids_r17.txt` (empty), `done_r17.flag`, `witness_independent_verification.json`, `final_summary.json`, `REPORT.md`, `README.md`.
- Calibration/dry: `calib/*.json`, `dryrun/`.
- Aborted attempts: `attempt1_r17_aborted/` (summary with per-worker CPU samples at clean kill), `attempt2_deadline_reset/` (partial launcher log/meta).
- `final_summary.json` includes final 24-job rows, timeout aggregates, aborted-attempt records, and independent witness verification.
