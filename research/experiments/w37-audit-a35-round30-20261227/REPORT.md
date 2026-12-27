# Independent adversarial audit — restricted `a=35` S0-contained trades

Auditor: `audit-a35-30` (task-145). Workspace: only `scratch/audit-a35-round30` (new, untracked). No tracked edits, no commits. Timebox round30.

## 1. Verdict (final, corrected)

**Restricted `a=35` nonexistence is confirmed computationally, with an important model correction.**

Under exactly the K3527/K3530 restricted hypotheses (standard Desarguesian spread `S0`, `R⊂S0`, `|R|=35`, `L0,L∞∉R`, `A` a 35-line partial spread disjoint from `R` with equal point-incidence vector), **no such `(R,A)` exists**.

* Own independent 0‑1 model, field `F49=F7[z]/(z^2-5)` (θ=5, different from worker's θ=3), own enumeration/histogram generator:
  * **OR-Tools CP-SAT 9.15.6755** (exact integer): `INFEASIBLE` for **252/252** histograms with `Σm_s=5` (k=1..5), hence in particular **66/66** surviving ones (60 k4 + 6 k5).
  * **SciPy 1.18.0 `milp` / HiGHS**: status 2 (`model_status=Infeasible`) for **252/252**.
  * All runs finished far below the 60 s limit; no `UNKNOWN`, no timeout, no witness.
* k≤3 histograms are also excluded analytically by round29 R1 (uniform noninteger multiplicity `m_s/7`), inherited. Our corrected solvers also individually return INFEASIBLE for all 186 of them; the theorem does not need this computation.
* Combining with K3527 (`7|a`) and K3530 (`a=7,14,21,28` impossible): **every nonempty restricted S0-contained trade has `a≥42`**. Existence at `a=42` is neither asserted nor decided.

**Proof status:** computational finite-domain/MILP `INFEASIBLE` statuses from two different engines plus my own independent θ=5 implementation, plus inherited analytic exclusion of k≤3. No DRAT/LRAT proof was emitted; MIP solver answers are not a human-checkable paper proof. The contested analytic k4 reduction is **not** used and is downgraded to conditional/exploratory. The LP infeasibility for k≤4 is supporting evidence only (no rational Farkas vector extracted).

## 2. Two bugs caught during audit — important history

### 2.1 Worker factor‑7 bug (caught, fixed by worker)

Worker `a35_ilp.py` and `certificate.py` initially had class row sums `Σ_a x[s,a] == m[s]`, while main passed `m_s=1` or `2` (histogram multiplicities). But the actual class size is `|A_s| = n_s = 7 m_s` = 7 or 14 (K3527/K3530). Thus the early ILP selected only 1/2 elements per class (total 5), not 7/14 (total 35). After the worker changed `sum(y)==35` at 19:28 while leaving row sums `==m[s]`, the model became trivially inconsistent (`Σx=5` versus `Σy=35`), so its `INFEASIBLE` was vacuous.

I reported this at 19:39. Worker fixed `certificate.py` and `a35_ilp.py` to `==7*m[s]` at 19:29–19:30 JST and reran clean. Corrected worker `certificate.out` now reports 66/66 CP‑SAT INFEASIBLE, 66/66 HiGHS infeasible, k4 LP infeasible 60/60, k5 LP feasible 6/6, total wall 19.1 s — matching this audit. Old buggy outputs are voided and not cited by worker.

### 2.2 My own first run had the same bug (self-corrected)

My first `audit_a35.py` also wrote class rows `== m_s` while hardcoding `sum y == 35`. Its initial “all 252 INFEASIBLE” and “LP all infeasible” messages (sent ~19:26–19:34) were therefore **vacuous and are retracted**. I found the discrepancy via the factor‑7 check against `|A_s|=7m_s`, patched `audit_a35.py` to class sums `7*m_s` in MILP, CP‑SAT and solution validation, and reran everything. **Every number in this REPORT/results_summary is from the corrected rerun.** Interim claims to the worker that “k5 LP is infeasible” were also from my bug and are retracted; corrected LP matches worker's intended claim (k5 LP feasible fractional, k4 LP infeasible).

Lesson recorded: the logical equivalence audit alone is insufficient; dimensional consistency `Σ_s |A_s| = 7 Σ_s m_s = 35 = Σ_t y_t` must be asserted in code. In final test, corrected solvers show genuine search on nontrivial instances (CP‑SAT k4 max 22 conflicts/3354 branches; k5 max 18 conflicts/4192 branches), and positive controls below are feasible — unlike the trivial inconsistent buggy version.

## 3. Audited model and equivalence (exact, corrected)

Inherited from K3527/K3530: write `F49=F7[z]/(z^2-5)` (quadratic extension; θ=5 non-square), Frobenius `x^7`, `Tr(a+bz)=2a`, `μ8={u∈F49*:u^8=1}` order 8, `x^6` maps `F49*` onto `μ8`. Every line of `A` skew to `L0,L∞` is the graph of a nonsingular self-adjoint F7-linear map `φ(x)=a x+s x^7`, `a∈F49`, `s∈F7`; nonsingular iff `a∉s μ8`. For `b=s≠0`, the count `n_s=#{i:s_i=s}` satisfies `n_0=0`, `n_s=7m_s` (`m_s∈Z≥0`), and `Σ_{s∈F7*} m_s=a/7=5`.

Equal point incidence is equivalent to the multiset identity
```
{ a_i + s_i u : i=1..35 } = T   for every u∈μ8,       (R)
```
with `T⊂F49*`, `|T|=35`, the parameter set of `R={L_t:t∈T}`. Within each class `A_s={a_i:s_i=s}`, the `a_i` are distinct (otherwise values collide for every u and RHS is a set), `|A_s|=7m_s`, and all values lie outside `s μ8`.

**0‑1 model actually audited** (`audit_a35.py`):
```
x[s,a] ∈ {0,1}   for s∈B, a∈F49\(s μ8)   (41 allowed cells/class)
y[t]  ∈ {0,1}   for t∈F49*
Σ_{a∈valid(s)} x[s,a] = 7 m_s            for every s∈B
Σ_{t∈F49*} y[t] = 35
Σ_{s∈B} x[s, t−s u] = y[t]               for every t∈F49*, u∈μ8.   (E)
```
For `t=0`, terms are `x[s,−s u]` with `−u∈μ8`, hence forbidden cells; multiplicity at 0 is already 0, so `y_0=0` is automatic. For fixed `t,u`, LHS is exactly the multiplicity of `t` in `{a+s u : s∈B,a∈A_s}`. Therefore:

* **Model solution ⇒ (R)**: binary x gives distinct `A_s` of size `7m_s`; `y` gives a set `T` of 35 nonzero values; (E) for all u says every translated multiset has multiplicity vector `y`, hence equals `T`; forbidden cells give nonsingularity and exclude 0. Pairwise skewness of `A` follows because any intersection of two graphs at nonzero `x` would give a collision `a_i+s_i u=a_j+s_j u` at `u=x^6`, contradicting RHS being a set.
* **(R) plus distinct within class ⇒ model solution**: set `x_{s,a}=1` iff `a∈A_s`, `y_t=1` iff `t∈T`. Nonsingularity is `a_i∉s_i μ8`. `Σ_t y_t=35` follows from summing (E) at any fixed u (`Σ x=35`, no value at 0).
* Conversely each model solution yields lines `graph(a x+s x^7)` for all selected `(s,a)`, giving a valid restricted trade. Thus the model is exact, with no missing nonsingular/distinct/set conditions.

`Σ_t y_t=35` is implied by (E) and class sums, but kept explicitly; it also exposed the bug above. All final code uses class sums `7*m_s`.

## 4. Exhaustion of histograms

Histograms: nonempty `B⊆F7*={1..6}`, positive integers `m_s` on B with `Σ m_s=5`. Total `C(5+6−1,5)=C(10,5)=252`:
| support k | count | profiles |
|---|---|---|
| 1 | 6 | (5) |
| 2 | 60 | 15 supports × (1,4),(2,3),(3,2),(4,1) |
| 3 | 120 | 20 supports × compositions of 5 into 3 positive (6 each) |
| 4 | 60 | 15 supports × 4 choices of doubled class: (2,1,1,1) |
| 5 | 6 | 6 choices of missing r: all m_s=1 |
| **total** | **252** | k≤3:186; surviving computational k4+k5: **66** |

No histogram is omitted: k=0 impossible (`Σm=5>0`); k=1,2,3 covered analytically by R1 (also computed); k=4 profile must be (2,1,1,1); k=5 all ones. Worker's 66 count is complete for surviving cases. k≤3 R1 applies because all `m_s∈{1..5}` and `m_s/7∉Z`; the round29 R1 rank lemma was independently audited in `w37-audit-a28-round29` and we did not find a gap in its application here.

## 5. Independent results (corrected, θ=5)

Own scripts: `audit_a35.py` (field, enumeration, model, solvers), raw per-histogram results `own_highs_results.json`, `own_cpsat_results.json`, `own_lp_results.json`; aggregate `results_summary.json`.

| k | n | HiGHS MILP status2 INFEASIBLE | max/sum HiGHS s | own CP‑SAT INFEASIBLE | max/sum CP‑SAT s | CP‑SAT max conflicts/branches | LP (HiGHS linprog) |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 6/6 | 0.004 / 0.013 | 6/6 | 0.0013 / 0.005 | 0 / 0 | 6 infeasible |
| 2 | 60 | 60/60 | 0.005 / 0.168 | 60/60 | 0.0030 / 0.103 | 0 / 0 | 60 infeasible |
| 3 | 120 | 120/120 | 0.046 / 2.90 | 120/120 | 0.0708 / 4.55 | 12 / 2492 | 120 infeasible |
| 4 | 60 | 60/60 | 0.047 / 2.23 | 60/60 | 0.1273 / 3.67 | 22 / 3354 | 60 infeasible |
| 5 | 6 | 6/6 | 2.695 / 8.96 | 6/6 | 0.1242 / 0.47 | 18 / 4192 | **6 feasible (fractional)** |
| total | 252 | **252/252** | ~15.2 s wall | **252/252** | ~11.0 s wall | — | 246 infeasible / 6 feasible |

Notes: HiGHS is floating‑point MIP but returned explicit `model_status=Infeasible`; CP‑SAT is exact integer and gives `INFEASIBLE`, independently corroborating. Worker's corrected θ=3 run (single worker) matches: CP‑SAT 66/66 INFEASIBLE, HiGHS 66/66, LP k4 60 infeasible, k5 6 feasible; worker k5 CP‑SAT branches ~4116–4151/conflicts ~6–23; k4 branches ~3264–3330. My θ=5 CP‑SAT counts are of same order (differences expected from different field labelling and seed/workers). No positive witness at a=35 was found by either.

## 6. Controls and supporting LP pattern

Positive controls on the **corrected** own MILP, relaxing the `8` directions `u∈μ8` to a subset `us` while keeping everything else (class sums `7m_s`, total35, binary x,y, forbidden cells, t-equations):

* k4 profile `m=(1,1,1,2)` on `B={1,2,3,4}`: feasible (`status0`) for `us={1}` and `us={1,−1}`; 35 x selected; assignment decoded and directly validated as a multiset equality on the retained directions.
* k5 support `B={2,3,4,5,6}` (`m=1` each): feasible for `us={1}` and `us={1,−1}`; validated.
* `m=(1,4)` where `m_2=4`: feasible for `us={1}` and `{1,−1}`; validated.
* `m_1=5`: feasible for `us={1}`, infeasible for `us={1,−1}`.

Thus the encoding/solver path is not trivially unsat; dropping enough direction constraints restores feasible 35-line multiset assignments. Full `μ8` coupling is what makes all 252 unsat. These relaxed assignments are **not** trades and are only controls.

LP relaxation (`0≤x,y≤1`, class sums `7m_s`, `Σy=35`, `0≤y≤1`) in our corrected run: k1–k3 all infeasible, k4 mixed all 60 **infeasible**, k5 all 6 **feasible fractional**. This exactly supports worker REPORT: k≤4 is already linearly overdetermined; k5 needs integrality. The six k5 LP feasible points are fractional and not solutions. No rational Farkas certificate was extracted.

## 7. Audit of worker analytic narrative

Worker's original `REPORT.md` §4 “Step 1: B={1,2,3,4}” was an **overclaim with an invalid inference**; I reported it with an explicit counterexample. Worker accepted and downgraded §4 to conditional/exploratory at 19:27, removed `B_forced/m_forced` from `certificate.json` at 19:30, and rewrote README.

**Explicit counterexample** (`counterexample_and_controls.py`, results `counterexample_controls_results.json`), in worker's θ=3 field `F49=F7[w]/(w^2−3)`:
* Take `c=(1,1)` (direction D), `Z_c=Tr(c μ8)={2,3,4,5}`, `K={ζ^z:z∈Z_c}`, `G_Z(X)=∏_{z∈Z_c}(X−ζ^z)=1+g_1X+g_2X^2+g_1X^3+X^4` with numeric coefficients `[1, −0.80194, 1.44504, −0.80194, 1]` (exact cyclotomic arithmetic confirms).
* Let `B={1,2,3,5}`. For `c` in D, `M(c,B)` is 8×5 of rank 4/nullity 1. Its unique null relation is **not** `(g0,(g_s)_{s∈B})`. The polynomial `P(X)=G_Z(X)(X−g_1)` cancels the `X^4` coefficient and has support `{0,1,2,3,5}`; its coefficients numeric are `[−2.24698, −4.04892, −4.04892, −2.24698, 0, 1, 0]`. It vanishes on K, hence its coefficients `(p_0,p_1,p_2,p_3,p_5)` are the unique null relation of `M(c,B)`. On columns `(χ_{c1},χ_{c2},χ_{c3},χ_{c5})` the null vector is numerically `(−4.04892, −4.04892, −2.24698, 1)`; its `s=5` coefficient is `1≠0`.
* Equation (F) says `(τ_c,−α_c^{(s)})_{s∈B}` is a multiple of this null vector; hence `α_c^{(5)}` is proportional to `τ_c` with nonzero coefficient and is **not** forced to zero. The old argument “`g_s=0` for `s∈{5,6}` ⇒ `α_c^{(s)}=0`” assumes the relation is `G_Z` itself, which only holds when the exponent support is `{0,1,2,3,4}`, i.e. `B={1,2,3,4}`.

What remains of §4 is only **conditional**: if `B={1,2,3,4}`, then for I directions α=0,τ=0; for D directions `P(X)=τ−Σα_s X^s` has degree≤4 vanishing on 4 points so is `λG_Z`, giving `α_s=−λg_s`, `g0=1`; Parseval then gives `N_4(49−N_4)=490`, `N_4=7m_4∈{7,14}` ⇒ `N_4=14`, so `m_4=2`; then `A_1=A_3` and `A_4=F49\T` (via Fourier inversion). I checked this conditional algebra and it is plausible/valid **under that assumption**, but `B={1,2,3,4}` is not proved analytically and the other 56 k4 histograms are not touched by it. It is not needed: all 60 k4 histograms are exactly INFEASIBLE by both solvers. `certificate.json` now records conditional status and the counterexample.

Worker's §5 k5 Fourier identities/table are explicitly exploratory, “do not contradict by themselves”, and not used for elimination; I did not certify every entry and they carry no weight in the final verdict. Any future narrative must not cite them or §4 as proof of a35 nonexistence. Final evidence is solver-only for k4/k5 + round29 analytic k≤3.

## 8. Final theorem and honest limits

**Theorem (restricted S0-contained a=35 nonexistence, computational).** Under the round28/29 hypotheses with standard Desarguesian `S0` and `R⊂S0`, `|R|=a=35`, there is no disjoint equal-incidence partial spread `A` of 35 lines.

**Corollary.** Combining with K3527 (`7|a`) and K3530 (`a=7,14,21,28` impossible), every nonempty restricted S0-contained trade satisfies `a≥42`; a=42 existence is open, not claimed.

**Limits.** (i) Exact statuses are solver results; no DW/DRAT/LRAT externally checkable proof, though two independent engines and implementations agree, and default-worker CP‑SAT runs per worker show nontrivial search. (ii) Scope is only the restricted model: not arbitrary trades in arbitrary spreads/non-Desarguesian spreads, not non-S0-contained sides, not non-partial/general trades, not classification of a≥42. (iii) a=35 nonexistence does not by itself assert anything about original global minimum trade classification outside the restricted hypotheses. (iv) Worker analytic conditional reduction is not a proof; k5 table exploratory. (v) I did not run PySAT/DRAT third-engine proof; MILP/CP-SAT exact status + controls suffice for this computational audit. (vi) LP infeasibility for k≤4 not extracted as Farkas certificate and not used.

## 9. Files and reproduction

```
python scratch/audit-a35-round30/audit_a35.py quick      # one k4 case all engines
python scratch/audit-a35-round30/audit_a35.py highs      # 252 HiGHS MILP -> own_highs_results.json
python scratch/audit-a35-round30/audit_a35.py cpsat      # 252 own CP-SAT -> own_cpsat_results.json
python scratch/audit-a35-round30/audit_a35.py lp         # 252 LP -> own_lp_results.json
python scratch/audit-a35-round30/counterexample_and_controls.py
python scratch/audit-a35-round30/make_summary.py
```
* `REPORT.md` (this), `README.md`, `results_summary.json` — verdict/status/files/sha256.
* `audit_a35.py` — independent θ=5 field model, enumeration, MILP/CP-SAT/LP, validation.
* `counterexample_and_controls.py`, `counterexample_controls_results.json` — positive controls + explicit counterexample to old analytic B-forcing.
* `own_highs_results.json`, `own_cpsat_results.json`, `own_lp_results.json` — per-histogram raw outputs (corrected).
* `make_summary.py`, `find_tasks.py` — aggregation/helper only.
No tracked files edited by this audit; `git status` modifications under `research/` belong to other workers/root. Total audit scratch well under 100 MB.
