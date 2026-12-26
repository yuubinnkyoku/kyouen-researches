# Round16 final report (task-73)

**Bottom line.** All 15 normalised cases of an `a=16` nonpartial trade
(`n2=1,2,3` x five symmetry reps) are **INFEASIBLE / UNSAT** by two independent
approaches. No trade was found. With round9's exact partial-spread `a=16`
INFEASIBLE, `a=16` has no trade at all; the general lower bound moves
computationally to **`a>=17`** (rigorous bound remains `a>=15`). `a=17..23`
general and `a=20..23` partial-spread remain open.

## Actual runs (no timeouts, no runaway)

| engine | cases | result | wall range | notes |
|---|---:|---|---:|---|
| OR-Tools CP-SAT 9.15.6755 compact model, 4 workers | 15 | **INFEASIBLE x15** | solver 0.063–0.166 s | 0 conflicts/branches, presolve/probing; peak RSS 85–88 MB |
| PySAT CaDiCaL153 independent CNF | 15 | **UNSAT x15** | 0.026–0.143 s | 539/881/1903 vars for n2=1/2/3; proofs saved |
| PySAT Glucose4 same independent CNF | 15 | **UNSAT x15** | 0.012–0.036 s | independent CDCL engine |

External guard: every real solver finished well before its guard timeout;
guard self-test deliberately spawned a 60 s child with 2 s timeout, killed its
process tree, and recorded `termination_reason=external_timeout`,
`externally_killed=true`, post-kill RSS 0. `Kissat404` crashed with Windows
access violation on the CNF and was excluded; failed-pilot artifacts were
cleaned. Total scratch size ~0.7 MB, far below 200 MB.

## Why the reduction is exhaustive (details in README)

1. `a=16` nonpartial => `n2 in {1,2,3}` (round9 GQ local bound + refined
   triple-transversal inequality (★)); `Gamma_A,Gamma_R` are matchings.
2. At a double point `p0`, the two A-lines each have 7 outside R-neighbours;
   GQ disjointness makes these 14 lines all of `R\{r1,r2}`. Thus every other
   R-line meets exactly one A-pair line, and dually every other A-line meets
   exactly one R-pair line; other selected same-side lines are skew to their
   pair lines.
3. `symmetry_reps.py` constructs 8 explicit symplectic transvections,
   verifies each preserves all point-line incidences, and exhaustively
   computes subgroup orbits by BFS: 400 points, 400 lines, 3200 flags,
   22400 ordered A-pairs, and five orbits of size 67200 partitioning all
   336000 local configurations. Hence five R-pair reps
   `{2,3},{2,4},{2,6},{2,7},{4,6}` with `p0=0,{a1,a2}={line0,line1}` cover
   every trade up to automorphism.
4. Each normalised case has only 98 Pc + 98 Nc candidate lines; 14 r-points
   each on 7 Pc (exactly one selected), 14 a-points each on 7 Nc, and 343
   nonfixed points each on 2 Pc and 2 Nc, giving pairwise equality
   `p1+p2=n1+n2`. For n2>=2, `x_q=p1*p2`, `sum x=n2-1`, and matching caps
   `sum_{q in line}x_q<=1` on all candidate lines. Two separate
   implementations (`compact_model.py` CP-SAT and `sat_crosscheck.py` direct
   CNF truth table) assert these structural counts and encode them
   independently. Any SAT model would be expanded and checked by
   `common.verify`; none existed.

## Soundness caveats

This is a computational nonexistence result, not a hand-checkable proof. It
relies on the correctness of the reduction, the explicit automorphism/orbit
computation, and solver exactness. Two independent SAT engines agree with
CP-SAT on all 15 cases, and the structural assertions are checked by two
separately written builders. CaDiCaL DRAT proof logs exist in `proofs/`
(3443–55566 bytes each) but were not checked with an external `drat-trim`.
Kissat was unavailable (crash). `a=17` was not attempted due to the round
timebox. No tracked files were edited or committed.

## Recommended knowledge update for lead

Update K3390 round16 note: nonpartial `a=16` (`n2=1,2,3`) eliminated by
compact CP-SAT (15 INFEASIBLE) and independent CaDiCaL153+Glucose4 CNFs;
combined with round9 partial `a=16` UNSAT, no `a=16` trade exists
computationally; general lower `a>=17` (conditional), rigorous `a>=15`; open
general `a=17..23`, partial `a=20..23`. This is not an explicit trade and does
not change the a24 witness, cover catalog, or fixed-Y0 frontier.
