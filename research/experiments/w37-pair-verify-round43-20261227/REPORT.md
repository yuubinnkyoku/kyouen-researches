# Round43 independent verification of CP-SAT excluded pair-orbit INFEASIBLE (task-208)

Status: **67 of 104 excluded pair-orbit representatives (2,510 of 3,948 orbit-weighted subsets) now have externally machine-checked DRAT UNSAT certificates.** All excluded orbits with k>=6 are certified. No SAT/outside witness was found. All files are new under gitignored `scratch/pair-verify-round43/`; no tracked edits and no commits.

## Verified counts (drat-trim `s VERIFIED`, exit 0)

| k | excluded orbits | DRAT-verified | remaining unverified | verified orbit-weighted subsets |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 1 (`3`) | 0 |
| 3 | 5 | 0 | 5 (`5,6,8,14,15`) | 0 |
| 4 | 14 | 0 | 14 (`7,9,10,17,19,20,21,23,27,31,32,33,42,43`) | 0 |
| 5 | 17 | 0 | 17 (`11,22,24,25,28,34,35,37,44,45,46,47,49,53,58,59,61`) | 0 |
| 6 | 22 | **22** | 0 | 924 |
| 7 | 17 | **17** | 0 | 792 |
| 8 | 15 | **15** | 0 | 495 |
| 9 | 7 | **7** | 0 | 220 |
| 10 | 4 | **4** | 0 | 66 |
| 11 | 1 | **1** | 0 | 12 |
| 12 | 1 | **1** | 0 | 1 |
| **total** | **104** | **67** | **37** | **2,510** |

Verified orbit indices by k:
- k=6 (22): `12,26,29,36,38,39,48,50,51,54,60,62,63,66,67,68,70,74,85,87,90,99`
- k=7 (17): `30,40,52,55,64,69,71,72,75,78,80,86,88,91,95,100,102`
- k=8 (15): `41,56,65,73,76,79,81,82,89,92,94,96,101,103,105`
- k=9 (7): `77,83,93,97,104,106,107`
- k=10 (4): `84,98,108,109`
- k=11: `110`; k=12: `111`.

Remaining 37 orbits are NOT claimed UNSAT here: k=5 seventeen orbits were attempted and timed out; k=2/k=3/k=4 (20 orbits) were not attempted by the DRAT pool. Timeouts are bounded negatives, not proofs. No feasible excluded model and no outside witness appeared.

## Certificate pipeline (different engine from CP-SAT)

1. Inputs read read-only: tracked `research/experiments/w37-c4-sat-enum-round40-20261227/residual.cnf` (372 vars, 20,712 clauses) and `cnf_meta.json`; orbit roster tracked `research/experiments/w37-known-anchor-census-round41-20261227/pairline_orbit_census_round42.tsv` (112 reps = 104 excluded + 8 known-feasible); independent incidence reloaded from `cnf_meta.json` in `common.py`. D1 degrees 7x24, D2 degrees {8:216,7:144,6:12}; candidate types neutral216/singleton144/pair12; pair variable indices (0-based) `3,7,19,22,34,40,48,110,171,233,247,364`. All 37,296 known census masks were rechecked against raw point loads: 0 violations.
2. For each orbit rep, the fixed-P CNF is the tracked residual CNF plus 12 unit clauses fixing each pair variable according to `rep_mask12` (`certify_child.py`, `build_fixed_cnf.py`). Pair-mask mapping matches the round42 table/CP-SAT logs.
3. Solve with **PySAT CaDiCaL 1.95** (`Solver(name='cadical195', with_proof=True)`, not CP-SAT), exporting the full raw DRAT proof. Proofs are DRAT **with deletion lines** (not additions-only): total 10,248,211 proof lines of which 5,377,984 are `d ` deletion lines. (An earlier oral message saying additions-only/deletion_free was incorrect; the verified artifacts are full raw DRAT with deletions.)
4. Check each raw proof immediately with a freshly compiled local **drat-trim** built from tracked `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (source SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`). Only `exit 0` + `s VERIFIED` was counted; every verified `result.json` records `drat_exit`, `drat_status_line`, `drat_time`, raw proof SHA256/bytes, CNF SHA256. Counts/conflicts/times are recorded per orbit in `verified_orbits.csv` / `proofs/idxNNN/result.json`.
5. After verification, raw proof was xz-compressed to `proofs/idxNNN/proof.drat.xz` (raw kept next to it only when <=2 MB; otherwise removed to save space). All 67 compressed files were later decompressed and their SHA256/size rechecked against `raw_proof_sha256`: 0 mismatches. The full raw proof hash remains the authoritative hash; xz hash/size are also recorded.

Aggregate over the 67 verified orbits (from `summary.json`):
- raw proof bytes **509,262,125**; compressed xz bytes **109,314,964** (~104.3 MiB);
- CaDiCaL conflicts **4,470,907**; summed solve time **894.6 s**; summed drat-trim time **511.3 s**;
- solve time range 0.109 s (idx110) to 144.550 s (idx12); conflicts range 252 (idx111) to 580,959 (idx12).
- All 67 proofs have `drat_exit=0`, `drat_status_line='s VERIFIED'`, full raw DRAT; xz retained. Proof bodies and CNFs occupy ~166 MB of the 196.6 MB scratch tree at finalization, under the 700 MB cap.

## Failures, timeouts, and bounded negatives

- k=5 pool: all 17 ids `11,22,24,25,28,34,35,37,44,45,46,47,49,53,58,59,61` were killed at 180 s wall during solve (plus 2 s grace); no completed proof and no SAT result. Bounded negative only.
- idx12 (k=6): first attempt timed out at 90 s solve; retry with 180 s limit solved UNSAT in 144.550 s / 580,959 conflicts; proof 65,752,527 B raw -> 14,390,424 B xz; drat-trim 76.15 s VERIFIED. Counted.
- No completed SAT result occurred among the 84 attempted excluded orbits. No outside witness.

## Other engines / exploratory work (not counted as certificates)

- **Own C++ exact-cover solver** `exactcover.cpp` (forced propagation + MRV branching with earliest-candidate partition): while developing, known-feasible controls exposed two real soundness bugs (uint8 chosen-list truncation for line ids >=256; stale branch base after forced selections). Both were fixed; after fix, known-feasible control idx57 (k=4) gives SAT 15.36 s / 1,712,381 nodes with a 96-line witness; other known controls idx0,1,2,13,16,18 timed out at 20 s (not false UNSAT). Exploratory UNSAT outcomes after that fix include idx12 k6 2.40 s/269,134 nodes, idx30 k7 0.215 s/25,044 nodes, idx87 k6 0.84 s/94,262 nodes, idx99 k6 1.42 s/157,612 nodes, idx49 k5 9.29 s/1,061,888 nodes, idx53 k5 8.90 s/1,016,670 nodes, and idx108-111 in 0.002-0.012 s; idx11 k5 timed out >10 s. These are an independent search engine cross-check correlated with the DRAT outcomes for several orbits, not machine-checkable proofs; they are excluded from the 67 certified count pending independent proof extraction.
- **Raw CaDiCaL without proof, idx11 k5**: UNSAT in 123.6 s / 956,880 conflicts (first solver probe) with no proof exported. With proof logging enabled, idx11 exceeded 180 s and was killed (the 180 s pool timeout); no certificate.
- **CP-SAT `output_drat_proof` / `output_lrat_proof`**: OR-Tools 9.15 CP-SAT emits `drat.txt` under `output_drat_proof=True, cp_model_presolve=False, linearization_level=1, symmetry_level=1`. On idx11 this file (213,039 B, 5,331 lines) is relative to CP-SAT's internal encoding of the linear equalities: running tracked drat-trim on tracked residual CNF+pair units gave `s NOT VERIFIED`, RAT pivot failure at proof line 1. It was therefore NOT counted/used. A pure-SAT CP-SAT clause model (`AddBoolOr` of our 20,724 clauses) with proof output was also tested on idx11: UNKNOWN at 90.0 s (559,718 branches, 189,492 conflicts), no proof. CP-SAT proof mode is much slower than its default linear mode (idx11 default 0.094 s vs proof mode 26.3 s before this pure-SAT probe).
- LP-relaxation infeasibility for idx56, idx105 from round42 and round42 CP-SAT statuses are prior context, not re-audited as certificates here; both idx56 and idx105 are in our DRAT-verified list.

## Known-feasible controls

Orbit census marks 8 known-feasible orbits: idx0 (k0, size1, count15552), idx1 (k1, size12, 1344), idx2 (k2, size6,132), idx4 (k2,size12,72), idx13 (k2,size36,80), idx16 (k3,size36,14), idx18 (k3,size36,14), idx57 (k4,size9,8). All 37,296 census masks were checked to satisfy raw residual constraints (0 violations); this is a finite model-satisfaction check, not an exhaustive completeness proof. No excluded orbit returned a feasible model in any run here. Note idx6 is an excluded k=3 orbit (not a known-feasible control).

## Files and hashes

- `REPORT.md` (this file), `summary.json`, `verified_orbits.csv` (67 rows with per-orbit hashes/sizes/times), `SHA256SUMS.txt` (all 67 xz proof hashes + scripts + binaries).
- `proofs/idxNNN/`: `result.json`, `fixed.cnf`, `proof.drat.xz`; `raw.drat` also for small proofs. `proofs/pool_*.log` per-batch logs; `proofs/summary_*.json` per-batch archives.
- Scripts/code: `common.py`, `build_fixed_cnf.py`, `certify_child.py`, `certify_pool.py`, `summarize_results.py`, `prop_check.py`/`prop_check.json`, `exactcover.cpp`/`exactcover.exe`, `gen_instance.py`/`instance.txt`, `probe_cpsat_log.py`, `probe_cpsat_drat.py`, `probe_puresat.py`, `cpsat_proof_test/` (negative proof-format probes), `pure11/` (pure-SAT probe), `test_proof_idx111.py`, `probe_sat_idx11.py`, `probe_solvers_easy.py`, `write_test_cnfs.py`, `debug_known.py`.
- drat-trim locally compiled binary SHA256 `0d763b9fd13464c076d4da37be93944ffe7c1e2db418dd3c6d83e29ea6ea7b34` (184,530 B); source hash matches tracked vendor file. Binary hash differs from round42 scratch binary because of local toolchain/build path; every claim uses the local binary's `s VERIFIED` run on each raw proof.

## Honest limits

- Certificates establish UNSAT only for the **fixed-P residual CNF** built from tracked round40 `residual.cnf` + pair units; the equivalence of that residual model to the original geometric outside-cover problem is inherited from prior tracked rounds, not reproved here.
- Trust assumptions: tracked inputs, PySAT/CaDiCaL 1.95 proof production, drat-trim checker, xz/Python hashing/OS. Proof files were verified as raw DRAT during generation; xz copies were rehashed to raw proof hashes here, not individually re-run through drat-trim a second time.
- 37 excluded orbits remain without DRAT certificates here (all k<=5); 20 were not attempted in the DRAT pool, and 17 k=5 timed out at 180 s. No conclusion is drawn for them. No feasible excluded model was found, and no known-feasible orbit was counted in the 67.
- The own C++ solver is exploratory and had soundness bugs caught/fixed during this round; only externally verified DRAT results are counted.
