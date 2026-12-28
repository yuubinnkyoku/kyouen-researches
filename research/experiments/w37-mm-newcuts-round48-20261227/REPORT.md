# Round48 fixed-MM long CP-SAT with integrated enh2+r47new cuts (task-232)

Status: **INCOMPLETE / honest partial: 0 of 9 previously UNKNOWN fixed-MM subcases newly CP-SAT-INFEASIBLE; 9 remain UNKNOWN; 0 FEASIBLE models**

All files are NEW scratch only under `scratch/mm-newcuts-round48/` (well under 600 MB); no commits and no tracked edits.

## 1. Integrated model, cuts and soundness validation

- `base_model.py` is a verbatim copy of tracked `w37-mm-cases-round47-20261227/model.py` (sha256 `e65c09af...3344`): enh2 only.
- `newcuts_model.py` adds **r47new** to enh2:
  - `E0A,E0B` even via `E0A=2a`, `E0B=2b`, `a+b=6` (`E0A=ΣE` over O6A, `E0B` over O6B).
  - `EoA,EoB` = sums of `E_pr` over the six `E\O6` cross-colour pairs in block A/B, with explicit even lifts.
  - `zA = Σ_{j∈Z_SA} x_j`, `zB = Σ_{j∈Z_SB} x_j`, 36 zero-meet neutrals each.
  - degree-8 identities: `2E0A + EoB + 2zA = 48 + 2k` and `2E0B + EoA + 2zB = 48 + 2k`.
- Geometry (`O6A/B`, `EoA/EoB` pairs, `SA8/SB8` degree-8 sets, `Z_SA/Z_SB`, and all incidence weights underlying N1/N2) is recomputed from the tracked round42 structure / round40 metadata and asserted equal to tracked theory `newcuts_validation.json`. **All geometry assertions PASS.**
- Domain safety: `EoA,EoB` are each six `E` vars with domain 0..6, so the exact natural domain is 0..36; this model uses 0..36 (the theory-lane own test used 0..24, only a census maximum). `zA,zB` 0..36; halves 0..6. The integration therefore cannot exclude a feasible non-census load through too-tight auxiliary bounds.
- Note: the theory-lane `REPORT.md` prose lists EoB pair `(6,8)`, but the tracked geometry artifact `newcuts_validation.json`, the correct `E\O6` derivation and our recomputation all use `(8,10)`; the integration uses the geometry-recomputed/JSON-confirmed set.

### Validation evidence (`verify_fast_new.py` / `verify_fast_new.out`, OVERALL PASS, 96.6 s)

- **All 37,296 tracked known census masks** (vectorized numpy): every mask selects 96 residual candidates, full 400-point loads including anchor lines `[0,7,329,16]` are 2, all exact point equations hold, every enh2 cut holds, and every r47new cut holds (E0A/E0B/EoA/EoB even, N1, N2, e0A+e0B=12, EoA+E0A=EA, EoB+E0B=EB, EoA+EoB=Eo, zA+zB=Z, domains). **`identity_failures_total=0`, failures `{}`.**
- Distributions of new quantities exactly match theory round47: `E0A,E0B∈{2,4,6,8,10}`, `EoA,EoB∈{4,6,...,20}`, zA/zB in 6..20.
- fixed known P=(0, 1) cuts=enh2+r47new status=OPTIMAL 0.03s branches=0 conflicts=0
- fixed known P=(1, 2) cuts=enh2+r47new status=OPTIMAL 0.01s branches=0 conflicts=0
- fixed known P=(0, 6) cuts=enh2+r47new status=OPTIMAL 0.02s branches=0 conflicts=0
- fixed known P=(1, 2, 6) cuts=enh2+r47new status=OPTIMAL 0.01s branches=0 conflicts=0
- fixed known P=(0, 1, 7, 8) cuts=enh2+r47new status=OPTIMAL 0.01s branches=0 conflicts=0
- fixed known P=(0, 1) cuts=enh2 status=OPTIMAL 0.01s
- fixed known P=(1, 2) cuts=enh2 status=OPTIMAL 0.01s
- fixed known P=(0, 6) cuts=enh2 status=OPTIMAL 0.03s
- fixed known P=(1, 2, 6) cuts=enh2 status=OPTIMAL 0.01s
- fixed known P=(0, 1, 7, 8) cuts=enh2 status=OPTIMAL 0.01s
- **5 known fixed full models** (all 372 booleans fixed): P=(0,1),(1,2),(0,6),(1,2,6),(0,1,7,8) -> **OPTIMAL** under enh2+r47new (0.01–0.03 s); also OPTIMAL under enh2.
- **Known-infeasible control**: control P=[0, 1, 2, 3, 4] cuts=enh2 workers=2 seed=1 status=INFEASIBLE time=0.256s branches=588 conflicts=0
- **Known-infeasible control**: control P=[0, 1, 2, 3, 4] cuts=enh2+r47new workers=2 seed=1 status=INFEASIBLE time=0.301s branches=588 conflicts=0
- Base-copy enh2 search-tree fingerprints reproduce round47 exactly: idx3 MM0 5419/131, idx15 MM1 7525/182, idx3 MM18 13342/709 (branches/conflicts, seed1, single worker).
- r47new fingerprints on those already-closed cases: idx3 MM0 6586/135, idx15 MM1 10535/241, idx3 MM18 16510/629; statuses still INFEASIBLE. An auxiliary-free linear-expression encoding of the same r47new cuts gave identical counts/times (6586/135, 10535/241, 16510/629), so representation is not the cause; the new cuts did **not** show a tree-size speed-up on these controls.

Soundness caveat: parity of E0A/E0B is inherited from the tracked theory F2 rowspace audit; N1/N2 are exact sums of the degree-8 point equations using total selected singletons=24−2k. They are redundant consequences of the exact linear model and were checked on all 37,296 known masks. CP-SAT-reported INFEASIBLE means exact infeasibility of the reconstructed fixed-P/fixed-MM model (conditional on soundness), not a DRAT certificate and not a global UNSAT proof.

## 2. Long-run portfolio

**Operational incident (must read; see `INCIDENT.md`):** the first portfolio (8 seed1 baselines tlim1500 launched 14:06:09, queued idx15 MM13 baseline, 7 seed2 retries tlim1000, 7 short seed3 retries) **all crashed after CP-SAT returned**, at output serialization, because `run_case.py` called non-existent `solver.DeterministicTime()`. All 23 old logs `logs/r48_*.log` contain that traceback; no status/branches/conflicts were written. **Those runs are not reported as evidence of anything** (not even as UNKNOWN) and are excluded from all tables below. `manager.log` is kept only as incident evidence.

**Reported data = recovery portfolio only.** `manager2.py` (patched `run_case.py`, smoke-tested on closed idx3 MM0 -> INFEASIBLE 4.148 s, 6431 br/132 cf) launched at **14:56:32 JST** all **9** remaining subcases as concurrent single-worker seed1 baselines, enh2+r47new, lin=1 presolve on, default symmetry, tlim **900 s** each (lead-approved recovery budget after the incident; the originally planned 1500 s/1000 s portfolio was lost). Concurrency was 9 in this recovery because the deadline left no time for a queued 9th baseline. Every UNKNOWN completion enqueues an alternate-seed retry (seeds 2,3,4,...) if remaining time before the 15:12:05 JST deadline allows. Total reported runs **9** (9 baselines + 0 retries). Raw JSON in `results/r48b_*.json`, stdout `logs/r48b_*.log`, events `manager2.log`.

### 2a. Newly CP-SAT-INFEASIBLE with r47new

**None.** No run returned INFEASIBLE under enh2+r47new within this portfolio.

### 2b. Remaining UNKNOWN / all attempts

**idx3 MM=4** — final UNKNOWN

| seed | kind | tlim s | status | time s | branches | conflicts |
|---:|---|---:|---|---:|---:|---:|
| 1 | base | 900 | UNKNOWN | 900.17 | 661,585 | 35,824 |

**idx3 MM=6** — final UNKNOWN

| seed | kind | tlim s | status | time s | branches | conflicts |
|---:|---|---:|---|---:|---:|---:|
| 1 | base | 900 | UNKNOWN | 900.18 | 450,752 | 36,755 |

**idx3 MM=8** — final UNKNOWN

| seed | kind | tlim s | status | time s | branches | conflicts |
|---:|---|---:|---|---:|---:|---:|
| 1 | base | 900 | UNKNOWN | 900.31 | 443,958 | 37,144 |

**idx3 MM=10** — final UNKNOWN

| seed | kind | tlim s | status | time s | branches | conflicts |
|---:|---|---:|---|---:|---:|---:|
| 1 | base | 900 | UNKNOWN | 900.18 | 456,184 | 38,757 |

**idx3 MM=12** — final UNKNOWN

| seed | kind | tlim s | status | time s | branches | conflicts |
|---:|---|---:|---|---:|---:|---:|
| 1 | base | 900 | UNKNOWN | 900.22 | 483,327 | 38,188 |

**idx3 MM=14** — final UNKNOWN

| seed | kind | tlim s | status | time s | branches | conflicts |
|---:|---|---:|---|---:|---:|---:|
| 1 | base | 900 | UNKNOWN | 900.14 | 595,650 | 38,670 |

**idx15 MM=7** — final UNKNOWN

| seed | kind | tlim s | status | time s | branches | conflicts |
|---:|---|---:|---|---:|---:|---:|
| 1 | base | 900 | UNKNOWN | 900.37 | 532,170 | 38,915 |

**idx15 MM=9** — final UNKNOWN

| seed | kind | tlim s | status | time s | branches | conflicts |
|---:|---|---:|---|---:|---:|---:|
| 1 | base | 900 | UNKNOWN | 900.14 | 504,063 | 40,086 |

**idx15 MM=13** — final UNKNOWN

| seed | kind | tlim s | status | time s | branches | conflicts |
|---:|---|---:|---|---:|---:|---:|
| 1 | base | 900 | UNKNOWN | 900.23 | 671,151 | 38,910 |

### 2c. Totals after round48

| target | round47 INFEASIBLE | round47 UNKNOWN → round48 |
|---|---|---|
| idx3 | 0,2,16,18,20,22 | 4,6,8,10,12,14 → MM4:UNKNOWN, MM6:UNKNOWN, MM8:UNKNOWN, MM10:UNKNOWN, MM12:UNKNOWN, MM14:UNKNOWN |
| idx15 | 1,3,5,11,15,17,19,21 | 7,9,13 → MM7:UNKNOWN, MM9:UNKNOWN, MM13:UNKNOWN |

**Round48 closes 0 of 9 previously UNKNOWN with CP-SAT-INFEASIBLE under enh2+r47new; 9 remain UNKNOWN; 0 FEASIBLE/OPTIMAL target models found.** Combined fixed-MM tally (conditional on model soundness): **14/23 CP-SAT-reported INFEASIBLE, 9/23 UNKNOWN, 0 models**.

UNKNOWN is only a bounded negative about these runs, not evidence of infeasibility or feasibility. No global UNSAT closure is claimed unless a target run returned INFEASIBLE for every MM value; check the table above.

## 3. Files

`newcuts_model.py`, `base_model.py`, `run_case.py` (patched at ~14:48), `manager.py`/`manager.log` (lost first portfolio, incident evidence only), `manager2.py`/`manager2.log`/`manager_summary.json` (reported recovery portfolio), `verify_fast_new.py`, `make_summary.py`, `test_alt.py`, `INCIDENT.md`, `summary.json`, `REPORT.md`, `verify_fast_new.out`, `results/selftest_idx3_MM0_enh2r47new.json`, `results/r48b_*.json`, `logs/r48b_*.log`; old crashed logs `logs/r48_*.log` retained as evidence. `verify_new.py` is a superseded pure-Python draft (too slow; not relied upon). `r47_newcuts_validation_ref.json`, `validate_newcuts_ref.py`, `run_newcuts_ref.py` are read-only reference copies of tracked theory artifacts.
