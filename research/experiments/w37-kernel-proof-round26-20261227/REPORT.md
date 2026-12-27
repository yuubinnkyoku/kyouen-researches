# task-120 REPORT — round26 verified signed-kernel S40 proof attempt

## Headline

- **No SAT witness, no UNSAT proof. S40 remains UNKNOWN and the trade lower
  bound is not improved by this run.**
- All four final 780 s bounded arms failed to decide S40. Two timer-capable arms
  returned graceful bounded **UNKNOWN** with statistics (Glucose42 seeded direct:
  1,304,742 conflicts; MapleCM totalizer: 691,163 conflicts); two newer/older
  CaDiCaL plain-solve arms were still consuming CPU when the external watchdog
  stopped them at the driver cutoff (~826 s after launch), so they have **no
  solver result and no statistics**, only an externally bounded UNKNOWN.
- The round23 CaDiCaL rc=1 anomaly was diagnosed: this PySAT build does not
  implement `interrupt()` for CaDiCaL/Kissat, so timer-driven arms kept running
  and were killed by the driver deadline; proof logging was not the cause.
- The copied verified builder reproduced tracked CNF sizes and hashes exactly;
  exhaustive unit tests (28 checks / 21,708 solves) and all six full-geometry
  controls passed again in scratch. No `FOUND_*` and no proof files exist.

No tracked file was edited and no commit was made. All artifacts are new files
under gitignored `scratch/kernel-proof-round26/` (size shown at end).

## 1. Verified CNFs copied unchanged

The tracked round23 builder was copied byte-for-byte into this scratch directory
and rerun here, so every arm used the already audited formula, not a rewritten
encoding:

- `cnf_model.py`, `common.py`: SHA-256 identical to tracked round23 copies.
- `unit_tests.py`, `controls.py`: copied unchanged and rerun from this directory.

At S=40 the freshly built CNFs reproduce the tracked counts exactly:

| encoding | nvars | clauses | SHA-256 of full clause list |
|---|---:|---:|---|
| direct shared-threshold | 11,592 | 306,674 | `41563f6722abeb278ff42a7dcde13b07b2875e197423732acff5c007adccba32` |
| totalizer + reverse | 29,192 | 177,874 | `aeaf408916f770ea7126ed8640995cc2d31cf0979bbcaa8002052ea636f83559` |

Checks rerun in scratch:

- `unit_tests.json`: `ok=true`, 28 encoding-instance checks, 21,708 assumption
  solves, zero mismatches, 0.255 s (observed wall on this rerun).
- `controls.json`: `all_ok=true`. Forced tracked a24 hint: S48 SAT in both
  encodings, model decodes exactly to hint A/R and independently verifies
  support 48 with equal plus/minus loads; forced S47 and forced S40 UNSAT in both
  encodings. All six full-geometry controls passed.

Normalization remains `P_0=1, N_0=0`, and the redundant regular-degree bounds
`sum(P)<=20, sum(N)<=20` plus global `sum(P)+sum(N)<=40` are present as verified
in round23. No new encoding or unverified symmetry break was introduced.

## 2. Solver-wrapper diagnosis from short probes

The installed environment is Python 3.12.13, PySAT 1.9.dev27, OR-Tools 9.15.6755
on Windows. Inspecting the actual wrapper source and probing explained the
round23 CaDiCaL rc=1 anomaly:

- `Cadical195.interrupt()` in this PySAT build raises
  `NotImplementedError('Limited solve is currently unsupported by CaDiCaL.')`.
- `Kissat404.interrupt()` raises `NotImplementedError('Interrupt is not supported by Kissat in PySAT.')`.
- Therefore a `threading.Timer(..., solver.interrupt)` does not stop CaDiCaL or
  Kissat. In probe1 all four arms were still solving at the driver deadline
  `secs+grace=12+40`; the driver killed them and our first summary mislabeled the
  kills. The tracked round23 driver likewise used deadline `600+45`: its elapsed
  time was 645.162 s and the two CaDiCaL proof arms ended rc=1 with only the
  `built` log. That is fully consistent with unsupported interrupt followed by
  driver kill, **not with proof logging causing a crash**. Proof capture was not
  the cause; the round23 CaDiCaL arms simply never produced a solver result.
- A single CaDiCaL195 plain-solve probe with an unsupported 3 s timer kept running
  past 90 s and was killed; no orphan remains.
- Kissat404 was different: it twice terminated with Windows exit code
  3221225477 (0xC0000005 access violation), in probe1 (`solve_limited`) and in
  probe2 (plain `solve()`, totalizer CNF). Both are `NO_RESULT_NATIVE_EXIT`, not
  solver verdicts and not evidence. Kissat was therefore not used in the final
  portfolio.
- `glucose42` and `maplecm` wrappers do implement interrupt; heartbeats in the
  final run confirm their Python process is live and the timer path returns
  `UNKNOWN` normally. CaDiCaL plain `solve()` works (the six scratch controls
  used cadical195 and passed), but cannot be stopped by PySAT `interrupt()`.
  Final CaDiCaL arms were therefore plain `solve()` processes under an external
  wall-clock watchdog; if they do not finish they are killed by the driver and
  recorded as an externally stopped bounded UNKNOWN, with no solver statistics.

Probe artifacts are kept under `results/probe*` and `logs/probe*`; they are
engineering probes only, not S40 evidence. Probe process cleanup was verified
via `Win32_Process`: after probes only the four final arms remained, and after
the final driver completed no `run_arm.py`/`run_portfolio26.py` process remained.

## 3. Final bounded S40 portfolio

Four single-core OS processes were launched concurrently at 15:48:59 local on
2026-12-27 (<=4 CPU cores total), each with a 780 s bounded budget. Driver shared
deadline: launch t0 + 780 s + 45 s grace, i.e. about 16:02:44 local. The two
timer-capable arms started their timers after build (~15:49:03) and were expected
to return at about 16:02:03; the two plain CaDiCaL arms were scheduled to be
stopped by the external watchdog at the 16:02:44 cutoff.

| arm | encoding | solver | bounded method | proof logging | actual outcome |
|---|---|---|---|---|---:|---|
| `S40_cadical300_totalizer` | totalizer+reverse | cadical300 | plain `solve()`, external watchdog 780+45 s | no | still solving at cutoff; **UNKNOWN — killed by external watchdog**, rc=1, no stats/result |
| `S40_cadical195_direct` | direct | cadical195 | plain `solve()`, external watchdog 780+45 s | no | still solving at cutoff; **UNKNOWN — killed by external watchdog**, rc=1, no stats/result |
| `S40_glucose42_direct_seed20261227` | direct | glucose42, seed 20261227 | in-process timer 780 s | no | graceful **UNKNOWN** at 780.019 s solve / 784.215 s total, rc=0, stats below |
| `S40_maplecm_totalizer` | totalizer+reverse | maplecm | in-process timer 780 s | no | graceful **UNKNOWN** at 780.003 s solve / 784.169 s total, rc=0, stats below |

Detailed evidence is in `portfolio_final.json`, `results/S40_*.json`,
`logs/S40_*.log`, and `results/S40_*.progress.txt`. The runner writes its final
JSON and then exits via `os._exit(0)` to avoid the native teardown anomalies seen
after final output in round23; graceful arms should therefore show rc=0.

Actual per-arm evidence (from `portfolio_final.json` and `results/S40_*.json`):

| arm | build s | reported solve/total s | rc | outcome recorded | conflicts | decisions | restarts | propagations |
|---|---:|---|---:|---|---:|---:|---:|---:|
| `S40_cadical300_totalizer` | 2.805 | none (status JSON remains `state=solving`) | 1 | `UNKNOWN_WALL_TIMEOUT_KILLED_BY_DRIVER` | n/a | n/a | n/a | n/a |
| `S40_cadical195_direct` | 3.220 | none (status JSON remains `state=solving`) | 1 | `UNKNOWN_WALL_TIMEOUT_KILLED_BY_DRIVER` | n/a | n/a | n/a | n/a |
| `S40_glucose42_direct_seed20261227` | 3.445 | 780.019 / 784.215 | 0 | `UNKNOWN` (timer interrupt returned None) | 1,304,742 | 1,942,053 | 2,590 | 623,394,498 |
| `S40_maplecm_totalizer` | 3.691 | 780.003 / 784.169 | 0 | `UNKNOWN` (timer interrupt returned None) | 691,163 | 973,052 | 1,534 | 0 (not reported by wrapper; not literal zero propagation) |

- The driver (`portfolio_final.json`) started at local 15:48:58/59 and finished
  with `elapsed_s=825.943`, `limit_s=780`, i.e. the shared cutoff `780+45` s.
  The two CaDiCaL processes were observed alive and consuming CPU throughout
  (snapshot at 15:50:50: cadical300 totalizer 96.2 CPU-s / 86 MB; cadical195
  direct 93.9 CPU-s / 143 MB, both still increasing), but produced no terminal
  message before the watchdog killed them. Their logs contain only the `built`
  record. rc=1 is the driver's TerminateProcess code, **not** a native crash or
  evidence of UNSAT/SAT. They are honestly "externally stopped bounded UNKNOWN
  with no result or statistics", weaker evidence than a graceful solver timeout.
- The two timer arms wrote finished `UNKNOWN` JSON and exited rc=0. Heartbeat
  progress files reached elapsed ~754.5 s and `os._exit(0)` avoided the round23
  teardown anomaly. Glucose42 was configured with `rnd-seed=20261227`
  (`configured` recorded in its JSON). Both exceeded round23 conflict counts at
  600 s despite being only 780 s runs (round23: Glucose42 direct 494,464
  conflicts; MapleCM totalizer 232,737 conflicts), consistent with healthy
  search; MapleCM's `propagations: 0` is a wrapper non-report and must not be
  read literally.
- No `FOUND_*.json` exists; `proofs/` is empty. No arm returned SAT or UNSAT.

## 4. SAT verification and UNSAT proof handling

`run_arm.py` has an independent model verifier. If any solver returns SAT it
checks (i) the returned full model satisfies every clause of the built CNF,
(ii) decoded `P,N` are distinct in-range ternary sets, (iii) normalized
`P_0=1,N_0=0`, (iv) support <=S and nonzero, and (v) direct integer point-load
computation from W(3,7) lines gives equal plus/minus loads at all 400 points
(`Mx=0`). Only then does it write `FOUND_<tag>.json`; any SAT model would be
reported to the lead immediately after a separate recheck. No `FOUND_*.json`
exists unless explicitly listed below.

No final arm had proof logging enabled. This was a deliberate reliability and
scratch-size choice: CaDiCaL wrappers were run plain under an external watchdog,
and requesting DRUP would buffer a potentially huge proof through the PySAT
wrapper. Therefore if any final arm had returned UNSAT it would be
solver-confirmed on the exact verified CNF but without a saved/checked DRUP
certificate; should that occur we state that limitation explicitly rather than
calling it a proof-checked result. Under the actual outcomes reported above this
distinction does not arise unless noted.

## 5. Honest conclusion

1. The verified reduction/CNFs were reproduced exactly and re-audited in scratch.
2. S40 was **not decided**. The strongest completed evidence is two graceful
   bounded UNKNOWN results at 780 s (Glucose42 seeded direct with 1.30M conflicts;
   MapleCM totalizer with 0.69M conflicts). Two CaDiCaL plain-solve arms ran
   until the external watchdog stopped them and returned no result or stats.
3. Consequently there is no new rigorous negative: no proof that every nonzero
   signed kernel vector has support >40, no exclusion of trades a<=20, and no
   increase of the rigorous lower bound. No positive witness/trade was found.
4. The new engineering finding is that on installed PySAT 1.9.dev27, CaDiCaL
   and Kissat wrappers lack interrupt support; timer+interrupt drivers silently
   kill them at deadline. Round23's two CaDiCaL arms are explained this way and
   were not proof-logging crashes. Kissat404 also crashed natively (0xC0000005)
   twice here and is currently unusable on these CNFs; that is a tool failure,
   not evidence. Future CaDiCaL work should use an external supervisor (as here),
   native conflict budgets if calibrated, or a standalone binary.

Scope adherence: only new scratch `scratch/kernel-proof-round26/` was written;
all tracked files read-only. No commits/push. No heavy workflow started. No
task process remains. Final headline: **no SAT witness, no UNSAT proof, S40
UNKNOWN; no trade lower-bound improvement claimed.**
