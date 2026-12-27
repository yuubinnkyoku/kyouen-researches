# Round42 report: machine-checked DRAT for all 16,807 target8 partial-spread tuple encodings

For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-41), the fixed-tuple direct CNF for target **a=8** with exact x-cardinality bound **a-1=7** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=0** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 positive RAT-core rows, 0 failures, 0 missing, 0 SAT**.

## 1. Outcome and aggregate metrics

| metric | sum | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve_s (per row) | - | 0.0065 | 0.0030 | 0.0015 | 0.2912 |
| drat_time_s (checker-reported) | - | 0.6859 | 0.4050 | 0.1870 | 4.2230 |
| worker_wall_s (per row) | - | 1.8036 | 0.9173 | 0.4640 | 30.1971 |
| conflicts | 16,498 | 0.9816 | 1.0000 | 0 | 1 |
| decisions | 0 | 0.0000 | 0.0000 | 0 | 0 |
| propagations | 27,695,727 | 1647.8686 | 1634.0000 | 1,018 | 2,471 |
| restarts | 0 | 0.0000 | 0.0000 | 0 | 0 |
| proof_total_lines (raw solver trace) | 43,129,191 | 2566.1445 | 2344.0000 | 1,223 | 6,689 |
| proof_add_lines (stored trace) | 32,011,011 | 1904.6237 | 1862.0000 | 1,137 | 3,368 |
| proof_del_lines (raw trace, dropped) | 11,118,180 | 661.5208 | 506.0000 | 64 | 3,780 |
| proof_raw_bytes (additions-only) | 284,763,604 | 16943.1549 | 15820.0000 | 8,356 | 41,523 |
| proof_xz_bytes (xz preset6) | 57,573,800 | 3425.5846 | 3272.0000 | 1,664 | 7,180 |
| drat_core_clauses | 419,003 | 24.9303 | 25.0000 | 19 | 36 |
| drat_clauses | 554,861,575 | 33013.7190 | 33013.0000 | 32,905 | 33,613 |
| drat_core_lemmas | 16,807 | 1.0000 | 1.0000 | 1 | 1 |
| drat_lemmas | 32,027,818 | 1905.6237 | 1863.0000 | 1,138 | 3,369 |
| drat_res_steps | 419,003 | 24.9303 | 25.0000 | 19 | 36 |
| drat_rat_core | 0 | 0.0000 | 0.0000 | 0 | 0 |
| drat_redundant_lits | 0 | 0.0000 | 0.0000 | 0 | 0 |

- Status counts: `{"deletion_free": 16807}`, drat `{"VERIFIED": 16807}`, exits `{"0": 16807}`.
- RAT-core positive rows: **0** (sum of RAT lemmas in cores: 0).
- c12_count (m) distribution: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- nv distribution: `{"4131": 504, "4133": 2016, "4134": 3864, "4135": 5292, "4136": 3402, "4137": 672, "4138": 504, "4139": 504, "4146": 48, "4161": 1}`.
- Stored proofs: 16,807 files, xz total **57,573,800 B (54.91 MiB)**, raw total **284,763,604 B (271.57 MiB)**, unexpected files [].

## 2. Target8 encoding and why it corresponds to a=8 trades

The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-41. A fixed tuple K=(1,13,19,a,b,c,d,e) selects 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values above.

| id | constraint | count/role |
|---|---|---|
| A | for each p in Z0 (56 points): exactly one x-line through p (7 candidates, at-least-1 plus AMO pairs) | 56 ATL + 56*C(7,2) pairwise AMO clauses |
| B | fresh `CardEnc.equals(x_l, bound=7, top_id=343, mtotalizer)` | exact x count a-1=7; aux3692, clauses20,705, top4035 |
| C | for each of 336 outside points: AMO over its 7 x-lines; AMO over its y-lines; x_l -> OR y through p for each x-line; y_m -> OR x through p for each y-line | if no y-line through p, the x implications become unit not-x clauses |
| D | not(x_l and y_l) for each l in C12 | m binary clauses |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=0, top_id=4035+m, mtotalizer)` | exact y count a-8=0: m unit clauses -y_l, zero auxiliaries |

**Variable layout and counts.** `1..343` x literals; `344..4035` x-cardinality auxiliaries; `4036..4035+m` y literals in sorted C12 order; no y auxiliaries. `base_nv = nv = 4035+m`; `base_clauses` ranges 12116..12782 over the ten representative m values; total clauses `base_clauses + 20,705 + m` range 32917..33613. Full per-m table is in section 3.2.

**Edge cases at y bound0.** PySAT `CardEnc.equals(lits=range(...), bound=0, encoding=mtotalizer)` was probed for n=1,2,5,96,126: it returns exactly n unit clauses `[-lit_i]`, `nv=n`, zero auxiliaries. The encoder uses that generic call; every target8 instance y block equals the fresh bound0 block literally. C12 is nonempty for all 16,807 tuples (m>=96), so y=0 is never an empty-literal-set case; the tuple audit independently confirms m values. For outside points with zero y candidates (present in 11,220 tuples), encoder branch `ys=[]` adds C clauses `[-x_l]+[] = [-x_l]`, forcing every x-line through such a point false; this is the correct incidence equality 0=0 and is covered by the fresh-block semantics and full proof run.

**Forward (trade -> assignment).** For a normalized partial-spread trade of size a=8, P0=line0; P has 1+7 lines so seven further lines x are skew to line0; N contains the eight crossers K and a-8=0 extra lines y. A holds because P is a partial spread; B holds by size; C AMOs hold because P,N are partial spreads, and mutual implications hold because any line through an outside point on one side must be matched by a line through that point on the other side, while no y-line is selected; D,E hold vacuously for y=empty. So the assignment satisfies all clauses.

**Backward (assignment -> trade).** Any assignment satisfying A-E defines P={line0} union selected x and N=K (no y). Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C (any x through an outside point is forced false), so P is a partial spread of size 1+7=8. N=K is pairwise skew by construction and line0 is not in N, K is not in P. Incidence agrees on line0 (line0 covers all 8 points once from P; each crosser meets line0 at its own distinct point, covering all 8 once from N), on Z0 (A gives one x per point; each Z0 point lies on its unique crosser, giving one N per point), and outside (both counts are forced zero by C). Hence P,N are partial spreads of size 8 with equal point incidence; their difference is a partial-spread trade of size a=8 (all multiplicities at most one). D/E are consistent and redundant for the empty y set.

The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=8 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates. The equivalence is a paper argument plus this round's finite audits/SAT controls on the actual target8 CNF, not a proof-assistant formalization.

## 3. Controls and independent audits

### 3.1 DIMACS byte regressions (`control_audit.py`)

On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references (clauses, metadata and bytes):

| target | reference | checks | total clauses (idx0) | m (idx0) | reference encode.py SHA256 |
|---:|---|---:|---:|---:|---|
| 9 | round41 | 5 | 34,842 | 103 | `c52dfa686e9883d75f1a4f4c39dfc952ed85fdf2e427fccbb3591c84c07bce74` |
| 10 | round40 | 5 | 36,681 | 103 | `264d67bce87db6f2784213623f4ef3b2a1723d60ad810f60d59e0ba5be7fe9ca` |
| 11 | round39 | 5 | 36,681 | 103 | `c20ee45a9b051db22c67dabb546368b4f109905585a2ec3c589797ef520f200f` |
| 12 | round38 | 5 | 36,672 | 103 | `c0dcf1faaf9f20f792eb86dd2328f150757db6bc2412e98e408269708a70157d` |
| 13 | round37 | 5 | 36,672 | 103 | `9121f1609e4fdf10071b0aa6a22c319507a1c5304dc48afce1f578f4834e508f` |
| 14 | round36 | 5 | 36,672 | 103 | `231e6258c819adda562dd648aaf33998ba53db1f1cb9a174a35cef4737060365` |
| 15 | round35 | 5 | 36,672 | 103 | `2069121493cdfbf6e42537912dff67c062fd96a1ba5149ffcc28b99c97772357` |
| 16 | round34 | 5 | 36,672 | 103 | `c18a6f3e06363e596aa231de0c2e48dbff9047b37a17c401674bf0a39a6bd860` |
| 17 | round33 | 5 | 36,672 | 103 | `56c059a0fb093fe21548b72ef21740c159f88ce2c8c3cd11e1f2598ebb542e6c` |
| 18 | round32 | 5 | 36,681 | 103 | `cdeb67b75e4b0bf078e81d6b62faeeb522a5970d12cd4df59e271eeecf3bd5ef` |
| 19 | round31 | 5 | 36,698 | 103 | `f788223dd14e84645e790f940773290cab34fdad0e66556a0771df49beb7f010` |
| 20 | round29_corrected | 5 | 36,698 | 103 | `90a636ef8aba48ca92fe5914520045a6f61dad82d7c8b28d6167a9dd910a9cec` |
| 22 | round28 | 5 | 36,672 | 103 | `9fe5caba1f8b20fbe7ec228f09d050a239d9f321e64a4e0164c61e682bc407e9` |
| 23 | round27 | 5 | 36,672 | 103 | `e860a9434085941da34ef40ff8d319d8ec3dedfae622a6fcc3679a4d96d25f1d` |
| 24 | round27 | 5 | 36,672 | 103 | `e860a9434085941da34ef40ff8d319d8ec3dedfae622a6fcc3679a4d96d25f1d` |

Targets13..24 were additionally byte-compared against tracked round38 output on all five samples; all passed. The tracked round27 on-disk CNFs are earlier pilot-layout files and are recorded only as a diagnostic; the byte reference for target23/24 is the tracked round27 `encode.py` output, as in round41.

### 3.2 Target8 fresh-block semantic controls (`control_audit.py`)

For each representative tuple one per m, the actual target8 CNF was rebuilt. Extracted x block equals fresh `CardEnc.equals(bound=7)` on literals1..343; extracted y block equals fresh `CardEnc.equals(bound=0)` on actual tuple y vars. Under complete cardinality assignments: three selections each of x-size7 SAT with model x-count7; three each of sizes6 and8 UNSAT. Three empty selections of y-size0 SAT with model y-count0; three selections of y-size1 UNSAT. Joint x+y blocks: two first/spread patterns at (7,0) SAT with exact model counts (7,0); neighbors (6,0),(8,0),(7,1) in two patterns each UNSAT. Base A,C,D blocks identical across all sixteen targets 8,9,...,24; target8 x/y blocks differ from every other target for every m.

| m | idx | nv | clauses | base clauses | x aux / x clauses | y aux / y clauses | x count7 | y count0 | joint (7,0) |
|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| 96 | 16 | 4,131 | 32,917 | 12,116 | 3,692 / 20,705 | 0 / 96 | 3 SAT; 6,8 UNSAT | 3 SAT; 1 UNSAT | SAT(7,0); neighbors UNSAT |
| 98 | 8 | 4,133 | 32,949 | 12,146 | 3,692 / 20,705 | 0 / 98 | 3 SAT; 6,8 UNSAT | 3 SAT; 1 UNSAT | SAT(7,0); neighbors UNSAT |
| 99 | 3 | 4,134 | 33,005 | 12,201 | 3,692 / 20,705 | 0 / 99 | 3 SAT; 6,8 UNSAT | 3 SAT; 1 UNSAT | SAT(7,0); neighbors UNSAT |
| 100 | 1 | 4,135 | 33,006 | 12,201 | 3,692 / 20,705 | 0 / 100 | 3 SAT; 6,8 UNSAT | 3 SAT; 1 UNSAT | SAT(7,0); neighbors UNSAT |
| 101 | 4 | 4,136 | 33,027 | 12,221 | 3,692 / 20,705 | 0 / 101 | 3 SAT; 6,8 UNSAT | 3 SAT; 1 UNSAT | SAT(7,0); neighbors UNSAT |
| 102 | 56 | 4,137 | 33,073 | 12,266 | 3,692 / 20,705 | 0 / 102 | 3 SAT; 6,8 UNSAT | 3 SAT; 1 UNSAT | SAT(7,0); neighbors UNSAT |
| 103 | 0 | 4,138 | 33,093 | 12,285 | 3,692 / 20,705 | 0 / 103 | 3 SAT; 6,8 UNSAT | 3 SAT; 1 UNSAT | SAT(7,0); neighbors UNSAT |
| 104 | 60 | 4,139 | 33,099 | 12,290 | 3,692 / 20,705 | 0 / 104 | 3 SAT; 6,8 UNSAT | 3 SAT; 1 UNSAT | SAT(7,0); neighbors UNSAT |
| 111 | 632 | 4,146 | 33,268 | 12,452 | 3,692 / 20,705 | 0 / 111 | 3 SAT; 6,8 UNSAT | 3 SAT; 1 UNSAT | SAT(7,0); neighbors UNSAT |
| 126 | 9219 | 4,161 | 33,613 | 12,782 | 3,692 / 20,705 | 0 / 126 | 3 SAT; 6,8 UNSAT | 3 SAT; 1 UNSAT | SAT(7,0); neighbors UNSAT |

Representative tuple map: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. Target8 checks: 10. `control_audit.json` records every trial, model count and status.

### 3.3 Regression semantic controls (`control_audit.py`)

The same fresh-block semantic check was rerun for target9 (tracked round41 main) and targets10..18 across all ten m values, using fresh bounds x=8..17 and y=1..10; only the matching cardinality pair is accepted, with neighbors rejected and exact model counts on accepted trials. This verifies that adding target8 did not alter target9..18 behaviour.

| target | x bound | y bound | x SAT counts vs UNSAT neighbors | y SAT counts vs UNSAT neighbors | joint accepted | x trials / y trials / joint trials per m | checks |
|---:|---:|---:|---|---|---|---|---:|
| 9 | 8 | 1 | 8 SAT; 7,9 UNSAT | 1 SAT; 0/2 UNSAT | only (8,1) | 9 / 9 / 10 | 10 |
| 10 | 9 | 2 | 9 SAT; 8,10 UNSAT | 2 SAT; 1/3 UNSAT | only (9,2) | 9 / 9 / 10 | 10 |
| 11 | 10 | 3 | 10 SAT; 9,11 UNSAT | 3 SAT; 2/4 UNSAT | only (10,3) | 9 / 9 / 10 | 10 |
| 12 | 11 | 4 | 11 SAT; 10,12 UNSAT | 4 SAT; 3/5 UNSAT | only (11,4) | 9 / 9 / 10 | 10 |
| 13 | 12 | 5 | 12 SAT; 11,13 UNSAT | 5 SAT; 4/6 UNSAT | only (12,5) | 9 / 9 / 10 | 10 |
| 14 | 13 | 6 | 13 SAT; 12,14 UNSAT | 6 SAT; 5/7 UNSAT | only (13,6) | 9 / 9 / 10 | 10 |
| 15 | 14 | 7 | 14 SAT; 13,15 UNSAT | 7 SAT; 6/8 UNSAT | only (14,7) | 9 / 9 / 10 | 10 |
| 16 | 15 | 8 | 15 SAT; 14,16 UNSAT | 8 SAT; 7/9 UNSAT | only (15,8) | 9 / 9 / 10 | 10 |
| 17 | 16 | 9 | 16 SAT; 15,17 UNSAT | 9 SAT; 8/10 UNSAT | only (16,9) | 9 / 9 / 10 | 10 |
| 18 | 17 | 10 | 17 SAT; 16,18 UNSAT | 10 SAT; 9/11 UNSAT | only (17,10) | 9 / 9 / 10 | 10 |

Fresh x blocks for targets8..18 (bounds7..17) all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content: **55/55 pairs differ**.

### 3.4 Satisfiability positive control and forced known witness

- Target24 idx7890 (`meta nv=5060, clauses=36,534, m=101`): Cadical195 SAT in 2.0735 s with 4,566 conflicts; decoded P,N both size24, disjoint. Accepted by tracked round28 `verify_found.py` (sha256 `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`); decoded artifacts `control_a24_idx7890_decoded.json`, `control_a24_idx7890_verify_input.json`; log `control_verify.log`.
- Tracked round25 a24 FOUND witness forced through x/y projections is SAT and its decoded projection equals the tracked P,N sets exactly.
- Target8 forced-projection test not performed because no a8 SAT witness is known or expected; recorded as `target8_forced_projection.available=false`. Total controls: **187 OK**, 740.9500 s.

### 3.5 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)

- Elapsed 31.22 s. Geometry equal to tracked round23/24/25 `geom.txt` in order: true.
- Tracked round23 tuple-map ledger SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: contiguous idx0..16806; found=0, capped=0, exactCalls=0 every row; crossers mismatches0; nodes sum 13,200,615,552; Dleaves sum 161,532; sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}; matches tracked results summary.
- Crossers mismatches0 vs tracked round24 a21, round24 a22 and round25 a23 ledgers; round25 audit regression matched_count13 mismatches0.
- Per-tuple checks all passed: crossers pairwise skew; line0 crossings at points0..7 with1,13,19 at0,1,2; |Z0|=56; C12 identity skew-to-line0-and-all-crossers; C12 avoids Z0/line0; exactly7 positive candidates at each Z0 point; exactly7 x candidates at each outside point; y incidences over outside points = 8*m per tuple.
- m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`. Outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples.

### 3.6 Preflight (`preflight_round42.py`)

Fresh PySAT mtotalizer reference totals: x bound7 on343 literals `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound0 on m literals `top_id=4035+m`:

| m | rep idx | base_nv | ystart | y aux | y clauses | top nv |
|---:|---:|---:|---:|---:|---:|---:|
| 96 | 16 | 4,131 | 4,036 | 0 | 96 | 4,131 |
| 98 | 8 | 4,133 | 4,036 | 0 | 98 | 4,133 |
| 99 | 3 | 4,134 | 4,036 | 0 | 99 | 4,134 |
| 100 | 1 | 4,135 | 4,036 | 0 | 100 | 4,135 |
| 101 | 4 | 4,136 | 4,036 | 0 | 101 | 4,136 |
| 102 | 56 | 4,137 | 4,036 | 0 | 102 | 4,137 |
| 103 | 0 | 4,138 | 4,036 | 0 | 103 | 4,138 |
| 104 | 60 | 4,139 | 4,036 | 0 | 104 | 4,139 |
| 111 | 632 | 4,146 | 4,036 | 0 | 111 | 4,146 |
| 126 | 9219 | 4,161 | 4,036 | 0 | 126 | 4,161 |

Deterministic pre-run CNF snapshot: 76 rows, indices 0,263,...,16569 plus special representative/sample indices; combined SHA256 of ordered row hashes `7694147e11eb16ef2d1ffb731baa34aefa2a0723c5633a99740b4dac87b3fc5c`. Preflight source hashes recorded `{"encode.py": "fb5d76c794604360a2131659ccfbed6e5da3fab7d8e417fc1e3ee12b6eba36eb", "run_all.py": "8a00d476477287b097801f85413c33b710de42eeb7aa5c9761a811f581433990", "preflight_round42.py": "866fcfd6765679c9548c68a31144e1db13a7882310bb97fd47f83277e6342337", "drat-trim.c": "78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d"}`; elapsed 18.22 s.

## 4. Proof run, integrity and certificate rechecks

### 4.1 Provenance and timing

- **Attempt 1** (interrupted): detached PowerShell `Start-Process`, Python parent PID33384, started **2026-12-28 07:52:59 JST**, workers12, chunk300. It wrote 39 PROGRESS lines in `full/run_full_attempt1.log` (no END line, no run summary, stderr `full/run_full_attempt1.err.log` 0 bytes) and committed **984 UNSAT_VERIFIED rows** before the parent vanished around **2026-12-28 07:54:37 JST**. Cause of the parent's termination was not captured; there was no Python traceback. Twelve orphaned spawn workers (parent PID33384) were explicitly stopped; stale `full/tmp` removed.
- **Attempt 2** (resumed, final ledger): launched detached via WMI `Win32_Process.Create` at **2026-12-28 07:58:22 JST** as `run_all.py --resume` with **12 workers**, **chunk-size300**, progress-every25. Actual Python PID **29864** (launcher cmd PID8840). Log starts `resume: 984 verified rows already present (results compacted)`; ROUND42 start line `ROUND42 FULL RUN start=0 end=16807 todo=15823 workers=12 chunk_size=300 time=2026-12-28 07:58:22`. Ended `ROUND42 FULL RUN END {"todo": 15823, "verified_this_run": 15823, "bad_attempts":...`; summary `full/run_summary_20261228_084217.json`.
- Resumed segment elapsed **2635.2142 s = 43.92 min** for 15,823 verified rows, average 6.00 rows/s; 633 PROGRESS lines; 53 chunks planned; observed pool generations up to **53**; stored xz 54,246,504 B / raw 268,337,937 B in this segment; bad_attempts0, still_missing0; no ALERT/CHUNK/RETRY/EXCEPTION lines; stderr0 bytes. The host was shared; throughput varied with contention and the run tree was raised to High priority during the resumed segment. Timings are wall-clock on that host and do not affect verification statuses.
- Actual end wall time derived from start+elapsed: **2026-12-28 08:42:17 JST** approximately. Total final rows: 984 retained + 15,823 resumed = **16,807**. Final stored proof totals from full integrity sweep: 57,573,800 B xz, 284,763,604 B raw.
- Pilot before full launch: single worker idx0, raw 12,073 B, xz 2,576 B, elapsed 2.8010 s, verified_this_run1, bad_attempts0, summary `full/run_summary_20261228_075242.json`. The proof-tail bug and fix are described in section 4.2.

### 4.2 Runner details and target8 proof-log protocol

- Each worker builds `encode.build_instance(8, idx, 'mtotalizer')`, runs `Cadical195(bootstrap_with=clauses, with_proof=True)`. A SAT result would write `ALERT_SAT_idx*.json` and status SAT_UNEXPECTED; none occurred. UNSAT traces are split into additions (lines not starting `d `) and deletions. Target8 proofs are mostly unit-propagation refutations and CaDiCaL may append cleanup deletions after the empty clause; the additions-only list must end with `0`, and deletions are dropped entirely. The stored `.xz` is the xz-6 compression of addition lines only.
- CaDiCaL raw trace stats over all rows: total 43,129,191 lines = 32,011,011 additions + 11,118,180 deletions; stored/verified trace has only the additions. Every row reports status UNSAT_VERIFIED, proof_mode deletion_free, drat_status VERIFIED, drat_exit0.
- An earlier single-worker pilot under the round41-tail assertion raised `ALERT_EXCEPTION_idx00000` (`AssertionError((0, ['d -4138 0']))`); the alert file and failed summary were removed after the assertion was generalized to the additions-only tail. The fixed pilot then verified idx0 (raw12,073 B, xz2,576 B). This is recorded here for transparency; it was not a solver or checker failure.

### 4.3 Stored-artifact integrity (`summarize.py`)

- Validated all 16,807 rows, statuses, drat statuses/exits, modes; sorted ledger written; every proof xz re-read, xz SHA256 recomputed, decompressed, raw length/SHA256 recomputed, ascii ending exactly `0`, no line starting `d `, addition-line count matched, exact path `full/proofs/a8_idx%05d.additions.drat.xz`, directory compared to expected set.
- Result: **checked 16,807, bad 0**, all xz and raw hashes match, total xz 57,573,800 B, total raw 284,763,604 B, proof files 16,807, unexpected []. `results_sorted.tsv` SHA256 `b45d9b9126f29f6c3ac064e83a150850ecb8ccee804be681ce901d4c0a4314ec`; `results.tsv` SHA256 `50bc865f6b4ffffa451994ded8c8b77fdea2fc8bbebdf8e9250ba1f12ed2bb94`; summary `full/results_summary_all.json` SHA256 `7cb8e0bf3df1ac6e0eb9a0b4d9d363092a3847a3140f11ca7b244fdd52999753` (artifact integrity elapsed 92.26 s).

### 4.4 Fresh drat-trim recheck sample (`reverify_sample.py`)

- Selected 214 indices: every 100th index across 0..16806 plus preflight special/representative indices and top10 xz/solve/conflicts/drat-time entries. Each regenerated the target8 CNF from `encode.py`, compared SHA256 to worker `cnf_sha256`, checked stored xz SHA256, decompressed raw SHA256 and terminating `0`, then ran a fresh drat-trim process on regenerated CNF + stored proof. Result: **214/214 VERIFIED, bad 0, 17.0 s**; details `full/reverify_sample.json` SHA256 `6132bc01d859b3aca5a1cc1e965595ce7098685fba886e18982db387ad46f7bf`.

### 4.5 Metadata postaudit (`postaudit_round42.py`)

- All 16,807 rows: crossers match tuple map; m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations (x aux3692/clauses20705; y aux0/clauses m); proof paths `full/proofs/a8_idx%05d.additions.drat.xz`; all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT-core counts recorded nonnegative; raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: rows 16,807 OK, snapshot 76/76, errors 0, pattern mismatches 0, snapshot mismatches 0; 0.52 s; RAT-positive rows 0.

### 4.6 Proof checker provenance

- `drat-trim.c` SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d` equals tracked round41 copy and tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`).
- Compiled locally with GCC 15.2.0: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `bf310ae5613aa258a4492cd05ab24400e1f54cf53dc615018a9c6a793f3205e5`. Binary SHA256 may differ from earlier scratch builds because builds are path/toolchain-dependent; correctness is evidenced by every `s VERIFIED` output.

### 4.7 Top rows by timing/size

- Top solve seconds: (5374, 0.2912, 1, 3796); (3486, 0.29, 1, 3412); (3597, 0.2797, 1, 3068); (5237, 0.2756, 1, 3480); (5211, 0.2748, 1, 3892)
- Top drat-trim seconds: (5241, 4.223, 5352); (5228, 3.606, 2764); (5230, 3.558, 3520); (5238, 3.452, 2980); (5261, 3.452, 2304)
- Largest stored xz proof bytes: (8394, 7180, 1, 0.0031); (15118, 7156, 1, 0.003); (9742, 7152, 1, 0.0028); (2568, 6976, 1, 0.0043); (6008, 6928, 1, 0.0036)
- Most conflicts: (0, 1, 0.0031, 2576); (1, 1, 0.003, 2776); (2, 1, 0.003, 3536); (3, 1, 0.0027, 2512); (4, 1, 0.0032, 3736)

## 5. Scope and residual trust

**What is certified.** For each of the 16,807 tuples, the exact target8 CNF listed by `encode.py` is UNSAT by a CaDiCaL195 proof checked independently by drat-trim, with stored traces deletion-free additions-only and every proof freshly checked at row time plus integrity/sample rechecks.

**What bridges to mathematics.** (i) Tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target8 models and normalized partial-spread trades of size8 (section 2); (iii) tuple map/geometry audited on all16,807; (iv) PySAT mtotalizer semantics checked against fresh blocks and SAT/UNSAT boundary tests across all ten m for target8 and regression targets, plus a24 positive controls. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized.

**What follows.** Conditional on that base, no normalized partial-spread trade with a=8 exists. Together with the already tracked DRAT results for a9..a23, this extends machine-checked DRAT coverage to a8..a23. It does not change the existing conditional minimum trade size (a24 example), does not reprove round23's backtracking certificate or prior rounds' DRAT results, and does not address nonpartial/asymmetric trades, fixed-Y0/new-2cover questions, or Q9.1. Proof bodies are retained only in scratch pending root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 6. Artifact hashes at render time

| artifact | SHA256 |
|---|---|
| `encode.py` | `fb5d76c794604360a2131659ccfbed6e5da3fab7d8e417fc1e3ee12b6eba36eb` |
| `run_all.py` | `8a00d476477287b097801f85413c33b710de42eeb7aa5c9761a811f581433990` |
| `summarize.py` | `6addb150c9d778bd05a73099472e9dec241975a0deee63896bc997f7e22029c9` |
| `reverify_sample.py` | `c14242fa92a4089e8e224aeca0a1f8d077c0e85aafea8fd04866342acb9db22a` |
| `postaudit_round42.py` | `f4c9ef90cf30650e8bcaabb9dc38a58e2e1ed6033d9e2e2335ef53b50d79922b` |
| `preflight_round42.py` | `866fcfd6765679c9548c68a31144e1db13a7882310bb97fd47f83277e6342337` |
| `control_audit.py` | `b7fb39a544b7936dc436b37182c26a17675f3697932184b9015daea97bbd0c45` |
| `audit_tuples.py` | `35d1bedb6b8ff3e5359a55c75b9f25411b1d6bdad96d1f83b00ff892033d0c81` |
| `render_reports_round42.py` | `b5102913e1931d75e3c7c1f1c9427e16c51824aed02820b823cce4e141c83ccf` |
| `verify_found.py` | `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019` |
| `common.py` | `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048` |
| `drat-trim.c` | `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d` |
| `drat-trim.exe` | `bf310ae5613aa258a4492cd05ab24400e1f54cf53dc615018a9c6a793f3205e5` |
| `full/results_sorted.tsv` | `b45d9b9126f29f6c3ac064e83a150850ecb8ccee804be681ce901d4c0a4314ec` |
| `full/results.tsv` | `50bc865f6b4ffffa451994ded8c8b77fdea2fc8bbebdf8e9250ba1f12ed2bb94` |
| `full/results_summary_all.json` | `7cb8e0bf3df1ac6e0eb9a0b4d9d363092a3847a3140f11ca7b244fdd52999753` |
| `full/reverify_sample.json` | `6132bc01d859b3aca5a1cc1e965595ce7098685fba886e18982db387ad46f7bf` |
| `control_audit.json` | `3f72b4296f9cdb972294755693f12c225bf1b7523a44d5c0184037b5e452d8c4` |
| `preflight_round42.json` | `0abe1b057c4ee023a7a4f34542cddce21d3da980af643486636218b5160362a8` |
| `postaudit_round42.json` | `9e3d3047af3e9c7618c159bf92c64182a24e0dbd1ef69a178ccc57fb75b6e76b` |
| `audit_tuples.json` | `4ec26146c672d7daa19b6121e49930e06f071ee2dbb45e82068f3b1e210c9bac` |
| `full/run_full.log` | `584ad191a7d5e5a80c266d0355cbce715beab2a93c29b29026f3d80a9a79e90c` |
| `full/run_full_attempt1.log` | `00bf480923878c0e948363db7476b18aef54f227a854d1b4ee2f118aa8215ee1` |
| `full/run_provenance.json` | `5e857441a2b40edb1390d04b1ddc510d0c9a6d63eebae9ac849f95fb61a07b23` |

_Rendered 2026-12-28 08:45:39 from final audited artifacts in 0.22 s._
