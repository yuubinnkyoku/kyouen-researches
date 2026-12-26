# REPORT — a22-trade-round23 (task-102)

## 0. Scope and provenance

Scratch-only round23 task. All new files exist exclusively under `scratch/a22-trade-round23/`;
**no commits and no tracked edits**. `output/initial_git_status.txt` snapshots the tracked working tree
before work (it already had unrelated `n11` CSV modifications from other work, untouched).
Core scripts are byte-identical copies of tracked round22
`research/experiments/w37-a21-trade-round22-20261227`: `common.py`, `structure.py`, `pattern_model.py`,
`run_compact_suite.py`, `audit_compact.py`, `regress_tracked.py`, `aggregate_results.py` (SHA-256
`identical_to_tracked=true` in `output/results_summary.json → scripts`). New round23 files:
`run_pooled.py` (persistent pool driver), `finalize_round23.py` (authoritative final aggregation),
`aggregate_round23.py` (earlier general aggregator; not used for final conclusions).
Environment: Windows, Python 3.12.13, OR-Tools CP-SAT **9.15.6755**, 16 logical cores, shared host.
Inputs read: tracked round22 scripts/README/REPORT, tracked round9 `pattern_bounds.json` and
`runs_summary.json`, tracked round21/round22 `output/results_summary.json`, tracked round18/round19
structure modules (read-only via `regress_tracked.py`), W(3,7) geometry via tracked round9
`quotient.geometry(7)` through the copied `common.py`.

## 1. Result summary

| item | result |
|---|---|
| a22 compact patterns | **210** = 41,175? no: brute = derived, S distribution `{4:1,5:4,6:10,7:20,8:35,9:56,10:84}` |
| a22 cases | 210 patterns × 5 reps = **1050** |
| primary tag `c120_w1_p16` full pass | **508.33 s**; **1049 INFEASIBLE + 1 UNKNOWN** |
| sole UNKNOWN | `D1111` rep `(2,3)`: solve 119.976 s, build 1.752 s, wall 121.734 s, conflicts 670, branches 28459 (at 120 s limit) |
| same-protocol retry `D1111_23` | **UNKNOWN** again: solve 120.031 s, build 10.499 s, wall 130.537 s, conflicts 574, branches 19932 |
| resolution `c600_w4_p4` `D1111_23` | **INFEASIBLE**: solve **84.508 s**, build 2.578 s, wall 87.093 s, conflicts 549, branches 38532, workers 4, limit 600 s, pool wall 112.19 s |
| pilot `c120_w1_p16_pilot` (24-case sample) | **24/24 INFEASIBLE**, pool wall 111.10 s; already `D1111_23` **INFEASIBLE at w1/120 s, solve 99.058 s** |
| combined resolution | **1050/1050 resolved INFEASIBLE, 0 unresolved** (1049 primary c120 + 1 resolution c600_w4_p4) |
| FOUND / FEASIBLE / OPTIMAL / WORKER_ERROR | **0 / 0 / 0 / 0** |
| fresh a22 audit | **PASS** — 210 patterns, max entry 7, max pair sum 8, 84 zero-none boundary, 2100 count checks, 1050/1050 geometry cases, wall 9.49 s |
| tracked a18/a19 regression | **PASS** — 75/75 + 175/175 stats/patterns/counts/universes/geometry |
| serialization smoke (2 s, excluded) | **PASS** — complete UNKNOWN record, a=22, n2_upper=22, fixed_n2=null, 974 vars, 14127 constraints |
| primary raw/summary cross-check | **PASS** — 1050 raw, summary rows 1050, `summary_matches_raw=true`, errors=[], extra=[], missing=[] |
| conditional nonpartial lower bound | **a≥23** |
| general all-trades computational lower bound | **a≥20 remains** (partial-spread a20/a21/a22 open) |
| rigorous combinatorial lower bound | **a≥15 unchanged** (tracked) |

## 2. Exact conditional conclusion

All 1050 a22 nonpartial compact cases have an INFEASIBLE CP-SAT result: 1049 in primary tag
`c120_w1_p16` (w1/120 s/seed 2026122620/n2_upper=22) and `D1111` rep `(2,3)` in tag `c600_w4_p4`
(same encoding/seed/n2_upper, w4/600 s). The pilot additionally proved that case INFEASIBLE under the
exact primary protocol at w1/120 s. Therefore:

* **a=22 nonpartial trades (n2=1..22) are excluded computationally, conditional on**: tracked H8
  normalization certificate; tracked round9 `a≤23 ⇒ k_p≤2` and a22 `n2≤22` bounds; derived
  Gamma-degree/class-count necessary-condition reduction; independent arithmetic+geometry audit PASS;
  OR-Tools CP-SAT exactness; primary summary/raw cross-check; and the `c600_w4_p4` INFEASIBLE resolution
  of the single primary UNKNOWN.
* With tracked round21 a20 (350/350 INF, tag `c120_w1_p8`, n2_upper=14), tracked round22 a21
  (630/630 INF, tag `c120_w1_p16`, n2_upper=18) and earlier tracked a≤19, the **conditional nonpartial
  lower bound is a≥23**. a=23 nonpartial is untouched/open.
* **The general all-trades lower bound remains a≥20** and does not rise: partial-spread a=20, a=21 and
  a=22 (n2=0) remain OPEN (tracked round9 `partial_a20`/`partialL_a20`, `partial_a21`/`partialL_a21`,
  `partial_a22`/`partialL_a22` all UNKNOWN at 90 s/180 s; not rerun here). This suite covers nonpartial
  n2∈1..22 only. a=23 partial also untouched. Rigorous combinatorial lower bound a≥15 unchanged.
* **Do not state** an unconditional/all-trades lower bound a≥23, an a22 partial-spread exclusion, a
  single-pass 1050/1050 c120 result, or any new 2-cover/fixed-Y0 claim. No DRAT/external proof checking;
  one exact solver engine; compact necessary-condition model only (no direct full-400-line a22 model).

## 3. Structure, audit and regression

`structure.py` generalized `Structure(22)`: OTHER=20, MAX_DEG=7 (a−15), EDGE_SUM=8 (a−14), MIN_S=4,
MAX_S=10 (a−12). Positive tuples with r0+r1d≤8, s1+s2≤8, 4≤S≤10: **210**; S counts
1,4,10,20,35,56,84; 84 boundary patterns at S=10 have none=0 on both sides.

Fresh audit `python -B scratch/a22-trade-round23/audit_compact.py --a 22` (wall **9.49 s**, stderr empty)
→ `output/a22/audit_compact.json`: independent brute tuple enumeration equals derived patterns; max
entry 7, max pair sum 8; independent Pc/Nc recomputation equals `Structure.requirements` with **2100**
count checks (210×5 classes×2 sides), capacities 49/49/49/49/196; zero counts only P:{a0,a1,none},
N:{r1,r2,none}; 84 none=0 boundary patterns accepted; raw line-set intersections partition the 392 lines
outside p0 as 49/49/49/49/196 for all 5 reps; all **1050/1050** pattern×rep candidate universes, class
sizes, shared sets, fixed-line/candidate incidence totals checked.

Regression `regress_tracked.py` wall 3.19 s → `output/regression_tracked_a18_a19.json`: generalized
structure matches tracked round18 a=18 (15 patterns ×5=75) and round19 a=19 (35×5=175) exactly for
patterns, constants, requirements, classify partitions and every stats field; common.py SHA equals
tracked common.

## 4. Encoding and persistent-pool protocol

Pooled worker calls the copied `pattern_model.build_model(st, rep, pattern, geom, add_edge=True,
fixed_n2=None, n2_upper=22, add_class_degree_lb=True)` and the same extraction/verification as
`pattern_model.main`. Encoding model `compact_pattern_general_v1`:
* Bool P/N candidates in active classes (universes sizes 98..392); exact class counts and totals
  OTHER=20; shared-candidate disjointness;
* at all 400 points equal incidence Aexpr=Rexpr and both ≤2; `x_p ⇔ k_p=2` with p0 forced;
  `n2=Σx_p ≤ 22` (not fixed);
* exact fixed-line Gamma degrees r0,r1d,s1,s2; selected-line degree ≤7; selected P-lines in a0/a1 and
  N-lines in r1/r2 degree ≥1; edge inequality rdeg(l)+rdeg(m)≤8 on adjacent selected same-side lines
  meeting at a double point q≠0.
Every actual normalized trade satisfies these necessary conditions; any solver solution is extracted
as A,R and independently checked by `common.verify` (sizes 22, disjoint, equal incidence) before FOUND;
none occurred.

`run_pooled.py`: `multiprocessing` **spawn** pool of 16 persistent worker processes. Each worker runs
`_init_worker` once: imports OR-Tools (module import) and calls `ST.load_geometry()` once, builds
`Structure(22)` once. Each task builds a **fresh** `CpModel` + `ctx` via `build_model` and a **fresh**
`CpSolver` with `max_time_in_seconds`, `num_search_workers`, `random_seed`; cached geometry is read-only.
Parent assigns one task per completion (`imap_unordered(chunksize=1)`), writes each raw JSON atomically
(temp file in same dir + `os.replace`) as it finishes, logs progress/heartbeats, and writes summary at end.
Raw record = same fields as `pattern_model.main` plus `tag`, `worker_pid`, `process_wall_measured`, and
`FOUND` (False when not feasible). `process_wall_measured` = parent enqueue timestamp to worker result
receipt (includes pool startup/queue wait and worker build+solve); not comparable to old per-subprocess
wall. Each raw carries `tag` only; summary adds `returncode` rows.

First full pass (tag `c120_w1_p16`, started 03:25:16, pool wall **508.33 s**): 1050 raw;
**1049 INFEASIBLE, 1 UNKNOWN**. 16 distinct worker PIDs in first pass, each handled 58..72 cases
(verified from raw `worker_pid`); first-pass timing from archived summary: solve min/median/max/sum
0.225 / 3.734 / 119.976 / 5918.518 s; build 0.327 / 2.255 / 4.575 / 1988.296 s; wall
0.573 / 6.435 / 121.734 / 7909.047 s; process_wall 28.05 / 314.14 / 507.56 / 324389.47 s; conflicts sum
201020; branches sum 8012274 (values from `output/a22/retry/attempt1/c120_w1_p16_summary.json`).
Solve ≥10 s: 227 cases; ≥30 s: 11; ≥60 s: 2 (119.976 `D1111_23` UNKNOWN and 70.178 `D1111_46` INF).
All 5 reps ×210 patterns present; no missing/invalid/extra raw. No non-INF completion besides `D1111_23`.

Retry: archived original first-pass `D1111_23.json` and summary in `output/a22/retry/attempt1/`.
Same-tag `--resume` retry (only missing `D1111_23`, same w1/120 s/seed) returned **UNKNOWN** at
solve 120.031 s (build 10.499, conflicts 574, branches 19932); second attempt raw/summary/log copied to
`output/a22/retry/attempt2/`. Final primary tag dir therefore has 1050 raw = 1049 INFEASIBLE +
`D1111_23` UNKNOWN (retry record); final `c120_w1_p16_summary.json` includes all 1050 rows with 1049 INF
+ 1 UNKNOWN and `summary_matches_raw=true`; distinct worker PIDs across final raw = 17 (16 original +
1 retry PID). `finalize_round23.py` treats the first pass separately using archived attempt1 summary.
Per-case TSV records primary status/solve and resolved_by/status/solve.

Resolution (tag `c600_w4_p4`, separate dir): 4 pool processes, one case `D1111:2,3`, `--workers 4
--timeout 600`, same seed/n2_upper/encoding. Raw: status **INFEASIBLE**, solve **84.508 s**, build 2.578 s,
wall 87.093 s, conflicts 549, branches 38532, pid 22992, `FOUND=false`; model sizes identical to primary
(974 vars, 14127 constraints, nP=nN=294, shared=196, nmodel metadata identical). Pool wall 112.19 s,
1/1 INF, no FOUND/anomaly. Model hash not separately recorded; identical encoding evidenced by same
build function/arguments/geometry and equal model sizes/metadata across main smoke, pool smoke, primary
and resolution records (`encoding_probe_equal_main_pool_resolution=true`).

Pilot `c120_w1_p16_pilot`: evenly spaced 24 of 1050 cases, 16 persistent workers, w1/120 s; 24/24
INFEASIBLE, pool wall 111.10 s; includes `D1111_23` INFEASIBLE solve **99.058 s** (build 1.613,
wall 100.676, conflicts 730, branches 45106). Pilot and smoke live under `output/pilot/` and are excluded
from the official suite; pilot demonstrates the primary UNKNOWN is timing-dependent, not a different model.

Performance: persistent pool eliminated per-case OR-Tools import/geometry load overhead. Sum of
worker build+solve for primary first pass ≈7909 s over 16 workers ≈494 s, close to 508.33 s wall
(pool startup + dispatch + final writes ≈14 s). Compare tracked round22 a21 1223.04 s driver wall with
per-case subprocesses. a22 suite with larger models (n2_upper=22) finished in 8.47 min and is faster.

## 5. Aggregation checks and artifacts

`finalize_round23.py` (rc=0, stderr empty; stdout in `output/finalize_stdout.log`) re-reads all raw files:
* Primary: expected 1050, raw 1050, invalid 0, extra 0, missing 0; statuses
  `{INFEASIBLE:1049, UNKNOWN:1}`; every raw has model `compact_pattern_general_v1`, a=22, n2_upper=22,
  fixed_n2=null, internal_limit_s=120.0, workers=1, seed=2026122620, add_edge=true,
  add_class_degree_lb=true, OTHER=20, MAX_DEG=7, EDGE_SUM=8, MAX_S=10, tag `c120_w1_p16`, solve_s∈[0,180],
  FOUND false/absent; protocol_errors=[].
* Copied `aggregate_results.summarize_a(22, 'c120_w1_p16', 22)`: `summary_matches_raw=true`,
  `n_cases_raw=1050`, errors=[], extra_json=[].
* Resolution: protocol errors=[]; identity D1111 (2,3); status INFEASIBLE; workers=4,
  internal_limit_s=600.0, seed=2026122620, n2_upper=22; same model sizes as primary; summary 1 case,
  `{INFEASIBLE:1}`, timebox false.
* Combined: resolved_infeasible=1050, expected=1050, unresolved=[],
  `all_resolved_infeasible=true`.
* Audit pass true; regression ok true; encoding equal true.
* Final raw (1049 first-pass INF + retry UNKNOWN) timing: solve 0.225/3.734/120.031/5918.573 s; build
  0.327/2.255/10.499/1997.043 s; wall 0.573/6.435/130.537/7917.85 s; conflicts 0/52/1649/201366;
  branches 0/7439/77679/8026716. Per-rep status: every rep 209 INF + 1 UNKNOWN for rep `(2,3)`; all
  other reps 210/210 INF.

Artifacts (under `scratch/a22-trade-round23/`): `output/results_summary.json`,
`output/a22/results_summary.json`, `output/a22/audit_compact.json`, `output/regression_tracked_a18_a19.json`,
`output/a22/cpsat/c120_w1_p16/*.json` (1050), `output/a22/cpsat/c120_w1_p16_summary.json`,
`output/a22/cpsat/c600_w4_p4/D1111_23.json`, `output/a22/cpsat/c600_w4_p4_summary.json`,
`output/a22/retry/attempt1/` and `attempt2/`, `output/a22/per_case.tsv`, `output/a22/report_tables.txt`,
`output/a22/pool_c120_w1_p16.log`, `output/a22/pool_c600_w4_p4.log`, `output/pilot/` (24-case pilot +
smoke, excluded), `output/a22/probes/smoke_a22_D1111_23.json`, stdout/stderr logs, `README.md`, `REPORT.md`.

## 6. Limitations

* Compact INFEASIBLE is a finite exact-solver computation on a **necessary** condition model; soundness
  of the exclusion relies on the derived reduction and audit. No independent SAT engine/DRAT/LRAT proof;
  OR-Tools CP-SAT exactness trusted as reported; one solver engine only. No direct full-400-line a22 model.
* H8 normalization (5 R-pair orbits) and tracked round9 bounds (`a≤23 ⇒ k_p≤2`, a22 n2≤22, allowed
  n2=1..22) are inherited tracked inputs not re-proved here. Tracked a20/a21 results inherited, not rerun.
* The primary c120 first pass is 1049 INF + 1 UNKNOWN, not all-INF in one pass; the all-1050 statement
  combines first-pass INF with the w4/600 resolution (and pilot w1/120 INF). Same-protocol retry at
  w1/120 remained UNKNOWN, so CP-SAT wall-clock behaviour is not deterministic under host load.
* Pilot is a 24-case sample, not the suite; it is supporting evidence only and is excluded from official
  per-case counts. Pool `process_wall_measured` semantics differ from old subprocess driver.
* Partial-spread a20/a21/a22 and all a23 remain open; no claims about 2-covers, fixed-Y0, new trades,
  asymmetric covers, or external proof checking.
