# Near-repair of symplectic images of Y0 in W(3,7): no disjoint 2-cover within edit distance 40

**Status: NO CANDIDATE FOUND.** No valid 100-line 2-cover `Z'` disjoint from `Y0` was found, and no `CANDIDATE.json` exists in this directory. Work was confined to ``; no tracked files were edited, and nothing was committed or pushed.

## 1. Executive summary

* **Verified primary seed (overlap 2, GSp image).** `M2 = [[6,1,6,1],[1,1,0,0],[0,4,4,3],[0,4,6,3]]` mod 7 satisfies `M2^T J M2 = 2 J` (similitude factor 2; matrix order 48, projective order 8, `M2^8 = 5 I`). It maps the 100-line 2-cover `Y0 = dual_q7_m2.json` to a 100-line 2-cover `Z = M2(Y0)` with `|Z ∩ Y0| = 2`, the pairwise skew lines `{103, 117}`. The remaining `Zfree = Z \ Y0` has 98 free lines; each of the 16 points `D = L103 ∪ L117` has load 1 and every other point has load 2 (`L1 = L2^2 = 16`). This was independently recomputed from `frame_data.txt` coordinates and matches `scratch/lead_m4_portfolio/Zfree_overlap2.txt`.
* **Structural lower bound.** With `r = |R|` lines removed from `Zfree` and `a = |A|` added from the 202 unselected free lines `U`, cardinality gives `a - r = 2` and total edits `r + a = 2r + 2`. Any added line meets the union `D` of the two skew overlap lines in at most 2 points, and only 8 lines of `U` meet `D` twice (these 8 lines partition `D`). Hence `a >= 8`, i.e. `r >= 6`. The boundary case `r = 6` is impossible by exhaustive check: it forces `A` to be exactly those 8 lines, whose off-`D` support (48 points, load 1) contains no `Zfree` line disjoint from `D`. Thus every repair has **at least 16 edits**.
* **Certified bounded no-repair result.** For the overlap-2 seed, an exact CNF encoding (6 free lines through every point, exactly 2 selected; totalizer on the 300 edit literals) was solved with CaDiCaL195 for every even `K = 14,16,...,40`. All 14 instances are **UNSAT and have DRAT proofs verified by `drat-trim` (`s VERIFIED`, exit 0)**. Since edits are always even (`2r+2`), UNSAT at `K=40` proves: **every valid 100-line 2-cover `Z'` disjoint from `Y0` has `|Z' Δ Zfree| >= 42`** (equivalently `r >= 20` removals and `a >= 22` additions relative to this seed). This is a computation-assisted proof for the neighborhood of this seed, not a proof of global nonexistence.
* **Uncertified longer runs.** Without proof logging, CaDiCaL195 also returned UNSAT for `K=42` (442.1 s, 1,439,532 conflicts) and `K=44` (733.4 s, 2,055,210 conflicts). These are solver-only computations, not certified; if trusted they would raise the exclusion to `< 46` edits.
* **Best residual achieved.** The 98-line `Zfree` itself has `L1 = 16`, `L2^2 = 16` (16 points at load 1); it is the strongest near-solution structure. Any 100-line strict superset `Zfree + 2` lines from `U` has `L1 >= 24` (minimum 24, 28 argmin pairs, e.g. adding lines 5 and 19); no 100-line subset at edit radius `<= 40` has L1 0 (indeed none is valid). The lead's independent updated tabu search on this seed also reported best cost 16 in its 240 s runs; that local-search observation is not needed for the bounds above.

## 2. Geometry and seed verification (computation from coordinates)

All facts below are recomputed from the tracked curator copy `research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt` (400 points × 4 homogeneous coordinates, 400 lines × 8 point indices, 100 `Y0` line indices; byte-identical to the original export) and `research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json`; no frame-search or lead code is reused.

* Symplectic form: `<x,y> = x0*y2 - x2*y0 + x1*y3 - x3*y1 mod 7`.
* All 400 listed lines are closed under projective linear combinations (2D subspaces), are totally isotropic for this form, and cover all `400*56/2 = 11200` orthogonal pairs of distinct points (each line has `C(8,2)=28` pairs); hence they are exactly the 400 isotropic lines of `W(3,7)`.
* `Y0` in `frame_data.txt` equals the solution list of `dual_q7_m2.json`: 100 distinct lines, every one of the 400 points on exactly 2 of them.
* Old overlap-3 seed `M = [[3,4,0,1],[3,4,6,0],[3,3,0,1],[4,4,6,0]]`: `M^T J M = J`, matrix order 8, projective order 4 (`M^4 = 6 I`). `Z = M(Y0)` is a 2-cover and `Z ∩ Y0 = {117,137,302}`, three pairwise skew lines. `Zfree = Z \ Y0` has 97 lines; the 24 points on those 3 omitted lines have load 1 and the other 376 have load 2 (`L1 = L2^2 = 24`). (Old-seed exploratory checks are summarized in §6 and their probe scripts were not retained in this curated directory; they are not needed for the primary bound.)
* Primary overlap-2 seed as in §1: `Zfree` 98 lines, `U` 202 lines, `D` 16 points:
  `D = [14,16,85,86,140,143,188,200,208,236,265,284,322,332,372,380]`.
  The 8 lines of `U` meeting `D` twice:
  `[5,19,99,114,185,235,328,378]`, covering pairs
  `[85,86],[372,380],[14,208],[16,236],[140,200],[265,332],[284,322],[143,188]` — a partition of `D`.
  The other 202-line split: `Zfree` has 82 lines disjoint from `D` and 16 lines meeting `D` once; `U` has 130 disjoint, 64 meeting once, 8 meeting twice.

## 3. Exact residual lower bound for the overlap-2 seed

Let `R ⊂ Zfree`, `r=|R|`, and `A ⊂ U`, `a=|A|`; final `Z' = (Zfree \ R) ∪ A`. Since `|Zfree|=98` and `|Z'|=100`, `a-r=2`, so `a=r+2` and edits `r+a=2r+2` (even). Point loads: `Zfree` has deficit vector `d(p)=1` on `D`, 0 otherwise. Removing `R` adds `r_p` to the required added load at `p`; adding `A` must satisfy
`sum_{l in A, p in l} 1 = d(p) + |{l in R : p in l}|` for all 400 points.
Summing over `p`, `8a = 16 + 8r` (consistent with `a=r+2`).

Because any line other than `L103,L117` meets each of the two skew lines in at most one point, every added line hits `D` in at most 2 points. Let `s = sum_{l in R} |l ∩ D| >= 0`. Total `D`-incidence needed from `A` is `16+s`, so `2a >= 16+s >= 16`, giving `a>=8`, `r=a-2>=6`. For `r=6`, `a=8` and equality holds throughout: `s=0` and all 8 added lines must hit `D` twice, forcing `A` to be the full set `[5,19,99,114,185,235,328,378]` (the only 8 double-hit lines). These 8 lines are pairwise disjoint and cover 64 points once: 16 in `D` plus 48 off `D`. For `s=0`, every `R` line lies in `Zfree` disjoint from `D`, and every one of its 8 points must be among those 48 off-`D` points (since `A` adds load only there). Exhaustive scan of the 82 `Zfree` lines disjoint from `D` finds **zero** whose 8 points all lie in that 64-point support. Hence `r=6` is impossible; every repair needs `r>=7`, `edits>=16`. (The SAT UNSAT at `K=14` certifies the boundary directly; the certified range goes much further.)

Best 100-line superset benchmark (not a valid cover): adding any two lines from `U` to `Zfree` gives a 100-line set outside `Y0` with minimum `L1=24`, attained by 28 pairs (e.g. 5,19); histogram over all `C(202,2)` pairs: L1 24:28, 26:448, 28:3024, 30:8416, 32:8385.

## 4. Bounded-edit SAT encoding (exact)

For the 300 lines free (`not in Y0`), variable `x_l` means `l ∈ Z'`.

* **Point rows (400):** each point lies on 2 `Y0` lines and 6 free lines. Since `Z'` must be disjoint from `Y0`, `Z'` is a 2-cover iff exactly 2 of those 6 free lines are selected. CNF per point: 20 negative triple clauses (at most 2) + 6 positive 5-literal clauses (at least 2) = 26 clauses; 10,400 clauses total. Every assignment satisfying these rows yields 100 selected lines: summing the 400 equations gives `8|Z'| = 800`.
* **Edit budget:** edit literals are `¬x_l` for the `98` lines of `Zfree` (true iff removed) and `x_l` for the `202` lines of `U` (true iff added). A pysat `CardEnc.atmost(..., bound=K, encoding=totalizer)` constrains their sum to `<= K`; the sum is exactly `|Z' Δ Zfree|`.
* **Equivalence:** every valid disjoint 2-cover `Z'` with `|Z' Δ Zfree| <= K` gives a model; every model gives a valid `Z'` (verified from coordinates by `verify_lines`, including 100 distinct lines, disjoint from `Y0`, loads 2, and `Y0 ∪ Z'` a 200-line 4-cover with every load 4). Monotonicity in `K` means UNSAT at `K=40` excludes all `K<=40`.

Formula: 57,739 clauses, 2,788 variables (300 line variables + 2,488 totalizer auxiliaries); build ~0.7–3 s. Solver: `pysat` CaDiCaL195, `with_proof=True`; proof lines saved in DRUP/DRAT text format, checked by `drat-trim` (Temp build at `C:\Users\yuubi\AppData\Local\Temp\drat\drat-trim.exe`; lead also compiled `scratch/drat-trim/drat-trim.exe`; both accept the proofs). For `K=14` the canonical script reproduces the exact CNF SHA256 below.

## 5. Certified UNSAT results (overlap-2 seed)

All rows: status UNSAT, CaDiCaL195, DRAT **verified** by `drat-trim` (exit 0, `s VERIFIED`). `solve_s` is pure SAT solve time from the proof run; `wall` is build+proof+drat verification as recorded by the runner. Full CNF/proof SHA256 and byte sizes are in `proof_summary.jsonl`; per-K `drat-trim` logs are `drat_o2_K*.log`.

| K | status | solve_s | conflicts | proof lines | proof bytes | core lemmas | drat verify s | wall s | proof SHA256 (first 16 hex) |
|---:|:---:|---:|---:|---:|---:|---:|---:|---:|:---|
| 14 | UNSAT | 0.923 | 3,177 | 24,644 | 670,753 | 2,282 | 0.459 | 3.5 | `75CE46A6F8509BBE` |
| 16 | UNSAT | 1.177 | 4,765 | 24,071 | 882,314 | 2,885 | 1.518 | 4.4 | `5E65074A73094AF1` |
| 18 | UNSAT | 2.665 | 5,671 | 72,505 | 1,614,621 | 3,590 | 1.670 | 6.4 | `480359C0AB95F3EA` |
| 20 | UNSAT | 1.752 | 7,872 | 55,435 | 1,370,674 | 4,457 | 2.242 | 6.3 | `F186701C2F0F97D6` |
| 22 | UNSAT | 3.778 | 14,889 | 113,488 | 3,166,483 | 9,807 | 2.641 | 9.0 | `2D7647AAC902FEE4` |
| 24 | UNSAT | 4.547 | 19,498 | 135,230 | 4,279,528 | 13,551 | 3.073 | 8.8 | `C089145C8F1F3DAE` |
| 26 | UNSAT | 7.013 | 31,222 | 173,481 | 5,418,387 | 20,504 | 3.570 | 13.2 | `3A5E91AAE4866D8A` |
| 28 | UNSAT | 10.520 | 61,995 | 214,381 | 9,354,879 | 41,576 | 7.007 | 17.8 | `268DFCF801A41163` |
| 30 | UNSAT | 15.866 | 78,473 | 277,508 | 12,339,118 | 52,764 | 11.048 | 27.3 | `603CC8B1B4799EF0` |
| 32 | UNSAT | 26.757 | 132,808 | 377,574 | 18,136,941 | 79,114 | 14.537 | 38.8 | `DCD7B4C4F0A1FFC2` |
| 34 | UNSAT | 56.461 | 247,852 | 623,845 | 35,309,962 | 163,525 | 32.057 | 76.6 | `6A69520821BDADBC` |
| 36 | UNSAT | 99.313 | 408,266 | 952,582 | 54,725,140 | 230,846 | 49.296 | 130.0 | `C9BC97B9DE35C6B2` |
| 38 | UNSAT | 148.359 | 569,516 | 1,281,097 | 74,850,654 | 330,786 | 72.111 | 176.4 | `9B9AE65FB4DE5A30` |
| 40 | UNSAT | 242.135 | 869,349 | 1,917,124 | 124,000,893 | 570,188 | 141.961 | 295.8 | `FB7802286C507DD1` |

**Consequence (certified):** there is no `Z' ⊂ {0..399}\Y0` with `|Z'|=100`, every point on exactly 2 lines of `Z'`, and `|Z' Δ Zfree_o2| <= 40`. Equivalently any disjoint 2-cover (if one exists) differs from `Zfree_o2` in at least 42 lines.

### Uncertified solver-only runs (no proof logging)

| K | solver result | solve_s | conflicts | restarts | status |
|---:|:---:|---:|---:|---:|:---|
| 42 | UNSAT | 442.147 | 1,439,532 | 41,690 | computational only, NOT DRAT-certified |
| 44 | UNSAT | 733.384 | 2,055,210 | 82,338 | computational only, NOT DRAT-certified |

These use the identical CNF (only the totalizer bound changes); they are disclosed as uncertified evidence and are not part of the certified claim. A proof run for K=42 was stopped at lead's request when finalizing; no K42/K44 proof was verified.

## 6. Old overlap-3 seed (secondary, exploratory)

Independently verified seed in §2 (`Zfree` 97 lines, `U` 203 lines, `D` 24 points = union of 3 pairwise skew lines `{117,137,302}`, `L1=24`). Every added line meets `D` in at most 3 points, but only two lines of `U` (`138`, `231`) meet all three omitted lines; all other lines meet `D` in at most 2. Counting `D`-incidence gives `r>=8` (`edits>=19`). At the boundary `r=8, a=11`, incidence forces both triple lines `138,231` plus an exact cover of the other 18 `D` points by nine double-`D` lines; only two `A` configurations exist (`{138,231,115,304,330,130,219,215,366,99,39}` and `{138,231,115,308,330,130,196,366,99,197,39}`), and both fail because no `Zfree` line disjoint from `D` lies in the off-`D` support of `A`. Hence `r=8` is impossible too, so any repair of the old seed needs `r>=9`, `edits>=21`. These old-seed exploratory arguments were computed in scratch but their probe scripts were not retained; they are not needed for the primary certified result. A bounded SAT run for the old seed at `K=19` was not completed (the job aborted on a pysat API keyword error before solving); **no SAT/UNSAT result is claimed for the old seed from us**. The primary certified result is the overlap-2 seed.

## 7. Limits / what is not proved

* No valid disjoint 2-cover was found; `CANDIDATE.json` is absent. This is a negative/partial result for near-repair of `M2(Y0)`.
* The certified boundary is a Hamming/edit-distance statement about one seed `Zfree_o2` at radius 40. It does **not** rule out a disjoint 2-cover that differs in ≥42 lines (arbitrarily far from this seed), nor a 4-cover not containing `Y0`, nor nonexistence of disjoint 2-covers globally.
* K=42 and K=44 UNSAT are solver-only observations. No proof logs exist for them; treat them as unverified computational evidence.
* Local search was mainly run by the lead on this seed; our contribution is exact combinatorial lower bounds, exhaustive small-radius checks, and certified bounded SAT. Lead's tabu reaching only cost 16 is consistent with the exact exclusion but is not used as proof.
* A first MILP attempt (old seed, scipy HiGHS, 60 s) found no primal; not pursued as it is weaker than the exact SAT here.

## 8. Reproduction and artifacts

Canonical scripts (clean publication copies, Python 3.12; `pysat 1.9.dev27`, `numpy` not required):

* `geom.py` — frame_data parser, mod-7 symplectic geometry, seed/image analysis.
* `verify_seeds.py` — verifies geometry, `Y0`, both `M_O3` and `M_O2`; writes `canonical/seed_verification.json`.
* `residual_overlap2.py` — residual pattern split, structural lower bound checks, exhaustive `r=6` check, 100-line superset benchmark; writes `canonical/residual_overlap2.json`.
* `bounded_sat.py` — exact bounded-edit CNF/SAT and witness verifier. Example: `python canonical/bounded_sat.py 14 cadical195 --seed o2`.
* `run_proofs.ps1` — regenerates CNFs/proofs, runs `drat-trim`, records SHA256s/logs (default K list 14..40; writes to `canonical/proofs_run/`).
* The canonical curated scripts are `geom.py`, `verify_seeds.py`, `residual_overlap2.py`, `bounded_sat.py`, `run_proofs.ps1`; they reproduce the key results and the K=14 CNF SHA256 exactly. Earlier exploratory probe copies from scratch were deliberately removed from this tracked directory.

Verification logs and hashes kept (small, recommended for publication):

* `REPORT.md` (this file), `results_summary.json` (machine-readable consolidated results), `proof_summary.jsonl` (K=14..40 CNF/proof SHA256, bytes, wall times, drat exit/verified flags).
* `drat_o2_K14.log` ... `drat_o2_K40.log` — full `drat-trim` outputs (`s VERIFIED`, core counts, times).
* `log_o2_K14_proof.txt` ... `log_o2_K40_proof.txt` — CaDiCaL runs used for the proofs; `log_o2_K42.txt`, `log_o2_K44.txt` — uncertified runs.
* `canonical/seed_verification.json`, `canonical/residual_overlap2.json`, `canonical/geom.py`, `verify_seeds.py`, `residual_overlap2.py`, `bounded_sat.py`, `run_proofs.ps1`.

Large regenerable scratch files were cleaned to keep disk modest: the raw `cnf_o2_K*.cnf` files have been deleted, and each verified DRAT proof is kept gzip-compressed as `proof_o2_K*.drat.gz` (total 83.5 MB for K=14..40; `proof_gz_bytes` is recorded in `proof_summary.jsonl`; decompressed SHA256 equals the `proof_sha256` values above). These `.drat.gz` files are not for commit/publication; hashes and verification logs are sufficient to cite, and `run_proofs.ps1` regenerates raw CNF/proof pairs and re-runs `drat-trim` (for K=14 the canonical script reproduces the exact CNF SHA256, and CaDiCaL proof hashes are deterministic for the recorded runs; larger regenerated proofs were not re-hashed after cleanup).
