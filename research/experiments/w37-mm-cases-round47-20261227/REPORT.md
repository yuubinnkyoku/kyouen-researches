# Round47 fixed-MM long enhanced-cut CP-SAT (task-225, worker mm-cases47)

Status: **INCOMPLETE / honest partial. No global UNSAT closure and no model.**
Of the 15 fixed-MM subcases left UNKNOWN by round46, long runs close **6 more
CP-SAT-reported INFEASIBLE** subcases (idx3 MM=2,16; idx15 MM=3,5,11,15).
Together with round46's 8, **14 of 23 exhaustive fixed-MM subcases are
CP-SAT-INFEASIBLE; 9 remain UNKNOWN**. No target run returned FEASIBLE/OPTIMAL;
no witness or outside model was found. All files are NEW scratch only under
`scratch/mm-cases-round47/` (well under 1 MB); no commits/tracked edits.

## 1. Reconstructed model, cut set, and validation

`model.py` rebuilds the round46 model from tracked inputs only:
- `research/experiments/w37-c4-sat-enum-round40-20261227/cnf_meta.json` and
  `residual.cnf`: 372 residual candidates = 12 pair + 144 singleton + 216
  neutral; 24 D1 + 372 D2 exact point equations; pair variables fixed to P.
- `research/experiments/w37-pair-decomposition-round42-20261227/structure.json`:
  pair-line D1/D2 incidence, neutral meet sets, singleton owner/target metadata.
- Base cuts copied in structure from tracked
  `research/experiments/w37-pair-theory-round44-20261227/cuts_cpsat.py`:
  per-q pair-line equations (1), global identities (2)-(3), parity/even lifts
  (`EA,EB,Z` even, `MM≡k mod2`), colour equations (4).
- Round45 (`w37-agg-final-round45 REPORT`): `E0=12`, explicit `Z-MM=12+3k`,
  `Eo+2Z=72+4k`, block split variables `e0A,e0B` with `e0A+e0B=12`.
- Round46 `enh2` addition: owner-target singleton aggregates `s_{q,r}` (each
  sum of its two singleton booleans), summed owner D1 equations
  `2*x_q + Σ_r s_{q,r} = 2`, and target links `S_r = Σ_q s_{q,r}`.
- One additionally implied equality: total selected singletons `=24-2k`
  (sum of the 24 D1 equations). No other extra cuts were added.

**Cut set of every reported CP-SAT run is `enh2` only (with E0).** The newer
`r47new` cuts validated separately by teammate mm-theory47 were **not** added
to this model and were **not used in any run here**; their own 170 s tests were
UNKNOWN. `model.py` is the single source; `run_case.py` fixes P and MM, solves
one worker `lin=1 presolve=1` default symmetry, and validates any model.

Validation evidence (`verify.out`, script `verify_fast.py`; `verify.py` was a
superseded slow first draft, not used):
- **Exhaustive census check on all 37,296 tracked known masks** (0.57 s,
  vectorized): every mask selects 96 residual candidates, full 400-point loads
  are all 2, and **zero failures** for every identity/cut in enh2: per-q
  equations, EA/EB/Z sums, all four parity lifts, all colour equations,
  `E0=12`, `Z-MM=12+3k`, `Eo+2Z=72+4k`, `e0A+e0B=12`, owner-target equations,
  target aggregates, and total singleton count.
- Five known fixed full models with all 372 booleans fixed:
  P=(0,1),(1,2),(0,6),(1,2,6),(0,1,7,8) -> **OPTIMAL** each, 0.01–0.05 s.
- Known-infeasible control P=(0,1,2,3,4): **INFEASIBLE**, 0.20 s,
  branches **588**, conflicts **0** — exactly the round46 control branch/conflict
  counts (round46: 0.59 s, 588/0).
- **Exact search-tree fingerprint of round46**: runs with seed1 reproduced
  identical branch/conflict counts: idx3 MM0 **5419/131** (r46 8.26 s vs here
  4.35 s), idx15 MM1 **7525/182** (7.10 s vs 4.91 s), idx3 MM18 **13342/709**
  (18.45 s vs 14.82 s). Fast wall times reflect machine/load differences; branch
  counts establish equivalent model/search behavior.
- Soundness is conditional on these reconstructed formulas; parity is inherited
  from round44's F2 row space, not independently re-certified here. All cuts are
  redundant consequences of exact point equations validated above.

## 2. Long-run results

Scheduler: up to **8 concurrent single-worker** CP-SAT processes, one worker
each, seed1 baseline `tlim=1150 s` for all 15, then alternate-seed retries
(seed2–4, `tlim=900 s`) for UNKNOWN baseline cases as slots freed. Every case
was tried; 9 baselines never freed their slot early so got one run; 6 UNKNOWN
baselines received one retry. Total **21 runs** (15 baseline + 6 retries).
All times in seconds; "br" = branches, "cf" = conflicts. Raw per-run JSON is
`results/r47_*.json`, raw stdout `logs/*.log`, scheduler log `manager.log` and
`recovery.log`.

### 2a. Newly CP-SAT-INFEASIBLE (6 subcases; all seed1 baseline, tlim1150)

| target | MM | status | time s | branches | conflicts |
|---|---:|---|---:|---:|---:|
| idx3 P=[0,2] | 2 | **INFEASIBLE** | 109.47 | 70,344 | 5,266 |
| idx3 P=[0,2] | 16 | **INFEASIBLE** | 449.51 | 332,171 | 19,591 |
| idx15 P=[0,2,6] | 3 | **INFEASIBLE** | 143.77 | 79,764 | 6,924 |
| idx15 P=[0,2,6] | 5 | **INFEASIBLE** | 948.77 | 612,425 | 39,771 |
| idx15 P=[0,2,6] | 11 | **INFEASIBLE** | 223.27 | 92,802 | 10,723 |
| idx15 P=[0,2,6] | 15 | **INFEASIBLE** | 213.54 | 147,172 | 9,785 |

These are CP-SAT-reported exact proofs for the fixed-MM subproblem conditional
on model soundness (not DRAT certificates, not a global UNSAT proof).

### 2b. Remaining UNKNOWN (9 subcases; baseline seed1 tlim1150 plus retries)

| target | MM | seed1 baseline | time s | br / cf | retry |
|---|---:|---|---:|---|---|
| idx3 | 4 | UNKNOWN | 1149.90 | 880,636 / 48,005 | s3 t900 UNKNOWN 900.19 s, 625,409 / 37,803 |
| idx3 | 6 | UNKNOWN | 1150.02 | 511,001 / 47,023 | s4 t900 UNKNOWN 900.03 s, 446,151 / 39,102 |
| idx3 | 8 | UNKNOWN | 1150.02 | 643,858 / 45,422 | — |
| idx3 | 10 | UNKNOWN | 1150.20 | 429,354 / 49,017 | — |
| idx3 | 12 | UNKNOWN | 1150.02 | 459,533 / 50,116 | s3 t900 UNKNOWN 900.02 s, 488,048 / 37,579 |
| idx3 | 14 | UNKNOWN | 1150.18 | 596,210 / 47,646 | s2 t900 UNKNOWN 900.03 s, 481,125 / 38,923 |
| idx15 | 7 | UNKNOWN | 1150.02 | 665,053 / 47,927 | s2 UNKNOWN 595.98 s, 283,961 / 27,512 (tlim truncated to fit hard end) |
| idx15 | 9 | UNKNOWN | 1150.01 | 552,680 / 50,367 | — |
| idx15 | 13 | UNKNOWN | 1150.02 | 910,003 / 50,366 | s3 t900 UNKNOWN 900.02 s, 632,327 / 38,781 |

UNKNOWN is only a bounded negative about these runs, not evidence of
infeasibility or feasibility. No run found a FEASIBLE/OPTIMAL target assignment;
therefore no full-loads-2 validation or known/outside classification was
triggered.

### 2c. Totals after round47

| target | MM values INFEASIBLE | MM values UNKNOWN |
|---|---|---|
| idx3 (k2; even 0..22) | 0,2,16,18,20,22 (r46:0,18,20,22; r47 new:2,16) | 4,6,8,10,12,14 |
| idx15 (k3; odd 1..21) | 1,3,5,11,15,17,19,21 (r46:1,17,19,21; r47 new:3,5,11,15) | 7,9,13 |

**14/23 CP-SAT-reported INFEASIBLE, 9/23 UNKNOWN, 0 models.** The exhaustive
fixed-MM split (round46) still leaves idx3 and idx15 globally unresolved.

## 3. Operational incident and integrity

At 13:11:55 the original `manager.py` exited with a Windows `PermissionError`
on `os.replace(status.json.tmp, status.json)` **after** it had launched eight
`run_case.py` children. All children kept running and wrote their result JSON;
no result was lost. `recover.py` then tracked the live child PIDs and launched
the remaining queued alternate-seed retries using the same `model.py`/enh2,
hard end 13:34. The last retry finished 13:34:03. One retry (idx15 MM7 s2) was
started late with tlim truncated to 595.96 s; all other retry deliverables got
their full 900 s. `summary.json` consolidates every run and status. No
round47 process remains; no tracked file or commit was touched.

## 4. Files

`model.py`, `run_case.py`, `manager.py`, `recover.py`, `verify_fast.py`,
`make_summary.py`; `verify.out`; `summary.json`; `results/` (24 JSON: 21
reported runs + 3 fingerprint runs); `logs/` raw stdout; `manager.log`,
`recovery.log`. `verify.py` is a superseded first draft and `status.json.tmp`
the failed-replace leftover; neither is relied upon.
