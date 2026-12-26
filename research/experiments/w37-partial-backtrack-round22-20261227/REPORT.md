# task-99 REPORT — partial-backtrack-round22 (signed-kernel priority, bounded)

Scope: NEW scratch only (`scratch/partial-backtrack-round22/`, about 54 KB, gitignored).
No commits, no tracked edits. Timebox reached; all runs bounded.

## Headline

- **No positive result. Partial-spread trade a=20 (n2=0) remains UNKNOWN.**
- **No new rigorous negative was completed.** In particular no proof of
  a>=21 and no proof that signed kernel support<=40 is empty.
- The lead redirected the attack mid-run from backtracking to the signed
  integer kernel. That is the main content below. No clique/exact-cover
  backtracker was implemented.
- One SAT encoding was **unsound** and its spurious output (`support 1`,
  `pos={0}`, `neg={}`, loads plus 1 / minus 0 on 8 points of line0) was
  detected, **deleted, and is not evidence**. Details in "Invalid row".

## Algebraic setup and verified facts

`M` is the 400x400 point-line incidence matrix of W(3,7) in canonical
`quotient.geometry(7)` ordering (same as tracked round21 common.py).
Every line has 8 points, every point lies on 8 lines.

- `ranks.py`: rank(M) over F2,F3,F5,F7,F11,F13 = **225**, nullity **175**.
  (Matches the known F7 rank 225.) Hence the binary even-line-set code
  `C2 = ker(M mod 2)` has dimension 175, and the rational/integer kernel
  `K = {x in Z^400 : Mx=0}` has rank 175.
- Any trade with disjoint sides A,B gives `x = 1_A - 1_B in {-1,0,1}^400`,
  `Mx=0` over Z, support `2a`. Conversely any nonzero signed kernel vector
  gives equal positive/negative point loads, i.e. a weak trade (not
  necessarily a partial spread when loads k_p>=2).
  Therefore: proving no nonzero signed kernel vector with support<=40 is
  sufficient to prove **no trade with a<=20**, and in particular excludes
  partial-spread a=20 n2=0. This is the signed route requested by lead.
- Partial-spread a=20 n2=0 is exactly the special case support=40 with
  k_p in {0,1}, equivalently the support S=A union B is a set of 40 lines
  with every point on 0 or 2 of them, split 2-colourable into A and B.
- Small-q calibration `smallq.py`: rank/nullity mod2 W(3,2)=10/5,
  W(3,3)=25/15, W(3,5)=91/65. CP-SAT min nonzero signed kernel support:
  q=2 -> OPTIMAL 6, q=3 -> OPTIMAL 10. (Not evidence for q=7; calibration
  only. q=5 min not computed.)

## Valid bounded runs (all INCONCLUSIVE / UNKNOWN)

| tag | model | cutoff/objective | workers | limit s | status | conflicts | branches | objective / bound |
|---|---|---|---:|---:|---|---:|---:|---|
| `signed_S40_w8_120` | signed kernel CP-SAT v1 | support<=40 feasibility | 8 | 120 | **UNKNOWN** | 2016 | 21573 | none |
| `v2_S40_w8_240` | signed kernel CP-SAT v2 | support<=40 feasibility | 8 | 240 | **UNKNOWN** | 2001 | 11541 | none |
| `highs_S40_210` | signed kernel SciPy/HiGHS MILP | min support, support<=40 cutoff | HiGHS default | 210 | **UNKNOWN (time limit)** | n/a | n/a | primal none, fun null |
| `satfix_S40_150` | fixed pure-CNF CaDiCaL | support<=40 feasibility | 1 | ~150 | **UNKNOWN / killed at timebox; no output persisted** | n/a | n/a | none |

Models:

1. `signed_kernel.py` (v1): `P_l,N_l in {0,1}`, `P_l+N_l<=1`, `P_0=1,N_0=0`
   (WLOG: Sp(4,7) is transitive on lines and x -> -x flips sign, so any
   nonzero signed kernel vector has some nonzero line mapped to + at line0),
   `sum(P+N)<=40`, and for every point `sum_{l ni p} P_l = sum_{l ni p} N_l`.
   (Only symmetry normalization is x_0=+1.)
2. `signed_kernel_v2.py`: same plus explicit `k_p=inc_P(p)=inc_N(p) in 0..4`,
   `a=sumP=sumN<=20`, and implied constraints per line l with
   `s_l=P_l+N_l`: `sum_{p in l} k_p >= 8 s_l` and
   `sum_{p in l} k_p <= a + 6 s_l` (a minus line contributes 8 at its own
   points and at most 1 elsewhere; symmetric for plus). Still UNKNOWN.
3. `highs_signed.py`: SciPy `milp` (HiGHS) binary MILP, objective
   `min sum(P+N)`, rows point balances, `P+N<=1`, P0=1,N0=0, row
   `sum(P+N)<=40`. Result: HiGHS status 1, message "Time limit reached.
   (HiGHS Status 13: model_status is Time limit reached; primal_status is
   None)", 210.298 s, no primal solution.
4. `sat_signed_fixed.py`: pure CNF, P/N booleans, P0 true/N0 false,
   pairwise not-both, per-point iterative totalizers (ubound8) for plus and
   minus counts, **plus explicit reverse threshold clauses** forcing
   `rhs[k]` (k=0..3) to imply at least k+1 true literals, equivalence of
   thresholds 1..4, units forbidding counts>=5, and global totalizer over
   all 800 literals with bound sum<=40. 157,326 clauses, top var 24984.
   CaDiCaL was launched with 150 s interrupt; the job had not produced a
   status when the timebox/finalization cutoff arrived and was cancelled.
   No SAT/UNSAT claim is made from it.

## Invalid row (excluded, not a witness)

The first CNF attempt (`sat_signed.py`, now deleted) used ITotalizer output
variables as exact thresholds without reverse implications. Totalizer
outputs may over-estimate (be true while the true count is smaller), so
equating plus/minus output thresholds did not enforce equal counts. CaDiCaL
returned in 0.435 s a bogus model with `P_0=1`, all other P/N zero
(support 1, point loads plus 1/minus 0 on the 8 points of line0), which is
**not** in ker(M). `debug_tot.py`,`debug_tot2.py`,`debug_tot3.py`,
`test_tot*.py` reproduce the indexing/over-estimation bug. The artifacts
`FOUND_sat_sat_S40_150.json` and `sat_signed_S40_sat_S40_150.json` were
**deleted**. `sat_signed_fixed.py` adds the missing reverse clauses; its
run is unfinished. No positive witness exists in this deliverable.

## Binary-code side runs (secondary)

- `code_minweight.py`: CP-SAT minimize weight of nonzero x in {0,1}^400 with
  `Mx=0 mod 2` encoded as `sum_{l ni p} x_l = 2 y_p`, x0=1, hint = tracked
  a24 partial trade union (weight 48). 60 s / 8 workers: **FEASIBLE**,
  objective **48**, best bound **16**, conflicts 0, branches 0. Recovered
  support weight 48 with load histogram `{0:208, 2:192}` (the known a24
  hint). This is only upper bound d(C2)<=48 / consistency check; not a
  lower bound and not a new object. Output `code_minweight_result.json`.
- `code_weight_feas.py`: same parity-only model plus `sum x = 40`, x0=1,
  45 s / 8 workers / seed 7: **UNKNOWN** (135 conflicts, 3623 branches).
  Weight-40 binary codeword existence neither proved nor refuted.
  Output `code_weight_feas.json`. Note even a weight-40 binary codeword
  would not automatically be a partial trade: loads could be 4/6/8; only
  all-loads-2 would give n2=0 partial structure.

## Structural observations for future backtracking (analytic, not run)

These came from the geometry and are recorded for the next worker; they are
not claimed as machine-certified counts here.

1. Fix P0 in A. Lines through P0: 57 incl P0 (56 other), skew to P0: 343.
   B has exactly 8 crossers, one through each p in P0. Through p there are
   7 choices besides P0; crossers through distinct points of P0 are
   automatically skew (GQ triangle-free). Need choose none/all: total
   `7^8 = 5,764,801` raw crosser tuples.
2. For fixed p in P0, the 7 non-P0 lines through p partition the 343 lines
   skew to P0 into 7 classes of 49 (each such crosser meets 49 skew lines,
   other lines through p meet none skew P0). If A contains P0 and X_p is a
   chosen B-crosser, X_p's 7 off-P0 points lie on 7 distinct A-lines, so
   the class of X_p contains **exactly 7** of the 19 A-lines. For every
   p in P0, the chosen crosser must therefore be a class of count 7.
   Counts per p sum to 19 with each <=7 and one equal to7.
3. For p!=q, X_p and X_q are skew; their 8 common transversals are P0
   plus 7 lines skew to P0. Thus each B non-crosser Y (skew to P0 and all
   X_p) is never a common transversal of two chosen crossers. The 12 Y
   lines are skew to P0 and all X_p and pairwise skew.
4. Full-transversal (T8) characterization of n2=0: for a partial spread A
   of size20 containing P0 with union U_A, define
   `T8(A) = {lines M not in A : |M cap U_A| = 8}` (equivalently M meets 8
   distinct A-lines; a line meets U_A in at most8 points). Any 20 pairwise
   skew lines from T8(A) automatically cover U_A exactly once and give the
   B side. So a20 n2=0 exists iff some size-20 partial spread A containing
   P0 has a partial spread of size20 inside T8(A). Conversely T8(A) is
   the natural completion-pruning target for an A-first exact search.
5. For any trade x, at each point the plus-count equals minus-count k_p;
   k_p<=4 and sum k_p=8a. For any line l not selected, sum_{p in l} k_p
   equals the number of minus lines meeting l, <=a; for l in plus this sum
   is also <=a; for l in minus it is <=a+6 (the bound used in v2).

## Artifacts

Scripts, result JSONs and this report in `scratch/partial-backtrack-round22/`.
JSON results: `signed_kernel_S40_signed_S40_w8_120.json`,
`signed_v2_S40_v2_S40_w8_240.json`,
`highs_signed_S40_highs_S40_210.json`, `code_minweight_result.json`,
`code_weight_feas.json`. No `FOUND*` or SAT result file exists.
