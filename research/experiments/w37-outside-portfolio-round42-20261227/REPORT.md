# Round42 — full 286-orbit-blocked outside-known SAT portfolio with proof tracing

Task: **task-202** (Round42 follow-up to K3584 / round41).
All new files are under `scratch/outside-portfolio-round42/`; **no commits and no tracked edits** by this worker.

## 0. Headline (honest, bounded, stopped early)

- **Bounded negative: 0 SAT models outside the 286-orbit known census, 0 UNSAT, 0 DRAT proofs, 0 classifier alerts/anomalies.**
- Built and independently audited the requested full formula: **372 vars, 20,712 residual clauses + 37,296 known-member blocking clauses = 58,008 clauses**.
- Ran a broader multi-family native/PySAT portfolio: **19 worker processes started** (18 main workers `w01..w18`, plus fallback `w19` replacing crashed Kissat). Families: CaDiCaL300/195/153/103, Glucose42/4, MapleChrono/CM/Maplesat, Mergesat3, Lingeling, Minisat22, Kissat404.
- **Portfolio was force-stopped at 08:26:29.348 JST at lead's urgent request** to free CPUs for the time-sensitive DRAT target8 run. Planned stop was 08:40:35; actual run window **08:01:35.397 -> 08:26:29.348 JST = 1,493.951 s (24.899 min)**. It is therefore a shorter-than-requested bounded negative, not a 40–45 min run.
- **No completeness claim, no UNSAT claim.** The full286-block formula's satisfiability remains open after this bounded portfolio. Absence of a model here is not proof that none exists.
- **w18 Kissat404 crashed** with Windows exception `3221225477 = 0xC0000005` (access violation) shortly after `SOLVE_START_UNBOUNDED`, at elapsed ~20.36 s (12.827 s after its own start); stderr empty. Fallback **w19 CaDiCaL300 proof** was launched at ~08:04:15 and ran normally until the stop.
- No alerts, no `solutions/SAT_*.json`, no `proofs/*.drat`; `alerts/`, `proofs/`, `solutions/` are empty.

## 1. Formula construction and independent audit (`build_cnf_full.py` -> `build_audit.json`, `full286_meta.json`)

Inputs (tracked, read-only):
- `research/experiments/w37-c4-sat-enum-round40-20261227/residual.cnf` + `cnf_meta.json`: 372 residual candidate variables, 20,712 point-demand clauses (built and audited in round40 from anchor round37 `anchor_stats.json`).
- `research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv` (37,296 raw anchored completions) and `generated_orbits.tsv` (286 H-orbit reps).

Built artifact **`full286.cnf`**:
- Header `p cnf 372 58008`; residual clauses copied verbatim from tracked CNF (SHA verified against `cnf_meta.json`: `cf599b0d...0edcf0dd`), followed by 37,296 blocking clauses, one per known raw member, each a 96-literal negative clause `[-v for v in selected residual vars]`.
- **SHA-256 `c612d95ab858a14d5db508ec44d467b7f79686480c8d394cf64ee20896093afe`, 17,496,621 bytes.**
- Independent audit PASS:
  - 37,296 raw masks unique; label counts O1 3,708, O2 3,708, O3 2,628, O4 12,312, O5 2,628, O6 12,312.
  - 286 reps; H-orbit weight histogram 144:238, 72:36, 36:12; stabilizer histogram 1:238, 2:36, 4:12.
  - Every one of 37,296 masks re-evaluated from tracked 400 line geometry: 100 lines, all 4 anchor lines, every one of 400 points load exactly 2; bijection to 96 residual vars; every block clause is exactly the negatives of those 96 vars.
  - Residual-clause semantics checked on members incl. Y0; Y0 is a blocked member.
  - 58,008 = 20,712 + 37,296.

### Soundness controls (`controls.py` -> `controls_result.json`)
CaDiCaL195 used only as a quick control solver:
- **A** residual-only + assumptions fixing all 372 vars to Y0: **SAT**, 0 conflicts, Y0 model satisfies all residual clauses.
- **B** full 58,008-clause formula + same Y0 assumptions: **UNSAT**, 1 conflict — the Y0 block clause is present and correctly mapped.
- **C** residual-only + Y0 phase hints, no assumptions: **SAT**, selects exactly Y0's 96 residual vars, all clauses satisfied.
- **D** full formula with **exactly the one Y0 blocking clause removed** (58,007 clauses) + Y0 phase hints: **SAT**, model exactly Y0, satisfies all remaining 58,007 clauses, falsifies the removed block. This is the remove-one-known-block control requested by the task: blocking is not vacuous and a known model is recoverable when its block is removed.
- Note: an initial control-check formula in `debug_controlA.py` had a sign-membership bug in the test harness only; corrected semantic evaluation in `controls.py`/controls_result.json is the authoritative control. No CNF/build bug.

## 2. Portfolio design and exact outcomes

Manager `manager.py` launched `w01..w18` at 08:01:35–40 with per-worker logs/events. `w19` (fallback) was launched separately after w18 crashed. All workers independently loaded the same SHA-verified `full286.cnf`, set phases where wrapper supported it, and emitted JSONL events. CaDiCaL workers ran **chunked** (`conf_budget` + `solve_limited`) for periodic checkpoints; other families ran **unbounded** because their wrappers expose no mid-solve conflict count.

Stop detail: lead requested immediate stop at ~08:25 JST; I parsed only our own worker PIDs from `events/*.jsonl` and force-terminated them with `Stop-Process -Force` at **08:26:29.348 JST**. The manager process was also terminated, so no `manager_summary_raw.json`; `stop_info.json` records stop epoch/reason/method. Last manager heartbeat was 08:26:01 and showed all w01–w17 alive. `returncode` of force-terminated workers was not captured individually; only w18's crash code was captured from manager logs. w19's background job exited with harness-reported code 1 on kill.

| id | solver | config focus / phases | mode | proof | status | wall s | completed chunks | conflicts (last cp) | decisions | restarts |
|---:|---|---|---|---|---|---:|---:|---:|---:|---:|
| w01 | CaDiCaL300 | seed101, restartint2/margin10, walk/warm/rephase | chunk 300k | yes | stopped-early UNKNOWN (in next chunk) | 1492.3 | 2 | 600,000 | 739,467 | 11,591 |
| w02 | CaDiCaL300 | seed202, aggressive restartint1/margin5, otfs/shrink/chrono/walk/warm/shuffle, random p.25 | chunk 300k | no | stopped-early UNKNOWN | 1492.2 | 3 | 900,002 | 1,068,272 | 9,990 |
| w03 | CaDiCaL300 | seed303, inprocessing/elim/probe/vivify/subsume/sweep/congruence/backbone/factor/ternary/transred ON, inverse Y0 | chunk 300k | no | stopped-early UNKNOWN | 1492.2 | 2 | 600,003 | 716,353 | 5,034 |
| w04 | CaDiCaL300 | seed404, inprocessing family OFF, walk OFF, random p.40 | chunk 300k | no | stopped-early UNKNOWN | 1491.2 | 3 | 900,002 | 1,080,503 | 11,315 |
| w05 | CaDiCaL195 | seed505, restartint1/margin5, walk/warm/lucky/otfs/shrink/rephase, Y0 | chunk 200k | yes | stopped-early UNKNOWN | 1491.1 | 8 | 1,600,012 | 2,252,479 | 69,776 |
| w06 | CaDiCaL195 | seed606, aggressive inprocessing round limits, random p.30 | chunk 250k | no | stopped-early UNKNOWN | 1490.5 | 8 | 2,000,004 | 2,295,868 | 15,480 |
| w07 | CaDiCaL195 | seed707, stabilize/reluctant/target/compact/bumpreasons/score/chrono/lucky/walk, random p.20 | chunk 250k | no | stopped-early UNKNOWN | 1490.1 | 9 | 2,250,009 | 2,872,745 | 212,189 |
| w08 | CaDiCaL153 | default (wrapper has no configure), Y0 | chunk 250k | yes | stopped-early UNKNOWN | 1489.6 | 7 | 1,750,008 | 2,066,617 | 24,309 |
| w09 | CaDiCaL103 | default; `set_phases` unsupported by wrapper | chunk 250k | no | stopped-early UNKNOWN | 1488.8 | 8 | 2,000,001 | 2,458,150 | 24,403 |
| w10 | Glucose42 | rnd-seed1729, Y0 phases | unbounded | no | stopped-early UNKNOWN | 1488.6 | 0 | unreported | unreported | unreported |
| w11 | Glucose4 | random p.258 phases | unbounded | no | stopped-early UNKNOWN | 1488.4 | 0 | unreported | unreported | unreported |
| w12 | MapleChrono | Y0 phases | unbounded | no | stopped-early UNKNOWN | 1488.3 | 0 | unreported | unreported | unreported |
| w13 | MapleCM | random p.30 phases | unbounded | no | stopped-early UNKNOWN | 1488.0 | 0 | unreported | unreported | unreported |
| w14 | Maplesat | random-sign phases | unbounded | no | stopped-early UNKNOWN | 1487.7 | 0 | unreported | unreported | unreported |
| w15 | Mergesat3 | Y0 phases | unbounded | no | stopped-early UNKNOWN | 1487.3 | 0 | unreported | unreported | unreported |
| w16 | Lingeling | Y0 phases | unbounded | no | stopped-early UNKNOWN | 1486.8 | 0 | unreported | unreported | unreported |
| w17 | Minisat22 | random p.30 phases | unbounded | no | stopped-early UNKNOWN | 1486.6 | 0 | unreported | unreported | unreported |
| w18 | Kissat404 | default; `set_phases` unsupported; phases event then SOLVE_START | unbounded | no | **CRASHED 3221225477 (0xC0000005)** | 12.8 | 0 | n/a | n/a | n/a |
| w19 | CaDiCaL300 | fallback for w18; seed1919, restartint1/margin5, walk/warm/otfs/shrink/inprocessing ON, random p.30 | chunk 300k | yes | stopped-early UNKNOWN | 1333.5 | 2 | 600,002 | 886,567 | 8,875 |

All w01–w09 and w19 completed chunks returned `UNKNOWN` (conflict-budget exhaustion), no result. All w10–w17 phase hints were accepted (`PHASES_SET`) and they were alive/inside `solve()` at the last heartbeat; their wrappers returned no mid-solve stats before termination, so conflicts/decisions are honestly `unreported`, not zero. w03's completed-chunk wall is 900.3 s for 2 chunks (slow aggressive inprocessing); w01 proof C300 completed2 chunks in1249.0 s. w19 started at elapsed160.5 s and completed2 chunks in1082.6 s.

### Aggregate completed-checkpoint work (lower bounds)
- Chunked workers reporting conflicts: **10** (`w01..w09,w19`).
- Completed checkpoint chunks: **52**.
- Sum of last-checkpoint conflicts: **13,200,043** (~13.20M).
- Sum of last-checkpoint decisions: **16,437,021**.
- Sum of restarts: **392,962**.
- Sum of propagations at last checkpoints: **857,582,344** (exact per-worker values recorded in `summary.json`).
- Sum of completed-chunk wall times: **12,552.039 s** across those10 workers inside a **1,493.951 s** global window.
- These are conservative lower bounds: each chunked worker was force-stopped inside a further in-flight chunk whose conflicts/decisions are not reported; w01,w03,w04,w19 in particular may have spent time in next chunk. No completed-chunk conflicts are included from unbounded families because unavailable.
- Throughput: 13,200,043 / 12,552.039 s = **1,051.6 completed-chunk conflicts per chunk-CPU-second**; /1493.951 wall = **8,835.6 conflicts per wall-second** aggregated over chunked workers (not directly comparable to round41's 18.53M/1651s because fewer chunked workers and different configs/CPU contention).

## 3. Proof logging and crash evidence

- `with_proof=True` was enabled on **w01 CaDiCaL300**, **w05 CaDiCaL195**, **w08 CaDiCaL153**, **w19 CaDiCaL300 fallback**. The pysat wrappers use a temporary binary DRAT trace; if a proof-enabled worker returned UNSAT the worker would call `get_proof()`, save text DRAT to `proofs/<wid>.drat`, record size/SHA, then alert. None returned UNSAT, so **no proof exists to save or verify**. `tmp/*` is empty after stop (0 files); `proofs/` empty.
- To validate the proof pipeline independently, tracked `drat-trim.c` (round41 DRAT experiment) was compiled with `gcc -O2 -Dgetc_unlocked=getc` to `drat-trim.exe` (184,530 bytes) and verified tiny UNSAT DRAT emitted through pysat `get_proof()` for both CaDiCaL195 and CaDiCaL300 (`s VERIFIED`). These tiny controls are in scratch; they are **not** proofs for the portfolio formula.
- w18 crash: stdout shows WORKER_START at7.53 s, LOADED (58008 clauses, setup0.383 s) at11.46 s, `PHASES_UNSUPPORTED` at20.35 s, `SOLVE_START_UNBOUNDED` at20.36 s, then process exit code3221225477 captured by manager at next heartbeat; stderr empty. This matches earlier Kissat404 crash reports on larger CNF; reduced58,008-clause CNF still crashes in this wrapper. We did not retry Kissat because fallback w19 was launched instead.

## 4. Interpretation / limits

- **Bounded negative only:** across 13 solver families/wrappers, 4 CaDiCaL versions with diverse strong configs and proof tracing, plus10 configs spanning CaDiCaL195/300 incl seeded random/inverse phases, no model outside the286-orbit census and no UNSAT was found within the completed checkpoints before the early stop.
- **Do not report as 40–45 min portfolio:** actual window24.899 min due lead-requested early stop. It still provides additional broader-family and stronger-config evidence beyond round41's14 CaDiCaL195 runs (27.5 min): notably CaDiCaL300, CaDiCaL153/103, all strong restart/inprocessing/stabilization variants, and8 other solver families, with proof tracing active.
- **No completeness, no classification of new orbit, no Y0 extension result, no proof of UNSAT.** Formula unsatisfiability remains open. If later a proof is desired, CaDiCaL300/195/153 proof tracing is confirmed to emit parseable DRAT on tiny controls; a longer/underloaded rerun would be required to obtain and verify a full proof.
- **No tracked edits/commits.** Scratch size 17,905,423 bytes (~17.1 MiB), 87 files incl. all logs/events/scripts, well below800 MB. Empty `alerts/`, `proofs/`, `solutions/`, `tmp/`.

## 5. Artifacts (all in `scratch/outside-portfolio-round42/`)

| file | notes |
|---|---|
| `full286.cnf` | 17,496,621 bytes; SHA-256 `c612d95ab858a14d5db508ec44d467b7f79686480c8d394cf64ee20896093afe` |
| `full286_meta.json`, `build_audit.json` | formula metadata / PASS audit |
| `build_cnf_full.py` | builder + independent geometry audit |
| `controls.py`, `controls_result.json` | A–D soundness controls |
| `portfolio.json` | 18 main specs + fallback w19 (`enabled:false`; launched manually) |
| `worker.py`, `manager.py`, `summarize.py`, `inspect_final.py`, `inspect_summary.py` | execution + aggregation |
| `events/w*.jsonl` | per-worker authoritative event records (19 workers) |
| `logs/w*.stdout.log`, `w*.stderr.log`, `logs/manager.log` | process logs, heartbeat progress |
| `summary.json` | machine-readable per-worker rows/totals/alerts/proofs/controls |
| `stop_info.json`, `external_returncodes.json` | early-stop metadata/return codes |
| `drat-trim.exe`, `Cadical195_tiny.drat`, `Cadical300_tiny.drat`, `tiny.cnf` | proof-tool compile + tiny verification controls |
| `probe_*.py`, `debug_controlA.py`, `write_stop_info.py` | setup diagnostics/utilities |
