# scratch/audit-a35-round30 — independent adversarial audit of restricted `a=35` S0-contained trade nonexistence

Auditor `audit-a35-30`, task-145, round30. Only new scratch files here; no tracked edits/commits; well under 100 MB.

## Final verdict (corrected)

**Restricted `a=35` nonexistence confirmed computationally, independently.** With standard Desarguesian `S0`, `R⊂S0`, `|R|=35`, `L0,L∞∉R`, no disjoint equal-incidence partial spread `A` of 35 lines exists. Own independent field `F49=F7[z]/(z^2−5)` (θ=5), own histogram enumeration and model:

* **OR-Tools CP-SAT** exact integer: `INFEASIBLE` **252/252** histograms `Σm_s=5` (k=1..5), i.e. **66/66** surviving k4+k5; max instances genuine search (k4 max22 conflicts/3354 branches; k5 max18/4192), all ≤0.13 s.
* **SciPy/HiGHS MILP**: status2 infeasible **252/252**; times k1–k3 ≤0.05 s, k4 max0.047 s, k5 max2.70 s.
* Corrected LP relaxation: k1–k3 all infeasible, **k4 all60 infeasible**, **k5 all6 feasible fractional** (integrality needed for k5).
* k≤3 also excluded analytically by round29 R1; theorem does not need computation there.
* With K3527 `7|a` and K3530 `a=7,14,21,28` impossible: every nonempty restricted S0-contained trade has **a≥42** (a=42 existence not asserted/decided).

Proof status: computational solver statuses from two independent engines/implementations + inherited analytic k≤3. No DRAT/LRAT exported; not a paper proof. Contested worker analytic k4 reduction is conditional/exploratory only and **not used**. LP infeasibility supporting only (no Farkas vector extracted).

## Critical corrections documented here

1. **Worker factor‑7 bug:** `a35_ilp.py`/`certificate.py` initially had class rows `Σx==m_s` (1/2), not `|A_s|=7m_s` (7/14); after `Σy==35` edit the ILP was trivially infeasible. Reported by audit 19:39; worker fixed to `==7*m[s]` at19:29–19:30 and reran clean (certificate.out 66/66 CP‑SAT INF, 66/66 HiGHS inf, k4 LP inf60, k5 LP feasible6), matching this audit.
2. **My own first run had same bug:** hardcoded `Σy=35` with class rows `m_s`, giving total x=5 vs y=35; initial all252 INFEASIBLE/LP messages were vacuous and are **retracted**. `audit_a35.py` patched to `7*m[s]` in MILP/CP-SAT/validation; every number in this scratch is from corrected rerun. My interim claim “k5 LP infeasible” was likewise wrong; corrected LP matches worker (k5 feasible fractional).
3. **Worker analytic overclaim:** old §4 Step1 claimed `B={1,2,3,4}` forced via null relation of `G_Z`; invalid. Explicit counterexample `B={1,2,3,5}`, c=(1,1) direction D: unique null relation is `G_Z(X)(X−g_1)`, support `{0,1,2,3,5}`, X⁵ coefficient 1≠0, so `α_c^(5)` not forced 0. Worker downgraded §4 to conditional-only and removed `B_forced/m_forced` from certificate. Conditional Parseval consequences under assumed B={1..4} (N4=14, A1=A3, A4=F49\T) are not used; k5 Fourier table exploratory only.

## Positive controls

Corrected own MILP with directions relaxed to `us={1}` or `{1,−1}` (class sums 7m_s, total35): k4 `m=(1,1,1,2)`, k5 `{2..6}`, and `m=(1,4)` are feasible status0 with 35 selected x, validated as multiset equality on retained directions; `m=(5)` feasible at `{1}`, infeasible at `{1,−1}`. Full 8-direction coupling is source of contradiction; solver path not trivially contradictory.

## Files

* `REPORT.md` — full audit proof/equivalence, bug history, results, analytic counterexample, limits.
* `README.md` — this summary.
* `results_summary.json` — aggregate corrected statuses/times/controls/counterexample/sha256.
* `audit_a35.py` — independent θ=5 model/enumeration/MILP/CP‑SAT/LP.
* `counterexample_and_controls.py`, `counterexample_controls_results.json` — controls + analytic counterexample exact.
* `own_highs_results.json`, `own_cpsat_results.json`, `own_lp_results.json` — corrected raw per-histogram results.
* `make_summary.py`, `find_tasks.py` — summary generation/helper.

Reproduce: `python audit_a35.py {quick,highs,cpsat,lp}`; `python counterexample_and_controls.py`; `python make_summary.py`.
