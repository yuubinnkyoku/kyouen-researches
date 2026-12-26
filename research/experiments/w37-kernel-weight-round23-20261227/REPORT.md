# task-104 REPORT — verified signed-kernel CNFs and bounded S40 portfolio

## Headline

- **No SAT witness, no UNSAT proof. S40 remains UNKNOWN.**
- Two independent encodings of the normalized signed ternary kernel problem were exhaustively unit-tested and passed both positive and negative controls.
- Of four bounded S40 arms launched at ~03:45:39 local, **two returned UNKNOWN on timer expiry** (Glucose42 on the direct encoding; MapleCM on the totalizer encoding), and **two proof-enabled CaDiCaL195 arms exited abnormally with no solver result**. No `FOUND*` or proof file exists.
- Therefore this task does **not** prove absence of nonzero `x in {-1,0,1}^400` with `Mx=0` and support <= 40, and does not raise the lower bound on trades. The only rigorous output is the verified reduction/encoding plus bounded solver evidence.

Scope: only NEW gitignored `scratch/kernel-weight-round23/` (about 99 KB total including the two reports and Python bytecode caches). No commits, no tracked edits. Local scratch `common.py` is a byte copy of the tracked round22 geometry helper so its relative ROOT lookup works at scratch depth. The tracked `quotient.py` is imported read-only through it.

## 1. Problem statement and normalization

`M` is the 400x400 point-line incidence matrix of W(3,7) in canonical `quotient.geometry(7)` ordering: every line has 8 points and every point lies on 8 lines. A signed ternary vector `x` is represented by Boolean variables `P_l,N_l`:

- `P_l + N_l <= 1` for each line (so `x_l in {-1,0,1}`).
- At every point `p`, `sum_{l ni p} P_l = sum_{l ni p} N_l` (so `Mx=0` over the integers).
- `P_0=1, N_0=0`, and global support `sum_l(P_l+N_l) <= S`.

A normalized satisfying assignment directly gives a nonzero signed kernel vector with support <=S. Conversely, any nonzero signed kernel vector has a nonzero coordinate; the sign can be flipped and a line-transitive collineation (Sp(4,7)/the W(3,7) collineation group; the standard transitivity already used in the tracked round22 setup) maps that coordinate to line 0. Thus **UNSAT of the normalized formula at S=40 would imply no nonzero signed kernel vector of support <=40**. This transitivity fact was not re-proved computationally here. Any normalized SAT assignment is unconditionally a valid witness even without using the WLOG argument.

Why every trade of size `a` gives such a vector: for disjoint sides `A,B` with equal point incidence, `x=1_A-1_B` is in `{-1,0,1}^400`, has support `2a`, and `Mx=0`. Consequently a rigorous normalized S40 UNSAT result would exclude all trades with `a<=20`, including partial-spread `a=20` (`n2=0`). It would also exclude any weak signed kernel vector of that weight. S40 was **not** decided.

### Sound redundant individual bounds

For the full geometry each line has incidence degree 8. Summing the 400 point equalities gives `8*sum(P) = 8*sum(N)`, so `sum(P)=sum(N)=a` and support is `2a`. Hence `support<=S` implies `sum(P)<=floor(S/2)` and `sum(N)<=floor(S/2)`; at S40 both are <=20. These redundant cardinality bounds are included at S40. They are **only** enabled automatically when the incidence hypergraph is regular with positive line degree. For arbitrary nonregular tiny test instances the builder disables them automatically (`aux.regular=false`) because equal point loads need not imply equal total side sizes for a nonregular incidence matrix. Explicitly forcing them on a nonregular hypergraph raises `ValueError`.

## 2. Two exact encodings (`cnf_model.py`)

Both builders accept arbitrary incidence lists, line count, S, optional normalized line, and optional individual bounds. `decode_model` reads only the original `P_l,N_l` variable IDs.

### 2.1 Direct shared-threshold encoding (`build_direct`)

For each point of degree `d`, put `K=floor(d/2)` (so `K=4` for W(3,7)). Allocate one shared unary variable `k_{p,i}` for each `i=1..K`, used for both signs. For each side's `d` literals `L_1..L_d` and each `i`:

- `k_{p,i} -> count >= i`: for every subset of size `d-i+1`, add clause `[-k_{p,i}] + positive subset literals`.
- `count >= i -> k_{p,i}` (contrapositive: `not k_{p,i} -> count <= i-1`): for every subset of size `i`, add clause `[k_{p,i}] + negated subset literals`.
- Forbid `count >= K+1`: for every subset of size `K+1`, add the all-negative subset clause.

These clauses alone make `k_{p,i}` true iff `count_P(p)>=i` and true iff `count_N(p)>=i`, and forbid either side exceeding K. Sharing the same `k` variable therefore forces the two point counts to be equal. (No reliance on line at-most-one or global bounds for this pointwise equivalence.) At `K=4`, the per-point/per-side count boundary (counts 5 versus 4) is explicitly tested below. Global and individual support bounds are encoded with PySAT `ITotalizer` through `_add_atmost`: for `bound < len(lits)`, unit `[-rhs[bound]]`, where `rhs[bound]` is the totalizer threshold `>= bound+1`; `bound=0` uses direct negative unit clauses.

### 2.2 PySAT totalizer encoding with reverse implications (`build_totalizer`)

For each point and each sign separately, a PySAT `ITotalizer(lits=side_lits, ubound=d, top_id=top)` provides a forward totalizer tree. Its output `rhs[i]` is guaranteed by the tree to be true whenever `count>=i+1`. **Over-estimation is possible without reverse clauses**, as the tracked round22 invalid prototype demonstrated. We therefore add, for every `i=0..K-1` (threshold `r=i+1`), every subset of size `d-r+1`:

`[-rhs[i]] + positive subset literals`.

This is exactly `rhs[i] -> count >= r` (if fewer than r inputs are true, some size-r complement is all false). Together with the forward direction each `rhs[i]` is the exact threshold `count>=i+1`. We add units `[-rhs_P[K]]` and `[-rhs_N[K]]` forbidding either count `>=K+1`, and equivalences `[-rhs_P[i], rhs_N[i]]`, `[-rhs_N[i], rhs_P[i]]` for `i=0..K-1`. Thus both exact threshold vectors match, which is equivalent to equal point counts. Bounds are again added by `_add_atmost` using PySAT totalizers.

For W(3,7) at S40 the resulting sizes are:

| encoding | variables (top id) | clauses |
|---|---:|---:|
| direct shared-threshold | 11,592 | 306,674 |
| PySAT totalizer + reverse clauses | 29,192 | 177,874 |

Forced-hint controls at S48 had 11,976 vars / 316,106 clauses (direct) and 29,576 vars / 187,306 clauses (totalizer).

## 3. Exhaustive unit tests (`unit_tests.py`, `unit_tests.json`)

We checked **projection equivalence onto `(P,N)`**, not merely that some sample models look right. For tiny arbitrary incidence hypergraphs, every ternary vector `x in {-1,0,1}^L` was enumerated, brute conditions were evaluated independently (normalization if present, support<=S, point plus/minus counts equal), and CaDiCaL195 was asked to solve the CNF under assumptions fixing every `P_l,N_l`. For every accepted projection the returned full model was decoded and checked equal to the enumerated `x`.

Result: **28 encoding-instance checks passed with zero mismatches, covering 21,708 assumption solves** (`ok=true`, 0.477 s):

- 3 hand-built four-line kernel instances per encoding (6 checks): columns `{0,1},{2,3}` on the positive side and `{0,2},{1,3}` on the negative side, with the unique minimum-support-4 vector `[1,1,-1,-1]`; S4 normalized accepts, S3 normalized rejects, S4 unnormalized accepts.
- 10 random arbitrary small incidence hypergraphs x both encodings (20 checks), `L in {3,4,5,6}`, varying point counts/degrees, S in `{0,1,2,3,4,5,6,10}`, normalization none/line0/random. Both regular and nonregular cases occurred, exercising automatic individual bounds.
- One degree-8 single-point boundary instance x both encodings (2 checks): 6,561 ternary assignments each, explicitly covering count patterns with one side 5 and the other <=4, and both sides equal up to4. All accepted assignments had equal counts <=4; every mismatch or overflow was rejected.

Development note: the exhaustive harness caught two real implementation bugs before solver launch — a reversed sign in the direct threshold reverse clause and accidental nonshared allocation of `k` per side. Both were fixed; the tests above and all controls below were then rerun from scratch. No S40 solver time was spent on a known-buggy formula. The final direct encoding was independently cross-checked against the structurally different PySAT totalizer encoding on every tiny instance and on all full-geometry controls.

## 4. Full-geometry positive/negative controls (`controls.py`, `controls.json`)

Tracked hint: `research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json` (`A`,`R`, each 24 lines, A contains0). Independent verifier: distinct/in-range, disjoint, normalized, plus/minus point loads both hist `{0:208, 1:192}`, hence equal and `Mx=0`; support 48 (combined selected lines have load2 on192 points). This is a known valid a24/weight48 trade.

The hint assignment was forced by assumptions on all 800 original variables in both full CNFs:

| encoding | S | forced hint status | decoded model | expected | ok |
|---|---:|---|---|---|---|
| direct | 48 | SAT | exactly hint A/R; independent verification ok, support48 | SAT | yes |
| direct | 47 | UNSAT | n/a | UNSAT (support48 >47) | yes |
| direct | 40 | UNSAT | n/a | UNSAT | yes |
| totalizer+reverse | 48 | SAT | exactly hint A/R; independent verification ok, support48 | SAT | yes |
| totalizer+reverse | 47 | UNSAT | n/a | UNSAT | yes |
| totalizer+reverse | 40 | UNSAT | n/a | UNSAT | yes |

`controls.json` has `all_ok=true`. This confirms both encodings accept a genuine minimal-by-current-knowledge signed kernel vector at its support bound and reject it under tighter bounds; it is a constraint sanity/control check, not a proof of S40.

## 5. Bounded S40 portfolio (`run_portfolio.py`, `run_solver.py`, `results/`, `logs/`, `portfolio_summary.json`)

Four single-process arms were launched concurrently at ~03:45:39 local with `--secs 600` and proof logging requested. Each runner built the S40 normalized CNF in its own process, wrote a `solving` status, ran `solve_limited(expect_interrupt=True)` with a 600 s timer interrupt, and would independently verify and save any SAT model or gzip a DRUP proof on UNSAT. No new runs were started after these four. Wall-clock elapsed for the portfolio driver: 645.162 s. No solver process remains.

| arm | encoding | solver | bound | build s | solve s | final outcome | conflicts | decisions | restarts |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| `S40_direct_cadical195` | direct | cadical195 (proof enabled) | 600 | 8.274 | not recorded | **NO RESULT** — process exited rc=1 during solve | n/a | n/a | n/a |
| `S40_totalizer_cadical195` | totalizer | cadical195 (proof enabled) | 600 | 6.009 | not recorded | **NO RESULT** — process exited rc=1 during solve | n/a | n/a | n/a |
| `S40_totalizer_maplecm` | totalizer | maplecm | 600 | 7.596 | 600.028 | **UNKNOWN** bounded timeout | 232,737 | 360,005 | 570 |
| `S40_direct_glucose42` | direct | glucose42 | 600 | 6.655 | 602.279 | **UNKNOWN** bounded timeout | 494,464 | 805,183 | 1,333 |

Details and caveats:

- **CaDiCaL195 arms:** both logged the `built` record, then their processes terminated with exit code 1 before printing any `UNKNOWN`/result or rewriting the status file (which remains `state=solving`). There is no traceback in the redirected logs and no proof or result certificate. They are recorded as `NO_RESULT_NATIVE_EXIT_DURING_SOLVE`; they are **not** counted as completed UNKNOWN timeouts and are not evidence of UNSAT/SAT. The cause (e.g. interaction of the PySAT CaDiCaL195 proof wrapper with interruption/native teardown on Windows) was not diagnosed within the timebox. Earlier control runs of cadical195 without proof exited normally. These status files were annotated after the driver ended to prevent misreading; no solver result was invented.
- **MapleCM arm:** `solve_limited` returned `None` after 600.028 s, i.e. it did not establish SAT or UNSAT within the cutoff. The runner wrote its finished `UNKNOWN` JSON. The wrapper-reported stats were restarts570, conflicts232737, decisions360005, propagations0 (the last field appears unreported by this wrapper and should not be read as zero propagation literally).
- **Glucose42 arm:** `solve_limited` returned `None` after 602.279 s; runner wrote finished `UNKNOWN` JSON with the stats above (propagations232,794,904).
- Both completed arms' OS processes showed exit code `3221226505` (0xC0000409) after their final JSON/log output had already been written. This teardown anomaly is recorded in each result and in `portfolio_summary.json`; it does not change that `solve_limited` returned `None` on timer expiry. It is not treated as a proof or solver verdict.
- Proof logging was requested on all arms, but none produced an UNSAT result or proof; `proofs/` is empty and there is no `FOUND*` file.

## 6. Conclusion / honest status

1. The correctly verified reduction and CNFs are ready and audited: exhaustive tiny projection tests + full a24 S48/S47/S40 controls both pass.
2. Only two of four arms gave a valid bounded outcome, both **UNKNOWN at ~600 s**. The other two crashed without a result. Therefore **S40 is not decided by this run**.
3. There is no new rigorous negative, no rigorous lower bound increase (trades a<=20 / partial a20 n2=0 remain UNKNOWN via this route), and no positive witness/trade. No claim of UNSAT is made. The conditional statement stands: a verified UNSAT proof for the exact normalized S40 CNF would exclude every nonzero signed kernel vector of support<=40 and hence every trade of size a<=20.
4. Artifacts total ~99 KB, far below the 200 MB scratch cap. No tracked file was changed and no commit was made by this task.

## Artifacts

`cnf_model.py`, `unit_tests.py`, `unit_tests.json`, `controls.py`, `controls.json`, `run_solver.py`, `run_portfolio.py`, `portfolio_summary.json`, `results/*.json`, `logs/*.log`, `common.py` (scratch copy of tracked helper), `README.md`, `REPORT.md`. `proofs/` exists but is empty. No `FOUND*` exists.
