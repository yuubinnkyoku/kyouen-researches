# a18-trade-round18 — normalized direct + compact elimination of a=18 nonpartial trades (scratch only)

Task-81. New files only under `scratch/a18-trade-round18/`; **no tracked edits,
no commits**. Geometry/verifier `common.py` is a byte-identical copy of tracked
round16/round17 `common.py` (canonical `quotient.geometry(7)` ordering).

## Bottom line

* **Direct normalized full-400-line CP-SAT: 40/40 INFEASIBLE, no timeout left,
  no FOUND.** 8 values `n2=1..8` x 5 H8 R-pair reps `{2,3},{2,4},{2,6},
  {2,7},{4,6}`. Model is the tracked round17 direct model with sizes 18
  (`run_one_a18.py`): P,N Bool over 400 lines, disjoint, P0=P1=1,
  N_r0=N_r1=1, `kp,kn in 0..2` equal incidence sums and `kp=kn`, `z_p` iff
  `kp=2`, `sum z=n2`; no extra constraint in reported runs.
  * Quick scan `quick45_w1` (1 worker/case, 45 s, 8 parallel): **22
    INFEASIBLE, 18 UNKNOWN**, no FOUND. Fast cases included n1 all5,
    n2 all5 (30–39 s w1), n4 rep24 3.6 s, n4 rep26 12.7 s, n5 rep26 17.0 s,
    n6 rep27 4.7 s, n7/n8 several.
  * `long240_w2_p6` on the 18 UNKNOWN (2 workers/case, 240 s, 6 parallel):
    **16 INFEASIBLE, 2 UNKNOWN** (n7_r23, n8_r23).
  * `long420_w8_p2` on those 2 (8 workers/case, 420 s, 2 parallel):
    **n8_r23 INFEASIBLE 212.88 s** (234 conflicts, 55,090 branches),
    **n7_r23 INFEASIBLE 232.32 s** (294 conflicts, 45,701 branches).
  * Final exact walls 0.25–232.32 s, median 37.61 s; 0 UNKNOWN, 0 FOUND.
    Slower cases: n7_r23 232.32, n8_r23 212.88, n7_r26 201.51, n7_r27
    154.06, n5_r24 125.59, n4_r27 124.49, n8_r46 105.40, n4_r46 102.40 s.
* **Independent compact Gamma-degree-pattern CP-SAT: 75/75 INFEASIBLE.**
  15 patterns in `{1,2,3}^4` (Gamma degrees of the four fixed lines through
  the normalized double point) with edge `r_u+r_v<=a-14=4`, `S<=6`, exact
  class counts (derived in `structure18.py`); x 5 reps. All constraints
  necessary; n2 is **not fixed**, only tracked necessary `n2<=8` posted.
  Solve 0.178–13.909 s (median 0.522 s, sum 123.05 s), conflicts 0–1093,
  0 timeouts, 0 FOUND (1 worker/case, 4 parallel, 120 s limit; orchestrator
  wall 452.2 s under shared-host load).
* Tracked round9 `partial_a18` (`n2=0`) is already INFEASIBLE (35.306 s wall).
  Hence **no a=18 trade computationally**: general lower bound moves to
  **a>=19 computational** (rigorous combinatorial bound stays a>=15). Open:
  general **a=19..23**, partial-spread **a=20..23**. Finite computation
  depending on H8 certificate, tracked `k<=2`/`n2<=8` bounds, solver exactness
  and compact derivation; no DRAT/external proof checked here.

## Inputs verified from tracked files

* `w37-trade-round9-20261226/output/pattern_bounds.json` `"18"`:
  `allowed_n2_nonpartial=[1..8]`, `max_n2=8`, note `a<=23 => k_p<=2
  (n3=n4=0)`, all eight k2 slacks positive.
* `w37-trade-round9-20261226/output/runs_summary.json` row `partial_a18`:
  status INFEASIBLE, wall 35.306 s, solve 34.993 s, conflicts 500,
  branches 11622; a=18, n2=0 partial-spread case.
* `w37-a17-trade-round17-20261226/root/run_one_a17.py` and root logs
  (`a17_normalized_all.json`, `a17long_*.json`): source direct model and
  baseline timings; round17 worker `output/symmetry_orbits.json` is the
  tracked rerun of the round16 H8 certificate (5 local-config orbits of
  67,200, reps `{2,3},{2,4},{2,6},{2,7},{4,6}`). Not re-run here.

## a=18 compact reduction in one paragraph

With `k_p<=2` for a<=23, at a double point p with A-lines u,v each meets
`8+r_u` R-lines and the external R-neighbours of u,v outside p's two R-lines
are disjoint, so `(6+r_u)+(6+r_v)<=a-2=16` => `r_u+r_v<=4` (dually for R).
Thus positive Gamma degrees lie in `{1,2,3}`; any same-side pair sharing a
double point sums to <=4. The four fixed lines have degrees
`(r0,r1d,s1,s2)` in `{1,2,3}^4` with `r0+r1d<=4`, `s1+s2<=4`; class counts
of the 392 other lines force `4<=S=sum<=6`, giving 15 patterns. Counts:
P other A-lines `a0=r0-1, a1=r1d-1, r1=6+s1, r2=6+s2, none=6-S`; N other
R-lines `a0=6+r0, a1=6+r1d, r1=s1-1, r2=s2-1, none=6-S` (each sums to 16).
`structure18.py` asserts the 49/49/49/49/196 partition and all counts; full
derivation and model audit are in `REPORT.md` section 3.

## Files

* `common.py`, `run_one_a18.py`, `scan.py` — verifier copy, direct model,
  parallel robust driver (per-case internal limit + external kill margin).
* `structure18.py`, `output/structure18.log` — a=18 Gamma/class reduction.
* `pattern_model18.py`, `run_compact_suite18.py` — compact model/driver.
* `output/direct/{quick45_w1,long240_w2_p6,long420_w8_p2}/` and
  `output/direct/*_summary.json` — every direct case and attempt.
* `output/cpsat/c120_w1_p4/` + `c120_w1_p4_summary.json` — all 75 compact
  cases.
* `output/logs/` — per-case stdout/stderr for all runs.
* `aggregate_results.py`, `make_tables.py`, `output/results_summary.json`,
  `output/report_tables.txt` — merged machine-readable results/tables.
* `REPORT.md` — full report, tables, soundness audit, limitations,
  recommended knowledge wording. Scratch-only, no tracked edits/commits.
