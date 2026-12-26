# REPORT — a23-trade-round24 (task-109)

## 0. Scope and provenance

Scratch-only round24 task. All new files exist exclusively under `scratch/a23-trade-round24/`;
**no commits and no tracked edits**. `output/initial_git_status.txt` snapshots the tracked working tree
before work (it already had 12 unrelated `n11` CSV modifications from other work, untouched);
`output/final_git_status.txt` and the diff-stat snapshots are identical to the initial ones (no differences).
Core scripts are byte-identical copies of tracked round23
`research/experiments/w37-a22-trade-round23-20261227`: `common.py`, `structure.py`, `pattern_model.py`,
`run_compact_suite.py`, `audit_compact.py`, `regress_tracked.py`, `aggregate_results.py`, `run_pooled.py`
(SHA-256 equality in `output/results_summary.json → scripts`, all 8 `identical_to_tracked=true`).
New round24 files: `finalize_round24.py` (authoritative generic final aggregation/reporting; consumes
separate resolution tags) and `independent_checks_round24.py` (independent raw/summary/audit/provenance
checks, not importing finalize or aggregate_results).
Environment: Windows, Python 3.12.13, OR-Tools CP-SAT **9.15.6755**, 16 logical cores, shared host.
Inputs read: tracked round23 scripts/README/REPORT/outputs, tracked round22/round21 outputs, tracked
round9 `pattern_bounds.json` and `runs_summary.json`, tracked round18/round19 structure modules (read-only
via `regress_tracked.py`), W(3,7) geometry via tracked round9 `quotient.geometry(7)` through copied
`common.py`.

## 1. Result summary

| item | result |
|---|---|
| a23 compact patterns | **330** = brute tuple enumeration = derived; S distribution `{4:1,5:4,6:10,7:20,8:35,9:56,10:84,11:120}` |
| a23 cases | 330 patterns × 5 reps = **1650** |
| primary tag `c120_w1_p16` full pass | **1569.31 s** (26.16 min, started 04:33:48, finished 04:59:57); **1649 INFEASIBLE + 1 UNKNOWN** |
| sole primary UNKNOWN | `D1111` rep `(2,3)`: solve **120.018 s**, build 1.609 s, wall 121.632 s, conflicts 1452, branches 13060, pid 11588 (at 120 s internal limit) |
| resolution tag `c600_w4_p4` `D1111_23` | **INFEASIBLE**: solve **90.505 s**, build 1.366 s, wall 91.877 s, conflicts 1513, branches 21461, pid 30180, workers 4, limit 600 s, seed 2026122620, n2_upper=26, pool parallel 1, pool wall **97.74 s** (started 05:02:28, finished 05:04:06) |
| combined resolution | **1650/1650 resolved INFEASIBLE, 0 unresolved**, 1649 primary c120 + 1 resolution c600_w4_p4 |
| FOUND / FEASIBLE / OPTIMAL / WORKER_ERROR / timebox | **0 / 0 / 0 / 0 / false** |
| fresh a23 audit | **PASS** — 330 patterns, max entry 8, max pair sum 9, 120 zero-none boundary, 3300 count checks, 1650/1650 geometry cases, wall 10.33 s |
| tracked a18/a19 regression | **PASS** — 75/75 + 175/175 stats/patterns/counts/universes/geometry exact |
| serialization + pooled encoding smoke (2 s, excluded) | **PASS** — both UNKNOWN, identical encoding and sizes: 974 vars, 14127 constraints, nP=nN=294, shared=196, a=23, n2_upper=26, fixed_n2=null |
| primary raw/summary cross-check | **PASS** — 1650 raw, summary rows 1650, `summary_matches_raw=true`, errors=[], extra=[], missing=[] |
| independent raw/summary/provenance/combined checks | **PASS** — `ok=true`, `protocol_ok=true`, `resolution_protocol_ok=true`, errors=[], warnings=[], wall 1.47 s |
| conditional nonpartial lower bound | **a≥24** |
| general all-trades computational lower bound | **NOT raised to a≥24**; partial-spread a21/a22/a23 remain open (tracked round9 UNKNOWN; not rerun here) |
| rigorous combinatorial lower bound | **a≥15 unchanged** (tracked) |

## 2. Exact conditional conclusion

All 1650 a23 nonpartial compact cases have an INFEASIBLE CP-SAT result: 1649 in primary tag
`c120_w1_p16` (w1/120 s/seed 2026122620/n2_upper=26) and `D1111` rep `(2,3)` in tag `c600_w4_p4`
(same encoding/seed/n2_upper, w4/600 s). Therefore:

* **a=23 nonpartial trades (n2=1..26) are excluded computationally, conditional on**: tracked H8
  normalization certificate; tracked round9 `a≤23 ⇒ k_p≤2` and a23 `n2≤26` bounds; derived
  Gamma-degree/class-count necessary-condition reduction; independent arithmetic+geometry audit PASS;
  OR-Tools CP-SAT exactness; primary summary/raw cross-check PASS; independent raw/summary/provenance
  check PASS; and the `c600_w4_p4` INFEASIBLE resolution of the single primary UNKNOWN.
* With tracked round21 a20 (350/350 INF, tag `c120_w1_p8`, n2_upper=14), tracked round22 a21
  (630/630 INF, tag `c120_w1_p16`, n2_upper=18), tracked round23 a22 (all 1050 resolved INFEASIBLE:
  1049 c120_w1_p16 + 1 c600_w4_p4, n2_upper=22), earlier tracked a≤19, and this round24 a23, the
  **conditional nonpartial lower bound is a≥24** (all nonpartial sizes below 24 are conditionally
  excluded). Tracked explicit a=24 trade examples exist per the task brief/tracked prior, not
  re-verified here; hence the conditional nonpartial lower bound reads a≥24.
* **The general all-trades lower bound is NOT raised to a≥24 by this suite.** This task covers only
  nonpartial n2∈1..26. Partial-spread a=21, a=22 and a=23 remain **OPEN** (tracked round9
  `partial_a21`/`partialL_a21`, `partial_a22`/`partialL_a22`, `partial_a23`/`partialL_a23` all UNKNOWN
  at 90 s/180 s; not rerun here). Tracked round23 listed partial a20 open too; a20 partial is likewise
  not addressed here. Tracked round23's general all-trades computational lower bound a≥20 is therefore
  unchanged by this nonpartial-only suite. Rigorous combinatorial lower bound a≥15 unchanged.
* **Do not state** an unconditional/all-trades lower bound a≥24, an a23 partial-spread exclusion, a
  single-pass 1650/1650 c120 result, or any new 2-cover/fixed-Y0/trade-found claim. No DRAT/LRAT/external
  proof checking; one exact solver engine; compact necessary-condition model only (no direct
  full-400-line a23 model).

## 3. Structure, audit and regression

`structure.py` generalized `Structure(23)` (unchanged tracked copy): OTHER=21 (a−2), MAX_DEG=8 (a−15),
EDGE_SUM=9 (a−14), MIN_S=4, MAX_S=11 (a−12). Positive tuples with r0+r1d≤9, s1+s2≤9 and 4≤S≤11:
**330**, S counts 1,4,10,20,35,56,84,120 for S=4..11. The a23 S distribution is the prior a22 distribution
extended by S=11:120. 120 boundary patterns at S=11 have none=0 on both sides.

Fresh audit `python -B scratch/a23-trade-round24/audit_compact.py --a 23` (wall **10.33 s** inside JSON,
10.72 s command; stderr empty) → `output/a23/audit_compact.json`:
* independent brute tuple enumeration equals derived patterns: **330**, `patterns_brute_equal_derived=true`;
  max entry 8, max pair sum 9; S distribution exact `{4:1,5:4,6:10,7:20,8:35,9:56,10:84,11:120}`;
  boundary S=11 zero-none patterns **120** accepted on both sides.
* independent Pc/Nc recomputation equals `Structure.requirements` with **3300** count checks
  (330×5 classes×2 sides); capacities 49/49/49/49/196; zero counts exactly in allowed places
  P:{a0:120,a1:120,none:120}, N:{r1:120,r2:120,none:120}; constants OTHER=21, MAX_DEG=8, EDGE_SUM=9,
  MIN_S=4, MAX_S=11.
* raw line-set intersections partition the 392 lines outside p0 as 49/49/49/49/196 for all five reps;
  all **1650/1650** pattern×rep candidate universes, class sizes, shared universes (49..392), fixed-line
  and candidate incidence totals checked (per rep: |Puniv|,|Nuniv| 98..392, shared 49..392, 330 patterns).
  The copied generic audit already asserts these arithmetic/geometry facts; the a23-specific closed-form
  counts/Sdist/boundary/zero-class tallies are additionally asserted in `independent_checks_round24.py`
  and `finalize_round24.py`.

Regression `regress_tracked.py` wall 3.51 s (JSON) / 4.19 s command, stderr empty →
`output/regression_tracked_a18_a19.json`: generalized structure matches tracked round18 a=18 (15 patterns
×5=75 stats) and round19 a=19 (35×5=175 stats) exactly for patterns, constants, requirements, classify
partitions and every stats field; copied `common.py` SHA-256
`12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048` equals tracked round18/round19 common.

## 4. Encoding and persistent-pool protocol

Pooled worker calls the copied `pattern_model.build_model(st, rep, pattern, geom, add_edge=True,
fixed_n2=None, n2_upper=26, add_class_degree_lb=True)` and the same extraction/verification as
`pattern_model.main`. Encoding model `compact_pattern_general_v1` (a=23):
* Bool P/N candidates in active classes; exact class counts and totals OTHER=21; shared-candidate
  disjointness.
* At all 400 points equal incidence Aexpr=Rexpr and both ≤2; `x_p ⇔ k_p=2` with p0 forced; `n2=Σx_p ≤ 26`
  (not fixed).
* Exact fixed-line Gamma degrees r0,r1d,s1,s2; selected-line degree ≤8; selected P-lines in a0/a1 and
  N-lines in r1/r2 degree ≥1; edge inequality rdeg(l)+rdeg(m)≤9 on adjacent selected same-side lines
  meeting at a double point q≠0.
Every actual normalized trade satisfies these necessary conditions; any solver solution is extracted as
A,R and independently checked by `common.verify` (sizes 23, disjoint, equal incidence) before FOUND;
none occurred.

`run_pooled.py`: `multiprocessing` **spawn** pool of 16 persistent worker processes. Each worker runs
`_init_worker` once: imports OR-Tools and calls `ST.load_geometry()` once, builds `Structure(23)` once.
Each task builds a **fresh** `CpModel` + `ctx` via `build_model` and a **fresh** `CpSolver` with
`max_time_in_seconds`, `num_search_workers`, `random_seed`; cached geometry read-only. Parent assigns
tasks one per completion (`imap_unordered(chunksize=1)`), writes each raw JSON atomically as it finishes,
logs progress, and writes summary at end. `process_wall_measured` = parent enqueue timestamp to worker
result receipt (includes pool startup/queue wait and worker build+solve); not comparable to old
per-subprocess wall.

First/only primary full pass (tag `c120_w1_p16`, 04:33:48→04:59:57, pool wall **1569.31 s**): 1650 raw;
**1649 INFEASIBLE, 1 UNKNOWN**. 16 distinct primary worker PIDs, each handled 85..127 cases (verified
from raw `worker_pid`; counts: 2040:93, 3608:121, 4932:120, 5368:107, 6204:96, 8828:99, 11588:108,
13084:110, 15184:86, 15376:91, 22100:94, 22192:96, 22940:127, 26540:85, 27980:101, 29152:116).
Primary timing over all 1650 raw: solve min/median/max/sum 0.206 / 5.929 / 120.018 / 18317.895 s; build
0.304 / 2.579 / 18.595 / 6538.657 s; wall 0.519 / 9.800 / 121.632 / 24861.82 s; process_wall 31.41 /
594.465 / 1566.65 / 1144173.38 s; conflicts 0/4/1452/154185; branches 0/4964/32925/7570594. Over 1649
INFEASIBLE primary cases only: solve 0.206/5.922/109.885/sum18197.877 s; build 0.304/2.579/18.595/
6537.048 s; wall 0.519/9.788/111.913/24740.188 s; conflicts 0/4/1318/152733; branches 0/4964/32925/
7557534. Solve ≥100 s: **5 cases** (`D1111_23` UNKNOWN 120.018, `D1131_27` INF 109.885, `D1113_46`
INF 108.218, `D1111_26` INF 103.876, `D1111_46` INF 100.568); `D1111_24` INF 96.723 is just below
100 s. All 1650 pattern×rep keys present; no
missing/invalid/extra raw; no anomaly. Sum build+solve 24856.552 s over 16 workers ≈1553.5 s + pool
startup/dispatch ≈15.8 s = 1569.31 s wall.

Per-rep primary results (330 cases each):
| rep | statuses | solve min/median/max/sum (s) | build sum (s) |
|---|---|---|---|
| (2,3) | 329 INF + 1 UNKNOWN | 0.210 / 6.052 / 120.018 / 3692.097 | 1230.500 |
| (2,4) | 330 INF | 0.217 / 6.219 / 96.723 / 3548.520 | 1346.371 |
| (2,6) | 330 INF | 0.206 / 6.533 / 103.876 / 3441.226 | 1310.283 |
| (2,7) | 330 INF | 0.234 / 5.998 / 109.885 / 3833.469 | 1329.286 |
| (4,6) | 330 INF | 0.215 / 5.300 / 108.218 / 3802.583 | 1322.217 |

Slowest 20 primary by solve_s: `D1111_23` UNKNOWN 120.018; `D1131_27` 109.885; `D1113_46` 108.218;
`D1111_26` 103.876; `D1111_46` 100.568; `D1111_24` 96.723; `D1111_27` 81.944; `D3221_46` 59.088;
`D3222_27` 59.088; `D3222_23` 57.896; `D3222_46` 56.867; `D3221_27` 56.444; `D3212_23` 55.373;
`D3212_27` 55.359; `D3221_23` 53.985; `D3321_46` 53.804; `D3221_24` 53.228; `D4212_23` 53.207;
`D4122_27` 53.166; `D3221_26` 53.085 (all listed ones except first are INFEASIBLE). Full table in
`output/a23/report_tables.txt`; per-case primary/resolved fields in `output/a23/per_case.tsv`.

Model-size ranges over primary raw: nP,nN 98..392; shared 49..392; variables 603..1184; constraints
3731..24743. For `D1111_23`: Pc={a0:0,a1:0,r1:7,r2:7,none:7}, Nc={a0:7,a1:7,r1:0,r2:0,none:7};
nP=nN=294, shared=196, nmodel_vars=974, nmodel_constraints=14127.

Resolution (tag `c600_w4_p4`, separate dir): 1 persistent pool process (`--parallel 1`), `--workers 4
--timeout 600`, same seed 2026122620/n2_upper=26/encoding, `--only-case D1111:2,3`. Raw: status
**INFEASIBLE**, solve **90.505 s**, build 1.366 s, wall 91.877 s, conflicts 1513, branches 21461, pid
30180, `FOUND=false`, process_wall_measured 97.51 s; pool wall 97.74 s, 1/1 INF, no FOUND/anomaly,
timebox_hit=false. Model sizes identical to primary `D1111_23` (974 vars, 14127 constraints, nP=nN=294,
shared=196, identical Pc/Nc and metadata); no model hash separately recorded. Resolution raw carries
the complete same encoding arguments; encoding equality additionally checked field-by-field against the
main serialization smoke and pooled smoke (`encoding_equal=true`, `encoding_equal_vs_primary=true`,
`encoding_equal_vs_resolutions={"c600_w4_p4": true}`).

Smoke probes (excluded from official suite): serialization `pattern_model.py --a 23 --pattern D1111 --rep
2,3 --workers 1 --seconds 2 --seed 2026122620 --n2-upper 26` → status UNKNOWN, solve 1.493 s, build
1.391 s, 974 vars, 14127 constraints; pooled pilot `run_pooled.py --a 23 --tag pilot_smoke --timeout 2
--workers 1 --parallel 1 ... --only-case D1111:2,3 --outdir output/pilot/a23/cpsat/pilot_smoke` → status
UNKNOWN, solve 1.951 s, build 1.528 s, same sizes; both a=23, n2_upper=26, fixed_n2=null, OTHER=21,
MAX_DEG=8, EDGE_SUM=9, MAX_S=11. The pilot is an encoding smoke only, not a same-protocol w1/120 result.

## 5. Aggregation checks and artifacts

`independent_checks_round24.py` (rc=0, stderr empty, wall 1.47 s → `output/independent_checks.json`):
* brute pattern enumeration from raw inequalities: 330, Sdist `{4:1,5:4,6:10,7:20,8:35,9:56,10:84,11:120}`,
  max entry 8, max pair sum 9, S=11 boundary 120, expected cases 1650.
* audit JSON: patterns330, brute=derived, Sdist, max entry8/max pair sum9, count_checks3300,
  geometry cases1650, zero-none120, zero-class tallies P:a0,a1,none=120 and N:r1,r2,none=120, constants,
  per-rep stats all exact. Regression JSON: a18 15 patterns×5=75 stats, a19 35×5=175 stats, all equal
  flags true, common SHA matches copied and tracked.
* provenance: all 8 copied core scripts SHA-256 identical to tracked round23.
* primary raw directory: expected1650, actual1650, invalid=[], extra=[], missing=[], unexpected=[],
  statuses `{INFEASIBLE:1649, UNKNOWN:1}`. Every raw checked for model/a/n2_upper/fixed_n2/limit/workers/
  seed/add_edge/add_class_degree_lb/OTHER/MAX_DEG/EDGE_SUM/MAX_S/tag; nP/nN/shared/model sizes/ranges;
  solve/build/wall bounds and wall≥solve; conflicts/branches nonnegative; FOUND/status consistency.
  Summary checked field-by-field against all 1650 raw rows (status, timings, conflicts, branches, model
  sizes, worker_pid, FOUND, tag,a) and protocol metadata; status_counts, all_infeasible, any_found,
  timebox_hit, 16 worker PIDs; `summary_matches_raw` equivalent true.
* resolution `c600_w4_p4`: raw count1 equals summary n_cases and rows1; only target `D1111_23`, which
  was primary-UNKNOWN (not primary-INFEASIBLE); same encoding/a/n2_upper/seed/tag; workers=4 and limit=600
  equal summary; status INFEASIBLE; solve/wall bounds; no FOUND/anomaly; timebox false.
* combined independent recomputation: primary INFEASIBLE 1649 + resolution c600_w4_p4 INFEASIBLE 1 =
  1650/1650; unresolved=[]; all_resolved_infeasible=true; found_records=[]; errors=[]; warnings=[].

`finalize_round24.py` (rc=0, stderr empty; stdout in `output/finalize_stdout.log`) re-reads all raw files
and auto-discovers resolution tag dirs:
* Primary: expected1650, raw1650, invalid0, extra0, missing0; statuses `{INFEASIBLE:1649, UNKNOWN:1}`;
  every raw has model `compact_pattern_general_v1`, a=23, n2_upper=26, fixed_n2=null,
  internal_limit_s=120.0, workers=1, seed=2026122620, add_edge=true, add_class_degree_lb=true,
  OTHER=21, MAX_DEG=8, EDGE_SUM=9, MAX_S=11, tag `c120_w1_p16`; solve_s∈[0,180]; protocol_errors=[].
  Copied `aggregate_results.summarize_a(23, 'c120_w1_p16', 26)`: `summary_matches_raw=true`,
  `n_cases_raw=1650`, errors=[], extra_json=[], summary_n_cases=1650, audit_pass true; cross_ok=true.
* Resolution: protocol errors=[]; identity D1111 (2,3); status INFEASIBLE; workers=4, internal_limit_s=600,
  seed=2026122620, n2_upper=26, n_cases=1, statuses `{INFEASIBLE:1}`, timebox_hit=false; model sizes
  equal primary D1111_23; targets=[D1111_23]; targets_that_were_primary_infeasible=[].
* Combined: resolved_infeasible=1650, expected=1650, unresolved=[], resolved_nonprimary=1,
  all_resolved_infeasible=true, any_found=false; found_records=[].
* Audit pass true; regression ok true; encoding_equal true; independent_checks ok true; all core scripts
  identical true. Conclusion branch `all_ok` taken.
* Final per-case rows1650; resolution attempts for D1111_23 `c600_w4_p4:INFEASIBLE:90.505`; every other
  row primary INFEASIBLE; no unresolved.

Artifacts (under `scratch/a23-trade-round24/`): `output/results_summary.json`,
`output/a23/results_summary.json`, `output/a23/audit_compact.json`, `output/regression_tracked_a18_a19.json`,
`output/independent_checks.json`, `output/a23/cpsat/c120_w1_p16/*.json` (1650),
`output/a23/cpsat/c120_w1_p16_summary.json`, `output/a23/pool_c120_w1_p16.log`,
`output/a23/cpsat/c600_w4_p4/D1111_23.json`, `output/a23/cpsat/c600_w4_p4_summary.json`,
`output/a23/pool_c600_w4_p4.log`, `output/a23/per_case.tsv`, `output/a23/report_tables.txt`,
`output/a23/probes/smoke_a23_D1111_23.json`, `output/pilot/a23/...` smoke, stdout/stderr logs,
initial/final git snapshots, `README.md`, `REPORT.md`. Scratch tree total ≈3.14 MB (well under 200 MB);
no large intermediates/caches. No pycache written (`PYTHONDONTWRITEBYTECODE=1`, `python -B`,
`sys.dont_write_bytecode`).

## 6. Limitations

* Compact INFEASIBLE is a finite exact-solver computation on a **necessary** condition model; soundness
  of the exclusion relies on the derived reduction and its audit. No independent SAT engine/DRAT/LRAT
  proof; OR-Tools CP-SAT exactness trusted as reported; one solver engine only. No direct full-400-line
  a23 model.
* H8 normalization (5 R-pair orbits) and tracked round9 bounds (`a≤23 ⇒ k_p≤2`, a23 n2≤26, allowed
  n2=1..26) are inherited tracked inputs not re-proved here. Tracked a20/a21/a22 results are inherited,
  not rerun; tracked a=24 examples are not re-verified here.
* The primary c120 first pass is **1649 INF + 1 UNKNOWN**, not all-INF in one pass; the all-1650
  statement combines first-pass INF with the w4/600 resolution. Unlike round23 there was no
  same-protocol w1/120 pilot of `D1111_23`; only a 2 s serialization/pool encoding smoke. CP-SAT
  wall-clock behaviour is not deterministic under host load; a same-protocol retry might differ. No
  claim of 1650/1650 single-pass c120.
* Pilot/smoke are excluded from official per-case counts; `process_wall_measured` includes pool startup/
  queue wait and is not comparable to old per-subprocess wall times.
* Partial-spread a20/a21/a22/a23 and all a23 partial (n2=0) remain outside this suite; no claims about
  2-covers, fixed-Y0, new trades, asymmetric covers, or external proof checking. General all-trades
  lower bound is not raised to a≥24.
