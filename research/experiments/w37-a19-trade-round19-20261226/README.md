# w37-a19-trade-round19-20261226

Round19 a=19 incidence trade elimination attempt (finished/resumed after environment gap 2026-12-27 01:30 JST).
Root-curated from worker `a19-trade` persisted outputs; no commit by worker.

## Result

- **Compact Gamma-degree/class-count CP-SAT: 175/175 INFEASIBLE**, all 35 degree patterns × 5 H8 R-pair reps.
  - tag `c120_w1_p8`, 8 parallel processes × 1 CP-SAT worker, internal limit 120 s; solve 0.165–12.381 s (median 0.579, sum 355.86), wall 0.393–13.974 s (sum 541.32), resumed driver wall 117.95 s.
  - `output/cpsat/c120_w1_p8_summary.json`, 175 per-case JSONs, `output/results_summary.json`, `output/audit_compact19.json` (all pass, patterns=35, class counts/capacities/universes checked), `output/structure19.log`.
  - First environment attempt persisted 80 exact INF JSONs; resumed run reused them and solved remaining 95 under same tag. No timeouts/FOUND.
- **Direct full-400-line CP-SAT: partial only, 8/55 INFEASIBLE, 47 UNKNOWN** (incl. 10 quick-stage external timeouts); FOUND0. No all-direct confirmation.
  - n1 all5 reps INF; n2 reps24/26/27 INF; remaining cases UNKNOWN/timeout. See `output/results_summary.json`, `output/direct/` per-case/summary, `run_one_a19.py`, `scan.py`.
- Round9 tracked `partial_a19` (n2=0) already INFEASIBLE.

## Consequence (conditional)

With partial a19 excluded by round9 and compact nonpartial 175/175 negative:
**a19 trade nonexistent computational, conditional on H8 normalization, tracked k≤2/n2≤11 bounds, the derived Gamma-degree/class-count necessary-condition reduction, its audit and OR-Tools CP-SAT exactness.**
- General lower bound becomes **a ≥ 20 computational (conditional)**; rigorous combinatorial bound remains a ≥ 15.
- Open: general a20..23 and partial-spread a20..23.
- No DRAT proof, no independent SAT engine crosscheck, direct full400 all-case confirmation incomplete.
- Does not imply new-asymmetric-2cover or fixed-Y0 nonexistence.

## Soundness notes

`structure19.py` derives for normalized p0=0, A={line0,line1}, R-pair reps {23,24,26,27,46}: other A-line class counts `P a0=r0−1,a1=r1d−1,r1=6+s1,r2=6+s2,none=7−S`; dual R counts `N a0=6+r0,a1=6+r1d,r1=s1−1,r2=s2−1,none=7−S`, S=r0+r1d+s1+s2. Degrees in {1..4}, pair sums ≤5=a−14, 4≤S≤7 → 35 patterns. `pattern_model19.py` encodes necessary equal-incidence/k≤2/Gamma-degree/class constraints. Audit had a too-strict zero-class assertion for `none` when S=7; root fixed by allowing `none` zero for both sides, reran audit pass. Protocol/scripts otherwise worker output.
