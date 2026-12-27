# Round 30 — restricted `a=35` S0-contained trades do not exist

Scratch workspace: `scratch/a35-moments-round30` only. No tracked files edited, no commits.
Certificate: `certificate.py` → `certificate.json`, stdout `certificate.out` (self-contained; ≈50 KB JSON, total scratch well under 100 MB).

## 1. Verdict

**Theorem (restricted `a=35` nonexistence).** Let `S0` be the standard Desarguesian spread in `W(3,7)` (graphs `y=t x`, `t∈F49`, plus the vertical line). Let `R⊂S0` with `|R|=a=35`, choose `L0,L∞∈S0\R`, and let `A` be a partial spread of 35 isotropic lines disjoint from `R` with the same point-incidence vector as `R`. Then **no such pair `(R,A)` exists.**

Together with round 28 (`7|a`) and round 29 (`a=7,14,21,28` impossible), **every nonempty restricted S0-contained trade satisfies `a≥42`**. Existence at `a=42` is not asserted or decided.

The final proof rests on:
* `k≤3`: the analytic round29 Fourier-rank/uniform-multiplicity contradiction;
* `k=4` mixed (60 histograms) and `k=5` (6 histograms): a direct exact 0‑1 linear formulation of the full multiset identity (R), solved **INFEASIBLE for all 66 surviving `a=35` histograms** by two independent solvers: OR‑Tools CP‑SAT (exact integer, deterministic) and HiGHS MILP (SciPy). For all 60 `k=4` mixed profiles even the LP relaxation is infeasible.

The Fourier/rank/Parseval material in §4 is **conditional/exploratory only** and is NOT used to force `B={1,2,3,4}` or to eliminate any `k=4` histogram; see the correction notice at the start of §4. The `k=5` identities in §5 are likewise exploratory and are not used for elimination.

Scope is exactly the round28/29 restricted model. Nothing is claimed about non-`S0`-contained trades, other spread orbits, or `a≥42`.

## 2. Inherited reduction

From rounds 28/29 (`w37-extendable-moments-round28`, `w37-a28-impossibility-round29`): write `F49=F7[w]/(w²−3)`, `w²=3`, `Tr(a+bw)=2a`, `μ8={u:u⁸=1}` order 8. Every line in `A` is the graph of a nonsingular self-adjoint map `φ_{a,b}(x)=a x+b x⁷`, `a∈F49`, `b∈F7`, and `n_s=#{i:b_i=s}` satisfies `n_0=0`, `n_s=7m_s` for `s∈F7*`. For `a=35`, `Σ_s m_s=5`. Equal incidence is exactly the multiset identity
```
{ a_i + b_i u : i=1..35 } = T   for every u∈μ8,        (R)
```
with `T⊂F49*`, `|T|=35`, the parameter set of `R`. Nonsingularity is `a_i∉b_i μ8`. Within each equal-`b` class the `a_i` are distinct (for fixed `u`, all values lie in the set `T`).

Let `B={s:m_s>0}`, `k=|B|`, `A_s` the multiset of `a_i` with `b_i=s` (a set of size `7m_s`).

For `a=35`, the histograms with `k≤3` are excluded by round29 Step 1: the matrix columns `1,(χ_{cs})_{s∈B}` are independent for `|B|≤3`, so every nonzero Fourier coefficient of every `A_s` vanishes, forcing constant multiplicity `|A_s|/49=m_s/7∉Z`. Thus only:
* `k=5`: `B` is any 5-subset of `F7*` and `m_s=1` for all `s∈B` (6 histograms);
* `k=4`: one class has `m_s=2`, the other three have `m_s=1` (`|B|=4`; 15 supports × 4 choices = 60 histograms).

## 3. New structural lemma: trace images and exact ranks

Let `ζ=e^{2πi/7}`, `χ_c(x)=ζ^{Tr(cx)}`. For `s∈F7⊂F49`, `Tr(c·s u)=s Tr(cu)`. Hence for `c≠0`
```
χ_{cs}(u) = ζ^{s Tr(cu)}
```
depends on `u∈μ8` only through `z=Tr(cu)∈Z_c:=Tr(c μ8)⊂F7`. Direct exact computation (certificate) gives:
* for the four projective D directions `cF7*`, `D={1,2,5,6}`: `|Z_c|=4`, with `Z_c` one of `Z_D={1,2,5,6}`, `{1,3,4,6}`, `{2,3,4,5}` (each occurring for 8 of the 24 nonzero D vectors);
* for the four projective I directions, `I={0,3,4,∞}`: `|Z_c|=5`, with `Z_c` one of `{0,1,2,5,6}`, `{0,1,3,4,6}`, `{0,2,3,4,5}` (each 8 times).
All six sets satisfy `Z=−Z` and `Σ_{z∈Z}z=0` in `F7`.

For any `S⊂F7*`, `M(c,S)` has rows indexed by `u∈μ8`, columns `[1,(χ_{cs}(u))_{s∈S}]`. Rows with equal `z=Tr(cu)` are identical, so
```
rank_C M(c,S) ≤ |Z_c|.
```
Modulo any prime `q≡1 mod7` (ζ↦primitive 7th root in `F_q`), the rank can only drop relative to characteristic 0. Certificate checks `q=29,43`: for every `c∈F49*`, every 4-subset `S` (`1440` matrices per prime) and every 5-subset `S` (`576` per prime),
```
rank_{F_q} M(c,S) = |Z_c|.
```
Combining lower and upper bounds gives exact characteristic-zero ranks:
```
rank_C M(c,S) = 4 for c direction in D, |S|∈{4,5};
rank_C M(c,S) = 5 for c direction in I, |S|∈{4,5}.
```
This extends round29's R2 to `k=5` and identifies the rank as `|Z_c|` without heavy cyclotomic elimination.

The coefficient relations are polynomial evaluations. Put `G_Z(X)=∏_{z∈Z}(X−ζ^z)`, `K={ζ^z:z∈Z}` (size `|Z|`).
* If `|S|=5` and `c` is in direction I, the nullspace of the `8×6` matrix has dimension 1. A vector `(w_0,(w_s)_{s∈S})` in it corresponds to a polynomial `w_0+Σ_{s∈S}w_s X^s` of degree ≤6 vanishing on the 5-point set `K`, hence `P(X)=G_Z(X)(aX+b)`. Equation (F) is exactly `(τ_c,−α_c^{(s)})_{s∈S}` in this nullspace (coefficient of the missing exponent is zero, which is one linear constraint on `a,b`).
* If `|S|=5` and `c` is in direction D, the nullspace has dimension 2 and `P(X)=G_Z(X)(aX²+bX+c)`, again with the missing-coefficient constraint.
* If `|S|=4` and `c` is in direction D, the nullspace has dimension 1 but its polynomial `P(X)=τ_c−Σ_{s∈S}α_c^{(s)}X^s` has degree ≤6 (the maximum exponent in `{0}∪S`), so `P=G_Z(X)Q(X)` with `deg Q≤2`, subject to the coefficients at the two missing exponents vanishing. Only when `S={1,2,3,4}` does `deg P≤4` force `Q` to be a constant, hence `P=λG_Z`. For other supports, `Q` can be nonconstant: e.g. `S={1,2,3,5}` gives `P=aG_Z(X)(X−g_1)`, supported on `{0,1,2,3,5}`. This was the source of the corrected overclaim in §4.
* If `|S|=4` and `c` is in direction I, full column rank 5 gives `α_c^{(s)}=0` for all `s∈S` and `τ_c=0`.

Exactly (over `Z[ζ]`, verified by integer cyclotomic arithmetic in `certificate.py`):
```
D: G_Z(X) = 1 + g1 X + g2 X² + g1 X³ + X⁴,   g0=g4=1, g1≠0, g2≠0
   (g1,g2): Z={1,2,5,6}: (-0.80194,1.44504); Z={1,3,4,6}: (0.55496,-0.24698); Z={2,3,4,5}: (2.24698,2.80194)
I: G_Z(X) = -1 + h1 X + h2 X² - h2 X³ - h1 X⁴ + X⁵  (degree 5, anti-palindromic, all coefficients nonzero).
```

## 4. Analytic part I — conditional Fourier/Parseval reduction for `k=4` (DOWNGRADED: exploratory, not used)

> **Correction notice (audit finding, accepted).** An earlier version of this report claimed to prove `B={1,2,3,4}` and hence eliminate classes with `s∈{5,6}`. That claim was **wrong**: for `c` in direction D, `M(c,B)` has rank 4 and nullspace dimension 1, but the null relation is not necessarily the coefficient vector of `G_Z` itself when the exponent support `{0}∪B` is not `{0,1,2,3,4}`. For example, with `B={1,2,3,5}` the missing exponents are 4 and 6; a polynomial vanishing on `K` and supported in `{0,1,2,3,5}` is `P=a·G_Z(X)(X−g_1)=G_Z(X)(aX−a g_1)` (`X⁴` coefficient cancels, `X⁶` is absent automatically), and its `X⁵` coefficient is `a≠0`. So `α_c^{(5)}` is **not** forced to vanish. The statements below are therefore valid only **under the conditional assumption `B={1,2,3,4}`**; they do not establish that assumption. No `k=4` histogram is eliminated by this section. Final elimination of all 60 `k=4` mixed histograms rests solely on the exact 0‑1 model / solver statuses in §6.

Here `|B|=4`, `Σ m_s=5`; one class has `m_{s*}=2` (`|A_{s*}|=14`), the other three have size 7.

**Step 1 (conditional, only if `B={1,2,3,4}`).** For `c` in direction I, `|Z_c|=5` and `M(c,B)` is `8×5` of rank 5, so `α_c^{(s)}=0` for all `s∈B` and `τ_c=0`. Now assume `B={1,2,3,4}`. For `c` in direction D, `|Z_c|=4`, `M(c,B)` is `8×5` of rank 4 with columns `1,(X^s)_{s∈B}` evaluated at `K`. Since `P(X)=τ_c−Σ_{s∈B}α_c^{(s)}X^s` has degree ≤4 and vanishes at the four points of `K`, it is a multiple `P=λ G_Z`; this is where the support restriction `B={1,2,3,4}` is essential (otherwise `P` may be `G_Z` times a quotient of degree ≥1, as in the `B={1,2,3,5}` counterexample above). Since `g_0..g_4` are all nonzero, `(τ_c,(−α_c^{(s)})_{s∈B})=λ_c(g_0,(g_s)_{s∈B})`, i.e. `τ_c=λ_c g_0=λ_c` and `α_c^{(s)}=−λ_c g_s` for `s=1,2,3,4`.

**Step 2 (conditional): Parseval then forces the double class to be `s=4`.** For `c∈D`, `G_Z(0)=g_0=1` and leading coefficient `g_4=1`, so under the assumption `B={1,2,3,4}`:
```
τ_c = λ_c,    α_c^{(4)} = −λ_c g_4 = −λ_c,   hence τ_c = −α_c^{(4)} for c∈D,
and both α^{(4)}, τ are 0 for c∈I.
```
For `s∈{1,2,3,4}`, `A_s` is a set of `N_s=7m_s` distinct points, so Parseval gives `Σ_{c∈F49}|α_c^{(s)}|²=49N_s` and `Σ_{c∈F49}|τ_c|²=49|T|=49·35`. Separating `c=0`:
```
Σ_{c∈D}|λ_c|² = Σ_{c∈D}|α_c^{(4)}|² = 49 N_4 − N_4²,
Σ_{c∈D}|λ_c|² = Σ_{c∈D}|τ_c|² = 49·35 − 35² = 490.
```
Thus `N_4(49−N_4)=490`, i.e. `N_4∈{14,35}`. Since `N_4∈{7,14}`, `N_4=14`, i.e. **`m_4=2`** and `m_1=m_2=m_3=1`. The same Parseval argument immediately excludes `m_1=2` or `m_3=2` if tried alone; combined with `α^{(1)}=α^{(3)}` below it is consistent only with the double class at `s=4` (certificate/exploration; the linear system for `s=1,2,3` with `m=(1,1,1,2)` has positive weights `W_Z=(152.39,318.20,19.41)`, whereas `m_1=2` gives a negative weight).

**Step 3 (conditional consequences).** Assuming `B={1,2,3,4}`, we have `g_3=g_1`, so `α_c^{(1)}=−λ_c g_1=α_c^{(3)}` for all `c∈D`, and both vanish on I and equal 7 at `c=0`; hence `A_1=A_3` as sets. Also `τ_c=−α_c^{(4)}` for every `c≠0`, while `τ_0=35`, `α_0^{(4)}=|A_4|=14`. Inverse Fourier inversion gives
```
1_{A_4}(x) = 1_{F49}(x) − 1_T(x),
```
i.e. **`A_4=F49\T`** (which contains 0; `a=0,b=4` is allowed and nonsingular). Equivalently the complement `C=F49\T` has size 14, contains 0, and satisfies `C−4u⊂T` for all `u∈μ8`.

Even conditional on `B={1,2,3,4}`, this is not by itself a contradiction. The assumption `B={1,2,3,4}` is not proved analytically, and the 4 histograms with `B={1,2,3,4}` are eliminated only by the solver together with the other 56 `k=4` mixed histograms. Under the conditional assumption, `A_4=F49\T` is a necessary consequence; it is not asserted unconditionally. For every one of the 60 `k=4` mixed histograms the LP relaxation of the exact 0‑1 model in §6 is already infeasible, so no integrality argument is needed for `k=4`.

## 5. Analytic part II — `k=5` observations

For `k=5`, all `m_s=1`, `B=F7*\{r}`. The polynomial relations in §3 give, on all 24 vectors `c` in I directions, a one-dimensional coefficient space after imposing the missing coefficient. Eliminating the scalar parameter yields exact relations among Fourier transforms valid on I directions. They are (verified numerically in `explore_ns.py`; not needed for the final elimination):

| missing `r` | `α_s=τ` class | opposite pairs `α_s=−α_t` on I |
|---|---|---|
| 1 | 2 | (3,6), (4,5) |
| 2 | 4 | (1,3), (5,6) |
| 3 | 6 | (2,4), (1,5) |
| 4 | 1 | (3,5), (2,6) |
| 5 | 3 | (4,6), (1,2) |
| 6 | 5 | (1,4), (2,3) |

For example, the opposite pair relation means that for fixed `c∈I` the trace-fiber counts `N_z^{(s)}+N_z^{(t)}=2` for every `z∈F7`; `α_s=τ` means the center class counts plus 4 equal the T counts in every trace fiber. These are genuine constraints but do not contradict by themselves; the D directions have two free parameters per `c`, so Parseval alone is inconclusive (LP relaxation of the exact system is feasible). We did not find a construction/witness. The six `k=5` histograms are eliminated exactly by the same 0‑1 model below (CP-SAT presolve proves infeasibility with zero branching).

## 6. Exact 0‑1 model for all surviving `a=35` histograms

For a histogram `m=(m_s)` with support `B` and `Σ m_s=5`, introduce binary variables
```
x_{s,a} ∈ {0,1}   (s∈B, a∈F49 \ s μ8; 41 allowed cells per class),
y_t ∈ {0,1}       (t∈F49*),   y_0:=0.
```
`x_{s,a}=1` means `a∈A_s`; binary encodes distinctness inside a class. `a∉s μ8` is exactly nonsingularity. Constraints:
```
Σ_{a∈valid(s)} x_{s,a} = 7 m_s           for every s∈B,
Σ_{t∈F49*} y_t = 35,
Σ_{s∈B} x_{s, t−s u} = y_t               for every t∈F49*, every u∈μ8.    (E)
```
For `t=0`, (E) reads `Σ_s x_{s,−s u}=0`; since `−1∈μ8` and `μ8` is a subgroup, `−s u∈s μ8`, so every summand is already excluded. Thus the omitted `t=0` equations are redundant.

**Equivalence.** For fixed `u`, the LHS of (E) at `t` is the multiplicity of `t` in `{a+s u : s∈B,a∈A_s}`. Hence if a 0‑1 solution exists, setting `A_s={a:x_{s,a}=1}`, `T={t:y_t=1}` gives a multiset equality `{a_i+b_i u:i=1..35}=T` for every `u∈μ8`, i.e. (R). Conversely (R) with distinct values inside each class gives such a 0‑1 solution (`y=1_T`). Note `Σ_t LHS=Σ_s|A_s|=35=Σ y_t`, so the multiset uses all 35 values exactly. By the inherited reduction, a solution is equivalent to the restricted trade. Also `A_4=F49\T` from §4 is visible here: `y_t` is independent of `u` while `x` are fixed.

**Exhaustion.**
* `k≤3`: excluded analytically (round29 Step 1), no solver used.
* `k=5`: 6 choices of missing `r`, all `m_s=1`.
* `k=4` mixed: `C(6,4)=15` supports × 4 choices of the doubled class = 60.
Total **66** histograms (`certificate.py` asserts these counts).

**Results (recorded per histogram in `certificate.json`).**
* OR‑Tools CP‑SAT 9.15.6755, exact integer solver, `num_search_workers=1`, `random_seed=1`: `status=INFEASIBLE` for **66/66**, all at presolve/root (`branches=0`, `conflicts=0`), each ≈0.01–0.02 s. Logs for the solving path (default workers) confirm genuine finite-domain search/conflicts on the same model, not a constant-false encoding.
* SciPy 1.18.0 `milp` (HiGHS MIP, floating branch-and-bound, exact-status `model_status=Infeasible`): **66/66 infeasible**, each ≈0.01 s.
* SciPy/HiGHS `linprog` LP relaxation with `0≤x,y≤1`: **60/60 `k=4` mixed infeasible**; the six `k=5` LPs are feasible (fractional), so `k=5` needs integrality and is closed by both integer solvers.

**Soundness checks.** The model is a direct literal transcription of (R); domain cells exclude exactly `s μ8`; `y` is binary and independent of `u`; row sums equal the prescribed class sizes. The LP relaxation was checked feasible for `k=5` (so the encoding is not trivially contradictory over reals), while it becomes infeasible only for `k=4`, matching the independent Parseval/rank analysis that singles out `k=4` as highly overdetermined. Earlier exploratory mislabeled runs (`ilp_k4_results.json`, 30 entries with five-element supports and sum `m=6`, i.e. `a=42`) were discarded; the corrected `k=4` enumeration uses 4-element supports and sum `m=5`, 60 entries. The certificate and final counts use only the corrected code.

**Certificate limitation.** CP‑SAT/HiGHS `INFEASIBLE` are exact finite-domain/MIP solver answers, reproduced by two independent engines (the independent auditor also reproduced all 66 and reports all 252 histograms with `k=1..5`, `Σm=5`, infeasible in both engines), but no externally checkable DRAT/LRAT proof was emitted (`LRAT_status: NA` in CP‑SAT logs). For `k=4` the LP infeasibility could in principle be certified by a rational Farkas vector; we did not extract one, relying on the solver statuses. No witness or construction at `a=35` was found; both solvers exclude one.

## 7. Reproduction / artifacts

```
python scratch/a35-moments-round30/certificate.py
```
Writes `certificate.json`; `certificate.out` is the captured stdout (~7 s total).

* `REPORT.md` — this file.
* `README.md` — task, status, scope, warnings.
* `certificate.py`, `certificate.json`, `certificate.out` — field/μ8, Z sets, exact modular ranks (1440 k4 +576 k5 matrix-prime checks), exact cyclotomic `G_Z` coefficients and nonvanishing, all 66 histogram solver results, verdict. `analytic_k4_reduction` in the JSON is explicitly marked `CONDITIONAL / exploratory only; NOT used`, with the `B={1,2,3,5}` counterexample to the earlier unconditional claim recorded.
* `results_summary.json` — compact machine-readable summary.
* `a35_ilp.py` — corrected direct CP-SAT script (`k5`, `k4` modes).
* `explore_ns.py`, `rank_scan.py` — early exploratory nullspace/rank scripts (not final evidence).
* `ilp_k4_results.json` — **current file is the corrected 60-entry k=4 mixed run** (4-element supports, `Σm=5`, `a=35`) produced by the corrected `a35_ilp.py`; it is exploratory CP-SAT output and the authoritative record is `certificate.json`. An earlier intermediate 30-entry run had a five-element-support/`Σm=6` bug (actually `a=42`); that bug was caught and fixed before finalization, and the stale 30-entry file is no longer present.
* `ilp_k5_results.json` — exploratory six-entry `k=5` CP-SAT run; authoritative record is `certificate.json`.

No commits, no tracked edits; pre-existing tracked modifications in `git status` were not touched.
