# REPORT — round17 fixed-Y0 disjoint 2-cover: dedicated longer cube + symmetry-broken CaDiCaL195 portfolio

**Verdict: UNKNOWN / bounded wall-clock timeout. No SAT model, no UNSAT result, no DRAT proof, no witness.** The final dedicated run (tag `r17`) externally killed all **16 active single-thread workers** at its 790 s hard deadline (20:00:52 → 20:14:02 JST, elapsed 790.81 s): **all 15 plain point-0 cubes + full-instance SB2 CaDiCaL195 default** returned no result and are `TIMEOUT` = UNKNOWN. The 8 queued stable symmetry-broken backup arms were `NOT_STARTED`. This is **not** a negative result: existence and non-existence of a 2-cover disjoint from Y0 remain undecided by this round. No tracked file was edited; only new gitignored `scratch/y0-sat-round17/` (~0.34 MB) was written.

Earlier launches: attempt1 aborted at 234.88 s by a launcher telemetry exception (all 16 workers were still cleanly killed, no solver result, CPU sampled); attempt2 ran ~73 s and was stopped to meet the lead's 20:14 hard deadline (unmeasured CPU). Both are documented in §4; the final run is §2–§3.

## 1. What is new versus round15/round16

- Round15 launched 22 workers on this 300-variable CNF; all 15 cubes and 7 full arms were force-cut at ~613 s wall under heavy contention, with only ~136–229 sampled CPU-s per cube (and several samples lost). Round16 launched at most 10 workers at 805 s; only the plain backup cube `cube195_p0_01` ran among cubes (~595 sampled CPU-s) and all SB arms timed out; one configured CaDiCaL300 arm crashed.
- Round17 makes **all 15 point-0 cubes** active together on the 16 logical processors, each as a single-thread CaDiCaL195 point+plane worker with **no SB and no random transformation**, plus the unmodified full-instance **SB2 CaDiCaL195 default** arm in slot 16. Eight stable SB variants are queued only as replacements for early-finished cubes.
- The cube split is the complete disjoint partition at point 0: the six free lines through point0, exactly two chosen (`pair true`, other four false), 15 pairs. Every full assignment satisfies exactly one cube. Therefore if all 15 cubes were UNSAT the residual would be UNSAT; if any is SAT its model validated against the original rows is a full witness. No SB is applied inside a cube because SB is only valid on the G-invariant full instance. `sb2_cad195_pp_default` is the round16-audited exact lex-leader on 32 bits with 480 aux vars / 2,820 SB clauses; it is equisatisfiable with the full base formula and a SAT model needs no reconstruction.
- Instance/scripts `instance.json`, `solve_one.py`, `stab_analysis.json` are byte-identical copies from tracked round16, whose build/SB audits are trusted here. Point+plane base is 300 vars / 20,800 clauses; a cube adds 6 units → 20,806 clauses; SB2 default is 780 vars / 23,620 clauses. Smoke calibration (`calib/`): cube 2,002 conflicts in 0.325 s solve wall; SB2 default 2,001 conflicts in 0.329 s; both `BUDGET_EXHAUSTED` as intended.

Hardware: AMD Ryzen 7 5800HS, **8 physical cores / 16 logical processors** (not 15 physical cores). Launching 15 cubes + 1 SB arm fills all 16 logical processors; per-worker speed depends on other host load.

## 2. Host contention actually observed

Other round17 teammates used substantial CPU for the first half of our window despite an initially quiet baseline at 19:48–19:52 JST (~1.7 cores total).

| time JST | measurement |
|---|---|
| 19:55:51, attempt1 | 10 s `Get-Process` CPU delta: total **15.93 logical CPU-s/s (99.6% of 16)**. Four multithreaded python a17 jobs (PIDs 30944, 30968, 7932, 29900) at ~2.29/1.73/1.72/1.71 cores ≈7.45 cores; `quotient_search` (bfixed scratch) also running; desktop/OS ~1 core. Our 16 workers averaged only **0.311 CPU-s/wall-s** over attempt1. |
| 19:58:34, between attempts | other workloads alone: total 12.78 logical CPU-s/s; PID 30944 3.78 cores; **8 `quotient_search` processes each ~0.92–0.96 core** (~7.4 cores total). |
| 20:02:57, final | our 16 workers' cumulative CPU 794.3 s over 121.7 s wall = **6.53 logical CPU-s/s aggregate**; seven `quotient_search` processes still active. |
| 20:06:47, final | our workers' cumulative CPU 3,239.5 s over 353.3 s = **9.17 logical CPU-s/s aggregate**; `quotient_search` had exited; only one other python process (~83 MB) noted; a17 multithreaded jobs gone. |
| 20:14:02, final kill | full-run per-worker average **0.667 CPU-s/wall-s** (range 0.637–0.690), aggregate **10.67 logical CPU-s/s**; per-worker total CPU 503.64–545.47 s. |

Thus 16 hyperthreaded workers on 8 physical cores accumulated up to ~10.7 per-logical-processor CPU-s per wall second once competing jobs ended, but only ~0.31–0.41 each during the congested first minutes. Sampled CPU seconds are logical-processor time (SMT siblings each count), so aggregate can exceed 8.

## 3. Final run results

Launcher PID 5576, watchdog PID 37264, `max_parallel=16`, wall budget 790.0 s, start 20:00:52.3 JST, deadline 20:14:02.3 JST; all 16 launched at +0.0–0.6 s. CPU/RSS columns are the Win32 `GetProcessTimes`/`GetProcessMemoryInfo` sample taken immediately before external kill at deadline. Logs are 0 bytes because PySAT emits statistics only when solve returns; killed runs have **no conflict counts**.

| job | solver / variant / SB | wall s | CPU s (user+sys) | avg CPU-s/wall-s | RSS MB at kill | outcome |
|---|---|---:|---:|---:|---:|---|
| cube195_p0_01 | cadical195 / point+plane / none | 789.99 | 534.75 (523.95+10.80) | 0.677 | 49.3 | TIMEOUT/UNKNOWN |
| cube195_p0_02 | cadical195 / point+plane / none | 790.01 | 545.47 (535.75+9.72) | 0.690 | 50.8 | TIMEOUT/UNKNOWN |
| cube195_p0_03 | cadical195 / point+plane / none | 790.01 | 535.22 (524.92+10.30) | 0.677 | 48.7 | TIMEOUT/UNKNOWN |
| cube195_p0_04 | cadical195 / point+plane / none | 790.04 | 519.03 (507.98+11.05) | 0.657 | 42.3 | TIMEOUT/UNKNOWN |
| cube195_p0_05 | cadical195 / point+plane / none | 790.04 | 503.64 (491.69+11.95) | 0.637 | 48.6 | TIMEOUT/UNKNOWN |
| cube195_p0_12 | cadical195 / point+plane / none | 790.04 | 530.52 (518.47+12.05) | 0.672 | 48.9 | TIMEOUT/UNKNOWN |
| cube195_p0_13 | cadical195 / point+plane / none | 790.05 | 534.55 (523.47+11.08) | 0.677 | 51.8 | TIMEOUT/UNKNOWN |
| cube195_p0_14 | cadical195 / point+plane / none | 790.06 | 511.47 (500.25+11.22) | 0.647 | 49.9 | TIMEOUT/UNKNOWN |
| cube195_p0_15 | cadical195 / point+plane / none | 789.97 | 513.22 (502.06+11.16) | 0.650 | 50.0 | TIMEOUT/UNKNOWN |
| cube195_p0_23 | cadical195 / point+plane / none | 789.97 | 504.86 (492.91+11.95) | 0.639 | 49.5 | TIMEOUT/UNKNOWN |
| cube195_p0_24 | cadical195 / point+plane / none | 789.96 | 530.23 (519.42+10.81) | 0.671 | 49.6 | TIMEOUT/UNKNOWN |
| cube195_p0_25 | cadical195 / point+plane / none | 789.96 | 531.86 (520.36+11.50) | 0.673 | 48.6 | TIMEOUT/UNKNOWN |
| cube195_p0_34 | cadical195 / point+plane / none | 789.96 | 544.67 (533.22+11.45) | 0.689 | 50.2 | TIMEOUT/UNKNOWN |
| cube195_p0_35 | cadical195 / point+plane / none | 789.96 | 532.47 (522.88+9.59) | 0.674 | 50.3 | TIMEOUT/UNKNOWN |
| cube195_p0_45 | cadical195 / point+plane / none | 789.90 | 543.95 (532.31+11.64) | 0.689 | 49.4 | TIMEOUT/UNKNOWN |
| sb2_cad195_pp_default | cadical195 / point+plane / SB2 32-bit | 789.81 | 520.73 (509.73+11.00) | 0.659 | 51.7 | TIMEOUT/UNKNOWN |

Final-run aggregates (16 sampled timeouts): total **8,436.64 CPU-s**, mean 527.29 CPU-s, range 503.64–545.47; wall sum 12,639.73 s; mean per-worker utilization 0.667 CPU-s/wall-s. The 15 cubes alone: 7,915.91 CPU-s, mean 527.73, range 503.64–545.47; SB2 default 520.73 CPU-s. Peak RSS observed by periodic sampling was ~55–57 MB for workers that were near 50 MB at kill. `summary_r17.json`, `status_r17.json`, `results/*.json` (16 timeout records), `launcher_r17.out`, and `final_summary.json` hold the raw evidence.

Queued never started (8): `sb2_cad195_pp_seeded`, `sb2_cad195_pp_seeded2`, `sb2_cad195_pp_rnd3`, `sb3_cad195_pp_default`, `sb2_cad195_po_default`, `sb2_cad300_pp_default`, `sb2_glucose42_pp_rnd`, `sb2_maplechrono_pp_rnd` — all stable in round16 except the deliberately omitted crashing cadical300 configured/randomized arm; none was exercised round17.

## 4. Aborted launches and launcher hardening

**Attempt1 (19:54:19, wall 1200, tag r17, launcher PID 9204).** 16 workers (same config) ran normally; at +233.1 s an external status read coincided with the launcher's `os.replace(status_r17.json.tmp, status_r17.json)`, raising `PermissionError: [WinError 5]`. The exception path sampled and killed every worker in `finally` (no solver result, no crash of any solver); elapsed 234.88 s, watchdog exit rc 0, statuses all `KILLED_LAUNCHER_FINALLY`. Per-worker CPU at clean kill: **1,160.17 CPU-s total**, mean 72.51, range 45.61–111.40, mean utilization 0.311 CPU-s/wall-s — a direct signature of the a17+quotient contention above. Artifacts: `attempt1_r17_aborted/` (full heartbeat log, per-job samples, watchdog log). This was a launcher bug, not a solver outcome; all 16 runs are aborted partial work, not timeouts of the final budget.

**Fix.** `run_portfolio.py` `atomic_write` now: writes unique temp, retries `os.replace` up to 5 times on `PermissionError`, then falls back to a direct in-place write, returns False instead of raising; `write_status` is wrapped so telemetry can never terminate the portfolio. Final run: `launcher_error: null`, `watchdog_exit_code: 0`, watchdog log `DONE_FLAG_NORMAL`, no process matching `y0-sat-round17` remained after 20:14:03, `active_pids_r17.txt` empty.

**Attempt2 (19:59:31, wall 1050).** Stopped at 20:00:44 with `taskkill /PID 23244 /T /F` after the lead set hard deadline 20:14 JST; launcher, watchdog and all 16 workers terminated (verified), no result; ~72.7 s wall. Archived `attempt2_deadline_reset/`; its CPU was not sampled per job and is excluded from totals.

**Round17 cumulative dedicated compute (attempt1 + final; attempt2 excluded, positive but unmeasured):** **9,596.81 sampled CPU-s**. Per job totals across those two launches range **563.62–653.92 CPU-s** (mean 599.80; cubes 580.34–653.92, mean 600.84; SB2 default 584.19 = 63.46 + 520.73). For comparison round16 sampled 5,691.21 CPU-s over 10 workers; final run alone delivered 8,436.64 CPU-s (1.48×), and every cube received at least ~580 cumulative CPU-s versus round15's ~136–229 each. This is compute delivered, not evidence about relative solver difficulty.

## 5. What can and cannot be concluded

Can conclude:
- The tracked Y0 residual remains exactly the 300-variable point+plane CNF; the 15 point-0 pair cubes form a complete disjoint split. For the first time all 15 cubes ran concurrently to a dedicated external wall deadline on a 16-logical-processor host, each with 503.64–545.47 sampled CPU-s in the final launch (at least 580.34 including attempt1).
- Under the final 790 s wall and observed contention, **none of the 15 cubes and not the full-instance SB2 CaDiCaL195 default arm returned SAT or UNSAT**; all 16 are UNKNOWN timeouts, no witness/proof exists, and the 8 queued SB variants were never run. The run itself gives no existence or non-existence proof and no individual cube UNSAT claim.
- The external kill and evidence collection worked in the final run: exact per-worker CPU/RSS at kill, zero surviving processes, zero-byte solver logs explained by PySAT's return-only stats.
- The aborted attempt1 is only evidence of delivered partial CPU under contention and of the launcher telemetry race; it contributed no solver result.

Cannot conclude:
- No SAT model and no UNSAT/DRAT certificate; UNKNOWN is not negative evidence. No conflict counts for any killed run, so no quantitative solver-config comparison or progress rate is inferred. Round17 did not test whether longer than 790 s uninterrupted per cube or SB default would finish.
- No claim that SB helps or hurts: SB2 default timed out at 520.73 CPU-s final (584.19 cumulative with attempt1), but there are no completed solves either way.
- No guarantee that host contention would have been lower with fewer workers; it was due to other concurrent round17 workloads, and per-worker totals remain below the ideal exclusive-core run. Queued arms and the crashing CaDiCaL300 configured combination were not validated.

## 6. Artifacts and reproduction

See `README.md` §5 for commands. Key artifacts: `configs_r17.json`, `run_portfolio.py`, `watchdog_r17.py`, `launcher_r17.out`, `summary_r17.json`, `status_r17.json`, `results/*.json`, `watchdog_r17.log`, `final_summary.json` (rows + aggregates + aborted attempts + independent witness audit), `verify_witness_r17.py` → `witness_independent_verification.json` (`witness_count: 0`, `any_valid_witness: false`; Y0 audited 100 distinct lines load2). Aborted evidence in `attempt1_r17_aborted/` and `attempt2_deadline_reset/`; calibration in `calib/`; 2-worker 6 s dry run in `dryrun/`. Re-run `python finalize_r17.py` to regenerate the summary table from scratch-local files only.

## 7. Bounded suggestions if continuing

1. If another dedicated slot is authorized, repeat the same 16-worker config when no other teammate workloads run: final observed 0.667 CPU-s/wall-s vs 0.311 in attempt1 implies a truly exclusive 16-logical-processor run could give each worker substantially more CPU-s for the same wall.
2. If only fewer slots are available, prioritize fewer cubes with pinning/affinity to one physical core each over 16 hyperthreaded contenders, but accept incomplete coverage of the 15-way partition; alternatively prioritize `sb2_cad195_pp_default` alone for a much longer wall.
3. Consider enabling native conflict-limit progress reporting or a native CaDiCaL binary for per-timeout conflict counts if relative progress is needed; keep proof logging off unless a run is expected to finish (PySAT proof teardown issue noted round15), and avoid the cadical300+configure/permutation crash combination.
