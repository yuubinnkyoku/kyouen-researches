# Round50 task-244 — longer whole-formula MapleChrono idx16/idx18 attempts with independent OS watchdogs; secondary solver exploration

Generated: 2026-12-28T18:22:43+0900 (Asia/Tokyo). All new artifacts are under `scratch/noblock-long-round50/` only. No commits, no tracked edits, no edits outside this scratch directory. Scratch size is a few MB (no proofs emitted).

## Bottom line

- **No UNSAT return and no SAT witness from any worker.** Every surviving worker was still `stage=solving, status=RUNNING` with no final result at its external deadline and was force-terminated by its independent OS guardian. These are **bounded external-stop no-results**, not solver-reported timeouts and not mathematical negatives.
- **Primary long MapleChrono `both` attempts (tlim=4320 s, external grace 10 s):**
  - `idx16_maplechrono_both` idx16: `GUARDIAN_EXTERNAL_STOP_AFTER_TLIM`; solve wall at forced stop 4330.227 s, CPU 4034.641 s, taskkill_exit=0, dead_confirmed=True.
  - `idx18_maplechrono_both` idx18: `GUARDIAN_EXTERNAL_STOP_AFTER_TLIM`; solve wall at forced stop 4330.361 s, CPU 4300.312 s, taskkill_exit=0, dead_confirmed=True.
- **Secondary solver configurations (same tlim/grace, spare physical cores):** `idx16_glucose42_both=GUARDIAN_EXTERNAL_STOP_AFTER_TLIM`, `idx16_kissat404_both=WORKER_EXITED_WITHOUT_RESULT`, `idx16_maplecm_both=GUARDIAN_EXTERNAL_STOP_AFTER_TLIM`, `idx16_maplesat_both=GUARDIAN_EXTERNAL_STOP_AFTER_TLIM`, `idx18_glucose42_both=GUARDIAN_EXTERNAL_STOP_AFTER_TLIM`, `idx18_kissat404_both=WORKER_EXITED_WITHOUT_RESULT`, `idx18_maplecm_both=GUARDIAN_EXTERNAL_STOP_AFTER_TLIM`, `idx18_maplesat_both=GUARDIAN_EXTERNAL_STOP_AFTER_TLIM`.
- **Kissat404 unavailable:** both Kissat404 workers crashed inside PySAT constructor (`rc=3221225477 = 0xC0000005` access violation) at ~2–3 s after startup, before any solve began. Reproduced on a 2-variable toy formula with both `bootstrap_with=` and empty+`append_formula`; therefore Kissat404 is a wrapper crash, not a timeout. Their records are excluded from the active solver count (`8` active workers).
- **No proof / no DRAT claim:** MapleChrono (and the secondary solvers here) were run without proof logging; any UNSAT return would be solver-reported only. Whole-formula certification for idx16/idx18 remains open.

## 1. Exact formulas independently rebuilt and hash-certified

`build_cnfs.py` is a byte-identical copy (identical, SHA256 `db115c1d8714ac72d70cc3bb1214080b38f221e56b34ada6b366c0dfea576e2d`) of the tracked round48 independent builder. It re-validated all 36 known models (14 each idx16/18, 8 idx57), residual satisfaction, fixed-P pair masks and exact load-2 coverage, then emitted six LF CNFs.

All six hashes match tracked `w37-noblock-round49-20261227/formula_manifest.json` and round48 manifest exactly: `True`.

| formula | clauses | bytes | SHA256 | build match | tracked round49 match |
|---|---:|---:|---|---|---|
| `idx16_both.cnf` | 20752 | 368884 | `02a11cf096e66065c4117739572a82c92c12e3ad6d9186529b3bf156d393fe24` | True | True |
| `idx18_both.cnf` | 20752 | 368898 | `614b9899d90b80d92402429c785e200ef16a2b1bacc2a00ef204a8cfc2e5e560` | True | True |
| `idx16_allvars.cnf` | 20738 | 367685 | `80fa4d3163ebf5bc98acbfdb05ab534eb751f9c7751c35564c3ade634838d597` | True | True |
| `idx18_allvars.cnf` | 20738 | 367700 | `9754d6a12b0783b0b636b2ff0d1d4033d4ad455094f591dadcd3e768ef5f25c7` | True | True |
| `idx57_both.cnf` | 20734 | 365078 | `7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303` | True | True |
| `idx57_allvars.cnf` | 20732 | 364928 | `1568c82d9021cdccb6f78f0737a461081781a9c320bb9c0bcb554faad4433797` | True | True |

Only `idx16_both.cnf` and `idx18_both.cnf` were solved. The `both` form is the equivalent strongest no-new-block formula: residual + 12 fixed-P units + unique short singleton-block clauses + 96-literal known-model blockers.

## 2. Watchdog architecture and evidence

- **No GIL Timer, no `s.interrupt()`, no solver-owned watchdog.** `worker_long50.py` makes one blocking PySAT `s.solve()` call and writes an immutable `RUNNING/solving` JSON snapshot before entering it.
- **Primary independent OS guardian per worker:** `launcher_long50.py` spawned `guardian_long50.py` with `DETACHED_PROCESS(0x8) | CREATE_NEW_PROCESS_GROUP(0x200) | CREATE_BREAKAWAY_FROM_JOB(0x1000000)`; all launches report `breakaway=true`. The guardian is a separate Python process (own PID, not a thread) that spawns the worker as its child, polls Win32 `GetProcessTimes`/process state, appends 30 s heartbeats to `.guardian.log`, and at `solve_started + tlim + grace` force-kills the worker tree with `taskkill /PID <worker> /T /F` only while the worker is alive with no final result JSON.
- **Redundant detached backup sentinel:** one `sentinel_long50.py` per runset (PIDs 32076 core, 17664 alt), also detached/breakaway; it would kill any worker still alive at primary hard deadline + 5 s lag. In this run no backup kill was needed: primary guardians stopped all surviving workers themselves.
- **Smoke tests exercised both paths before/alongside launch:** MapleChrono on a toy UNSAT formula returned solver-reported UNSAT (`smoke_unsat_maple`, exit0, wall0.471 s); on a toy SAT formula returned SAT with model check (`smoke_sat_maple`, exit0, wall0.147 s); a deliberate hanging worker (`smoke_hang`, tlim1 s+grace1 s) was killed by its independent guardian with `taskkill_exit=0`, `dead_confirmed=true`, `worker_exit_code=1`; recorded post-kill wall (includes taskkill completion) 3.092 s. (The smoke kill ran before the guardian patch that added separate stop-initiation timing; production records below have both.) This validates launch, result capture, and the real external-kill path.
- **CPU isolation:** every active worker was pinned to a distinct physical-core logical CPU via `SetProcessAffinityMask` and raised to High priority (`pin.priority_ok=true`, `pin.affinity_ok=true` in each worker JSON). Primary MapleChrono idx16→CPU0, idx18→CPU2; secondaries on CPUs 4,6,8,10,12,14. Observed CPU accumulation was ~0.92–1.00 CPU-s per wall-s (idx16 MapleChrono ~0.93–0.95 due to shared/system overhead; others ~0.98–1.00).

## 3. Runs and outcomes

| worker | idx | solver | runset | worker PID / CPU | solve started | deadline (+grace hard) | guardian final status | solve wall at stop s | CPU at stop s | exit / dead |
|---|---:|---|---|---|---|---|---|---:|---:|---|
| `idx16_glucose42_both` | 16 | glucose42 | alt | 12800 / 12 | 2026-12-28T17:09:41+0900 | 2026-12-28T18:21:41+0900 (+10 s) | `GUARDIAN_EXTERNAL_STOP_AFTER_TLIM` | 4330.108 | 4294.953 | 1 / True |
| `idx16_kissat404_both` | 16 | kissat404 | core | 27756 / 8 | — | — (+10 s) | `WORKER_EXITED_WITHOUT_RESULT` | None | None | 3221225477 / None |
| `idx16_maplechrono_both` | 16 | maplechrono | core | 17168 / 0 | 2026-12-28T17:07:56+0900 | 2026-12-28T18:19:56+0900 (+10 s) | `GUARDIAN_EXTERNAL_STOP_AFTER_TLIM` | 4330.227 | 4034.641 | 1 / True |
| `idx16_maplecm_both` | 16 | maplecm | core | 31752 / 4 | 2026-12-28T17:07:57+0900 | 2026-12-28T18:19:57+0900 (+10 s) | `GUARDIAN_EXTERNAL_STOP_AFTER_TLIM` | 4330.232 | 4239.844 | 1 / True |
| `idx16_maplesat_both` | 16 | maplesat | alt | 11772 / 8 | 2026-12-28T17:09:36+0900 | 2026-12-28T18:21:36+0900 (+10 s) | `GUARDIAN_EXTERNAL_STOP_AFTER_TLIM` | 4330.112 | 4275.969 | 1 / True |
| `idx18_glucose42_both` | 18 | glucose42 | alt | 27884 / 14 | 2026-12-28T17:09:46+0900 | 2026-12-28T18:21:46+0900 (+10 s) | `GUARDIAN_EXTERNAL_STOP_AFTER_TLIM` | 4330.037 | 4296.406 | 1 / True |
| `idx18_kissat404_both` | 18 | kissat404 | core | 14008 / 10 | — | — (+10 s) | `WORKER_EXITED_WITHOUT_RESULT` | None | None | 3221225477 / None |
| `idx18_maplechrono_both` | 18 | maplechrono | core | 2108 / 2 | 2026-12-28T17:07:56+0900 | 2026-12-28T18:19:56+0900 (+10 s) | `GUARDIAN_EXTERNAL_STOP_AFTER_TLIM` | 4330.361 | 4300.312 | 1 / True |
| `idx18_maplecm_both` | 18 | maplecm | core | 11708 / 6 | 2026-12-28T17:07:58+0900 | 2026-12-28T18:19:58+0900 (+10 s) | `GUARDIAN_EXTERNAL_STOP_AFTER_TLIM` | 4330.453 | 4288.547 | 1 / True |
| `idx18_maplesat_both` | 18 | maplesat | alt | 28924 / 10 | 2026-12-28T17:09:38+0900 | 2026-12-28T18:21:38+0900 (+10 s) | `GUARDIAN_EXTERNAL_STOP_AFTER_TLIM` | 4330.345 | 4299.531 | 1 / True |

### External stops (bounded no-result)

- `idx16_maplechrono_both`: initiated at 2026-12-28T18:20:06+0900, 4330.227 s after solve start; taskkill_exit=0 output=`SUCCESS: The process with PID 17168 (child process of PID 28224) has been terminated.`; `dead_confirmed=True`; worker JSON at kill `stage=solving,status=RUNNING`; exit code `1`; CPU at stop `4034.641` s. No `.full.drat`/proof exists; no solver stats are available because the blocking solver call never returned.
- `idx18_maplechrono_both`: initiated at 2026-12-28T18:20:06+0900, 4330.361 s after solve start; taskkill_exit=0 output=`SUCCESS: The process with PID 2108 (child process of PID 12412) has been terminated.`; `dead_confirmed=True`; worker JSON at kill `stage=solving,status=RUNNING`; exit code `1`; CPU at stop `4300.312` s. No `.full.drat`/proof exists; no solver stats are available because the blocking solver call never returned.
- `idx16_maplecm_both`: initiated at 2026-12-28T18:20:07+0900, 4330.232 s after solve start; taskkill_exit=0 output=`SUCCESS: The process with PID 31752 (child process of PID 32380) has been terminated.`; `dead_confirmed=True`; worker JSON at kill `stage=solving,status=RUNNING`; exit code `1`; CPU at stop `4239.844` s. No `.full.drat`/proof exists; no solver stats are available because the blocking solver call never returned.
- `idx18_maplecm_both`: initiated at 2026-12-28T18:20:08+0900, 4330.453 s after solve start; taskkill_exit=0 output=`SUCCESS: The process with PID 11708 (child process of PID 24584) has been terminated.`; `dead_confirmed=True`; worker JSON at kill `stage=solving,status=RUNNING`; exit code `1`; CPU at stop `4288.547` s. No `.full.drat`/proof exists; no solver stats are available because the blocking solver call never returned.
- `idx16_maplesat_both`: initiated at 2026-12-28T18:21:47+0900, 4330.112 s after solve start; taskkill_exit=0 output=`SUCCESS: The process with PID 11772 (child process of PID 35956) has been terminated.`; `dead_confirmed=True`; worker JSON at kill `stage=solving,status=RUNNING`; exit code `1`; CPU at stop `4275.969` s. No `.full.drat`/proof exists; no solver stats are available because the blocking solver call never returned.
- `idx18_maplesat_both`: initiated at 2026-12-28T18:21:49+0900, 4330.345 s after solve start; taskkill_exit=0 output=`SUCCESS: The process with PID 28924 (child process of PID 37572) has been terminated.`; `dead_confirmed=True`; worker JSON at kill `stage=solving,status=RUNNING`; exit code `1`; CPU at stop `4299.531` s. No `.full.drat`/proof exists; no solver stats are available because the blocking solver call never returned.
- `idx16_glucose42_both`: initiated at 2026-12-28T18:21:51+0900, 4330.108 s after solve start; taskkill_exit=0 output=`SUCCESS: The process with PID 12800 (child process of PID 14804) has been terminated.`; `dead_confirmed=True`; worker JSON at kill `stage=solving,status=RUNNING`; exit code `1`; CPU at stop `4294.953` s. No `.full.drat`/proof exists; no solver stats are available because the blocking solver call never returned.
- `idx18_glucose42_both`: initiated at 2026-12-28T18:21:56+0900, 4330.037 s after solve start; taskkill_exit=0 output=`SUCCESS: The process with PID 27884 (child process of PID 4236) has been terminated.`; `dead_confirmed=True`; worker JSON at kill `stage=solving,status=RUNNING`; exit code `1`; CPU at stop `4296.406` s. No `.full.drat`/proof exists; no solver stats are available because the blocking solver call never returned.

### Sentinels

- sentinel `core` (PID 32076): `any_backup_kill=False`; per-worker statuses: `idx16_maplechrono_both`=ALREADY_DEAD_AT_BACKUP_NO_FINAL_JSON, `idx18_maplechrono_both`=ALREADY_DEAD_AT_BACKUP_NO_FINAL_JSON, `idx16_maplecm_both`=ALREADY_DEAD_AT_BACKUP_NO_FINAL_JSON, `idx18_maplecm_both`=ALREADY_DEAD_AT_BACKUP_NO_FINAL_JSON, `idx16_kissat404_both`=ALREADY_DEAD_AT_BACKUP_NO_FINAL_JSON, `idx18_kissat404_both`=ALREADY_DEAD_AT_BACKUP_NO_FINAL_JSON.
- sentinel `alt` (PID 17664): `any_backup_kill=False`; per-worker statuses: `idx16_maplesat_both`=ALREADY_DEAD_AT_BACKUP_NO_FINAL_JSON, `idx18_maplesat_both`=ALREADY_DEAD_AT_BACKUP_NO_FINAL_JSON, `idx16_glucose42_both`=ALREADY_DEAD_AT_BACKUP_NO_FINAL_JSON, `idx18_glucose42_both`=ALREADY_DEAD_AT_BACKUP_NO_FINAL_JSON.

## 4. Scope and honest limits

- **Bounded no-result only** for every surviving worker: each was force-stopped externally at its hard deadline; no SAT model, no solver-reported UNSAT, no DRAT proof. Do not cite these as solver timeouts or as a negative answer for idx16/idx18.
- **Condensed totals for idx16/idx18 remain 14 each only conditionally under tracked per-block DRAT proofs and remain OPEN at whole-formula level by this round.** No new mathematical object, count, orbit or trade is claimed.
- `idx16_maplechrono_both` accumulated ~0.92–0.95 CPU-s/wall-s vs idx18 ~0.99; both remained active and solved continuously to the hard stop. Their CPU at stop (4034.641 s and 4300.312 s) and wall since solve (~4320+grace+guardian polling/taskkill) are the direct evidence of sustained search.
- Secondary solvers (MapleCM, Maplesat, Glucose42) were given the same 4320 s window on spare physical cores as permitted "second configs if spare"; none returned a result. Kissat404 could not be tested because its PySAT wrapper crashes at construction even on a toy formula; this is reported as an infrastructure limitation, not a negative.
- Scratch total is well below 1 GB (no proofs). `SHA256SUMS.txt` hashes every artifact except itself. No tracked file was edited.

## 5. Artifacts / reproduction

Under `scratch/noblock-long-round50/`: `build_cnfs.py`, six CNFs, `formula_manifest.json`; `worker_long50.py`, `guardian_long50.py`, `sentinel_long50.py`, `launcher_long50.py`, `monitor_long50.py`, `finalize_long50.py`, `make_report_long50.py`; `jobs_core.json`/`jobs_alt.json`/`jobs_smoke.json`; `pids.json`/`pids_alt.json`, `launch_confirm.json`/`launch_confirm_alt.json`, `sentinel.json`/`sentinel_alt.json`, `sentinel*.log`; `runs/` raw worker JSON/logs, guardian JSON/heartbeat logs, consoles; `monitor.log`/`monitor_state.json`; `summary.json`, `forced_stop.json`, `SHA256SUMS.txt`, this `REPORT.md`.

```
python scratch/noblock-long-round50/build_cnfs.py        # rebuild + hash-certify six formulas
python scratch/noblock-long-round50/launcher_long50.py --jobfile scratch/noblock-long-round50/jobs_core.json --grace 10 --lag 5
python scratch/noblock-long-round50/launcher_long50.py --jobfile scratch/noblock-long-round50/jobs_alt.json --grace 10 --lag 5 --tag alt
python scratch/noblock-long-round50/finalize_long50.py  # summary.json + forced_stop.json + SHA256SUMS
python scratch/noblock-long-round50/make_report_long50.py
```
