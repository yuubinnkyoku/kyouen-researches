# a21-trade-round22 — a=21 nonpartial compact Gamma-degree/class-count elimination (task-97, round22)

Task-97, round22, **scratch-only**. All new files are under
`scratch/a21-trade-round22/`; **no tracked edits and no commits**. The seven
core scripts (`common.py`, `structure.py`, `pattern_model.py`,
`run_compact_suite.py`, `audit_compact.py`, `regress_tracked.py`,
`aggregate_results.py`) are byte-identical copies of tracked round21
(`research/experiments/w37-a20-trade-round21-20261227`); their SHA-256
checksums and equality flags are recorded in
`output/results_summary.json` → `scripts`. Two new round22 helpers were added:
`run_boxed.py` (timeboxed driver/monitor with process-tree cutoff) and
`aggregate_round22.py` (round22 reporting; reuses the tracked-copy
`aggregate_results.summarize_a` for the complete-suite cross-check). Total
scratch size is below 2 MB (limit 200 MB).

## Bottom line

* **a=21 nonpartial compact CP-SAT: 630/630 INFEASIBLE** — all 126
  Gamma-degree patterns × 5 H8-orbit R-pair representatives, tag
  `c120_w1_p16`, 16 parallel processes × 1 CP-SAT worker, internal limit 120 s,
  n2 upper **18** (tracked round9 bound; n2 **not** fixed), seed `2026122620`.
  **No FOUND, no FEASIBLE, no OPTIMAL, no UNKNOWN, no timeout, no anomaly.**
  Driver wall **1223.04 s** (20.38 min); boxed runner elapsed **1227.11 s**
  (20.45 min), completed normally at 2026-12-27 03:04:47 before the 1500 s
  timebox: no cutoff, no final-wave grace used. Solve times 0.169–34.146 s
  (median 2.683 s, sum 3049.539 s); build 0.222–15.634 s (median 1.641 s, sum
  1209.319 s); worker wall 0.395–41.546 s (median 4.668 s, sum 4264.942 s);
  driver-measured process wall incl. startup/import 7.00–80.43 s (median
  26.49 s, sum 19498.51 s). No solve reached the 120 s limit.
* **Raw/summary cross-check PASS**: 630 raw worker JSONs, 630 driver summary
  rows, all tagged `c120_w1_p16`; status counts `{INFEASIBLE: 630}` in both;
  `summary_matches_raw=true`, errors=[], extra_json=[]; 630/630 raw records
  pass the protocol metadata checks (model `compact_pattern_general_v1`,
  a=21, n2_upper=18, fixed_n2=null, limit120, workers1, seed2026122620,
  OTHER=19, MAX_DEG=6, EDGE_SUM=7, MAX_S=9, edge+class-degree-lb on).
  All 630 pattern×rep keys (126×5=630) present; no invalid/extra/missing files.
* **Fresh independent arithmetic + geometry audit PASS for a=21**: brute
  tuple enumeration = 126 patterns, S distribution
  `4:1, 5:4, 6:10, 7:20, 8:35, 9:56`; max entry 6, max pair sum 7; 56 zero-none
  boundary patterns at S=9 accepted for both sides; **1260** class-count checks
  and **630/630** pattern×rep geometry/universe checks pass. Fresh audit is
  field-identical to the tracked round21 a21 audit except `timestamp`/`wall_s`
  (fresh wall 13.46 s vs tracked 8.53 s on a loaded host).
* **Tracked regression PASS**: generalized `structure.py` reproduces tracked
  round18 a=18 (15 patterns × 5 reps = 75) and round19 a=19 (35 × 5 = 175)
  exactly for patterns, constants, counts, classify partitions and every stats
  field.
* **Serialization smoke PASS**: 2 s probe a=21 D1111 rep 23 wrote a complete
  JSON record (`UNKNOWN`, a=21, n2_upper=18, fixed_n2=null, 974 vars, 14127
  constraints, 294 P/N candidates, 196 shared). Excluded from the suite; the
  tracked round21 duplicate-key `a` serialization bug is fixed in the copied
  `pattern_model.py` (byte-identical to tracked).
* **a21 remains excluded only for nonpartial (n2=1..18) trades, conditionally**;
  partial-spread a21 (n2=0) is still OPEN (tracked round9 UNKNOWN at 90 s/180 s;
  not rerun here), and a22..23 are untouched. See below.

## Exact conditional consequence

With tracked round21 already excluding a=20 nonpartial (350/350 INFEASIBLE,
tag `c120_w1_p8`, n2_upper=14) and tracked round19/earlier excluding a≤19, the
630/630 negative a21 nonpartial result gives:

* **a=21 nonpartial trades are excluded computationally, conditional on**:
  the tracked H8 normalization certificate, tracked round9 `a≤23 ⇒ k_p≤2` and
  a21 `n2≤18` bounds, the derived Gamma-degree/class-count necessary-condition
  reduction, its independent arithmetic+geometry audit PASS, OR-Tools CP-SAT
  9.15.6755 exactness, and completeness of all 630 cases (no FOUND/FEASIBLE/
  OPTIMAL/UNKNOWN/timeout/anomaly).
* **Conditional nonpartial lower bound is a≥22**: a=20 nonpartial excluded in
  tracked round21 and a=21 nonpartial excluded here, both conditional on the
  same reduction/CP-SAT assumptions. **a=22,23 nonpartial are untouched/open.**
* **The general all-trades computational lower bound remains a≥20** and does
  **not** rise to a≥22: **partial-spread a=20 (k_p≤1, n2=0) and partial-spread
  a=21 (n2=0) are still OPEN** (tracked round9 `partial_a20`/`partialL_a20`
  UNKNOWN at 90 s/180 s and `partial_a21`/`partialL_a21` UNKNOWN at 90 s/180 s;
  this task's suite covers nonpartial n2∈1..18 only and did not rerun partial
  spreads). Thus the conditional nonpartial lower bound is a≥22, while the
  general all-trades computational lower bound remains a≥20.
* **Partial-spread a=21 is OPEN**; a=22..23 (nonpartial and partial) are
  untouched. Rigorous combinatorial lower bound remains a≥15. No DRAT/external
  proof checking; one exact solver engine; no direct full-400-line a21 model
  was run.

## Derivation used (generalized; full proof in `structure.py` docstring)

For a nonpartial trade of size a with `k_p≤2`, normalize a double point to
p0=0, A-pair to `{line0,line1}`, and the R-pair through p0 to one of
`REPS={(2,3),(2,4),(2,6),(2,7),(4,6)}`. Let `r0,r1d` be the Gamma_A degrees of
fixed A-lines 0,1 and `s1,s2` the Gamma_R degrees of fixed R-lines r1,r2.

* Every fixed line carries p0, so all four degrees ≥1.
* Edge inequality: at a double point with A-lines u,v, the `6+r_u` R-lines
  meeting u away from p and the `6+r_v` meeting v away from p are disjoint (a
  shared R-line would make a triangle in W(3,7)), and only 2 R-lines pass
  through p. Hence `2+(6+r_u)+(6+r_v)≤a`, i.e. **`r_u+r_v≤a−14`**. A selected
  line of positive degree shares a double point with another of degree ≥1,
  so **`1≤degree≤a−15`**.
* The 392 lines outside the 8 through p0 split into classes a0,a1,r1,r2
  (49 each) and none (196), by the unique fixed line they meet.
* Exact selected counts (`OTHER=a−2` per side), with `S=r0+r1d+s1+s2`:
  * P (=A minus fixed A-pair): `a0=r0−1, a1=r1d−1, r1=6+s1, r2=6+s2,
    none=a−12−S`.
  * N (=R minus fixed R-pair): `a0=6+r0, a1=6+r1d, r1=s1−1, r2=s2−1,
    none=a−12−S`.
  * Both totals are a−2. Positivity of the four fixed degrees gives S≥4;
    nonnegativity of none gives S≤a−12. Zeros are permitted exactly for
    P:{a0,a1,none}, N:{r1,r2,none}; **none=0 is allowed at S=a−12** for both
    sides.
* Enumeration of positive tuples with pair sums ≤a−14 and 4≤S≤a−12 gives:
  a=20 → **70** patterns; a=21 → **126** patterns, largest entry 6 (=a−15),
  largest pair sum 7 (=a−14), S distribution
  `4:1, 5:4, 6:10, 7:20, 8:35, 9:56` (56 boundary S=9 patterns with none=0).

The CP-SAT model posts only necessary conditions: equal incidence `k_p≤2` at
all 400 points; `x_p ⇔ k_p=2`; exact active-class counts/totals; shared-
candidate disjointness; fixed-line exact degrees; selected-line degree cap
a−15; edge sum a−14 on adjacent selected same-side lines; `n2=Σx_p≤18`.
Every actual normalized trade in a pattern must satisfy them, so INFEASIBLE
excludes the pattern. Any solver solution would be extracted as A,R and
independently checked by `common.verify` (sizes a, disjoint, equal incidence);
none occurred.

## Files

Scripts: `common.py`, `structure.py`, `pattern_model.py`,
`run_compact_suite.py`, `audit_compact.py`, `regress_tracked.py`,
`aggregate_results.py` (byte-identical tracked-copy core);
`run_boxed.py`, `aggregate_round22.py` (new round22 helpers); `README.md`,
`REPORT.md`.

Outputs (under `output/`):

* `results_summary.json` — consolidated task-97 result, provenance, protocol,
  tracked-input facts and conditional conclusion; `a21/results_summary.json` —
  a21 detail (`aggregate_round22.py`).
* `a21/audit_compact.json`, `a21/audit_stdout.log` — fresh a21 audit;
  `a21/tracked_ref_audit_compact.json`, `a21/tracked_ref_audit_stdout.log` —
  exact copies of the tracked round21 a21 audit for comparison;
  `a21/audit_compare_tracked.json` — fresh vs tracked field comparison.
* `regression_tracked_a18_a19.json`, `regress_stdout.log` — tracked regression.
* `a21/cpsat/c120_w1_p16_summary.json` — driver summary (when the suite
  completes); `a21/cpsat/c120_w1_p16/` — raw worker JSONs.
* `a21/boxed_c120_w1_p16_summary.json` — boxed-run/timebox/monitor summary;
  `a21/monitor_c120_w1_p16.log`, `a21/driver_c120_w1_p16.log`,
  `a21/driver_c120_w1_p16.err` — monitor and driver logs.
* `a21/logs/compact_c120_w1_p16_a21_*` — per-case `.out` + `.err` logs.
* `a21/probes/smoke_a21_D1111_23.json` (+ `.stdout.log`, `.stderr.log`) — 2 s
  serialization smoke test, excluded from the suite.
* `a21/per_case.tsv`, `a21/report_tables.txt` — per-case and per-pattern/rep
  tables; `a21/aggregate_stdout.log`, `a21/aggregate_stderr.log`.
* `initial_git_status.txt` — tracked working-tree status snapshot taken before
  any work (to show our scope added no tracked edits).

## Reproduce

From repo root, PowerShell, with `PYTHONDONTWRITEBYTECODE=1`:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python -B scratch/a21-trade-round22/audit_compact.py --a 21
python -B scratch/a21-trade-round22/regress_tracked.py
python -B scratch/a21-trade-round22/pattern_model.py --a 21 --pattern D1111 --rep 2,3 `
  --workers 1 --seconds 2 --seed 2026122620 --n2-upper 18 `
  --out scratch/a21-trade-round22/output/a21/probes/smoke_a21_D1111_23.json
python -B scratch/a21-trade-round22/run_boxed.py --a 21 --tag c120_w1_p16 `
  --timeout 120 --workers 1 --parallel 16 --seed 2026122620 --n2-upper 18 `
  --max-wall 1500 --grace-final-wave 220
python -B scratch/a21-trade-round22/aggregate_round22.py --tag c120_w1_p16 --n2-upper 18
```

`run_boxed.py` invokes the tracked-copy driver
`run_compact_suite.py --a 21 --tag c120_w1_p16 --timeout 120 --workers 1
--parallel 16 --seed 2026122620 --n2-upper 18`; alternatively the driver can
be run directly (its output paths are `output/a21/cpsat/<tag>/`,
`output/a21/cpsat/<tag>_summary.json` and `output/a21/logs/` relative to the
copied script directory, i.e. inside scratch here). See `REPORT.md` for
detailed protocol, timing, audit evidence, scope and limitations.
