# trade-small-round16 — exact elimination of nonpartial a=16 trades?

Scratch-only, new files under `scratch/trade-small-round16/`; no commits or
tracked edits. Geometry is the tracked canonical `quotient.geometry(7)`/
`wplane.build(7)` ordering used by K3390 and round9. No explicit trade was found.

## Result

All 15 normalised CP-SAT cases for an `a=16` nonpartial trade with
`n2=n in {1,2,3}` returned **INFEASIBLE** (exact, not timeouts). Every
solver run finished in **0.063–0.166 s** wall, 0 conflicts/branches in
CP-SAT's presolve/probing, peak process-tree RSS **86–88 MB**. No external
kill was needed in real runs.

Two independent PySAT CNF encodings/solvers agree: **CaDiCaL153 UNSAT**
on all 15 cases (0.026–0.143 s) and **Glucose4 UNSAT** on all 15 cases
(0.012–0.036 s). CaDiCaL produced 15 DRAT proof files (total 337,207 bytes);
they are saved but were not independently checked with `drat-trim`.

Together with the tracked round9 exact result that partial-spread `a=16`
(`n2=0`) is INFEASIBLE (`k2_a16_partial.json`, 2.26 s), this gives:

* **No `a=16` incidence trade of any kind**, conditional on the symmetry
  reduction and solver exactness.
* Combined with K3390, the general trade lower bound becomes
  **`a>=17` computationally**; `a>=15` remains the rigorous combinatorial
  bound. Open general range: `a=17..23`; partial-spread open: `a=20..23`.
* No `a=17` search was attempted in this round. UNKNOWN was not encountered.

## Exact a=16 reduction

Round9/K3390 prove for `a<=23` that `k_p<=2`, and for `a=16` that
`Gamma_A,Gamma_R` are matchings (each selected line has `r_l in {0,1}`
double points; `sum r=2n2`). Here `n2<=3` by round9's refined inequality (★).
Let `p0` be a double point, `{a1,a2}` its two A-lines, `{r1,r2}` its two
R-lines. Then:

1. Each of `a1,a2` has 7 non-`p0` points, all with `k=1`, giving 7 distinct
   R-neighbours outside `{r1,r2}`. The two sets are disjoint by the GQ axiom,
   so they exhaust the 14 lines of `R\{r1,r2}`. Hence every other R-line meets
   exactly one of `a1,a2`; symmetrically every other A-line meets exactly one
   of `r1,r2`.
2. No other selected A-line can meet `a1` or `a2` (else a second double point
   lies on that pair line, contradicting `r=1`), and similarly for R.
3. Choose an order `(a1,a2)` and normalise by the verified symplectic subgroup
   `H=<8 transvections>`: `symmetry_reps.py` checks each generator preserves
   the tracked incidence geometry. Its orbits have sizes 400 on points/lines,
   3200 on flags, 22400 on ordered distinct pairs `(p;a1,a2)` through `p`, and
   five orbits of size 67200 on the 336,000 local configurations
   `(p,a1,a2,{r1,r2})`. In the fibre `(p0=0,a1=line0,a2=line1)`, unordered
   `{r1,r2}` has exactly five orbit representatives:
   **`{2,3}, {2,4}, {2,6}, {2,7}, {4,6}`**.
   Thus the 15 normalised cases are exhaustive up to incidence automorphism.
4. Fix one representative. Candidates for the other 14 A-lines are exactly the
   lines meeting `r1` or `r2` outside `p0` and skew to `line0,line1`: **98
   lines `Pc`**. Dually there are **98 lines `Nc`** for the other 14 R-lines.
   Candidate incidence geometry is checked by assertion in two independently
   written builders:
   * 14 `r`-points (on `r1/r2` outside `p0`): each lies on **7 Pc, 0 Nc**;
     equality forces exactly one selected Pc through each such point.
   * 14 `a`-points (on `line0/1` outside `p0`): each lies on **0 Pc, 7 Nc**;
     equality forces exactly one selected Nc through each.
   * **343 nonfixed points**: each lies on exactly **2 Pc and 2 Nc** lines.
     Write the candidate booleans `p1,p2` and `n1,n2`. Point equality is
     `p1+p2 = n1+n2 in {0,1,2}`. For `n2>=2`, `x_q=p1*p2` marks a double
     point; equality then forces `n1=n2=1`. 28 further nonfixed points lie on
     no candidate and have `k=0`.
   * The two families of exactly-one constraints imply `sum Pc=sum Nc=14`
     (each candidate meets exactly one fixed-side point).
   * Matching condition: each selected candidate line contains at most one
     `x_q=1` point. Since `x_q=1` implies both Pc (and both Nc) lines through
     `q` are selected, this is the unconditional inequality
     `sum_{q in l} x_q <= 1` for each of the 98 Pc and 98 Nc lines.
   * `sum_q x_q = n2-1`, because `p0` already accounts for one double point.
     For `n2=1`, all nonfixed `p1+p2<=1` and `n1+n2<=1` explicitly.

These conditions are necessary and sufficient in each normalised case; any
solver model is expanded to original line indices and passed through the
independent full-geometry verifier `common.verify` (sizes, disjointness,
point incidence equality/histogram, Gamma degrees/matching, double-point line
counts, bipartite intersection graph components/indecomposability).

## Status table

| n2 | R-pair reps | CP-SAT | CaDiCaL153 | Glucose4 |
|---:|---|---|---|---|
| 1 | {2,3},{2,4},{2,6},{2,7},{4,6} | all INFEASIBLE | all UNSAT | all UNSAT |
| 2 | same five | all INFEASIBLE | all UNSAT | all UNSAT |
| 3 | same five | all INFEASIBLE | all UNSAT | all UNSAT |

CP-SAT is OR-Tools 9.15.6755. Each CP-SAT run had 4 workers, internal limit
60 s, external guard limit 75 s; all completed early. `runs` details:
`output/suite_n1.json`, `output/suite_n23.json`, `output/results_summary.json`.

## Honest scope / limitations

* The nonexistence is a **finite computational result**, not a hand proof.
  It depends on CP-SAT's presolve/probing being sound, the explicit symmetry
  orbit certificate, and the reduction above. The independent CaDiCaL and
  Glucose CNF runs are a strong cross-check of both implementation and model;
  both were built from the same mathematical reduction. DRAT proofs are
  stored but not checked by an external proof checker here.
* No `a=17..23` cases were run. No `a=16` witness exists in these outputs.
* `Kissat404` via PySAT crashed with Windows exception 0xC0000005 on this
  benchmark; it was discarded and its artifacts removed.

## Files

* `common.py` — tracked geometry loader, independent verifier.
* `guarded.py` — external wall-clock/RSS process-tree guard; self-test
  recorded in `output/guard_selftest.json` (2 s child timeout, killed
  with `taskkill /F /T`, post-kill RSS 0, `pass_external_kill=true`).
* `symmetry_reps.py` -> `output/symmetry_orbits.json`.
* `compact_model.py` — compact CP-SAT model; `run_suite.py` writes per-case
  JSON/logs and suites.
* `sat_crosscheck.py` — independent CNF builder, proof logging; `run_sat_suite.py`.
* `proofs/*.drat` — CaDiCaL proof logs (15).
* `REPORT.md`, `output/results_summary.json` — final summary.
