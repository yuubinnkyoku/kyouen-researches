# Round32 report: machine-checked DRAT for all 16,807 target18 partial-spread tuple encodings

## 1. Result

For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-31), the fixed-tuple direct CNF for target **a=18** with exact x-cardinality bound **a-1=17** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=10** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.

| metric | total | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve seconds | 2918.7584 | 0.1737 | 0.1514 | 0.0322 | 17.2346 |
| drat-trim seconds | 7031.2380 | 0.4184 | 0.3850 | 0.1810 | 12.7910 |
| conflicts | 20,737,312 | 1233.8 | 1105.0 | 265.0 | 162863.0 |
| decisions | 24,997,656 | 1487.3 | 1352.0 | 317.0 | 198307.0 |
| propagations | 5,620,365,868 | 334406.3 | 288135.0 | 67277.0 | 27697905.0 |
| restarts | 332,601 | 19.8 | 15.0 | 0.0 | 4369.0 |
| proof total lines | 309,646,079 | 18423.6 | 16546.0 | 1571.0 | 452820.0 |
| proof addition lines | 149,853,179 | 8916.1 | 8219.0 | 1055.0 | 219583.0 |
| proof deletion lines | 159,792,900 | 9507.5 | 8273.0 | 355.0 | 233237.0 |
| raw proof bytes | 2,987,919,130 | 177778.3 | 161637.0 | 16395.0 | 12561707.0 |
| xz proof bytes | 497,138,896 | 29579.3 | 26284.0 | 4280.0 | 2647160.0 |
| drat core clauses | 51,178,709 | 3045.1 | 2990.0 | 1539.0 | 13236.0 |
| drat core lemmas | 15,758,028 | 937.6 | 800.0 | 188.0 | 125940.0 |
| drat lemmas | 149,869,986 | 8917.1 | 8220.0 | 1056.0 | 219584.0 |
| drat resolution steps | 622,050,065 | 37011.4 | 30954.0 | 7454.0 | 5943196.0 |
| drat RAT lemmas in core | 0 | 0.0 | 0.0 | 0.0 | 0.0 |
| drat redundant literals | 9,788,160 | 582.4 | 446.0 | 66.0 | 78762.0 |
| worker wall seconds | 22267.7436 | 1.3249 | 1.1016 | 0.6134 | 44.4620 |

Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **497,138,896 bytes (474.11 MiB)** raw 2,987,919,130 bytes (2849.50 MiB).

### Hardest tuples

| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |
|---:|---|---|
| 1 | idx9219: 2,647,160 B, 162,863 conflicts, 17.2346 s | idx9219: 17.2346 s, 162,863 conflicts, 2,647,160 B |
| 2 | idx320: 257,488 B, 6,578 conflicts, 1.3370 s | idx5813: 2.8061 s, 6,879 conflicts, 218,764 B |
| 3 | idx9330: 248,704 B, 6,451 conflicts, 1.2732 s | idx4864: 2.0426 s, 7,002 conflicts, 238,900 B |
| 4 | idx8362: 247,884 B, 6,803 conflicts, 1.2868 s | idx5888: 1.8373 s, 6,424 conflicts, 228,244 B |
| 5 | idx15987: 244,592 B, 6,734 conflicts, 1.2255 s | idx5910: 1.7364 s, 2,678 conflicts, 58,004 B |

The solve-hardest tuple idx9219 (m=126) is also the largest-xz tuple: it accounts for 0.53% of stored xz bytes and 17.2 s of the 2918.8 s solve total. Excluding it, the next largest solve is 2.8061 s (idx5813) and the next largest xz is 257,488 B (idx320).

### Distributions

- m=|C12| -> tuples: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`
- nv -> tuples: `{"4985": 504, "5003": 2016, "5014": 3864, "5051": 5292, "5060": 3402, "5069": 672, "5078": 504, "5087": 504, "5152": 48, "5317": 1}`
- proof_mode: `{'deletion_free': 16807}`; drat_status: `{'VERIFIED': 16807}`; drat_exit: `{'0': 16807}`; status: `{'UNSAT_VERIFIED': 16807}`
- RAT core positive rows: 0; sum drat_rat_core = 0 (every verified proof core is RUP-only)

## 2. Target18 encoding and why it corresponds to a=18 trades

The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-31. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.

Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.

Clauses of `encode.build_instance(18, idx)`:

| id | constraint | role |
|---|---|---|
| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |
| B | fresh `CardEnc.equals(x_1..x_343, bound=17, top_id=343, mtotalizer)` | exact x count a-1=17 |
| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |
| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=10, top_id=4035+m, mtotalizer)` | exact y count a-8=10 (redundant consequence of A-D, kept as propagation aid) |

With P={line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+17=18 and |N|=8+10=18.

**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=18, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=17 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=10 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.

**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size18 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: summing outside-point incidences gives 8|y|=8(a-1)-56=8(a-8)=80 (using A for the 56 Z0 incidences), but bound10 is retained explicitly as a propagation aid.

For a=18 the numbers are 1+17=18 and 8+10=18 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one fewer x-line and one fewer y-line than target19. The equivalence is a paper argument plus finite audits/controls on the actual target18 CNF, not a proof-assistant formalization.

The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=18 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.

## 3. Controls, semantic tests and independent audits

### 3.1 Exact-byte encoder regressions (`control_audit.py`)

On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target19 equals tracked round31 `encode.py`; target23 and target24 equal tracked round27 `encode.py`; target22 equals tracked round28; target20 equals corrected tracked round29. Each of the 25 target/sample comparisons records identical clauses, identical metadata and equal CNF SHA256. The fenced target18 bounds were `x_bound=target-1=17`, `y_bound=target-8=10`, while the regression targets retain their prior values (19: 18/11, 20: 19/12, 22: 21/14, 23/24: 22/15).

Diagnostic on the only on-disk tracked reference CNFs: a23_idx0_mtotalizer.cnf is 641268 bytes (SHA256 `15d5f7dabf8c709838fec3d0949e19771c78608d57d42192804efa6eb8c43764`, old pilot layout with nclauses 36672) while the final encoder emits 647205 bytes (SHA256 `a8415f2e76c7cb9b92912a191bf10937186c3301be72416e8b21edb7b6fefd07`, nclauses 36672), first differing byte 15124; this tracked round27 file predates the optimized layout and is not a byte reference; a24_idx7890_mtotalizer.cnf is 638550 bytes (SHA256 `733c60c57b688ab9462fe83343bef2561c7449f54952d05f9b925def75e6ec49`, old pilot layout with nclauses 36534) while the final encoder emits 644317 bytes (SHA256 `aa28d30d48baee6a4e106d4057938ed4708c53823e4221f5ac0eb57032ff642b`, nclauses 36534), first differing byte 15103; this tracked round27 file predates the optimized layout and is not a byte reference. The target23/24 byte regressions against tracked round27 `encode.py` above are exact.

### 3.2 Target18 cardinality blocks and semantics across all ten m values

Representative tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. 
For each m the target18 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=17)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=10)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 17 is SAT with model x-count 17; every one of 3 selections of size 16 and 3 of size 18 is UNSAT. On the extracted y block: 3 selections of size 10 are SAT with model count 10; 3 of size 9 and 3 of size 11 are UNSAT. On the joint x+y blocks, (17,10) in two selection patterns is SAT with exact model counts (17,10); (16,10),(18,10),(17,9),(17,11) in two patterns are UNSAT. Base clauses A,C,D are identical across targets18,19,20,22,23,24 for each tuple while target18 x/y blocks differ from target19, target20 and target23. Total **37 controls** (timing 52.26 s).

| m | idx | nv | clauses | base clauses | x aux (3,692) / x clauses (20,705) | y aux | y clauses | x17/y10 | x16,18 / y9,11 |
|---:|---:|---:|---:|---:|---|---:|---:|---|---|
| 96 | 16 | 4,985 | 36,003 | 12,116 | 3692 / 20705 | 854 | 3182 | SAT | UNSAT |
| 98 | 8 | 5,003 | 36,099 | 12,146 | 3692 / 20705 | 870 | 3248 | SAT | UNSAT |
| 99 | 3 | 5,014 | 36,189 | 12,201 | 3692 / 20705 | 880 | 3283 | SAT | UNSAT |
| 100 | 1 | 5,051 | 36,498 | 12,201 | 3692 / 20705 | 916 | 3592 | SAT | UNSAT |
| 101 | 4 | 5,060 | 36,551 | 12,221 | 3692 / 20705 | 924 | 3625 | SAT | UNSAT |
| 102 | 56 | 5,069 | 36,629 | 12,266 | 3692 / 20705 | 932 | 3658 | SAT | UNSAT |
| 103 | 0 | 5,078 | 36,681 | 12,285 | 3692 / 20705 | 940 | 3691 | SAT | UNSAT |
| 104 | 60 | 5,087 | 36,719 | 12,290 | 3692 / 20705 | 948 | 3724 | SAT | UNSAT |
| 111 | 632 | 5,152 | 37,137 | 12,452 | 3692 / 20705 | 1006 | 3980 | SAT | UNSAT |
| 126 | 9219 | 5,317 | 38,329 | 12,782 | 3692 / 20705 | 1156 | 4842 | SAT | UNSAT |

| m | idx | crossers | target18 nv | nclauses | base clauses | base identical targets18/19/20/22/23/24 |
|---:|---:|---|---:|---:|---:|---|
| 96 | 16 | [1, 13, 19, 22, 29, 36, 45, 52] | 4985 | 36,003 | 12,116 | yes |
| 98 | 8 | [1, 13, 19, 22, 29, 36, 44, 51] | 5003 | 36,099 | 12,146 | yes |
| 99 | 3 | [1, 13, 19, 22, 29, 36, 43, 53] | 5014 | 36,189 | 12,201 | yes |
| 100 | 1 | [1, 13, 19, 22, 29, 36, 43, 51] | 5051 | 36,498 | 12,201 | yes |
| 101 | 4 | [1, 13, 19, 22, 29, 36, 43, 54] | 5060 | 36,551 | 12,221 | yes |
| 102 | 56 | [1, 13, 19, 22, 29, 37, 44, 50] | 5069 | 36,629 | 12,266 | yes |
| 103 | 0 | [1, 13, 19, 22, 29, 36, 43, 50] | 5078 | 36,681 | 12,285 | yes |
| 104 | 60 | [1, 13, 19, 22, 29, 37, 44, 54] | 5087 | 36,719 | 12,290 | yes |
| 111 | 632 | [1, 13, 19, 22, 30, 41, 49, 52] | 5152 | 37,137 | 12,452 | yes |
| 126 | 9219 | [1, 13, 19, 25, 34, 42, 44, 50] | 5317 | 38,329 | 12,782 | yes |

### 3.3 a24 positive control and forced projection

Target24 idx7890 (m=101, nv5060, 36534 clauses) solved SAT with 4,566 conflicts, 5,518 decisions, 1,040,720 propagations, 66 restarts (0.6119 s). Decoded P24 = `0, 64, 91, 95, 144, 148, 159, 168, 170, 176, 192, 225, 241, 268, 281, 291, 308, 313, 337, 352, 365, 374, 383, 391`; N24 = `1, 13, 19, 25, 31, 36, 43, 51, 70, 88, 151, 161, 163, 173, 178, 227, 270, 282, 306, 315, 355, 370, 373, 381`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence histogram {0:208,1:192}, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets.

No target18 forced-projection positive test was performed because no a18 SAT witness is known or expected: the full-run claim is that all 16,807 target18 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target18_forced_projection.available = false`.

### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)

- Geometry equals tracked round23/24/25 `geom.txt` in line order.
- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}.
- `crossers_for_idx(idx)` mismatches **0** against round23 a20 progress_final, round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].
- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m. m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- Positive-candidate r distribution `{"1": 2239488, "2": 1306368, "3": 435456, "4": 90720, "5": 12096, "6": 1008, "7": 48, "8": 1}`; outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples (these yield the unit not-x clauses of C).

### 3.5 Preflight (`preflight_round32.py`)

Fresh PySAT mtotalizer reference totals: x bound17 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound10 on m lits `top_id=4035+m`:

| m | y literals range | base_nv | y aux | y clauses | nv |
|---:|---|---:|---:|---:|---:|
| 96 | 4036..4131 | 4131 | 854 | 3182 | 4985 |
| 98 | 4036..4133 | 4133 | 870 | 3248 | 5003 |
| 99 | 4036..4134 | 4134 | 880 | 3283 | 5014 |
| 100 | 4036..4135 | 4135 | 916 | 3592 | 5051 |
| 101 | 4036..4136 | 4136 | 924 | 3625 | 5060 |
| 102 | 4036..4137 | 4137 | 932 | 3658 | 5069 |
| 103 | 4036..4138 | 4138 | 940 | 3691 | 5078 |
| 104 | 4036..4139 | 4139 | 948 | 3724 | 5087 |
| 111 | 4036..4146 | 4146 | 1006 | 3980 | 5152 |
| 126 | 4036..4161 | 4161 | 1156 | 4842 | 5317 |

A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `58d0e66bee769f1b369cad4a341f2adb0f409cb6db37c372e9d8e069fb1c1432`.

## 4. Full-run execution and provenance

Runner `run_all.py` (generalized from corrected tracked round31): each worker builds `encode.build_instance(18, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.

- Detached full run PID **31568**, launched 2026-12-27 23:04:45 JST; finished 2026-12-27 23:37:53 JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_20261227_233754.json`: `{"todo": 16807, "verified_this_run": 16807, "bad_attempts": 0, "bad_rows_count": 0, "still_missing": [], "still_missing_count": 0, "elapsed_s": 1988.1866433620453, "workers": 12, "chunk_size": 300, "stored_xz_bytes_this_run": 497138896, "raw_bytes_this_run": 2987919130}`.
- Run log `full/run_full.log`: start line + 673 progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0.
- Timing includes short single-core control/preflight/audit work overlapped early while the 12 proof workers ran; solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed 1988.19 s, mean throughput 8.45 rows/s, aggregate sum of solve_s 2918.76 s and drat trims 7031.24 s across parallel workers.
- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 182,747 B, xz 31,584 B, UNSAT_VERIFIED drat VERIFIED exit0) preceded and is superseded by the full run; `full/results.tsv` was reopened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.

## 5. Post-run integrity

1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total 497,138,896 B, raw total 2,987,919,130 B, proof files 16807, unexpected []. `results_sorted.tsv` SHA256 `2ad2a1e198712eea9f5e7b9b12cb80f1c6647a795eff207c730566ab30dedff8`. Summary `full/results_summary_all.json`.
2. **reverify_sample.py**: selects 209 indices = every 100th index over the full range plus 0,1,7855,7873,7874,7886,7890,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target18 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **209/209 VERIFIED, bad 0, 25.10 s**; details `full/reverify_sample.json`.
3. **postaudit_round32.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a18_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, 0.33 s.
4. **RAT core**: sum of `drat_rat_core` = 0; positive rows 0. Every verified core is RUP-only.

## 6. drat-trim provenance and smoke

- Source copied from tracked round31 `drat-trim.c`, SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`).
- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `bab949cbad0c04b4377ca959ce5618ca4ee6d8ff38bb7cbdc481fd821e6d7d0e`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on the tracked round27 pilot smoke and all 16,807 target18 proofs plus the fresh sample.
- Pilot smoke `drat_trim_round27_pilot.log`: tracked round27 `a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat`, `s VERIFIED`, exit0. That tracked CNF is target23-shaped, not target18; it only smoke-tests the compiled checker. The target18 idx0 pilot is separately recorded in `full/run_pilot_idx0.log`.

## 7. Trusted base and scope

What is certified: for each of the 16,807 tuples, the exact target18 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target18 models and normalized partial-spread trades of size18; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=18 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=18 (alongside the already tracked a19, a20, a21, a22 and a23 DRAT results); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 8. Scratch artifacts and SHA256

- `encode.py`: `cdeb67b75e4b0bf078e81d6b62faeeb522a5970d12cd4df59e271eeecf3bd5ef`
- `run_all.py`: `3a0651d71afc43559cd778d6d5fd8a90d07a532ae7d0ce156e05dc8d1da6a5cc`
- `summarize.py`: `8743b43b013ed9f539cb3e3eab5fcbdeda7b0c0da2f4ce6377f58f3987ebfb88`
- `reverify_sample.py`: `8c73fb4f96968fd60813166d1067ac966f761ba507765163fc839abed28da901`
- `postaudit_round32.py`: `d0099fad4c1872ae352883ddd5f6ff1f4582651bbe319f96a17f0a37fedac5a1`
- `preflight_round32.py`: `cde4a8f0694a5a27685c236c01c8d41922c07dc34a1a16e5883820eb748a2c77`
- `control_audit.py`: `dd7ebec2a89a2abdc1719887e275c897274a62bb07af84283a9c38ac27451909`
- `audit_tuples.py`: `b16b5676186ab70185eb3156510e82e38b183b316005c7ef3f195ade33a3c230`
- `render_reports_round32.py`: `376ff8a246f87e04d587f204092c2ca91d3a29a69577acda2b827af7f0b90533`
- `drat-trim.c`: `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `lrat-check.c`: `6283834a55a39b2b879ee18e7542ad3e969eba564eee5e4ec28cdf39d68a95d0`
- `verify_found.py`: `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `common.py`: `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `drat-trim.exe` (compiled): `bab949cbad0c04b4377ca959ce5618ca4ee6d8ff38bb7cbdc481fd821e6d7d0e`
- `full/results_sorted.tsv`: `2ad2a1e198712eea9f5e7b9b12cb80f1c6647a795eff207c730566ab30dedff8`
- `full/results.tsv`: `5dc79c46482e800978063b2daec7966e4c252b09f7ea25ed558797f39e5b6407`
- `full/results_summary_all.json`: `2cf98f71c1d19381ad7ca4f1eb9d39255fc5c0e191e3fe4a26c6f5b7d5b1f47c`
- `full/reverify_sample.json`: `be32860dd053c29eb5a24825080e48e4f7ede2bd3352d6e19804bc5953170c62`
- `full/run_full.log`: `ce3af3c8eecc43019f3bfbb1b8d5f0ab6256e76be4c24f6721aa10863025e328`; `run_summary_20261227_233754.json`: `722d8cd491b6cbd0a2fc7a5cfa62326fee2ff5e5700a28e69aa471f3c093536a`
- `postaudit_round32.json`: `1f7e9cdde5982855e0ea5fbd3cbf7e6d010edb27ad6e4427bbdb0e8d66315415`; `control_audit.json`: `ef8adddfe845464d2cba1e2d68955d3a38089ab499f4b7084339b806105b396d`; `audit_tuples.json`: `38fd5c822b182b8ff13039308b4728597f98e7ded4416fd129a2311485bdb71d`; `preflight_round32.json`: `aa7bfa3f40b17f1877ae9ec32f5b2b4f01a7e9a8db4a4da40f6bce05b3b6cfd7`

