# Round48 operational incident — lost first-wave results (post-solve instrumentation bug)

**These runs produced NO recorded status/branches/conflicts/time and must not be cited as evidence.**

- `run_case.py` as launched at 14:06:09 JST built the correct enh2+r47new model and ran CP-SAT, but after `solver.Solve(model)` returned it evaluated `solver.DeterministicTime()`, which does not exist in OR-Tools 9.15 (`CpSolver` has `deterministic_time`, not `DeterministicTime`). The exception occurred while constructing the output dict, before any result JSON or status line was written.
- Consequently **all 8 seed1 baseline runs launched 14:06:09** (idx3 MM4/6/8/10/12/14, idx15 MM7/9; tlim1500) crashed at 14:31:13–16, and **the queued seed1 baseline idx15 MM13**, launched at 14:31:14 with tlim1296, crashed at 14:52:57.
- `manager.py` read a missing result file, logged `ERROR reading ... (exit=1)`, and treated the crash as an UNKNOWN-like outcome, enqueueing alternate seeds. **7 seed2 retry runs** (tlim1000, launched 14:31:14–16) crashed identically at 14:48:01–05. Manager then launched 7 short seed3 runs with tlim284–289 at 14:48:01–05 (before the file patch was visible to newly spawned children? see below); they also crashed at 14:53:00–03. The 9th (idx15 MM7 seed3) and later seed2 idx15 MM13/seed4 retries were skipped for insufficient remaining time.
- Exact evidence: `logs/r48_*.log` — **23 old logs**, every one (`23/23`) contains the `AttributeError: 'CpSolver' object has no attribute 'DeterministicTime'` traceback; `manager.log` rows are all `ERROR reading ... (exit=1)`; `manager_summary.json` has `results={}` and empty attempts (overwritten by manager2 at the end); `results/` has zero `r48_*.json`.
- The file was patched at about 14:48 (remove `DeterministicTime`, use `getattr(solver, 'deterministic_time', None)`, cast counts to int, fix values keys), but every already-running child had loaded the old code and could not be fixed retroactively. The manager's 14:53 seed3 relaunches also crashed; the patch only took effect for runs launched afterward.

## Recovery

- Smoke test after patch: `run_case.py 3 0 30 9 selftest_idx3_MM0_enh2r47new 1 enh2+r47new 1` -> **INFEASIBLE 4.148 s, branches 6431, conflicts 132**, JSON written (`results/selftest_idx3_MM0_enh2r47new.json`).
- `manager2.py` launched at **14:56:32 JST**: all **9** remaining subcases as concurrent single-worker seed1 baselines, nominal/actual tlim **900 s**, deadline 15:12:05. New tags `r48b_*`; evidence in `manager2.log`, `logs/r48b_*.log`, `results/r48b_*.json`, `manager_summary.json`. Only these patched runs are reported data.
- Consequence: the planned 1500 s baseline / 1000 s retry portfolio was not delivered. This round's actual long-run evidence is the 900 s seed1 baselines (plus any early-freed alternate-seed retries allowed by the extended deadline). The valid model/soundness verification is unaffected.
