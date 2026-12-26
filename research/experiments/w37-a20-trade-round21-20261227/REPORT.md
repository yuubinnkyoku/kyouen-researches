# REPORT — a20-trade-round21 (task-92)

## 0. Scope and provenance

* Scratch-only task. New files exist exclusively under
  `scratch/a20-trade-round21/`; **no commits, no tracked edits**.
* Inputs read from tracked round19 (`w37-a19-trade-round19-20261226`):
  `README.md`, `structure19.py`, `pattern_model19.py`,
  `run_compact_suite19.py`, `audit_compact19.py`, `output/results_summary.json`,
  and geometry via tracked round9 `quotient.geometry(7)` (through the copied
  `common.py`). Tracked round18 `structure18.py` and tracked round9
  `pattern_bounds.py` / `output/pattern_bounds.json` /
  `output/runs_summary.json` were read for regression and input facts.
* Tracked modules are only imported/read; bytecode writing is disabled
  (`python -B`, `sys.dont_write_bytecode`, child env
  `PYTHONDONTWRITEBYTECODE=1`). `common.py` in scratch is byte-identical to
  tracked round18/19 `common.py`, sha256
  `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`.
* Environment: Windows, Python 3.12.13, OR-Tools CP-SAT 9.15.6755,
  numpy/scipy/sympy available. Shared 16-logical-core host at times 100% load
  from other concurrent workers; this inflated wall/process times.

## 1. Result

| item | result |
|---|---|
| a=20 nonpartial compact CP-SAT | **350/350 INFEASIBLE**, 70 patterns × 5 reps, tag `c120_w1_p8` |
| FOUND / FEASIBLE / OPTIMAL / UNKNOWN / timeout | 0 / 0 / 0 / 0 / 0 |
| a=20 audit | **PASS** — 70 patterns; 700 count checks; 350/350 geometry universes |
| tracked a18+a19 regression | **PASS** — 75 + 175 stats/counts/universes exact |
| a=21 | **NOT RUN** (audit only passes: 126 patterns; 630/630 geometry cases) |
| a=20 partial-spread n2=0 | **OPEN** — tracked round9 UNKNOWN at 90 s and 180 s; not rerun |
| general all-trades lower bound | **a≥20 remains**; not raised to a≥21 because partial a20 is open |

**Conditional conclusion.** With tracked round19 excluding a=19 and earlier
rounds excluding a≤18, the a20 nonpartial compact negatives exclude **a=20
nonpartial trades computationally**, conditional on the H8 normalization
certificate inherited unchanged, the tracked round9 `k_p≤2` and `n2≤14`
bounds, the derived Gamma-degree/class-count necessary-condition reduction,
its independent audit, and CP-SAT exactness. The all-trades computational
lower bound stays **a≥20** because partial-spread a=20 remains unresolved.
The conditional nonpartial lower bound becomes **a≥21**. Rigorous
combinatorial lower bound stays **a≥15**. No claim is made here about a≥21,
partial spreads, new 2-covers, fixed-Y0, or DRAT/external proof checking.

## 2. Generalized reduction and formula validation

`structure.py` implements `Structure(a)` for 16≤a≤23, generalizing tracked
round19/round18:

| constant | formula | a=19 | a=20 | a=21 |
|---|---|---:|---:|---:|
| OTHER | a−2 | 17 | 18 | 19 |
| MAX_DEG (positive selected/fixed degree cap) | a−15 | 4 | **5** | **6** |
| EDGE_SUM (r_u+r_v on adjacent selected lines) | a−14 | 5 | **6** | **7** |
| MIN_S | 4 | 4 | 4 | 4 |
| MAX_S (S=r0+r1d+s1+s2) | a−12 | 7 | **8** | **9** |
| patterns | positive tuples, per-pair sum ≤EDGE_SUM, 4≤S≤MAX_S | 35 | **70** | **126** |

Derivation is in `structure.py` docstring and summarized in README:

1. **Edge inequality** `r_u+r_v≤a−14`: at double point p with A-lines u,v,
   u meets 8+r_u R-lines total; excluding the two R-lines through p gives
   6+r_u away from p. The corresponding 6+r_v R-lines for v are disjoint
   (otherwise an R-line plus u,v is a triangle of pairwise intersecting lines
   in the generalized quadrangle W(3,7)); only the two R-lines through p are
   in both count sets, giving `2+(6+r_u)+(6+r_v)≤a`.
2. **Degree cap** `r_l≤a−15`: if r_l≥1, l shares a double point with another
   selected same-side line m of degree ≥1, so r_l+r_m≤a−14 gives r_l≤a−15.
   Hence the fixed degrees r0,r1d,s1,s2 at p0 are in {1..a−15}; at a=20
   entries are 1..5 and pair sums ≤6 (maximum pair sum 6 is attained, e.g.
   D5111 has r0=5,r1d=1). The task shorthand "positive degrees up to
   a−14=6" refers to the pair/edge bound; the tuple set is identical whether
   one loops entries 1..6 or 1..5 at a20 because the partner degree is ≥1.
3. **Class counts**: classes a0,a1,r1,r2 each 49 lines, none 196. With
   S=r0+r1d+s1+s2 and OTHER=a−2:
   * P: `a0=r0−1` (r0 = line1 + P∩a0), `a1=r1d−1`, `r1=6+s1`,
     `r2=6+s2` (summing incidence over fixed R-line r1/r2: A-side
     2+Pc[r], R-side 8+s), `none=a−12−S`.
   * N: `a0=6+r0`, `a1=6+r1d` (dually over fixed A-line 0/1: A-side 8+r,
     R-side 2+Nc[a]), `r1=s1−1`, `r2=s2−1`, `none=a−12−S`.
   Both totals are a−2. Always-positive: P r1,r2; N a0,a1. Allowed zeros:
   P a0,a1,none; N r1,r2,none. In particular **none=0 at S=a−12 is valid for
   both sides**.

Independent audit (`audit_compact.py`, output `output/a{A}/audit_compact.json`):

* **a=20 PASS** (wall 17.92 s):
  * brute over all positive tuples in `range(1,a+1)` using raw inequalities
    equals `Structure.patterns`: **70** patterns, uniquely named;
  * max entry in patterns **5**, max pair sum **6**; S distribution
    `{4:1, 5:4, 6:10, 7:20, 8:35}`;
  * 35 patterns have S=maxS=8 and both none counts zero; accepted for P and N
    (boundary patterns D1115, D1124, …, D5111 listed in audit JSON);
  * zero-class tallies: P:a0 35, P:a1 35, P:none 35, N:r1 35, N:r2 35,
    N:none 35; no disallowed zero and no overflow;
  * independently recomputed Pc,Nc from equations/totals equal
    `Structure.requirements` for every pattern; sums=18; each count within
    capacity 49/49/49/49/196; **700 class-count checks** pass;
  * raw line-set intersections partition the 392 lines outside p0 for each of
    5 reps into 49/49/49/49/196; raw partition equals `classify`; for every
    pattern×rep, `Puniv`/`Nuniv` are exactly all lines in active classes and
    sizes match sum of capacities; `|Puniv|,|Nuniv|` range **98..392**;
    `|shared|` range **49..343**; fixed-line incidences (2 each at p0, ≤1
    elsewhere, totals16 each), candidate incidence totals (8|universe|),
    point-stat total 400 all pass; **350/350 geometry cases pass**.
* **a=21 PASS** (audit only; wall 8.53 s): **126** patterns, S distribution
  `{4:1, 5:4, 6:10, 7:20, 8:35, 9:56}`, max entry 6, max pair sum 7, none-zero
  boundary S=9 with **56** patterns accepted both sides; 1260 count checks;
  **630/630** geometry cases pass; `|Puniv|,|Nuniv|` 98..392, shared49..392.
  No solver cases were launched for a21.

Regression (`regress_tracked.py`, `output/regression_tracked_a18_a19.json`,
wall 7.94 s): generalized `Structure(18)`/`Structure(19)` match tracked
round18/round19 module pattern dicts, constants, `classify` partitions,
`requirements` and every `stats` field (`Puniv,Nuniv,both,Pc,Nc,cls,fixedA,
fixedR,cntP,cntN,stats,p`) for **75/75** and **175/175** cases. The earlier
tracked round19 audit had a too-strict none-zero assertion fixed by root; our
generalized audit accepts none=0 and additionally confirms boundary count 35
at a20 and 56 at a21.

## 3. CP-SAT encoding and protocol

`pattern_model.py --a A --pattern P --rep r1,r2` builds the compact model for
one pattern/rep (`output/a20/cpsat/c120_w1_p8/D{r0}{r1d}{s1}{s2}_{r1}{r2}.json`).
Model `compact_pattern_general_v1`:

* Bool `P_i`/`N_j` for candidate universes from active classes; exact count in
  each active class (`Pc[c]`, `Nc[c]`); total OTHER each side; `P_i+N_j≤1` on
  shared candidates;
* integer/Boolean incidence expressions `Aexpr=Rexpr≤2` at all 400 points;
  `x_p=0` where max incidence <2, `x_p=1` at p0, otherwise `x_p ⇔ Aexpr=2`
  (`Aexpr≥2x_p`, `Aexpr≤1+x_p`), so `x_p` is the exact double-point
  indicator; `n2=Σx_p≤n2_upper=14` (tracked round9; n2 not fixed);
* fixed lines `rdeg(0)=r0, rdeg(1)=r1d, rdeg(rep0)=s1, rdeg(rep1)=s2`,
  where `rdeg(l)=Σ_{q∈l}x_q`;
* every selected candidate line `rdeg≤MAX_DEG=5`; selected P-lines in class
  a0/a1 forced degree≥1; selected N-lines in class r1/r2 forced degree≥1
  (a P-line meeting fixed A-line 0/1 at q≠p0 makes q a double point, and
  dually);
* for every adjacent selected same-side line pair sharing a double point
  `q≠0`, `rdeg(l)+rdeg(mm)≤EDGE_SUM=6`; fixed-fixed sums at p0 are already
  guaranteed by pattern enumeration; all constraints are necessary.

Run protocol (clean run):

```
python -B scratch/a20-trade-round21/run_compact_suite.py --a 20 --tag c120_w1_p8 \
  --timeout 120 --workers 1 --parallel 8 --seed 2026122620
```

`n2_upper=14` from `DEFAULT_N2_UPPER[20]`; `--n2` not fixed. Each case is a
fresh subprocess `pattern_model.py --a 20 ... --n2-upper 14 --out <raw json>`;
external kill guard `timeout+60=180 s`; per-process logs in
`output/a20/logs/compact_c120_w1_p8_a20_*.out/.err`. Raw per-case JSON is
written by the worker; the driver adds `tag`, `returncode`,
`process_wall_measured` and `argv_note` in memory for the summary. The
aggregator cross-checks all 350 summary rows against the 350 raw JSONs
(status, solve/wall/build, conflicts, branches, model/universe sizes, tags);
`summary_matches_raw=true`, errors=[], extra_json=[].

### Exact status/timing (clean run)

| metric | min | median | max | sum |
|---|---:|---:|---:|---:|
| CP-SAT solve_s | 0.147 | 1.410 | 64.559 | 1453.045 |
| model build_s | 0.174 | 1.337 | 12.145 | 545.658 |
| worker wall_s (build+solve etc.) | 0.323 | 2.771 | 74.697 | 2001.386 |
| driver process_wall_measured (incl. startup/load waiting) | 4.74 | 8.82 | 134.68 | 5889.28 |

* Driver total wall **740.56 s**; status counts `{INFEASIBLE: 350}`;
  `all_infeasible=true`, `any_found=false`; all 350 raw JSONs exist, all 350
  summary rows tagged `c120_w1_p8`.
* Conflicts: max 782, sum 24593, nonzero in 125 cases. Branches: max 14187,
  sum 700024, nonzero in 148 cases. Solve ≥10 s: 22 cases; ≥30 s: 12; <1 s:
  163. No solve reached the 120 s limit (no UNKNOWN/timeouts).
* Model sizes: nP,nN 98..392; shared 49..343; variables **603..1135**;
  constraints **3731..21998**.
* Slowest cases (all INFEASIBLE): D1111 reps 46 [solve 64.559 s, process wall
  134.68 s, 96 conflicts, 14187 branches], 23 [62.843 s], 26 [59.800 s],
  24 [51.609 s], 27 [46.407 s]; D1112 reps 24 [40.880 s],26 [40.023 s],
  23 [39.834 s]; D1113 26 [30.897 s],24 [30.766 s]. Per-pattern/per-case
  tables are in `output/a20/per_case.tsv` and
  `output/a20/report_tables.txt`.
* Every rep has 70/70 INFEASIBLE. All 70 patterns have all five reps
  INFEASIBLE.

`output/a20/results_summary.json` and `output/results_summary.json` carry the
raw/derived statistics and tracked-input facts:
`pattern_bounds.json["20"].allowed_n2_nonpartial=[1..14]`, max_n2=14,
`a<=23 => k_p<=2`; round9 rows `partial_a20` UNKNOWN 90.246 s wall (90.022 s
solve, 2 workers) and `partialL_a20` UNKNOWN 180.275 s wall (180.027 s solve,
2 workers); same for a21 (`partial_a21`, `partialL_a21`, both UNKNOWN).

## 4. Operational note — first launch failed and was discarded

The first driver launch of the a20 suite (after scripts were written) had a
bug: `pattern_model.py` constructed its record as
`dict(a=st.a, ..., **ctx["meta"])`, while `ctx["meta"]` already contained
`a`, raising `TypeError: dict() got multiple values for keyword argument 'a'`
after build/solve and before writing JSON. The lead noticed rc=1/no-result
logs. The driver was killed immediately; no per-case JSON had been written;
all crash logs and the empty tag directory/output log were deleted; nothing
from that attempt was reused. The duplicate keyword was removed (meta supplies
`a`), an explicit strict FOUND check/anomaly print is in the driver, and a
2 s serialization smoke test (`output/a20/probes/smoke_a20_D1111_23.json`,
UNKNOWN, a=20, 12.029 s wall) confirmed the record writes. The clean run
reported above then produced all 350 raw JSONs and summary. No processes from
this task remain running after completion.

## 5. Limitations and honest scope

* Compact INFEASIBLE is a finite exact-solver computation on a **necessary**
  condition model; soundness of "no a20 nonpartial trade" relies on the
  derivation and audit. No independent SAT engine crosscheck, no DRAT/LRAT
  proof, no direct full-400-line CP-SAT confirmation was performed here.
  CP-SAT exactness/UNSAT status is trusted as reported by OR-Tools 9.15.6755.
* The H8 normalization (five R-pair orbits) and tracked round9 bounds
  (`a≤23⇒k_p≤2`, n2≤14 for a20) are inherited tracked inputs, not re-proved.
  The tracked regression verifies our structure specializations match
  tracked a18/a19; the a20/a21 formulas were independently brute-audited.
* **a=21 solver cases were not launched** due to the lead's finalize
  instruction/timebox. Only its generalized audit passes; a21 and all higher
  sizes remain open. Partial-spread a20..23 remain open (tracked round9
  UNKNOWN; root/another worker may be attacking partial a20 separately).
* Therefore do not state "general a≥21 computational". The correct statement:
  **all-trades computational lower bound remains a≥20; a=20 nonpartial is
  computationally excluded conditionally; partial a=20 is open; a≥21 open.**
