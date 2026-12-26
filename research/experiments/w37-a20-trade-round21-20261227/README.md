# a20-trade-round21 — generalized compact Gamma-degree/class-count elimination (a=20 complete; a=21 prepared, not run)

Task-92, round21, scratch-only. **All new files are under
`scratch/a20-trade-round21/`; no tracked edits and no commits.** `common.py` is
a byte-identical copy of the tracked round19/round18 verifier/geometry helper
(sha256 `12b0eff7…cf048`). Total scratch size is under 1 MB.

## Bottom line

* **a=20 nonpartial compact CP-SAT: 350/350 INFEASIBLE** — all 70 Gamma-degree
  patterns × 5 H8-orbit R-pair representatives, tag `c120_w1_p8`, 8 parallel
  processes × 1 CP-SAT worker, internal limit 120 s, n2 upper **14** (tracked
  round9 bound; n2 **not** fixed), seed `2026122620`. No FOUND, no FEASIBLE,
  no OPTIMAL, no timeout, no anomaly after the clean restart.
  Driver wall **740.56 s** (≈12.34 min) on a heavily shared host; solve times
  0.147–64.559 s (median 1.410 s, sum 1453.045 s).
* **Independent arithmetic + geometry audit PASS** for a=20: brute tuple
  enumeration = 70 patterns, S distribution `4:1, 5:4, 6:10, 7:20, 8:35`;
  all 700 class-count checks (70 patterns × 2 sides × 5 classes) and all
  350/350 pattern×rep geometry/universe checks pass. Zero class `none` at
  `S=a−12=8` is accepted for both sides (35 such patterns).
* **Tracked regression PASS**: the same generalized `structure.py` reproduces
  tracked round18 a=18 (15 patterns × 5 reps = 75) and round19 a=19 (35 × 5 =
  175) exactly for patterns, counts, classify partitions and every stats field.
* **a=21 was NOT run**: generalized a21 structure/model/driver are prepared
  and its independent audit passes (126 patterns, S distribution
  `4:1, 5:4, 6:10, 7:20, 8:35, 9:56`, 630/630 geometry cases), but **no a21
  CP-SAT case was launched**. There is no a21 solver result.

## Exact conditional consequence

With tracked round19 already excluding a=19 (and a=18 excluded earlier), the
350/350 negative result gives:

* **a=20 nonpartial trades are excluded computationally, conditional on**:
  the tracked H8 normalization certificate, tracked round9 `a≤23 ⇒ k_p≤2` and
  `n2≤14` bounds, the derived Gamma-degree/class-count necessary-condition
  reduction, its independent audit, and OR-Tools CP-SAT exactness.
* **Partial-spread a=20 (`k_p≤1`, n2=0) is still OPEN**: tracked round9
  `partial_a20` is UNKNOWN at 90 s and `partialL_a20` UNKNOWN at 180 s. This
  task did not rerun or resolve it. Therefore **the all-trades computational
  lower bound remains a≥20**; it does **not** rise to a≥21.
* Conditional nonpartial lower bound is **a≥21**; the still-open nonpartial
  range is **a≥21** (a21 not run here; a22..23 untouched).
* Rigorous combinatorial lower bound remains a≥15. No DRAT/external proof was
  checked; one exact solver engine (OR-Tools CP-SAT 9.15.6755) was used; no
  direct full-400-line a20 confirmation was run here.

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
  a=20 → **70** patterns, largest entry **5** (=a−15), largest pair sum
  **6** (=a−14); a=21 → **126** patterns, largest entry 6, largest pair sum 7.
  (The "max degree 6/7" is the edge/pair bound; the actual positive degree cap
  is a−15. Enumerating entries up to a−14 with pair sums ≤a−14 yields the same
  tuple set.)

The CP-SAT model posts only necessary conditions: equal incidence `k_p≤2` at
all 400 points; `x_p ⇔ k_p=2`; exact active-class counts/totals; shared-
candidate disjointness; fixed-line exact degrees; selected-line degree cap
a−15; edge sum a−14 on adjacent selected same-side lines; `n2=Σx_p≤14`. Every
actual normalized trade in a pattern must satisfy them, so INFEASIBLE excludes
the pattern. Any solver solution would be extracted as A,R and independently
checked by `common.verify` (sizes a, disjoint, equal incidence); none occurred.

## Files

Scripts: `common.py`, `structure.py`, `pattern_model.py`,
`run_compact_suite.py`, `audit_compact.py`, `regress_tracked.py`,
`aggregate_results.py`, `README.md`, `REPORT.md`.

Outputs:

* `output/results_summary.json` — consolidated task result/conclusion and
  tracked-input facts; `output/a20/results_summary.json` — a20 detail.
* `output/a20/cpsat/c120_w1_p8_summary.json` — driver summary (350 cases);
  `output/a20/cpsat/c120_w1_p8/` — 350 raw worker JSONs.
* `output/a20/logs/compact_c120_w1_p8_a20_*` — 350 `.out` + 350 `.err`;
  `output/a20/driver_c120_w1_p8.log` — clean run driver log.
* `output/a20/audit_compact.json`, `output/a20/audit_stdout.log`.
* `output/a21/audit_compact.json`, `output/a21/audit_stdout.log` (audit only;
  **no a21 solver run/output**).
* `output/regression_tracked_a18_a19.json`.
* `output/a20/per_case.tsv`, `output/a20/report_tables.txt` — compact tables.
* `output/a20/probes/smoke_a20_D1111_23.json` — 2 s serialization smoke test
  after the first-launch bug fix (`UNKNOWN`, excluded from the suite).
* `output/aggregate_stdout.log`.

## Reproduce

From repo root, PowerShell, with `PYTHONDONTWRITEBYTECODE=1`:

```powershell
python -B scratch/a20-trade-round21/regress_tracked.py
python -B scratch/a20-trade-round21/audit_compact.py --a 20
python -B scratch/a20-trade-round21/audit_compact.py --a 21
python -B scratch/a20-trade-round21/run_compact_suite.py --a 20 --tag c120_w1_p8 `
  --timeout 120 --workers 1 --parallel 8 --seed 2026122620
python -B scratch/a20-trade-round21/aggregate_results.py --a 20 --tag c120_w1_p8
```

See `REPORT.md` for detailed protocol, timing, audit evidence, the first-launch
failure note and scope/limitations.
