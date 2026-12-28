# Round50 task-242 — alternate SAT solvers on final idx3 / idx15

Status: **INCOMPLETE — infrastructure abort at 1048.0 s wall; no solver result, no UNSAT,
no SAT, no proof, and no 3200 s timeout observation.** Updated 2026-12-28 18:12 JST
(well after the 18:05 hard deadline).

## Bottom line

- **No UNSAT, no SAT, no proof.** The six workers never returned from `solve()`.
- The first (and only) pool started **17:06:59 JST** and its orchestrator aborted at
  **17:24:27 JST, wall 1047.998 s**, because a read-only monitoring poll by this
  agent raced with the orchestrator's non-retrying `os.replace()` of
  `summary_live.json` (`PermissionError: [WinError 5]`). The exception handler then
  killed all six worker processes. This is **not** a tlim wall timeout and must not
  be counted as one.
- All six workers were verified computing normally before the abort: at 17:08:47 JST
  each had ~95.8–97.2 cumulative CPU-s, RSS 41.9–46.0 MB, and all `worker.log`s ended
  at `SOLVE_CALL_START`. No `result.json`, `sat_model.json`, or `validation.json`
  exists in any job directory.
- Tool-call/telemetry gaps then consumed the remaining wall until after **18:05 JST**,
  so the planned hardened relaunch was not possible within the deadline. No second
  attempt was launched; no solver processes were left running (all original PIDs gone
  when checked at 17:49:56 JST).

## 1. Exact fixed CNFs — rebuilt and independently audited

Sources (read-only tracked):
- `research/experiments/w37-c4-sat-enum-round40-20261227/residual.cnf`, SHA-256
  `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd`, 381,906 B,
  CRLF, header `p cnf 372 20712`, 20,712 non-unit clauses.
- `research/experiments/w37-final2-cdcl-round49-20261227/formula_manifest.json` (and
  round48 manifest) for target units/hashes.

Reconstruction in `audit_inputs.py`: split residual on CRLF, keep the 20,712 non-unit
clauses in original order, emit LF, change header to `p cnf 372 20724`, and **prepend**
the 12 zero-terminated pair-variable unit clauses immediately after the header.
(Units at the end give the right byte count but the wrong hash; prepending matches.)

| idx | k | mask | pairs | selected lines | SHA-256 | bytes |
|---:|---:|---:|---|---|---|---:|
| 3 | 2 | 5 | 0,2 | 11, 34 | `2c7520de1b860f4d7c3b9131b5a6716f49f32f3bc7ab2628725ca8ce569d699f` | 361266 |
| 15 | 3 | 69 | 0,2,6 | 11, 34, 63 | `f5d97cd98817b185d7fe29babe3184598f35d1ab087aee13cdeb4746f9f7d97e` | 361265 |

Both rebuilt files are **byte-identical to expected hashes**. `audit_inputs.json`
records: 12 units + 20,712 non-unit clauses each; non-units equal tracked residual in
order; LF only (0 CR bytes); rebuilt byte identical.

idx3 units: `4 -8 20 -23 -35 -41 -49 -111 -172 -234 -248 -365`
idx15 units: `4 -8 20 -23 -35 -41 49 -111 -172 -234 -248 -365`

Worker-side `read_cnf` also re-hashed each file before solving, and all six
`worker.log`s show `CNF_VERIFIED` with the expected hash/size then `SOLVE_CALL_START`.

## 2. Attempt 1 — jobs, processes, observed computing

Detached via WMI `cmd /c scratch/alt-sat-round50/launch.cmd` -> orchestrator pid
36632 (WMI returned cmd pid 12508, ReturnValue 0). Started 17:06:59.109 JST.

| job | idx | solver | config | worker PID | tlim | outcome |
|---|---:|---|---|---:|---:|---|
| idx003_glucose42 | 3 | glucose42 | `{}` default | 35208 | 3200 | aborted at pool wall 1048 s, no result |
| idx003_maplecm | 3 | maplecm | `{}` default | 37008 | 3200 | aborted, no result |
| idx003_mergesat3 | 3 | mergesat3 | `{}` default | 33804 | 3200 | aborted, no result |
| idx015_glucose42 | 15 | glucose42 | `{}` default | 19576 | 3200 | aborted, no result |
| idx015_maplesat | 15 | maplesat | `{}` default | 37112 | 3200 | aborted, no result |
| idx015_mergesat3 | 15 | mergesat3 | `{}` default | 2800 | 3200 | aborted, no result |

Last independent process telemetry at 17:08:47 JST (about 108 s after launch):
each worker cumulative CPU ~95.8–97.2 s and working set ~41.9–46.0 MB; all six
running at close to one core each. Orchestrator heartbeats from 17:06:59 through
17:24:26 JST show `active=6/6` and all six `RUNNING` every 15 s, with no RESULT or
CRASH line. At 17:49:56 JST all worker PIDs and orchestrator PID were gone; no
`result.json`, `sat_model.json`, or `validation.json` was ever written.

Artifacts preserved from attempt 1: `attempt1_runs/<job>/{started.json,worker.log}`,
`attempt1_orchestrator_events.log`, `attempt1_orchestrator_console.log`,
`attempt1_pool_start.json`, `attempt1_summary_live.json`. The raw orchestrator
summary with misleading live count `{"RUNNING":6}` is preserved as
`attempt1_machine_summary_RAW.json`; authoritative interpretation is
`summary.json` (`ABORTED_ORCHESTRATOR_ERROR`, 0 solved).

## 3. Failure cause and honest limits

`orchestrator.py` wrote periodic live snapshots via write-temp + `os.replace()` with
no retry. This agent's `wait_result.py` read-only poll opened `summary_live.json`
every 0.5 s. At 17:24:26 JST `os.replace(tmp, summary_live.json)` raised
`PermissionError: [WinError 5]`; the top-level exception handler logged
`ORCHESTRATOR_EXCEPTION`, killed every still-running worker, and exited. The
underlying solver processes had not returned; their in-memory search state was
discarded. No solver status, conflict count, proof trace, or timeout is available.

Therefore this lane contributes **zero** UNSAT/SAT conclusions and **zero** valid
tlim3200 timeout observations. idx3 and idx15 remain UNKNOWN/open from this lane's
perspective. Do not cite this run as independent solver evidence or as a bounded
full-length negative. The only positive evidence is input reconstruction/audit and
solver-binding sanity.

What would be needed for a retry (not performed): retry `os.replace` on
`PermissionError` with backoff or use an append-only telemetry log; never kill
workers on a telemetry-write failure; do not concurrently open a shared snapshot
from another process. A remaining-time relaunch was impossible once the hard
deadline had passed.

## 4. Controls / sanity (not orbit results)

`solver_sanity.json`: PySAT 1.9.dev27 on system Python 3.12.13. Each of glucose42,
maplecm, maplesat, mergesat3 returned SAT on tiny `[[1,2],[-1,2],[1,-2]]` with model
`[1,2]`, and UNSAT on tiny `[[1],[-1]]`, with `use_timer=True`.

`audit_inputs.json` also exercises the SAT validation path on known catalogue mask
O1 (`generated_raw_masks.tsv`): reconstructed full assignment gives 96 residual /
100 distinct lines, loads `{2:400}`, residual loads equal demand, 0 false non-unit
residual clauses, full mask exact-matches O1. Against the fixed idx3 target it is
correctly rejected only on its 3 pair-unit literals / pair pattern 16 vs target 5
(O1 is not an idx3-pattern completion). No SAT model from these runs existed to
validate; `worker.validate_sat_model` (adapted from tracked round45
`validate_solution.py`) is ready for a future SAT: it checks all fixed-CNF clauses,
100 distinct lines, loads all 2, target pair pattern, and classifies against the
37,296-mask known catalogue.

## 5. Files under scratch/alt-sat-round50 (gitignored, ~1 MB)

- `REPORT.md`, `summary.json`, `formula_manifest.json`, `audit_inputs.json`,
  `audit_inputs.py`, `audit_stdout.txt`, `solver_sanity.json`.
- `fixed/idx003/fixed.cnf`, `fixed/idx015/fixed.cnf` (exact hashes above).
- `worker.py` (final SHA-256 `5c89666b…783e41`; running attempt1 workers had loaded
  the launch version, which differs only in two extra diagnostic counter fields
  added to validation), `orchestrator.py`, `jobs.json`, `launch.cmd`,
  `wait_result.py`.
- `pool_start.json`, `summary_live.json`, `orchestrator_events.log`,
  `orchestrator_console.log`, `ALERT` absent, `POOL_ERROR.txt` traceback.
- `attempt1_*` preserved evidence listed above; live `runs/` directories contain
  only `started.json` and `worker.log`.

No tracked files edited; no commits/pushes performed.
