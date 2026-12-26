# Round17 a=17 trade elimination — research teammate report (task-77)

## Result

**No a=17 trade was found; all normalized cases are computationally
INFEASIBLE by two independent CP-SAT formulations plus PySAT CNF checks.**

1. **Independent compact pattern reduction (this worker).** For a=17
   nonpartial trades (`k_p<=2`, `n2=1..5`), the Gamma degrees of the four
   lines through a normalized double point are in `{1,2}^4` with sum <=5,
   giving exactly five degree patterns A–E. Crossed with the five verified
   H-orbit R-pair representatives this gives 25 exact cases. OR-Tools CP-SAT
   9.15.6755: **25/25 INFEASIBLE**, solve wall 0.155–3.038 s (process wall
   0.335–5.062 s), 0–204 conflicts, 0 timeouts; `output/compact_results.json`,
   `output/cpsat/*.json`. Removing optional edge inequalities still gives
   INFEASIBLE on A_23/B_23/D_23. Full derivation and model in README sections
   2–3 and `structure17.py`/`pattern_model.py`.
2. **Root normalized direct CP-SAT (audited, not duplicated).** Root's model
   is the direct definition of a normalized trade; its reported statuses are
   25/25 INFEASIBLE, with the four slowest n4 rep26=163.31 s, n4 rep46=80.30 s,
   n5 rep26=108.10 s, n5 rep46=210.81 s (`scratch/lead-r17/a17long_*.json`,
   `a17_normalized_all.json`). My compact 25/25 agrees case-by-case with this
   independent formulation (21 quick direct cases; the compact model is much
   faster because the pattern reduction shrinks the models to 98–294
   candidates per side and adds forced class counts/degree constraints).
3. **Own direct reproduction.** `direct_normalized.py` (written independently,
   no imports from root or pattern code) reproduced all five `n2=1` direct
   cases: **INFEASIBLE x5**, solve 0.169–0.425 s, 0 conflicts
   (`output/direct/n1_*.json`).
4. **Independent PySAT CNF, no pattern/degree reduction.** `direct_cnf.py`
   encodes only the normalized direct definition (400-line booleans reduced
   to the 392 lines not through p0 each side, fixed lines, disjointness, exact
   point equality via threshold CNF, CardEnc.seqcounter totals). CaDiCaL153:
   **UNSAT on all five n2=1 reps**, solve 3.308–6.182 s, 45,944 vars, 181,271
   clauses (`output/cnf/n1_*.json`). n2>=2 CNF was not run in the timebox.

Normalisation re-verified by rerunning the explicit H=<8 transvections> orbit
BFS in scratch: point/line/flag/ordered-A-pair orbit sizes 400/400/3200/22400
(ordered A pairs: total 400*8*7=22400, so transitive), five local-config
orbits of 67200 partitioning 336000, fibre reps {2,3},{2,4},{2,6},{2,7},{4,6}
covering all 15 R-pairs. Every nonpartial a17 trade has a double point, so it
maps into one of the five normalized direct cases; the compact patterns further
partition them exactly.

## Consequence and scope

* Round9 tracked: partial-spread a17 (`n2=0`) INFEASIBLE. Here: nonpartial a17
  (`n2=1..5`) eliminated computationally. Hence **no a=17 trade** (computational).
* With a=16 round16 elimination, **general lower bound becomes a>=18
  computationally**; the rigorous combinatorial lower bound remains **a>=15**
  (round9). Open general range: **a=18..23**; partial-spread open: **a=20..23**.
* No change to the known a=24 partial-spread witness or other frontier data.
* This is a finite computational result conditional on the explicit symmetry
  certificate, the exact reduction/encoding arguments and solver exactness.
  The compact reduction proves `r_l<=2` and the five pattern counts from GQ
  no-triangle + edge inequality; both direct CP-SAT (no such assumptions) and
  direct CNF (n2=1) agree. Not a hand-checkable proof; no DRAT/LRAT proof
  checking was performed here; CNF proofs were not saved.
* Any hypothetical a=17 witness would have been expanded to original line
  indices and passed through `common.verify`; none was produced.

## Soundness audit of the root normalized direct model

Direct model variables/constraints: P,N Bool over 400 lines; sum P=sum N=17;
P_l+N_l<=1; P0=P1=1 and N_r1=N_r2=1 for the five fibre reps; for each point
kp,kn IntVar in 0..2 equal to sums of incident P/N booleans, kp=kn; zp Bool
with kp<=1+zp and kp>=2zp (with kp in {0,1,2} this is exactly zp=1 iff kp=2);
sum zp=n2. These are exactly the definition of a valid normalized trade with
sizes17 and n2 double points; there is no extra constraint that could exclude
a valid trade. The only possible gaps are normalisation exhaustiveness (checked
above) and the a<=23/n2<=5 scope (round9/K3390: k<=2, nonpartial n2<=5; larger
k/n2 already impossible for a=17 independent of this model). For n2=1 root's
original scratch/lead-r17/a17_n2_1_normalized.json exists; own reimplementation
agrees. I inspected root's long-run JSONs for the four slow cases and they
record INFEASIBLE with exact CP-SAT status, no timeouts; I did not rerun those
four long direct runs myself because the compact second formulation eliminated
them in 0.3–5.1 s.

## Recommended knowledge wording for lead

Round17: nonpartial a=17 (`n2=1..5`) eliminated. Evidence: root normalized
direct CP-SAT 25/25 INFEASIBLE (five reps x n2=1..5); independent compact
degree-pattern reduction 25/25 INFEASIBLE (five patterns A–E x five reps,
<=5.1 s each); independent direct reimplementation n2=1 x5 INFEASIBLE;
independent CaDiCaL153 direct CNF n2=1 x5 UNSAT. With round9 partial a17 UNSAT
and round16 a16 elimination, **a>=18 computationally (general), rigorous
a>=15 unchanged; partial-spread a>=20 remains open a=20..23**.

## Artifacts

`README.md`, `results_summary.json`, `structure17.py`, `pattern_model.py`,
`run_compact_suite.py`, `output/compact_results.json`, `output/cpsat/*.json`,
`symmetry_reps.py`, `output/symmetry_orbits.json`, `direct_normalized.py`,
`output/direct/n1_*.json`, `direct_cnf.py`, `output/cnf/n1_*.json`,
`output/noedge/*.json`, `explore.py`, `common.py`. Scratch only; total
~0.12 MB before this report, far below 200 MB; no tracked edits or commits.
