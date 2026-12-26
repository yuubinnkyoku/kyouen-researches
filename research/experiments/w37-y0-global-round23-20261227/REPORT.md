# Round23 / task-105 report — full global CP-SAT optimization of the fixed-Y0 residual

**Bottom line: no global improvement and no global proof.** One long OR-Tools
CP-SAT run (16 workers, 1200 s limit) on the full 300-free-line / choose-100
problem returned **FEASIBLE** with objective **I=408 (Q=8, E=16)** — exactly
the supplied tracked `E16:0` hint mask — and dual bound **raw 400.0**, i.e.
only the trivial **I >= 400, Q >= 0, E >= 0**. The bound never improved after
1.43 s. No E=0 witness, no E<16 mask, no new E16 mask, no proof that E=16 is
optimal and therefore **no rigorous global non-existence of E<16**; E=0 remains
open. The global LP relaxation also has optimum 400 (Q=0), so the entire gap
is an integrality gap. Everything new is under gitignored
`scratch/y0-global-round23/` (~0.15 MB); no tracked edits, no commits.

## 1. Inputs and independent geometry validation

* Geometry rebuilt read-only from tracked
  `research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt`
  (SHA256 `a57a7773…c10`) by `geom.py` (copy of the tracked round21 validator,
  SHA256 `07bbe155…826`): 400 points, 300 free lines (all lines outside fixed
  Y0), every free line through 8 points, every point on exactly 6 free lines,
  every point already loaded exactly 2 by Y0. `geom.eval_mask` asserts
  E == 2*I - 800.
* Hints read from tracked
  `research/experiments/w37-y0-plateau-round21-20261227/results_summary.json`
  (`E16.all_four_distinct_masks_hex`, `E24_new_masks[].hex`) into
  `tracked_hints.json`. Independently decoded/recomputed (`validate_result.py`):
  all four E16 masks have E=16, I=408, hist `{1:8, 2:384, 3:8}`, low8/high8;
  all three E24 masks have E=24, I=412, hist `{1:12, 2:376, 3:12}`.

## 2. Exact full-problem model (`solve_full.py --model compact`)

No lines are fixed and no neighborhood is restricted: `x_l in {0,1}` for all
300 free lines, `sum_l x_l = 100`, `L_p = sum_{l thru p} x_l in 0..6` (6 terms),
`E = sum_p (L_p-2)^2`.

To expose the integer parity of E, the minimized objective is `I = sum_p I_p`
where `I_p = C(L_p,2)`:
`I_p >= a L_p - a(a+1)/2` for a=1..5; these chord (integer convex-hull)
inequalities are tight at every integer L_p in 0..6, and I_p is IntVar 0..15.
Also added the valid incidence/Cauchy-Schwarz cut `sum_p I_p >= 400`.
For every feasible integer mask, with Y0 load 2:
`I = sum_p C(L_p,2) = # intersecting selected free-line pairs`,
`E = sum_p (L_p-2)^2 = 2I - 800 = 2(I-400)` (using sum_p L_p = 800). Hence `Q := I-400` is a
nonnegative integer and `E = 2Q` exactly. `model.Minimize(I)` is exact; the
chords dominate the round21 tangent envelope in the LP relaxation.

Every incumbent is decoded from its 100-char / 400-bit original-line hex and
its loads, E, I, hist recomputed independently (`geom.eval_hex`,
`validate_result.py`).

## 3. LP relaxation probes (`lp_probe.py`, HiGHS via SciPy 1.18.0)

| model | min sum I | Q_lp | note |
|---|---:|---:|---|
| chords only (x,L,I; no pair vars) | 400.0 | 0.0 | root LP of main model |
| pair-AND y_ij (no Q>=0 cut) | 0.0 | -400.0 | weak, invalid bound on E |
| pair-AND y_ij + valid sum y>=400 | 400.0 | 0.0 | |
| combined chords + pair-AND, I_p=sum y_e at p | 400.0 | 0.0 | equality I_p=Y_p not even needed for LP value with Q cut |
| combined + sum I>=400 | 400.0 | 0.0 | |

The root LP optimum is exactly 400, attained at the uniform fractional point
x_l=1/3 (loads all 2, Q=0). A positive integer bound must come from
integrality/cuts, not from the LP.

## 4. Main global CP-SAT run

`main_compact_w16_seed1.json`, raw log `logs/main_compact_w16_seed1.log`.
OR-Tools CP-SAT 9.15.6755, compact chord model, `workers=16`, `seed=1`,
`max_time_in_seconds=1200`, default parameters otherwise, complete hint from
tracked `E16:0`, objective `min sum I_p`. Model build 0.12 s; presolve/search
start at 1.44 s; wall 1200.56 s.

Every progress line logged by CP-SAT (none later):

```
#Bound   1.43s best:inf   next:[400,6000] initial_domain
#1       1.43s best:408   next:[400,407]  complete_hint
#Model   1.44s var:1100/1100 constraints:2401/2401
Starting search at 1.44s with 16 workers.
status: FEASIBLE
objective: 408
best_bound: 400
walltime: 1200.53
```

No `#Bound` improvement and no second `#<n>` solution line occurred during the
remaining ~1199 s. Final `CpSolverResponse`: **status FEASIBLE** (time limit,
gap unclosed; equivalently timeout-UNKNOWN with an incumbent), raw objective
408.0, raw best bound 400.0. Since the objective is integer and raw bound is a
valid lower bound, rigorous integer mapping is:

* **I >= 400** (trivial Cauchy bound), **Q = I-400 >= 0**, **E = 2Q >= 0**.
* No nontrivial lower bound: bound did not even reach 401 (which would give
  E>=2), let alone 408 (E>=16).
* Incumbent: I=408, Q=8, **E=16**, hist `{1:8, 2:384, 3:8}`, low8/high8.
  Hex `0520c404219201888821815802053009442c10209808885241050340c025104848840c80864051500930486180351220c822`
  — byte-identical to the supplied `E16:0` hint; no new mask, no improved
  objective, no E0/E<16 candidate. `validate_result.py` audit: PASS
  (100 distinct free lines, loads recomputed, E/I/Q identities, hex bit
  round-trip, Y0 overlap0).

Effort (aggregated from the end-of-run per-subsolver `Search stats` table):
16 workers spent 38,018,373 branches, 3,887,640 conflicts, 42,333 restarts,
943,353,047 Boolean propagations and 992,820,937 integer propagations.
Largest workers: `core` 6.27M branches / 1.59M conflicts; `no_lp` 20.55M
branches / 0.95M conflicts; `max_lp_sym` 1.45M branches / 0.99M conflicts;
`quick_restart_no_lp` 9.31M branches / 0.32M conflicts. This large bounded
effort still left the root bound unchanged.

## 5. Short pilots (not used for claims)

`--element` adds exact `I_p == AddElement(L_p, [0,0,1,3,6,10,15])`; `combined`
adds 6000 pair-AND Bool y_ij with `I_p == sum_{e at p} y_e`. Both are exact
models but in an 8 s w16 pilot each ended **UNKNOWN** at presolve/search setup
with no incumbent and raw domain bound 0 (6.45 s and 7.99 s wall). Their
`E_lower_bound_even = -800` in the JSONs is just the uninformative raw-domain
value, not a claimed bound on E. They were not pursued because the compact
model was solving and the timebox allowed one long run.

## 6. Honest interpretation and limits

* This run is **not** a proof of E>=16 and **not** a proof that no E<16 state
  exists globally. It found no E0 witness and no state below E=16; the
  observed minimum remains E=16.
* Proving `OPTIMAL` with bound >=408 (E>=16), or a complete `INFEASIBLE` on a
  decision constraint `E<=14` / `Q<=7`, was not achieved. FEASIBLE at timeout
  with bound400 gives no rigorous exclusion of E=0,2,...,14.
* Only one long run (compact chords, w16, seed1) was completed. No separate
  decision-form run, no different seed/strategy long run, no SAT/DRAT proof,
  no symmetry breaking.
* LP value 400 at uniform x=1/3 shows the root LP is exactly tight at E=0 only
  fractionally; all progress would require integrality reasoning.
* Reproduce: `python geom.py`; `python lp_probe.py`; `python solve_full.py
  --model compact --time 1200 --workers 16 --seed 1 --hint e16:0 --tag
  main_compact_w16_seed1 --out main_compact_w16_seed1.json`;
  `python validate_result.py`; `python summarize.py`.

Files: `geom.py`, `solve_full.py`, `lp_probe.py`, `tracked_hints.json`,
`validate_result.py`, `summarize.py`, `main_compact_w16_seed1.json`,
`logs/main_compact_w16_seed1.log`, `pilot_compact_element.json`,
`pilot_combined.json`, `logs/pilot_*.log`, `lp_probe.json`, `lp_probe_log.txt`,
`audit.txt`, `summarize_out.txt`, `results_summary.json`, `README.md`,
this `REPORT.md`.
