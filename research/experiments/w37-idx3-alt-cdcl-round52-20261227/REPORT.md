# Round52 — direct alternate SAT and CaDiCaL proof attempts on idx3 (sole remaining CP-SAT-unclosed excluded orbit)

## Scope

After Round50 closed all 11 idx15 fixed-MM cases, the only remaining CP-SAT-unclosed
excluded orbit is **idx3** (k=2, mask=5, pairs {0,2}, orbit size 12, weight 12).
Round52 returned to direct SAT on its fixed residual CNF, now using the hardened
root-detached proof pool prepared in the interrupted Round51 attempt.

## Fixed CNF

- Built from tracked `research/experiments/w37-c4-sat-enum-round40-20261227/residual.cnf`
  (SHA256 cf599b0d…cf0dd) + 12 pair-unit clauses for mask 5 / pairs 0,2.
- **361,266 bytes, 372 vars, 20,724 clauses, SHA256
  `2c7520de1b860f4d7c3b9131b5a6716f49f32f3bc7ab2628725ca8ce569d699f`**.
- All seven `fixed.cnf` copies under `alt_sat/` and `cadical/` hash to this value
  (verified after the runs); the manifest records the unit list and upstream hashes.

## Runs (root-detached, started 20:39:21 JST)

Pool `run_pool.py` (worker.py from the Round51 hardened lineage) launched 7 workers;
all used the exact fixed CNF and a 3,100 s solve wall limit.

| lane / solver | config | limit | outcome | wall |
|---|---|---:|---|---:|
| altSAT glucose42 | proof=False | 3100 s | TIMEOUT_SOLVE | 3102.05 s |
| altSAT maplecm | proof=False | 3100 s | TIMEOUT_SOLVE | 3102.07 s |
| altSAT maplesat | proof=False | 3100 s | TIMEOUT_SOLVE | 3102.07 s |
| altSAT mergesat3 | proof=False | 3100 s | TIMEOUT_SOLVE | 3102.07 s |
| CaDiCaL195 proof=True seed=5 | proof tracing | 3100 s | TIMEOUT_SOLVE | 3102.08 s |
| CaDiCaL195 proof=True seed=6 | proof tracing | 3100 s | TIMEOUT_SOLVE | 3102.22 s |
| CaDiCaL195 proof=True seed=7 | proof tracing | 3100 s | TIMEOUT_SOLVE | 3102.34 s |

- AltSAT pool ended 21:31:03 with `TIMEOUT_SOLVE: 4`; CaDiCaL pool ended 21:31:04
  with `TIMEOUT_SOLVE: 3`. No `result.json`, `solved.stage.json`, SAT model, or raw
  proof exists; `get_proof()` was never reached. These are wall-clock timeouts under
  contention (the same window also ran 9 CP-SAT workers), not mathematical negatives.
- No new DRAT certificate and no new exact count; external DRAT coverage remains
  84/104 orbits, weight 3,302/3,948. CP-SAT-reported remains 103/104, weight
  3,936/3,948, only idx3 weight12 open; fixed-MM remains 18/23 INFEASIBLE and 5/23
  UNKNOWN (idx3 MM6,8,10,12,14).

## Notes / honest limitations

- Round51's separate altSAT/cdcl subagents failed with QUOTA before launching actual
  runs (the altSAT directory was empty; cdcl had only scripts); those are **not**
  counted as timeouts. Only the seven Round52 runs above contribute timeout
  observations.
- The Round52 altSAT attempt is distinct from the failed Round50 altSAT orchestrator
  (which crashed on a summary-file PermissionError at 1,048 s and is excluded in
  K3629). The Round52 pool uses append-only event logs and completed cleanly here.
- Scripts used are copied under `scripts/` (worker.py, run_pool.py, build_fixed.py,
  validate_sat.py, common.py, formula_manifest.json). The fixed CNFs and all pool
  logs/events/summaries are preserved in `alt_sat/` and `cadical/`.
