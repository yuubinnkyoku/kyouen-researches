# Round30 restricted S0-contained a=35 impossibility — corrected final evidence (root-curated)

**Result (computational, corrected final run):** no restricted standard-Desarguesian S0-contained equal-incidence partial-spread trade of volume a=35 exists. All **66** surviving a35 b-histograms (k=4 mixed profile (2,1,1,1):60; k=5 all-one:6) were solved **INFEASIBLE 66/66 by OR-Tools CP-SAT 9.15 and independently by HiGHS MILP via SciPy**, on the corrected direct 0–1 multiset model. Together with K3527 (7|a) and K3530 (a=7,14,21,28 impossible), this gives **a≥42 conditional computational** for nonempty restricted S0-contained trades. Existence at a=42 is not asserted.

## Critical correction history

An intermediate draft of `a35_ilp.py` and `certificate.py` imposed class sums `Σ_a x[s,a] = m_s` instead of `7 m_s`, giving total x=5 rather than 35 while y summed to35; its INFEASIBLE statuses were vacuous. Root's independent auditor caught the same factor-7 bug in its first own run. All such statuses were voided. The final tracked scripts/JSON/output use **`Σ_a x[s,a]=7m_s` (7 or14), `Σy=35`**. Corrected final rerun:
- worker CP-SAT: **66/66 INFEASIBLE** with genuine nontrivial integer search on both profiles (k4 branches3264..3330/conflicts3..12; k5 branches4116..4151/conflicts6..23), HiGHS MILP **66/66 infeasible**.
- independent auditor, own different F49 representation θ=5 and own enumeration: **all252 histograms k=1..5 (6+60+120+60+6) INFEASIBLE/status2 in both own CP-SAT and own HiGHS MILP** on corrected class sums7m_s, total35. This includes all66 a35 cases. Positive controls dropping full 8-u constraints to {1} or {1,−1} were FEASIBLE with35 selected x validated on retained directions, so model is not trivially contradictory.
- `certificate.out` final reports integer statuses above. LP-relaxation side observations were affected by revisions and are **not used as evidence** here; the theorem rests only on integer CP-SAT and HiGHS MILP statuses.

## Analytic material — exploratory only

The Fourier/rank algebra is valid as far as trace-image ranks and conditional statements, but an earlier claim that direction-D null relations force `B={1,2,3,4}` was **wrong**: for B={1,2,3,5}, the polynomial relation is `P=a G_Z(X)(X−g1)` with nonzero X^5 coefficient, so no class is forced to vanish. That claim is withdrawn in corrected REPORT §4 and marked conditional/exploratory in certificate.json. The analytic reduction is **not** used to eliminate any histogram. Only K3530's k≤3 uniform-multiplicity argument (valid analytic) and the corrected integer solver statuses on k4/k5 are used.

## Model

`x[s,a]∈{0,1}` for s in support B, `a∈F49\sμ8` (nonsingular graphs), `Σ_a x[s,a]=7m_s`; `y[t]∈{0,1}` t∈F49*, Σy=35; for every t∈F49*, u∈μ8, `Σ_{s∈B} x[s,t−su]=y[t]`. This is exactly multiset `{a_i+b_i u}=T` independent of u. Fixed k≤3 analytic; k4/k5 all66 enumerated. Source of truth for corrected integer solver outputs: `certificate.json`, `certificate.out`; independent reproduction in audit directory.

## Limits

Exact finite-domain/MIP solver statuses from two engines + independent own-model rerun, **not** DRAT/LRAT certificates, rational Farkas vectors or Lean formalization. Restricted S0/partial-spread hypotheses only; no claim for other spread orbits, nonpartial/general trades, a24–a28 known examples, a42 existence, new2cover or fixed-Y0.
