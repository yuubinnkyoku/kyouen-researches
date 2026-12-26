# REPORT — a21-trade-round22 (task-97)

## 0. Scope and provenance

* Scratch-only task. All new files exist exclusively under
  `scratch/a21-trade-round22/`; **no commits, no tracked edits**. Our scope is
  clean in `git status`/`git diff`; `output/initial_git_status.txt` snapshots
  the tracked working tree before work (it already contained unrelated `n11`
  CSV modifications from other work, untouched by this task).
* Core scripts are **byte-identical copies** of tracked round21
  (`research/experiments/w37-a20-trade-round21-20261227`), verified by SHA-256
  in `output/results_summary.json` → `scripts`:
  `common.py` (`12b0eff7…cf048`), `structure.py`,
  `pattern_model.py`, `run_compact_suite.py`, `audit_compact.py`,
  `regress_tracked.py`, `aggregate_results.py` — all `identical_to_tracked=true`.
* New round22 helpers: `run_boxed.py` (timeboxed driver/monitor; recorded in
  `round22_helpers`) and `aggregate_round22.py` (round22 reporting; imports
  `aggregate_results.summarize_a` for the complete-suite cross-check and never
  runs its round21 CLI main, which hardcodes round21/`NOT RUN` conclusions).
* Environment: Windows, Python 3.12.13, OR-Tools CP-SAT **9.15.6755**,
  numpy/scipy/sympy available, 16 logical cores. The host was heavily shared
  during the run (see §5). Bytecode writing was disabled (`python -B`,
  `PYTHONDONTWRITEBYTECODE=1` in child environment).
* Inputs read: tracked round21 scripts, README/REPORT and `output/results_summary.json`
  / `output/a21/audit_compact.json`; tracked round9 `pattern_bounds.json` and
  `runs_summary.json`; tracked round18/round19 `structure18.py`/`structure19.py`
  (read-only, through `regress_tracked.py`); W(3,7) geometry via tracked round9
  `quotient.geometry(7)` through the copied `common.py`.

## 1. Result

| item | result |
|---|---|
| a=21 nonpartial compact CP-SAT | **630/630 INFEASIBLE**, 126 patterns × 5 reps, tag `c120_w1_p16` |
| FOUND / FEASIBLE / OPTIMAL / UNKNOWN / timeout / anomaly | **0 / 0 / 0 / 0 / 0 / 0** |
| a=21 audit (fresh, independent) | **PASS** — 126 patterns, 1260 count checks, 630/630 geometry cases; field-identical to tracked ref except timestamp/wall |
| tracked a18+a19 regression | **PASS** — 75 + 175 stats/counts/universes exact |
| raw/summary cross-check | **PASS** — 630 raw JSONs = 630 summary rows, all tagged, `summary_matches_raw=true`, errors=[], extra=[]; 630/630 raw protocol metadata checks pass |
| serialization smoke (2 s, excluded) | **PASS** — complete JSON written; `UNKNOWN`; a=21, n2_upper=18, fixed_n2=null |
| driver wall / boxed elapsed | **1223.04 s** (20.38 min) / **1227.11 s** (20.45 min) |
| timebox | 1500 s hard wall + optional final-wave grace ≤220 s; **not triggered** (completed at 1227.11 s, no kill, no grace) |
| a=21 partial-spread (n2=0) | **OPEN** — tracked round9 `partial_a21`/`partialL_a21` UNKNOWN at 90 s/180 s; not rerun here |
| conditional nonpartial lower bound | **a≥22** (a20 nonpartial tracked round21 + a21 nonpartial here, both conditional) |
| general all-trades computational lower bound | **a≥20 remains** — partial-spread a20 and a21 open; not raised |
| rigorous combinatorial lower bound | a≥15 unchanged (tracked) |

**Conditional conclusion.** With tracked round21 excluding a=20 nonpartial
(350/350 INFEASIBLE, tag `c120_w1_p8`, n2_upper=14) and tracked round19/earlier
excluding a≤19, the 630/630 a21 negative results exclude **a=21 nonpartial
trades computationally**, conditional on the tracked H8 normalization
certificate, tracked round9 `a≤23 ⇒ k_p≤2` and a21 `n2≤18` bounds, the derived
Gamma-degree/class-count necessary-condition reduction, its independent
audit PASS, OR-Tools CP-SAT exactness, and completeness of all 630 cases.
Hence the **conditional nonpartial lower bound is a≥22**; a=22,23 nonpartial
are untouched/open. The **general all-trades lower bound stays a≥20** because
partial-spread a=20 and partial-spread a=21 remain unresolved (tracked round9
UNKNOWN at 90 s/180 s; this task did not rerun them and models only nonpartial
n2∈1..18). Do not state an unconditional/all-trades lower bound a≥22, nor an
a21 exclusion for partial spreads. No claim is made here about new 2-covers,
fixed-Y0, a22..23, or DRAT/external proof checking.

## 2. Generalized reduction, independent audit and regression

`structure.py` implements `Structure(a)` for 16≤a≤23 (parameterized form of
tracked round19/18). For a=21:

| constant | formula | a=21 |
|---|---|---:|
| OTHER | a−2 | 19 |
| MAX_DEG (positive selected/fixed degree cap) | a−15 | 6 |
| EDGE_SUM (r_u+r_v on adjacent selected lines) | a−14 | 7 |
| MIN_S | 4 | 4 |
| MAX_S (S=r0+r1d+s1+s2) | a−12 | 9 |
| patterns | positive tuples, per-pair sum ≤EDGE_SUM, 4≤S≤MAX_S | **126** |

Derivation (full proof in `structure.py` docstring, summarized in README):
edge inequality `r_u+r_v≤a−14` from disjoint R-neighbour sets at a double
point (no triangles in W(3,7)); selected-line degree cap `a−15`; partition of
the 392 lines outside p0 into classes a0,a1,r1,r2 (49 each) and none (196);
exact counts with `S=r0+r1d+s1+s2`:
P: `a0=r0−1, a1=r1d−1, r1=6+s1, r2=6+s2, none=a−12−S`;
N: `a0=6+r0, a1=6+r1d, r1=s1−1, r2=s2−1, none=a−12−S`.
Allowed zeros exactly P:{a0,a1,none}, N:{r1,r2,none}; **none=0 at S=a−12=9**
is accepted for both sides (56 boundary patterns at a=21).

Fresh audit (`audit_compact.py --a 21` → `output/a21/audit_compact.json`,
wall **13.46 s**, stdout `output/a21/audit_stdout.log`, stderr empty):

* Brute enumeration over all positive tuples with raw inequalities equals
  `Structure.patterns`: **126** patterns, uniquely named; max entry **6**, max
  pair sum **7**; S distribution `{4:1, 5:4, 6:10, 7:20, 8:35, 9:56}`.
* Zero-none boundary: 56 patterns at S=9 have `none=0` on both sides; accepted
  for P and N. Zero-class tallies: P:a0 56, P:a1 56, P:none 56, N:r1 56,
  N:r2 56, N:none 56; no disallowed zero and no overflow.
* Independently recomputed Pc,Nc equal `Structure.requirements` for every
  pattern; both totals 19; capacities 49/49/49/49/196 respected; **1260
  class-count checks** pass.
* Raw line-set intersections partition the 392 non-fixed lines for each of 5
  reps into 49/49/49/49/196; raw partition equals `classify`; for every
  pattern×rep, `Puniv`/`Nuniv` equal exactly all lines in active classes;
  `|Puniv|,|Nuniv|` range **98..392**, `|shared|` range **49..392**; fixed-line
  incidences, candidate incidence totals (8|universe|), point-stat totals 400
  and class-size assertions pass; **630/630 geometry cases pass**.
* Tracked reference: `output/a21/tracked_ref_audit_compact.json` is a byte copy
  of tracked round21 `output/a21/audit_compact.json` (SHA-256
  `0eacc5ea…f567cf6` matches source). Fresh vs tracked comparison
  (`audit_compare_tracked.json`): 19 keys, differing keys only `timestamp` and
  `wall_s` (fresh 13.46 s vs tracked 8.53 s on the shared host); all other
  fields equal, including 126 patterns, S distribution and 630 geometry cases.
  Fresh audit JSON SHA-256 `0aead183…cb5e96a7`.

Regression (`regress_tracked.py`, wall **9.15 s**,
`output/regression_tracked_a18_a19.json`): generalized `Structure(18)` /
`Structure(19)` match tracked round18/round19 PATTERNS/constants/requirements/
`classify` partitions and every `stats` field for **75/75** (15×5) and
**175/175** (35×5) cases; common.py sha equals tracked round18/19
`12b0eff7…cf048`.

## 3. CP-SAT encoding and protocol

`pattern_model.py` builds model `compact_pattern_general_v1` for each
(pattern, rep): Bool P/N candidates in active classes; exact class counts,
totals OTHER=19; disjointness on shared candidates; equal incidence and
`Aexpr=Rexpr≤2` at all 400 points; `x_p ⇔ k_p=2` with p0 forced and impossible
doubles fixed 0; `n2=Σx_p≤18` (`--n2` unset, not fixed); fixed-line exact
Gamma degrees r0,r1d,s1,s2; selected-line degree ≤MAX_DEG=6; selected P-lines
in a0/a1 and N-lines in r1/r2 degree ≥1; edge inequality rdeg(l)+rdeg(m)≤7 on
adjacent selected same-side lines sharing a double point q≠0. All constraints
are necessary for any actual normalized trade in the pattern; a solver
solution is extracted as A,R and independently checked by `common.verify`
(disjoint, sizes 21 each, equal incidence) before `FOUND` can be set. Only
INFEASIBLE occurred, so no certificate exists and none is claimed.

Protocol (via `run_boxed.py`, clean single run):

```
python -B scratch/a21-trade-round22/run_boxed.py --a 21 --tag c120_w1_p16 \
  --timeout 120 --workers 1 --parallel 16 --seed 2026122620 --n2-upper 18 \
  --max-wall 1500 --grace-final-wave 220
# invokes: run_compact_suite.py --a 21 --tag c120_w1_p16 --timeout 120 \
#   --workers 1 --parallel 16 --seed 2026122620 --n2-upper 18
```

`n2_upper=18` from `DEFAULT_N2_UPPER[21]` / tracked round9
`pattern_bounds.json["21"].max_n2=18` (allowed nonpartial n2=1..18). Each case
is a fresh subprocess `pattern_model.py --a 21 ... --workers 1 --seed
2026122620 --n2-upper 18 --out <raw JSON>`; driver external kill guard
timeout+60=180 s. Per-case raw JSONs:
`output/a21/cpsat/c120_w1_p16/<pattern>_<r1><r2>.json`; worker stdout/stderr:
`output/a21/logs/compact_c120_w1_p16_a21_<name>.out/.err`; driver summary:
`output/a21/cpsat/c120_w1_p16_summary.json` (written only on normal driver
completion); driver log/monitor: `output/a21/driver_c120_w1_p16.log`,
`output/a21/monitor_c120_w1_p16.log`; boxed summary:
`output/a21/boxed_c120_w1_p16_summary.json`.

Raw protocol metadata checks (`aggregate_round22.py`): 630/630 raw records
have exactly model `compact_pattern_general_v1`, a=21, n2_upper=18,
fixed_n2=null, internal_limit_s=120.0, workers=1, seed=2026122620, add_edge=true,
add_class_degree_lb=true, OTHER=19, MAX_DEG=6, EDGE_SUM=7, MAX_S=9; every
`solve_s` is within [0,180] (max 34.146 s); errors=[].

**Serialization smoke** (`output/a21/probes/smoke_a21_D1111_23.json`, excluded
from the suite): `pattern_model.py --a 21 --pattern D1111 --rep 2,3 --workers 1
--seconds 2 --seed 2026122620 --n2-upper 18` exited rc=0 and wrote a complete
record: status `UNKNOWN`, solve_s 2.569, build_s 2.649, wall_s 5.232, nP=294,
nN=294, shared=196, nmodel_vars=974, nmodel_constraints=14127, a=21,
n2_upper=18, fixed_n2=null (stderr empty). Process wall 45.8 s included cold
start/import/load on the saturated host. This confirms the tracked round21
duplicate-key `a` bug is fixed in the copied `pattern_model.py`
(`dict(..., **ctx["meta"])` with `a` supplied only by meta); no crash, no
missing raw JSON, no anomaly occurred in the suite.

## 4. Exact status and timing

All values below are from `output/a21/results_summary.json` and
`output/a21/report_tables.txt`.

| metric | n | min | median | max | sum |
|---|---:|---:|---:|---:|---:|
| CP-SAT solve_s | 630 | 0.169 | 2.683 | 34.146 | 3049.539 |
| model build_s | 630 | 0.222 | 1.641 | 15.634 | 1209.319 |
| worker wall_s (build+solve etc.) | 630 | 0.395 | 4.668 | 41.546 | 4264.942 |
| driver process_wall_measured (incl. startup/import/load wait) | 630 | 7.00 | 26.49 | 80.43 | 19498.51 |

* Status counts `{INFEASIBLE: 630}`; `all_infeasible=true`, `any_found=false`,
  `found=[]`, `non_infeasible=[]`, `summary_matches_raw=true`,
  `all_infeasible_and_audited=true`.
* Driver total wall **1223.04 s**; boxed elapsed **1227.11 s** (start
  2026-12-27 02:44:17, end 03:04:47). Raw worker timestamps span 02:44:54 to
  03:04:41. `killed_by_timebox=false`, `kill_reason=null`,
  `in_final_wave_grace=false`, `grace_used_s=0.0`, `remaining_count=0`,
  invalid/incomplete raw files=[], anomaly_lines=[], driver rc=0, stderr empty.
  No lingering `a21-trade-round22` python processes remained after completion.
* Conflicts: min 0, median 2, max 1306, sum 84189, nonzero in 332 cases.
  Branches: min 0, median 3455, max 31349, sum 2456109, nonzero in 345 cases.
* Solve ≥10 s: 80 cases; ≥30 s: 8; <1 s: 213; <5 s: 405. No solve reached the
  120 s internal limit (max 34.146 s, ~28% of limit).
* Model sizes: nP,nN each 98..392; shared candidates 49..392; variables
  603..1184; constraints 3731..24743.
* Every rep is 126/126 INFEASIBLE; every one of the 126 patterns has all five
  reps INFEASIBLE (`report_tables.txt` per-pattern grid; all rows `IIIII`).

Per rep:

| rep | done | statuses | solve min/median/max/sum (s) | process wall min/median/max/sum (s) |
|---|---:|---|---|---|
| (2,3) | 126 | INFEASIBLE 126 | 0.169 / 2.796 / 33.715 / 607.404 | 8.05 / 25.77 / 74.05 / 3900.89 |
| (2,4) | 126 | INFEASIBLE 126 | 0.175 / 2.640 / 30.940 / 613.353 | 7.89 / 25.54 / 80.43 / 3893.45 |
| (2,6) | 126 | INFEASIBLE 126 | 0.205 / 2.833 / 34.146 / 604.356 | 7.45 / 25.77 / 74.37 / 3931.37 |
| (2,7) | 126 | INFEASIBLE 126 | 0.205 / 2.660 / 31.287 / 635.673 | 7.25 / 27.43 / 80.22 / 3920.65 |
| (4,6) | 126 | INFEASIBLE 126 | 0.183 / 2.616 / 31.037 / 588.753 | 7.00 / 29.72 / 74.51 / 3852.15 |

Slowest 10 cases by solve_s (all INFEASIBLE):

| pattern | rep | solve_s | build_s | wall_s | process_wall | conflicts | branches |
|---|---|---:|---:|---:|---:|---:|---:|
| D2311 | 2,6 | 34.146 | 6.117 | 40.270 | 74.37 | 3 | 6589 |
| D1111 | 2,3 | 33.715 | 1.542 | 35.261 | 60.78 | 224 | 22610 |
| D2221 | 2,3 | 32.668 | 8.873 | 41.546 | 73.01 | 2 | 7332 |
| D2131 | 2,7 | 31.287 | 2.624 | 33.916 | 77.05 | 6 | 7346 |
| D1111 | 2,7 | 31.233 | 1.077 | 32.315 | 57.19 | 142 | 31349 |
| D1111 | 4,6 | 31.037 | 2.540 | 33.581 | 62.76 | 247 | 27179 |
| D2311 | 2,4 | 30.940 | 1.927 | 32.879 | 80.43 | 3 | 6594 |
| D2131 | 2,3 | 30.676 | 1.645 | 32.345 | 74.05 | 13 | 7408 |
| D2311 | 4,6 | 29.495 | 2.071 | 31.571 | 67.90 | 3 | 6590 |
| D2211 | 2,4 | 27.119 | 1.715 | 28.840 | 62.30 | 4 | 7141 |

Per-case data: `output/a21/per_case.tsv` (630 rows + header). Full per-pattern
126-row grid, per-rep summaries, slowest/missing/non-infeasible sections:
`output/a21/report_tables.txt`.

## 5. Operational notes — host contention and timebox

* The host was **not idle** at launch: other concurrent research workers
  (14 `scratch/asym-round22` CEGAR python workers started 02:39–02:40 with
  maxtime 1200 s, plus a `scratch/partial-backtrack-round22` worker and
  browser/agent processes) saturated the 16 logical cores; `ortools` import
  alone took **27.16 s** in a probe at ~02:42. This was reported to the lead
  before launch. The a21 suite still ran as specified with 16 single-worker
  CP-SAT processes, sharing the 16 cores. Sibling CEGAR workers had exited by
  ~03:03, after which throughput increased. The elevated driver
  `process_wall_measured` (median 26.49 s vs worker wall median 4.668 s) and
  the 1223 s driver wall reflect this shared host; solve_s itself is
  OR-Tools `WallTime()` including any preemption during the solve.
* `run_boxed.py` launched the driver at 02:44:17 with `--max-wall 1500` and a
  `--grace-final-wave 220` rule: at the 1500 s cutoff the process tree is
  killed with `taskkill /PID <driver> /T /F` unless the only not-yet-written
  cases are ≤ parallel (a final in-flight wave), in which case up to 220 s
  grace is allowed. The suite **completed normally at 1227.11 s**, so neither
  cutoff nor grace was used. The monitor logged progress every ~5 s on file
  count changes (plus 15 s heartbeats); FOUND_FLAG/`!!!`/Traceback/anomaly
  scanning found nothing.
* Scratch size: **~1.5 MB** across ~1925 files (630 raw JSONs, 630 `.out`,
  630 `.err`, logs/tables/docs), far below the 200 MB limit. No large
  intermediates, no caches.

## 6. Limitations and honest scope

* Compact INFEASIBLE is a finite exact-solver computation on a **necessary**
  condition model. Soundness of "no a21 nonpartial trade" relies on the
  reported derivation and its independent audit. No independent SAT engine
  cross-check, no DRAT/LRAT proof, no direct full-400-line CP-SAT confirmation
  was performed here. CP-SAT exactness/UNSAT status is trusted as reported by
  OR-Tools 9.15.6755. Only one solver engine was used.
* The H8 normalization (five R-pair orbits) and tracked round9 bounds
  (`a≤23 ⇒ k_p≤2`, a21 `n2≤18`, allowed n2=1..18) are inherited tracked inputs,
  not re-proved here. The tracked a20 result (350/350 INFEASIBLE, tag
  `c120_w1_p8`, n2_upper=14) is likewise inherited from round21 and not rerun.
* **Partial-spread a=21 and a=20 (n2=0) remain OPEN** (tracked round9
  `partial_a21` UNKNOWN 90.24 s wall/89.99 s solve, `partialL_a21` UNKNOWN
  180.262 s/180.023 s; `partial_a20` UNKNOWN 90.246 s, `partialL_a20` UNKNOWN
  180.275 s; 2 workers each). This task did not rerun them. Consequently the
  general all-trades computational lower bound remains **a≥20**, not a≥22.
* a=22,23 nonpartial and partial, direct a21 full-400 model, 2-covers,
  fixed-Y0, and external proof checking are not addressed here. Rigorous
  combinatorial lower bound remains a≥15 (tracked).
* Correct statements: **all 630 a21 nonpartial compact cases are
  INFEASIBLE; a=21 nonpartial excluded computationally conditional on the
  listed inputs; conditional nonpartial lower bound a≥22; all-trades
  computational lower bound a≥20 because partial-spread a20/a21 remain open.**

## 7. Artifact index

* Docs: `README.md`, `REPORT.md`.
* Scripts: core byte-identical copies listed in §0; `run_boxed.py`,
  `aggregate_round22.py` (new).
* Machine-readable: `output/results_summary.json` (top-level task/provenance/
  protocol/conclusion), `output/a21/results_summary.json` (a21 detail),
  `output/a21/boxed_c120_w1_p16_summary.json`,
  `output/a21/cpsat/c120_w1_p16_summary.json`, `output/a21/audit_compact.json`,
  `output/a21/audit_compare_tracked.json`,
  `output/a21/tracked_ref_audit_compact.json`,
  `output/regression_tracked_a18_a19.json`,
  `output/a21/probes/smoke_a21_D1111_23.json`, `output/a21/per_case.tsv`.
* Logs: `output/a21/monitor_c120_w1_p16.log`,
  `output/a21/driver_c120_w1_p16.log`, `driver_c120_w1_p16.err` (empty),
  `output/a21/logs/compact_c120_w1_p16_a21_*.out/.err` (630+630),
  `output/a21/audit_stdout.log`, `output/a21/aggregate_stdout.log`,
  `output/a21/aggregate_stderr.log` (empty), `output/regress_stdout.log`.
* Raw: `output/a21/cpsat/c120_w1_p16/*.json` (630).
