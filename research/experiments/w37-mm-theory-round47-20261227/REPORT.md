# Round47 theory lane (task-228) — new sound parity and degree-8 subset identities

Status: **INCOMPLETE / honest partial.** No global UNSAT proof and no model.
New analytic output: one new parity family (`E0A,E0B` even) and two new exact
integer identities on degree-8 block subsets linking `E0A/E0B`, `EoA/EoB` and
two 36-line subsets of the zero-meet neutrals. All validated on all 37,296
tracked census masks with zero failures and derived as exact sums of point
equations / F2 rowspace consequences. Cuts sent to mm-cases47. Files here are
NEW under `scratch/mm-theory-round47/` only; no commits or tracked edits.
Inputs read-only: round40 `cnf_meta.json`, round41 `generated_raw_masks.tsv`,
round42 `structure.json`, and teammate scratch `mm-cases-round47/model.py`
(read to reuse the reconstructed enh2 model; copied as `base_model.py`).

## 1. F2 rowspace parity audit (`analyze_census.py`)

F2 rank of the 400 point equations on the 372 residual variables is 221,
reproducing round44. Membership tests of aggregate indicator vectors:
- Forced parity 0: `E0A, E0B, EA, EB, Eo, S_A, S_B, S_XA, S_XB, S_YA, S_YB,
  S_tot, Z`; 119 of 132 tested group vectors (individual `E[pr]`, `S_q`,
  owner-target pair `s_owner,target`, all MM rows/cols) are NOT in the rowspace.
- `EA, EB, Z` even are round44 cuts; `Eo` even already follows from
  `Eo+2Z=72+4k`; the `S` colour-sum parities follow from round44 colour
  equations. **Genuinely new: `E0A` and `E0B` are even** (round46 only used
  `E0A+E0B=12`, which does not force each half even).
- Census distributions (correct 400-bit mask -> actual line IDs):
  `E0A,E0B ∈ {2,4,6,8,10}` only; `EoA,EoB ∈ {4,6,...,20}` only.

## 2. New exact subset identities (`validate_newcuts.py/.out`, `newcuts_validation.json`)

Let `O6A={(0,1),(2,5),(3,4)}`, `O6B={(6,9),(7,8),(10,11)}`,
`E0A=Σ_{pr∈O6A} E_pr`, `E0B=Σ_{pr∈O6B} E_pr`.
Let the six `E\O6` cross-colour pairs in block A be
`EoA_pairs={(0,2),(0,4),(1,3),(1,5),(2,3),(4,5)}` and in block B be
`EoB_pairs={(6,7),(6,8),(6,10),(7,11),(8,9),(9,11)}`,
with `EoA/EoB` their selected-neutral sums.
Let `SA8` be the 72 off-pair degree-8 D2 points lying on the 18 O6A E-neutral
lines (equivalently the degree-8 points whose unique O6 candidate belongs to
O6A); `SB8` is the complementary 72 degree-8 points. For every candidate type
the intersection with `SA8` is constant across each group:
O6A neutral=4, O6B neutral=0, EoA neutral=0, EoB neutral=2, every singleton=2,
every MM neutral=0, and among the 72 Z neutrals exactly 36 have weight 4
(`Z_SA`) and 36 have weight 0 (`Z_SB`). Summing the 72 demand-2 point
equations on `SA8` (and symmetrically `SB8`) gives, for every completion with
`k=|P|`:

    (N1)  2*E0A + EoB + 2*zA = 48 + 2k,    zA = Σ_{j∈Z_SA} x_j
    (N2)  2*E0B + EoA + 2*zB = 48 + 2k,    zB = Σ_{j∈Z_SB} x_j = Z - zA

Equivalently `EoB/2 + E0A + zA = 24+k` and `EoA/2 + E0B + zB = 24+k`.
Consequences: `EoA, EoB` are even (new parity); `e0A,e0B` even is independent
from (N1)/(N2) and from existing cuts. `Z_SA` line indices are listed in
`newcuts_validation.json` (`Z_SA_lines`).
Validation: `validate_newcuts.py` first asserts all incidence-weight claims on
the tracked geometry, then checks (N1),(N2), parities and `E0A+E0B=12`,
`zA+zB=Z` on all 37,296 census masks: **0 failures** (15.8 s). Symbolically
all are exact sums of the exact point equations; the parity cuts are F2
rowspace consequences. They are redundant with the full exact model, hence
sound additions only.

## 3. Cuts delivered and own CP-SAT test

`send_message` to mm-cases47 at 13:29 JST gave formulas, pair lists,
`Z_SA` definition and scratch file paths. **mm-cases47 confirmed at wrap that
the r47new cuts were NOT used in any of their reported CP-SAT runs**: every
round47 run used enh2 only (exact point equations + round44 base cuts / E0 /
parity / balances + owner-target aggregates), because no time remained to
build/test a new-cut model. Therefore there is **no r47new closure or
negative from mm-cases47**, and all their reported statuses are enh2-only.

Their final enh2-only fixed-MM tally (single-worker CP-SAT 9.15, seed1,
tlim1150 unless noted): NEW INFEASIBLE 6/15 — idx3 MM2 109.47 s (70344 br,
5266 cf), idx3 MM16 449.51 s (332171/19591), idx15 MM3 143.77 s
(79764/6924), idx15 MM5 948.77 s (612425/39771), idx15 MM11 223.27 s
(92802/10723), idx15 MM15 213.54 s (147172/9785). REMAINING UNKNOWN 9/15 —
idx3 MM4 (s1 1150 s 880636/48005; s3 retry 900 s 625409/37803), idx3 MM6
(s1 511001/47023; s4 retry 900 s 446151/39102), idx3 MM8 (s1 643858/45422),
idx3 MM10 (s1 429354/49017), idx3 MM12 (s1 459533/50116; s3 retry 900 s
488048/37579), idx3 MM14 (s1 596210/47646; s2 retry 900 s 481125/38923),
idx15 MM7 (s1 665053/47927; s2 retry 595.98 s 283961/27512), idx15 MM9
(s1 552680/50367), idx15 MM13 (s1 910003/50366; s3 retry 900 s 632327/38781).
Totals with round46: 14/23 fixed-MM CP-SAT-INFEASIBLE, 9 UNKNOWN, 0
FEASIBLE/OPTIMAL target models (mm-cases47 `REPORT.md`/`summary.json`,
soundness verify_fast PASS all 37296 masks, known fixed models OPTIMAL,
control k5 P01234 INFEASIBLE 588 br/0 cf).

Our own test script `run_newcuts.py` builds enh2 + new cuts (`E0A=2a`,
`E0B=2b`, explicit EoA/EoB/zA/zB, (N1),(N2)) and runs single fixed-MM cases.
Both test runs finished as **UNKNOWN** (bounded negatives only, no proof):

| case | cuts | limit | workers | seed | status | time | branches | conflicts |
|---|---|---:|---:|---:|---|---:|---:|---:|
| idx3 MM4 | enh2+r47new | 170 s | 2 | 7 | UNKNOWN | 170.13 s | 91,722 | 7,247 |
| idx15 MM7 | enh2+r47new | 170 s | 2 | 8 | UNKNOWN | 170.14 s | 64,924 | 7,470 |

Logs `run_newcuts_idx3_MM4.log`, `run_newcuts_idx15_MM7.log` and
`result_r47new_idx3_MM4_s7.json`, `result_r47new_idx15_MM7_s8.json`. These
short runs of r47new are the only runs that used the new cuts; they do not
show closure or a speed-up and no model/INFEAS was found.
They ran alongside the mm-cases47 portfolio (CPU load high), so no timing
comparison against round46 is claimed.

## 4. Established / not established

Established: parity audit; `E0A,E0B,EoA,EoB` even; exact identities (N1),(N2)
and their census validation. Not established: any new closed fixed-MM case
from this lane (unless log says INFEASIBLE), any global UNSAT or witness.
No unverified closure is claimed.
