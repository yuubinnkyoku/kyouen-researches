# Round49 task-236 — longer whole no-new-block CaDiCaL proof attempts for idx16/idx18: **NO RESULT** (all four externally stopped at tlim3900+grace)

Generated: 2026-12-28T16:50 JST (Asia/Tokyo). All new artifacts are under `scratch/noblock-round49/` only. No commits, tracked edits, or edits outside this scratch directory. Scratch total is about **2.6 MB**, far below 3 GB.

## Bottom line

- **No SAT witness, no UNSAT return, no proof emitted, and no DRAT verification for idx16 or idx18.** All four CaDiCaL proof workers remained in `stage=solving, status=RUNNING` until an independent external guardian force-terminated their process trees at **16:48:07–09 JST**. This is a bounded **external-stop no-result**, not a solver-reported timeout and not a mathematical negative.
- **The exact formulas were independently rebuilt and hash-certified in scratch before launch.** `idx16_both.cnf`: 20,752 clauses / 368,884 bytes / SHA256 `02a11cf096e66065c4117739572a82c92c12e3ad6d9186529b3bf156d393fe24`; `idx18_both.cnf`: 20,752 / 368,898 / SHA256 `614b9899d90b80d92402429c785e200ef16a2b1bacc2a00ef204a8cfc2e5e560`. Both match tracked `w37-noblock-round48-20261227/formula_manifest.json` byte-for-byte; all six mode hashes (both/allvars for idx16/18/57) also match.
- **Each worker ran ~3905 s at the solve stage before external stop** (versus round48's ~3096 s at manual stop; ~809 s longer), accumulating ~3846–3873 total process CPU-s. Evidence of active solving: CPU grew ~0.985–0.99 CPU-s per wall-s throughout, with guardian CPU/time heartbeats every 30 s. No proof file or drat-trim full run exists because no solver return occurred.
- **Conditional exact totals 14 each for idx16/idx18 are unchanged and not newly certified at whole-formula level.** idx57 round47 result is unaffected; idx57 was not rerun.

## 1. Rebuilt formulas

`build_cnfs.py` is a copy of the tracked round48 independent builder, run from scratch with `OUT` = scratch directory. It validates all 36 known models (14 each for idx16/18, 8 for idx57), residual satisfaction, fixed-P pair masks, and exact loads 2 on all 400 points, then re-emits LF CNFs. Output: six CNFs + `formula_manifest.json`. All hashes/bytes/clause counts match round48 (`hash_match=true` in `summary.json`). Only `idx16_both.cnf` and `idx18_both.cnf` were solved.

## 2. Fresh full-proof verifier ready

Official `drat-trim.c` fetched from `https://raw.githubusercontent.com/marijnheule/drat-trim/master/drat-trim.c` to `tools/drat-trim.orig.c` (59,546 bytes; SHA256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`). Patched only `getc_unlocked`→`getc` (5 occurrences) for MinGW and freshly compiled with `gcc -O3 -o tools/drat-trim.exe tools/drat-trim.c -lm`; executable 188,687 bytes SHA256 `bf4e86c712525fd3433ef8b004b3acf33f78500cb68099967e9bdd11614d67ab`. Smoke test on tiny UNSAT: exit 0, stdout contains `s VERIFIED` (`tools/smoke.out`). The worker invokes drat-trim on the FULL deletion-bearing raw DRAT proof with `subprocess.run(..., timeout=None)`. **drat-trim was never invoked on idx16/idx18 because no UNSAT proof was produced.**

## 3. Four long CaDiCaL proof workers

Launched 15:42:53 JST (setup latency delayed actual launch from planned 15:19). Worker PIDs spawned 15:42:57–58; solve started 15:43:02–03. All four used `proof=True`, exact `both` CNF, target `tlim=3900.0 s` from observed `solve_started`, external grace 5.0 s; all report `priority_ok=true`, `affinity_ok=true` with High priority and single-CPU affinity. No in-process `threading.Timer`, no `s.interrupt()`, no solver-owned watchdog: the GIL-holding PySAT call is bounded only by an independent OS process.

| label | idx | solver | CNF SHA256 | worker PID | CPU / mask | solve started | external forced-stop local | wall since solve at stop s | wall since spawn at stop s | CPU at stop s | result/proof |
|---|---:|---|---|---:|---|---|---|---:|---:|---:|---|
| `idx16_c195_both_proof` | 16 | CaDiCaL195 | `02a11cf0…fe24` | 25056 | 8 / 0x100 | 15:43:02 | 16:48:07 | 3905.167 | 3909.964 | 3845.94 | none; still solving |
| `idx18_c195_both_proof` | 18 | CaDiCaL195 | `614b9899…e560` | 34312 | 10 / 0x400 | 15:43:03 | 16:48:08 | 3905.112 | 3910.544 | 3872.52 | none; still solving |
| `idx16_c300_both_proof` | 16 | CaDiCaL300 | `02a11cf0…fe24` | 33380 | 12 / 0x1000 | 15:43:02 | 16:48:07 | 3905.150 | 3909.545 | 3869.05 | none; still solving |
| `idx18_c300_both_proof` | 18 | CaDiCaL300 | `614b9899…e560` | 5700 | 14 / 0x4000 | 15:43:03 | 16:48:09 | 3905.058 | 3910.614 | 3868.55 | none; still solving |

Each worker JSON was last written before entering solve and therefore remains the immutable `RUNNING/solving` snapshot (889–891 bytes), with CNF SHA verified and drat exe hash recorded. `.console.log`/`.log` contain only the START line. At forced stop no solve return had occurred, so solver conflict counts/solver stats are unavailable; do not invent them.

Deadlines: solve_deadline ≈16:48:02.56 /16:48:03.78 /16:48:02.66 /16:48:03.96 JST; hard stop = deadline+5 s. `forced_stop.json` and `summary.json` record exact unix times, wall/CPU, taskkill evidence and final snapshots.

## 4. External watchdog: initial failure and recovery (transparent)

- The first supervisor generation (`supervisor.py`) was a separate OS process per worker, spawned by `launch_r49.py`, and correctly avoided the solver GIL. However its frequent atomic `os.replace` of `.supervisor.json` hit `PermissionError: [WinError 5]` at ~15:43:00 for **idx16_c300 (supervisor pid34756)** and **idx18_c195 (pid37080)**, apparently while the status file was transiently open by concurrent readers. Those two supervisor processes died; **their workers (pid33380, pid34312) stayed alive and kept solving; no progress was lost.** Original supervisors for idx16_c195 (pid20368) and idx18_c300 (pid30676) remained alive through the run.
- Recovery was started immediately: `attach_guardians.py` launched a fresh independent OS process `guardian_r49.py` for **all four** already-running worker PIDs at **15:54:33 JST**: guardian PIDs **22820** (worker25056), **31112** (34312), **24196** (33380), **29680** (5700). Recovery guardians attach to existing PIDs, poll Win32 process handles/time with ctypes and read worker JSON, and record append-only `.guardian.log` heartbeats every 30 s plus rarely-replaced `.guardian.json` with retry/fallback. They never hold the solver GIL and never kill after stage advances to proof extraction/verification.
- All four recovery guardians recorded continuous active solving from 15:54 to 16:48. Root was notified at15:54 with all PIDs/deadlines and again at16:15. Actual launch15:43 meant tlim3900 ended16:48, not the nominal16:25 solve deadline/16:40 verify window in the task text; no explicit override to stop early was received, so the requested longer tlim was honored. This schedule deviation is reported honestly.
- At deadline the guardians executed `taskkill /PID <worker> /T /F`. For all four: `taskkill_exit=0`, `worker_dead_confirmed=true`, `worker_exit_code=1`; taskkill output reports the worker plus one child process terminated for each. Guardian status = `GUARDIAN_EXTERNAL_STOP_AFTER_TLIM`. No worker/supervisor/guardian PIDs remained alive at16:48:26. Original supervisor snapshots after kill are stale/ambiguous (`WORKER_EXITED:RUNNING` or old MONITORING); **recovery guardian final records (`.guardian.json`, `.guardian.log`) are authoritative.** Worker JSONs are immutable `RUNNING/solving` snapshots.
- After termination no `.full.drat`, `.drat_full.log`, or `.drat_full.stderr` exists for any label; no raw proof bytes were produced. Verification status for idx16/idx18 is therefore **not run / none**, not failure.

## 5. Scope and honest limits

- Bounded no-result only: four proof-capable CaDiCaL workers each ran ~3905 s at the solve stage (~3869–3873 CPU-s for the last three; ~3846 for idx16_c195, which had slightly more startup/affinity overhead) and had not returned SAT/UNSAT when force-stopped. We do not claim "UNSAT", "solver timeout", or any change to conditional counts for idx16/idx18.
- No whole-formula DRAT proof for idx16/idx18 was obtained or checked. The ready fresh drat-trim and full-proof path remain untested on these formulas.
- No new mathematical object, count, orbit or trade is claimed. idx57 certificate from round47 remains untouched.
- Scratch usage ~2.6 MB (scripts, six CNFs, verifier tools/smoke, logs/JSON, summary/report); no large proofs.

## 6. Artifacts / reproduction

Under `scratch/noblock-round49/`: `build_cnfs.py`, six `idx*_both/allvars.cnf`, `formula_manifest.json`, `tools/drat-trim.orig.c`, `tools/drat-trim.c`, `tools/drat-trim.exe`, `tools/smoke.*`; `worker_r49.py` (no GIL timer), `supervisor.py`/`launch_r49.py` original, `guardian_r49.py`/`attach_guardians.py` recovery, `monitor_r49.py` + `monitor_r49.log`, `supervisors.json`, `launch_confirm.json`, `guardian_pids.json`, `guardian_launch.log`, `runs/` raw immutable worker snapshots/logs, guardian logs/records, original supervisor snapshots/logs; `finalize_r49.py`, `summary.json`, `forced_stop.json`, `SHA256SUMS.txt`, this `REPORT.md`.

```
python scratch/noblock-round49/build_cnfs.py          # rebuild + hash-certify all six formulas
python scratch/noblock-round49/launch_r49.py           # original launch (done 15:42:53)
python scratch/noblock-round49/attach_guardians.py     # recovery attach to all four (done 15:54:31)
python scratch/noblock-round49/finalize_r49.py         # summary.json + forced_stop.json
```

No result was hidden or converted into a negative: **idx16/idx18 whole-formula status remains OPEN/UNKNOWN after round49.**
