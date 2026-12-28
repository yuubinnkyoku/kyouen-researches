# Round49 recovery (task-240) — r49b replacement pool

Status: **COMPLETE — all 8 replacement runs hit the 3000 s wall solve limit;
0 solver results, 0 new proofs, 0 certificates.** Updated 2026-12-28 16:52 JST.

## What happened to the first launch (r49w1) — lost to transport cleanup, NOT a timeout

- First attempt pool `proofs_r49w1` (in `proofs/`) started **2026-12-28 15:23:41 JST**
  via `run_pool.py` as a descendant of the previous `final2-cdcl49` subagent.
- Its `pool_r49w1.log` contains only the START line and eight LAUNCH lines
  (PIDs 28212, 31720, 31148, 35080, 12560, 29892, 5996, 33316).
- The previous subagent hit a TRANSPORT failure ~15:48. All eight PIDs were
  verified DEAD at 15:56:54. No TIMEOUT/result line was ever written; no
  `solved.stage.json`, `result.json`, raw/xz proof, or drat-trim run exists in
  any r49w1 job directory (only `fixed.cnf` and an empty `child.log`).
- Therefore r49w1 is recorded as **LOST TO TRANSPORT CLEANUP**, not as a
  3000/3300 s solver timeout. It contributes no UNSAT/SAT/timeout observation.
- r49w1 artifacts under `proofs/` were left untouched as the primary record.

## Replacement launch r49b — root-detached via WMI

- Launcher: `launch_r49b.cmd` (sets `PROOF_SLOTS=6`, `PYTHONUNBUFFERED=1`,
  runs `run_pool.py --jobs jobs_r49b.json --outroot proofs_r49b --parallel 8
  --wallmax 0 --tag r49b`, console redirected to `pool_r49b.console.log`).
- Started with `Invoke-CimMethod Win32_Process Create` (WMI), command
  `cmd.exe /c ...\launch_r49b.cmd`; WMI returned ProcessId **8744**,
  ReturnValue 0. Process tree observed: `cmd.exe 8744` -> `python.exe 27848`
  (`run_pool.py`) -> eight `worker.py` children. Parent of cmd was outside this
  subagent's pwsh process; pool is independent of the subagent transport.
- Pool START logged **2026-12-28 16:01:28 JST**. Eight workers launched at
  16:01:28; 3000 s solve limit each => nominal solve deadline ~16:51:30 JST.
  `wallmax=0` disables the pool wall kill so full proof extraction /
  verification may continue past the solve deadline.

| job dir (under proofs_r49b/) | idx | solver | proof | config | tlim(s) | worker PID |
|---|---:|---|---|---|---:|---:|
| idx003_c195_s2 | 3 | cadical195 | yes | {"seed":2} | 3000 | 23912 |
| idx003_c195_s3 | 3 | cadical195 | yes | {"seed":3} | 3000 | 34884 |
| idx003_c195_s4 | 3 | cadical195 | yes | {"seed":4} | 3000 | 33796 |
| idx015_c195_s2 | 15 | cadical195 | yes | {"seed":2} | 3000 | 764 |
| idx015_c195_s3 | 15 | cadical195 | yes | {"seed":3} | 3000 | 6240 |
| idx015_c195_s4 | 15 | cadical195 | yes | {"seed":4} | 3000 | 4444 |
| idx003_maplechrono | 3 | maplechrono | no | {} | 3000 | 14152 |
| idx015_maplechrono | 15 | maplechrono | no | {} | 3000 | 26784 |

- Per-job limits: `max_raw_mb=1200`, `verify_timeout=14400` s. No short
  verification timeout is applied: a completed UNSAT proof gets the full
  extraction plus drat-trim verification attempt.
- `worker.py` was copied from the previous agent's scratch and received ONE
  scratch-only hardening edit at 16:00 JST: in the proof-enabled SAT branch,
  `result.json` is now written/flushed before `s.delete()`, because a tiny
  PySAT/CaDiCaL195 sanity probe showed a native teardown access violation
  (0xC0000409) when `with_proof=True` returns SAT without `get_proof()`.
  The UNSAT-proof branch (`get_proof()` -> save raw -> fresh `drat-trim`) is
  unchanged. All edits are in scratch; no tracked files touched.

## Input integrity at 16:04 JST

All eight fresh `proofs_r49b/<job>/fixed.cnf` files hash-match
`formula_manifest.json`:

- idx3: `2c7520de1b860f4d7c3b9131b5a6716f49f32f3bc7ab2628725ca8ce569d699f`
  (361266 B; p cnf 372 20724; pair lines 11,34; mask 5)
- idx15: `f5d97cd98817b185d7fe29babe3184598f35d1ab087aee13cdeb4746f9f7d97e`
  (361265 B; p cnf 372 20724; pair lines 11,34,63; mask 69)

Fresh drat-trim binary SHA-256
`f220add9cb5003ddfa7439af5851e9e6d188fa63d1695253c58dcc8f4041663b`
(184,530 B). `common.py` hash `0c33948b...`; `run_pool.py` hash
`99d2df8e...`; scratch `worker.py` (hardened) hash `d0fd8ef2...`.
Prior sanity.json in this directory records s VERIFIED on tracked idx110
proof and tiny control; not a new orbit certificate.

## Monitoring

- Read-only `monitor_r49b.py` (ctypes; psutil is absent in system python)
  appends CPU/RSS telemetry to `monitor_r49b.log` every 20 s. It only reads;
  it never signals a worker. First psutil-based attempt is kept as
  `monitor_r49b_psutil_unavailable.log` (false DEAD fields, not evidence).
- At 16:04:25 JST: pool alive cpu=1.2 s; all 8 workers alive, each
  cpu 105–116 s, RSS ~40–42 MB, after ~177 s wall.

## Final results — all eight TIMEOUT_SOLVE, no SAT/UNSAT, no proof

Pool ended **2026-12-28 16:51:31 JST**, wall 3003.0 s from START 16:01:28.
`proofs_r49b/summary_r49b.json` has eight results, all `TIMEOUT_SOLVE`,
`solved_stage=false`, wall 3002.11–3002.69 s versus tlim 3000 s (the pool
parent killed each child ~2 s past tlim because no `solved.stage.json`
existed; it never entered proof extraction/verification).

| job dir | idx | solver/config | cumulative CPU s at 16:51:26 | RSS MB | final status | wall s |
|---|---:|---|---:|---:|---|---:|
| idx003_c195_s2 | 3 | cadical195 seed2 proof | 2466.7 | 62.6 | TIMEOUT_SOLVE | 3002.11 |
| idx003_c195_s3 | 3 | cadical195 seed3 proof | 2470.0 | 60.2 | TIMEOUT_SOLVE | 3002.23 |
| idx003_c195_s4 | 3 | cadical195 seed4 proof | 2454.9 | 63.3 | TIMEOUT_SOLVE | 3002.34 |
| idx015_c195_s2 | 15 | cadical195 seed2 proof | 2470.3 | 61.7 | TIMEOUT_SOLVE | 3002.45 |
| idx015_c195_s3 | 15 | cadical195 seed3 proof | 2463.0 | 62.6 | TIMEOUT_SOLVE | 3002.54 |
| idx015_c195_s4 | 15 | cadical195 seed4 proof | 2464.8 | 63.3 | TIMEOUT_SOLVE | 3002.62 |
| idx003_maplechrono | 3 | maplechrono no-proof | 2471.6 | 59.5 | TIMEOUT_SOLVE | 3002.69 |
| idx015_maplechrono | 15 | maplechrono no-proof | 2476.3 | 60.7 | TIMEOUT_SOLVE | 3002.68 |

CPU/RSS are last read-only telemetry at 16:51:26 JST (monitor wall 2821.4 s
from 16:04:25; worker age then ~2998 s). Average ~0.82 CPU-seconds per wall
second per worker under concurrent load from other round49 tasks; cumulative
CPU consumed is ~2455–2476 s per worker, below the 3000 s wall allowance.

Final artifact audit at 16:52:01 JST:

- All eight worker PIDs, pool PID27848, cmd PID8744 and monitor PID35672 are
  gone.
- Each `proofs_r49b/<job>/` contains only `fixed.cnf` (rehashed again at end:
  all four idx3 copies equal `2c7520de...d699f`, 361266 B; all four idx15
  copies equal `f5d97cd9...d97e`, 361265 B) and an empty `child.log`.
- No `solved.stage.json`, `result.json`, `raw.drat`, or `proof.drat.xz`
  exists anywhere under `proofs_r49b/`.
- `pool_r49b.log` and `pool_r49b.console.log` end with `EXIT 0` and
  `TIMEOUT_SOLVE: 8 -> [all eight names]`.
- Summary SHA-256 `d32b66eebd64633dd26007819ca823f2d482d9d34f109a79eb7530e645642e23`;
  pool log SHA-256 `bb5fd8e15f81181a477b3847cebfc07c95e201e40ac5e646bf24fc1e743a3b46`.

### Honest interpretation and limits

- **No UNSAT and no SAT was returned.** All six proof-enabled CaDiCaL195 runs
  and both MapleChrono runs were terminated at the external wall limit while
  still solving. A timeout is not UNSAT, not a refutation, and not evidence
  of satisfiability; idx3 and idx15 remain UNKNOWN/open in this round.
- Because solve never returned, `get_proof()` was never reached for any
  CaDiCaL run and no raw DRAT was emitted or checked. CaDiCaL `proof=True`
  tracing was active during each run, but the incomplete in-memory traces
  were discarded on kill; no `drat-trim` verification was performed (none
  was applicable). No new certificate exists.
- These are **wall-clock** limits, not CPU-second limits: CPU shares were
  ~0.82 core because other round49 experiments were running concurrently.
  Thus CPU consumed ~2455–2476 s/worker; this does not rule out completion
  with more wall time or exclusive cores.
- No solver conflict/decision counts are available for the timed-out jobs:
  the PySAT stats call happens only after `solve()` returns, and workers were
  killed before that; `child.log` is empty as expected.
- **r49w1 (first launch) was lost to transport cleanup, not a solver timeout
  or result.** It contributes zero observations. Only r49b's eight
  `TIMEOUT_SOLVE` rows above are timeout observations from this task.
- All work is confined to scratch `final2-cdcl-round49/`; no commits, pushes,
  tracked edits, or changes to other agents' scratch directories were made.

### Reproduction / audit entry points

- `proofs_r49b/summary_r49b.json`, `proofs_r49b/pool_r49b.log`,
  `proofs_r49b/<job>/{fixed.cnf,child.log}` — authoritative r49b record.
- `pool_r49b.console.log` — redirected pool stdout/stderr, ends `EXIT 0`.
- `monitor_r49b.log` — 20 s telemetry from 16:04:25 through timeout; final
  row `16:51:46 summary=True alive=0/8 ... MONITOR SUMMARY_PRESENT`.
- `jobs_r49b.json`, `launch_r49b.cmd`, `monitor_r49b.py`, scratch
  `run_pool.py`/`worker.py`/`common.py`/`drat-trim.exe` — launch/monitor
  code and checker binary.
- `proofs/` and `jobs_r49_w1.json` — untouched lost-attempt r49w1 record.
