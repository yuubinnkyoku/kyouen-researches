# Round29 report: machine-checked DRAT for all 16,807 target20 partial-spread tuple encodings

## 1. Result

For **all 16,807** normalized crosser tuples `idx=0..16806` (the same tuple ordering as tracked rounds23-28), the fixed-tuple direct CNF for target **a=20** with exact x-cardinality bound **a−1=19** over the 343 lines skew to line0 and exact y-cardinality bound **a−8=12** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.

| metric | total | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve seconds | 2841.9577 | 0.1691 | 0.1494 | 0.0472 | 20.6989 |
| drat-trim seconds | 6347.1640 | 0.3777 | 0.3610 | 0.1670 | 20.7120 |
| conflicts | 21,360,461 | 1270.9 | 1156.0 | 327.0 | 206370.0 |
| decisions | 25,265,247 | 1503.3 | 1378.0 | 370.0 | 241820.0 |
| propagations | 5,768,525,966 | 343221.6 | 299538.0 | 78314.0 | 30576597.0 |
| restarts | 301,689 | 18.0 | 14.0 | 0.0 | 3844.0 |
| proof total lines | 144,815,857 | 8616.4 | 6592.0 | 1698.0 | 552094.0 |
| proof addition lines | 67,671,535 | 4026.4 | 3203.0 | 1030.0 | 268437.0 |
| proof deletion lines | 77,144,322 | 4590.0 | 3321.0 | 554.0 | 283657.0 |
| raw proof bytes | 1,552,777,605 | 92388.7 | 74147.0 | 28957.0 | 18333297.0 |
| xz proof bytes | 368,503,436 | 21925.6 | 18416.0 | 7460.0 | 3839928.0 |
| drat core clauses | 51,370,564 | 3056.5 | 3013.0 | 1565.0 | 13204.0 |
| drat core lemmas | 15,932,509 | 948.0 | 824.0 | 190.0 | 169236.0 |
| drat lemmas | 67,688,342 | 4027.4 | 3204.0 | 1031.0 | 268438.0 |
| drat resolution steps | 631,496,892 | 37573.4 | 32080.0 | 7458.0 | 7491314.0 |
| drat RAT lemmas in core | 0 | 0.0 | 0.0 | 0.0 | 0.0 |
| drat redundant literals | 9,786,103 | 582.3 | 467.0 | 63.0 | 125238.0 |
| worker wall seconds | 19069.6894 | 1.1346 | 0.9622 | 0.5393 | 60.9138 |

Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **368,503,436 bytes (351.43 MiB)** raw 1,552,777,605 bytes (1480.84 MiB).

### Hardest tuples

| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |
|---:|---|---|
| 1 | idx9219: 3,839,928 B, 206,370 conflicts, 20.6989 s | idx9219: 20.6989 s, 206,370 conflicts, 3,839,928 B |
| 2 | idx2900: 234,604 B, 6,737 conflicts, 1.4087 s | idx1294: 1.7855 s, 6,898 conflicts, 205,888 B |
| 3 | idx11434: 234,244 B, 8,190 conflicts, 1.3306 s | idx6239: 1.7394 s, 6,770 conflicts, 211,292 B |
| 4 | idx6086: 233,348 B, 7,286 conflicts, 1.4651 s | idx1941: 1.7301 s, 5,928 conflicts, 207,792 B |
| 5 | idx12748: 232,956 B, 7,735 conflicts, 1.3826 s | idx3602: 1.7196 s, 7,054 conflicts, 213,176 B |

idx9219 (m=126, the unique m=126 tuple) accounts for 1.04% of stored xz bytes and 20.7 s of the 2842.0 s solve total; excluding it the next largest solve is 1.7855 s and next largest xz is 234,604 B.

### Distributions

- m=|C12| -> tuples: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`
- nv -> tuples: `{"4985": 504, "5003": 2016, "5014": 3864, "5051": 5292, "5060": 3402, "5069": 672, "5078": 504, "5087": 504, "5152": 48, "5317": 1}`
- proof_mode: `{'deletion_free': 16807}`; drat_status: `{'VERIFIED': 16807}`; drat_exit: `{'0': 16807}`; status: `{'UNSAT_VERIFIED': 16807}`

## 2. Target20 encoding and why it corresponds to a=20 trades

The geometry is W(3,7) with 400 points, 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-28. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and ranges over ten values.

Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.

Clauses of `encode.build_instance(20, idx)`:

| id | constraint | role |
|---|---|---|
| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |
| B | fresh `CardEnc.equals(x_1..x_343, bound=19, top_id=343, mtotalizer)` | exact x count a−1=19 |
| C | for each p outside line0∪Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit ¬x_l |
| D | `¬x_l ∨ ¬y_l` for each l in C12 | P and N disjoint |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=12, top_id=4035+m, mtotalizer)` | exact y count a−8=12 (redundant consequence of A-D, kept as propagation aid) |

With P={line0}∪{l∈Skew0:x_l} and N=K∪{l∈C12:y_l}, B and E give |P|=1+19=20 and |N|=8+12=20. Conversely a normalized partial-spread trade (P0=line0, 20 lines each side, N crossing line0 exactly on K) has 19 lines of P besides line0, all in Skew0; those meeting Z0 cover each of its 56 points exactly once, and equal point incidence forces the C-side remaining lines D⊂C12 and N_extra⊂C12\D to be pairwise skew, disjoint and exact partitions, satisfying A-D (and E). This is the general direct-selection correspondence proved in prior round reports with parameter a; for a=20 the NUMBERS simplify to k C-covers and 12 N-extra lines, identical to round23's general decomposition. As in round28, the equivalence is a paper proof plus finite audits/controls on the actual target20 CNF, not a proof-assistant formalization.

## 3. Controls, semantic tests and independent audits

### 3.1 Encoder regressions (control_audit.py)

- target23 and target24 clauses and metadata byte-identical to the tracked round27 encoder on idx0,1,100,7890,16806; target22 byte-identical to tracked round28 encoder on the same samples.
- `encode.build_instance(20, idx)` succeeds on all representative tuples and the full run covers all 16,807 indices.

### 3.2 Target20 cardinality blocks and semantics across all ten m values

Representative tracked tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. For each m the target20 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=19)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=12)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 19 is SAT with model x-count 19; every one of 3 selections of size 18 and 3 of size20 is UNSAT. On the extracted y block: 3 selections of size12 are SAT with model count12; 3 of size11 and 3 of size13 are UNSAT. On the joint x+y blocks, pairs (19,12) in two selection patterns are SAT with exact model counts (19,12); (18,12),(20,12),(19,11),(19,13) in two patterns are UNSAT. Base clauses A,C,D are identical across targets20,22,23,24 for each tuple while x/y blocks differ from target23. Total **30 controls** (timing 39.04 s).

| m | idx | nv | clauses | base clauses | x aux (3692) / x clauses (20722) | y aux | y clauses | x19/y12 | x18,20 / y11,13 |
|---:|---:|---:|---:|---:|---|---:|---:|---|---|
| 96 | 16 | 4985 | 36,020 | 12,116 | 3692 / 20722 | 854 | 3182 | SAT | UNSAT |
| 98 | 8 | 5003 | 36,116 | 12,146 | 3692 / 20722 | 870 | 3248 | SAT | UNSAT |
| 99 | 3 | 5014 | 36,206 | 12,201 | 3692 / 20722 | 880 | 3283 | SAT | UNSAT |
| 100 | 1 | 5051 | 36,506 | 12,201 | 3692 / 20722 | 916 | 3583 | SAT | UNSAT |
| 101 | 4 | 5060 | 36,559 | 12,221 | 3692 / 20722 | 924 | 3616 | SAT | UNSAT |
| 102 | 56 | 5069 | 36,646 | 12,266 | 3692 / 20722 | 932 | 3658 | SAT | UNSAT |
| 103 | 0 | 5078 | 36,698 | 12,285 | 3692 / 20722 | 940 | 3691 | SAT | UNSAT |
| 104 | 60 | 5087 | 36,736 | 12,290 | 3692 / 20722 | 948 | 3724 | SAT | UNSAT |
| 111 | 632 | 5152 | 37,145 | 12,452 | 3692 / 20722 | 1006 | 3971 | SAT | UNSAT |
| 126 | 9219 | 5317 | 38,356 | 12,782 | 3692 / 20722 | 1156 | 4852 | SAT | UNSAT |

| m | idx | crossers | target20 nv | nclauses | base clauses | base identical targets20/22/23/24 |
|---:|---:|---|---:|---:|---:|---|
| 96 | 16 | [1, 13, 19, 22, 29, 36, 45, 52] | 4985 | 36,020 | 12,116 | yes |
| 98 | 8 | [1, 13, 19, 22, 29, 36, 44, 51] | 5003 | 36,116 | 12,146 | yes |
| 99 | 3 | [1, 13, 19, 22, 29, 36, 43, 53] | 5014 | 36,206 | 12,201 | yes |
| 100 | 1 | [1, 13, 19, 22, 29, 36, 43, 51] | 5051 | 36,506 | 12,201 | yes |
| 101 | 4 | [1, 13, 19, 22, 29, 36, 43, 54] | 5060 | 36,559 | 12,221 | yes |
| 102 | 56 | [1, 13, 19, 22, 29, 37, 44, 50] | 5069 | 36,646 | 12,266 | yes |
| 103 | 0 | [1, 13, 19, 22, 29, 36, 43, 50] | 5078 | 36,698 | 12,285 | yes |
| 104 | 60 | [1, 13, 19, 22, 29, 37, 44, 54] | 5087 | 36,736 | 12,290 | yes |
| 111 | 632 | [1, 13, 19, 22, 30, 41, 49, 52] | 5152 | 37,145 | 12,452 | yes |
| 126 | 9219 | [1, 13, 19, 25, 34, 42, 44, 50] | 5317 | 38,356 | 12,782 | yes |

### 3.3 a24 positive control

Target24 idx7890 (m=101, nv5060, 36534 clauses) solved SAT with 4,566 conflicts, 5,518 decisions, 1,040,720 propagations, 66 restarts (0.5256 s). Decoded P24 = `0, 64, 91, 95, 144, 148, 159, 168, 170, 176, 192, 225, 241, 268, 281, 291, 308, 313, 337, 352, 365, 374, 383, 391`; N24 = `1, 13, 19, 25, 31, 36, 43, 51, 70, 88, 151, 161, 163, 173, 178, 227, 270, 282, 306, 315, 355, 370, 373, 381`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence histogram {0:208,1:192}, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets.

### 3.4 Tuple/geometry audit (audit_tuples.py, all 16,807 tuples)

- Geometry equals tracked round23/24/25 `geom.txt` in line order.
- Authoritative a20 ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sound-mix sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}.
- `crossers_for_idx(idx)` mismatches **0** against round23 a20 progress_final, round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok/mismatches=[].
- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m. m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- Positive-candidate r distribution `{"1": 2239488, "2": 1306368, "3": 435456, "4": 90720, "5": 12096, "6": 1008, "7": 48, "8": 1}`; outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples (these yield the unit ¬x clauses of C).

### 3.5 Preflight (preflight_round29.py)

Fresh PySAT mtotalizer reference totals: x bound19 on343 lits `top_id=343`: aux3692, clauses20722, xtop4035. For each m, y bound12 on m lits `top_id=4035+m`:

| m | y literals range | base_nv | y aux | y clauses | nv |
|---:|---|---:|---:|---:|---:|
| 96 | 4036..4131 | 4131 | 854 | 3182 | 4985 |
| 98 | 4036..4133 | 4133 | 870 | 3248 | 5003 |
| 99 | 4036..4134 | 4134 | 880 | 3283 | 5014 |
| 100 | 4036..4135 | 4135 | 916 | 3583 | 5051 |
| 101 | 4036..4136 | 4136 | 924 | 3616 | 5060 |
| 102 | 4036..4137 | 4137 | 932 | 3658 | 5069 |
| 103 | 4036..4138 | 4138 | 940 | 3691 | 5078 |
| 104 | 4036..4139 | 4139 | 948 | 3724 | 5087 |
| 111 | 4036..4146 | 4146 | 1006 | 3971 | 5152 |
| 126 | 4036..4161 | 4161 | 1156 | 4852 | 5317 |

A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `bebb1071281e476e598cddc108c35f5212acf7d2e09ece1311f4716875ccb17b`.

## 4. Full-run execution and provenance

Runner `run_all.py` (generalized from tracked round28): each worker builds `encode.build_instance(20, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.

- Detached full run PID **31880**, launched 2026-12-27 18:30:39 JST; finished 18:59:23 JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average 25 tasks per worker lifetime, max 25 for full chunks), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_20261227_185923.json`: `{"todo": 16807, "verified_this_run": 16807, "bad_attempts": 0, "bad_rows_count": 0, "still_missing": [], "still_missing_count": 0, "elapsed_s": 1724.4976975917816, "workers": 12, "chunk_size": 300, "stored_xz_bytes_this_run": 368503436, "raw_bytes_this_run": 1552777605}`.
- Run log `full/run_full.log`: start line + 673 progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0.
- Timing was solo for the proof run (only short single-core control/preflight/audit work overlapped early; stopwatch wall durations include that host load), whereas solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed 1724.50 s, mean throughput 9.75 rows/s, runner arithmetic sum of solve_s 2841.96 s and drat trims 6347.16 s aggregated across parallel workers.
- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 94,501 B xz 23,936 B) preceded and is superseded by the full run; `full/results.tsv` was reopened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.

## 5. Post-run integrity

1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total 368,503,436 B, raw total 1,552,777,605 B, proof files 16807, unexpected []. `results_sorted.tsv` SHA256 `eecfa0d1498fa0e4018b98d527f646005979bb4b3fc270b2ebdaf18d11fd1856`. Summary `full/results_summary_all.json`.
2. **reverify_sample.py**: selects 203 indices = every 100th index over the full range (169) plus 0,1,7855,7873,7874,7886,7890,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target20 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **203/203 VERIFIED, bad 0, 86.21 s**; details `full/reverify_sample.json`.
3. **postaudit_round29.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a20_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core0, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, 0.31 s.
4. **RAT core**: sum of `drat_rat_core` = 0; positive rows 0. Every verified core is RUP-only.

## 6. drat-trim provenance and pilot smoke

- Source copied from tracked round28 `drat-trim.c`, SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, equal to tracked round27 and tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`).
- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `b75ce541d424dff0764924e5ed4349de52912f31f71d3b08b404bbed57226178`. Its hash differs from round27/round28 scratch builds of the same source/flags, as expected for path/toolchain-dependent builds; correctness is evidenced by the checker's `s VERIFIED` outputs on the tracked round27 pilot and all 16,807 target20 proofs + fresh sample.
- Pilot smoke `drat_trim_round27_pilot.log`: tracked round27 `a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat` parsed 5078 vars/36672 clauses, core 2971 clauses/748 lemmas/27616 resolution steps, 0 RAT lemmas, `s VERIFIED`, exit0, 0.150 s. The tracked round27 pilot CNF has the same target23 structural shape as round28, not target20; it is only a checker smoke test.

## 7. Trusted base and scope

What is certified: for each of the 16,807 tuples, the exact target20 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round23 WLOG normalization and a20 exhaustive sound-mix certificate; (ii) the direct-selection correspondence between target20 models and normalized partial-spread trades of size20; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=20 exists, conditional on this base. This round does not address nonpartial/asymmetric trades, a≥24 (apart from the a24 SAT control), or a reproof of tracked a21/a22/a23 results; it supplies the a20 machine-checked DRAT leg. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 8. Scratch artifacts and SHA256

- `encode.py`: `90a636ef8aba48ca92fe5914520045a6f61dad82d7c8b28d6167a9dd910a9cec`
- `run_all.py`: `94ebc1f35d36134b9b39294ade6405a174c7d84d87fd9a97e0e9fbbeeb026251`
- `summarize.py`: `bf2217defe9952168c5d46f9a95f7dd1aa78c08d9cae6de6f985afecfae492e5`
- `reverify_sample.py`: `a1f470eb9eec3cac21d7414dbb559fad8bd536592eea8e311913d6b11cb7b24f`
- `postaudit_round29.py`: `20c85e2a1bc2d8aa676093c070fbc867437d43c99bcb50e6ea26332dd28d3eff`
- `preflight_round29.py`: `5853ee262abb3913fcb647fff194dc5397b9d7a252cb2ea86206ae9f345e3820`
- `control_audit.py`: `696e416ce6396650a79d639367969daf2ba512ebe0751e9171e91354cb1f484f`
- `audit_tuples.py`: `4c9a12e9608bf1a386e425104bf8948bb490cae0734c0d6b791625ae5de68c6c`
- `render_reports_round29.py`: `20c860af44a8b26ab3e4b9ac8eb9c8b8b987a2a144ebceea35b822a591f9e315`
- `drat-trim.c`: `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `lrat-check.c`: `6283834a55a39b2b879ee18e7542ad3e969eba564eee5e4ec28cdf39d68a95d0`
- `verify_found.py`: `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `common.py`: `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `drat-trim.exe` (compiled): `b75ce541d424dff0764924e5ed4349de52912f31f71d3b08b404bbed57226178`
- `full/results_sorted.tsv`: `eecfa0d1498fa0e4018b98d527f646005979bb4b3fc270b2ebdaf18d11fd1856`
- `full/results.tsv`: `66b26c0abdef0b651fd03cc59fb04a9c913ee484d9bf58e1c4abd8f58097af7e`
- `full/results_summary_all.json`: `9f821c8cb63916dcc3e562a6d5cbffe077d2e564d210f716a0ffd31bce69762c`
- `full/reverify_sample.json`: `74e91277fd9dc6d03ab4b02057ef567c56ef26554d5e095607b89a5aa76e16e0`
- `full/run_full.log`: `533c7a8192f049f2ca796d347ff3e3bfcc40f6fcf01184fc2374e3a89a79b429`; `run_summary_20261227_185923.json`: `134efb9ec437aa4dc184dbe60c2a3ecd30edb468f80bb7f71b8490e5cd34725c`
- `postaudit_round29.json`: `a3fa2de031a9138c417c3fbf8f12e19ba31b9e3b821911bb0e20606be824e8da`; `control_audit.json`: `d12aba91ca6312424a12eb31b986ee825356aac626dd73d9bed6b909a37078e7`; `audit_tuples.json`: `3e63a7c756f7594eda6ebc01a335131cbfb769d76c7258d03f7b3b1f5b288fe0`; `preflight_round29.json`: `0bae7e2eefbd4f7bdbffbcd9c8af966b75b1db660fa4ff4adb2badb58ae0a4ab`

