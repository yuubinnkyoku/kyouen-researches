# Round43 pair-hard — remaining 19 excluded pair-subset H-orbits (task-205)

Status: **14 of 19 newly solver-reported INFEASIBLE; 5 remain UNKNOWN (bounded negatives). No feasible model, no outside witness, no completeness claim.**
All new work is under `scratch/pair-hard-round43/` (5.8 MB, 250 files). No commits, no tracked edits. Solvers were stopped at 2026-12-28 09:38:48 JST.

## 1. Inputs and reproduction

- Inputs read read-only: tracked round40 `cnf_meta.json`, `residual.cnf` (SHA-256 `cf599b0d…0dd`), and tracked round41 `pairline_orbit_census_round42.tsv`.
- `root_pair_orbits.tsv` in this scratch directory was reconstructed by stripping the `#` header of the tracked 112-row pairline orbit table (112 rows, 104 excluded, 19 hard targets, 8 known orbits). Pair variables match `cpsat_batch.py` indices `[3,7,19,22,34,40,48,110,171,233,247,364]` and the 12-bit masks.
- `lib_residual.py`, `cpsat_probe.py`, `cpsat_batch_orig.py` are read-only copies of round42 helpers; all drivers/results are new here.
- Solver: OR-Tools CP-SAT 9.15.6755. `INFEASIBLE` is solver-reported, not an externally audited proof for the new orbits in this scratch (see §4).

## 2. Main result: per-idx outcomes on the 19 hard orbits

Columns: `idx | k | rep_mask12 | rep_pairs | H-orbit size | round42 status | round43 final | best round43 outcome (config: wall_s / branches / conflicts)`.
All 19 were UNKNOWN at 30 s in round42. Round43 configs:
- `lin1_default_540`: `cp_model_presolve=True, linearization_level=1, symmetry_level=2, num_search_workers=1, random_seed=1`, time limit 540 s.
- `lin1_final_s3_900`: same parameters with `random_seed=3`, time limit 900 s (`lin1_final_s3_780` with 780 s limit is the same search: 499.82 s, identical branches/conflicts; both files are present).
- UNKNOWN rows list the best completed-bound search work (work = branches/conflicts, WR = work reported by CP-SAT at the limit).

| idx | k | mask | pairs | orbit size | round42 | round43 final | best round43 outcome |
|---:|---:|---:|---|---:|---|---|---|
| 3 | 2 | 5 | 0,2 | 12 | UNKNOWN | UNKNOWN | UNKNOWN (540s WR 217964/27493; 180s lin0 WR 2450514/651796) |
| 5 | 3 | 7 | 0,1,2 | 24 | UNKNOWN | UNKNOWN | UNKNOWN (540s WR 422389/26139; 180s lin0 WR 2121225/569241) |
| 6 | 3 | 13 | 0,2,3 | 12 | UNKNOWN | INFEASIBLE | lin1_default_540: 292.14s / 195947 / 15147 |
| 8 | 3 | 22 | 1,2,4 | 4 | UNKNOWN | INFEASIBLE | lin1_final_s3_900: 378.53s / 136460 / 9940 |
| 9 | 4 | 23 | 0,1,2,4 | 12 | UNKNOWN | INFEASIBLE | lin1_default_540: 60.01s / 44519 / 2933 |
| 14 | 3 | 67 | 0,1,6 | 36 | UNKNOWN | UNKNOWN | UNKNOWN (540s WR 364100/25825; 180s lin0 WR 1492798/430528) |
| 15 | 3 | 69 | 0,2,6 | 72 | UNKNOWN | UNKNOWN | UNKNOWN (540s WR 269550/28008; 180s lin0 WR 1762977/472069) |
| 17 | 4 | 71 | 0,1,2,6 | 72 | UNKNOWN | INFEASIBLE | lin1_default_540: 269.21s / 161813 / 15095 |
| 19 | 4 | 75 | 0,1,3,6 | 72 | UNKNOWN | INFEASIBLE | lin1_default_540: 167.26s / 95256 / 8843 |
| 20 | 4 | 77 | 0,2,3,6 | 36 | UNKNOWN | INFEASIBLE | lin1_default_540: 301.01s / 215976 / 17531 |
| 21 | 4 | 78 | 1,2,3,6 | 36 | UNKNOWN | INFEASIBLE | lin1_default_540: 265.21s / 228655 / 14903 |
| 23 | 4 | 86 | 1,2,4,6 | 12 | UNKNOWN | INFEASIBLE | lin1_default_540: 51.26s / 31389 / 1864 |
| 27 | 4 | 105 | 0,3,5,6 | 12 | UNKNOWN | INFEASIBLE | lin1_default_540: 57.70s / 41515 / 2242 |
| 31 | 4 | 195 | 0,1,6,7 | 36 | UNKNOWN | INFEASIBLE | lin1_default_540: 159.25s / 123481 / 8255 |
| 32 | 4 | 197 | 0,2,6,7 | 36 | UNKNOWN | UNKNOWN | UNKNOWN (540s WR 416879/27707; 180s lin0 WR 1539838/402205) |
| 33 | 4 | 198 | 1,2,6,7 | 72 | UNKNOWN | INFEASIBLE | lin1_default_540: 271.87s / 192535 / 15583 |
| 34 | 5 | 199 | 0,1,2,6,7 | 144 | UNKNOWN | INFEASIBLE | lin1_default_540: 49.95s / 38320 / 2688 |
| 42 | 4 | 323 | 0,1,6,8 | 36 | UNKNOWN | INFEASIBLE | lin1_default_540: 99.87s / 71730 / 4409 |
| 43 | 4 | 326 | 1,2,6,8 | 36 | UNKNOWN | INFEASIBLE | lin1_default_540: 167.41s / 116482 / 7351 |

Newly closed by round43 (14 orbits): `[6,8,9,17,19,20,21,23,27,31,33,34,42,43]`.
Still UNKNOWN after completed round43 runs (5 orbits): `[3,5,14,15,32]`.
The first-pass `lin1_default_540` alone closed 13 (`[6,9,17,19,20,21,23,27,31,33,34,42,43]`); the seed-3 final run closed idx8. Seed 2, seed 3 and a 4-worker portfolio were launched on the remaining 6, but the seed-2 and 4-worker processes and the other still-running seed-3 jobs were stopped at 09:38:48 before their limits; they produced no `result.json` and are **not** counted as completed outcomes. Only idx8 completed (in both the 780 s and 900 s seed-3 launches).

## 3. Rates / weighted coverage (orbit-size weighted; excluded total 3,948 subsets in 104 H-orbits)

| stage | excluded orbits INFEASIBLE | weighted subsets | % of excluded weight |
|---|---:|---:|---:|
| round42 (three passes, ≤30 s) | 85 / 104 | 3,176 / 3,948 | 80.45% |
| round43 new closures | 14 / 19 | 592 / 3,948 | 14.99% |
| **combined** | **99 / 104** | **3,768 / 3,948** | **95.44%** |
| still UNKNOWN | 5 (3, 5, 14, 15, 32) | 180 / 3,948 | 4.56% |

Round43 new closures by k: k3: 2 orbits (idx6 size12, idx8 size4, total16); k4: 11 orbits (idx9,17,19,20,21,23,27,31,33,42,43; total 432); k5: 1 orbit (idx34 size144). Weighted new total 16+432+144=592. Remaining weight by k: k2:12; k3: idx5 24 + idx14 36 + idx15 72 =132; k4: idx32 36; total180. All excluded k≥6 and all but one k5 exclusion were already closed in round42 or earlier round43 pass (idx34 is now closed).

No run in this scratch reported FEASIBLE or OPTIMAL for any fixed excluded P, so no candidate/full-cover validation or known-census comparison was triggered. The five UNKNOWN orbits are bounded negatives only; they are not proofs.

## 4. Bugs / invalid runs explicitly excluded (DO NOT CITE AS RESULTS)

- **Invalid XOR-model INFEASIBLE results.** Early `runs/idx3_xor_lin0_100s`, `runs/idx3_xor_lin1def_100s`, `runs/idx3_xor_par_lin0_100s` reported `INFEASIBLE` in 0.03–0.06 s with 0 branches. These are **INVALID** and are excluded from `summary_all19.json` and all totals. Cause: in the first `run_xor.py` draft the constant-literal polarity for OR-Tools `AddBoolXOr` was reversed (`if rh: lits+[TRUE] else lits+[NOT TRUE]`), which makes every assignment violate the XOR set, so the model was unconditionally inconsistent. It was caught and fixed to `if rh: lits+[NOT TRUE] else lits+[TRUE]` (AddBoolXOr requires an odd number of true literals). Corrected runs on idx3 were all UNKNOWN (130 s lin1 default: dense-XOR 44,649 branches/7,010 conflicts; sparse-XOR 56,591/7,257; both 44,400/6,796; sparse-XOR lin0 1,335,713/385,495). No XOR result is used for any closure.
- **Fixed-corrected XOR sanity control:** known-feasible idx0 with corrected sparse XOR, lin0 15 s, was UNKNOWN (161,276 branches/67,069 conflicts), not INFEASIBLE. An earlier `check_xor.py`/`check_xor_fast.py` verification loop was killed for being too slow / failing json int64 serialization; soundness of the corrected XOR constraints is by construction (integer point equations reduced mod 2), not by that unfinished check.
- **HiGHS backend error.** First `milp_run.py` attempt on HIGHS returned status `85` in 0.01 s because `limits/gap` is not a valid HiGHS option; this is a tool error, not a solver result. After removing that option, HiGHS confirmations on high-k orbits timed out at 15 s (no `result.json`), so no HIGHS result is claimed.

## 5. Alternative attacks and performance findings (honest bounded negatives)

### 5.1 `lin0` vs `lin1` — speed is not proof power
- `lin0_p0_sym1_180` (`cp_model_presolve=False, linearization_level=0, symmetry_level=1, workers=1, seed=1`, 180 s) ran on all 19 in parallel (`runs/long1_lin0/`). **All 19 returned UNKNOWN**, with 1.07–2.45 M branches and 357–652 k conflicts per orbit (idx3 hardest: 2,450,514 branches /651,796 conflicts; idx6: 2,119,188/571,786; idx5: 2,121,225/569,241). Raw branch/conflict rate was ~100–150× higher than lin1 default (e.g. idx3: ~300 k branches/90 k conflicts per 20 s vs ~11 k/1 k), but without LP/cuts the search did not close these combinatorial exclusions.
- `lin1_default_540` with presolve on closed 13/19 (times 49.95–301.01 s, 31,389–228,655 branches, 1,864–17,531 conflicts). This is the effective configuration; a long lin0 wave is not recommended.
- Final per-seed work on remaining orbits was not completed before stop; no conclusion from killed processes.

### 5.2 Proof logging config on an already-closed orbit (idx11, not one of the 19)
- `cp_model_presolve=False, linearization_level=1, symmetry_level=1, workers=1, output_drat_proof=True` on idx11 (k5, mask31) returned INFEASIBLE in 25.48 s (27,709 branches, 2,003 conflicts), `drat.txt` 213,039 bytes.
- Our `drat-trim.exe` (copy of peer executable) did **not** verify that proof against `residual.cnf` + 12 pair-unit clauses (`runs/idx11/fixed.cnf`): default mode `conflict claimed, but not detected`; `-f` mode `RAT check on proof pivot failed at proof line 1`. The proof appears to be relative to CP-SAT's internal linear/Boolean encoding rather than the raw residual CNF. Our scratch therefore does not claim an externally verified DRAT proof for any new closure; lead reports pair-verify has separately externally verified 66 excluded orbits by its own procedure. No DRAT proof was exported for the 14 new closures.

### 5.3 F2/dense XOR redundancy analysis
- The 396 nonzero-demand point equations have rank 221 over F2 (and over all tested odd primes 3..103 the rank was also 221, so no extra odd-prime modular invariants beyond the rational row space).
- Over F2, the type-count functionals `Y_EA`, `Y_EB`, `Y_Z`, and singleton count have fixed parity 0 for every P (i.e. every integer completion must select an even number of EA neutral, EB neutral, and Z neutral lines). `Y_M` is not fixed by the F2 row space; aggregate equations then force `Y_M ≡ k (mod 2)` and `Y_0` even. These are sound linear-algebra facts recorded in `gf2_invariants.py`/`gfp_invariants.py`; their consistency was also checked conceptually against all known model type-count distributions (`explore3.py`), which are all even-EA/EB/Z.
- Adding 221 dense XORs, 396 sparse point XORs, or both to CP-SAT did not close idx3 in 130 s tests (§4), so they were not used in the main runs.

### 5.4 MILP / SAT probes on idx3 (excluded k2 orbit)
- OR-Tools SCIP: `NOT_SOLVED` at 59.68 s; CBC: `NOT_SOLVED` at 60.07 s (single process, full equality model plus redundant type aggregates). No closure.
- PySAT/CNF on fixed idx3, 20 s each (original residual CNF + units, interrupted, UNKNOWN): glucose42 121,481 conflicts; maplechrono 128,671; mergesat3 104,070; maplecm 105,837 (no propagations reported); minicard 171,906; minisat22 180,462; gluecard4 217,047. Cadical153/195/300 and kissat404 did not respond to the PySAT interrupt timer and were killed (no result claimed); Lingeling does not support limited solve.
- Independent CaDiCaL195 confirmation attempts with DRAT on 8 already-closed high-k orbits `[111,110,98,77,100,87,84,93]` each timed out at 25 s (they were run while final CP-SAT jobs saturated CPU; no claim beyond TIMEOUT). Both the CaDiCaL and HiGHS confirmation sets produced no completed UNSAT proof. The only completed independent-config cross-check in this scratch is idx11 above.

## 6. Controls and limitations
- Known-census sanity: round42 reports 37,296 valid known models and 148 nonzero pair subsets; our summary independently reproduces the 112 orbit rows and all 8 known orbits. No known-feasible instance was falsely reported INFEASIBLE by any corrected model used in main runs (the invalid reversed-XOR runs were removed; corrected sparse-XOR idx0 control was UNKNOWN, not INFEASIBLE).
- `lin1_default_540` and final seed runs fix P via all 12 pair variables and use the exact 400 point-demand equations over 372 residual candidates; CP-SAT presolve/symmetry are solver-internal and sound.
- INFEASIBLE statuses from CP-SAT are bounded computational evidence as recorded; no proof log audit was performed here. All UNKNOWNs (especially `[3,5,14,15,32]`, including the k2 exclusion idx3 and four k3 exclusions) remain open for proof/completeness. Nothing here proves the full 37,296 classification or rules out outside witnesses.

## 7. Files (scratch/pair-hard-round43)
- `summary_all19.json` (machine-readable per-idx runs/best statuses/totals; excludes invalid XOR runs).
- `root_pair_orbits.tsv`, `lib_residual.py`, `cpsat_probe.py`, `cpsat_batch_orig.py`, `run_cfg.py`, `old_run_one.py`/`bench_params.py` (bench experiments).
- `launch_wave.py`, `launch_lin1.py`, `launch_jobs.py`, `jobs_final_s23.json`, `jobs_final_w4.json`, drivers `long1_lin0_driver.log`, `lin1_default_540_driver.log`, `lin1_final_*_driver.log`.
- `runs/long1_lin0/idx*/result.json` (19), `runs/lin1_default_540/idx*/result.json` (19), `runs/lin1_final_s3_780/idx8/result.json`, `runs/lin1_final_s3_900/idx8/result.json`, `bench/`, `satbench/`, `milpruns/`, `confirm/`, `runs/idx11/`.
- Analysis scripts: `explore1.py`, `explore2.py`, `explore3.py`, `gf2_invariants.py`, `gfp_invariants.py`, `collect_summary.py`, `fmt_table.py`, `xor_basis.json`.
- Tool/log caveats: `drat-trim.exe` copied from peer `scratch/pair-verify-round43/drat-trim.exe`; `drat.txt`/`fixed.cnf` under `runs/idx11/`. Total size 5.8 MB (limit 600 MB).
