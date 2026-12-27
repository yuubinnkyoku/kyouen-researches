# Round33 report: machine-checked DRAT for all 16,807 target17 partial-spread tuple encodings

## 1. Result

For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-32), the fixed-tuple direct CNF for target **a=17** with exact x-cardinality bound **a-1=16** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=9** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.

| metric | total | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve seconds | 2758.9927 | 0.1642 | 0.1549 | 0.0320 | 12.1595 |
| drat-trim seconds | 6751.3520 | 0.4017 | 0.3880 | 0.1530 | 7.1230 |
| conflicts | 19,955,542 | 1,187.3 | 1,098.0 | 272.0 | 106,658.0 |
| decisions | 24,404,261 | 1,452.0 | 1,360.0 | 340.0 | 131,100.0 |
| propagations | 5,400,031,995 | 321,296.6 | 297,743.0 | 66,057.0 | 20,130,747.0 |
| restarts | 441,697 | 26.3 | 22.0 | 0.0 | 2,791.0 |
| proof total lines | 317,739,361 | 18,905.2 | 18,117.0 | 6,330.0 | 340,874.0 |
| proof addition lines | 149,563,109 | 8,898.9 | 8,714.0 | 2,704.0 | 163,127.0 |
| proof deletion lines | 168,176,252 | 10,006.3 | 9,424.0 | 3,626.0 | 177,747.0 |
| raw proof bytes | 2,886,369,604 | 171,736.2 | 164,380.0 | 42,440.0 | 8,167,652.0 |
| xz proof bytes | 472,440,532 | 28,109.7 | 26,440.0 | 8,704.0 | 1,716,544.0 |
| drat core clauses | 50,737,094 | 3,018.8 | 2,979.0 | 1,647.0 | 12,300.0 |
| drat core lemmas | 15,183,142 | 903.4 | 808.0 | 216.0 | 82,011.0 |
| drat lemmas | 149,579,916 | 8,899.9 | 8,715.0 | 2,705.0 | 163,128.0 |
| drat resolution steps | 601,817,552 | 35,807.6 | 31,222.0 | 8,738.0 | 4,052,035.0 |
| drat RAT lemmas in core | 0 | 0.0 | 0.0 | 0.0 | 0.0 |
| drat redundant literals | 9,012,509 | 536.2 | 432.0 | 69.0 | 48,011.0 |
| worker wall seconds | 21237.5327 | 1.2636 | 1.1170 | 0.5904 | 28.3974 |

Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **472,440,532 bytes (450.55 MiB)** raw 2,886,369,604 bytes (2752.66 MiB).

### Hardest tuples

| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |
|---:|---|---|
| 1 | idx9219: 1,716,544 B, 106,658 conflicts, 12.1595 s | idx9219: 12.1595 s, 106,658 conflicts, 1,716,544 B |
| 2 | idx9742: 207,336 B, 5,987 conflicts, 1.1287 s | idx14465: 1.2901 s, 6,142 conflicts, 201,576 B |
| 3 | idx14465: 201,576 B, 6,142 conflicts, 1.2901 s | idx8533: 1.1671 s, 6,038 conflicts, 191,124 B |
| 4 | idx12801: 197,892 B, 5,193 conflicts, 1.0046 s | idx9354: 1.1623 s, 5,936 conflicts, 178,956 B |
| 5 | idx10169: 193,220 B, 5,832 conflicts, 1.1245 s | idx5581: 1.1496 s, 5,491 conflicts, 162,156 B |

The solve-hardest tuple idx9219 (m=126) is also the largest-xz tuple: it accounts for 0.36% of stored xz bytes and 12.1595 s of the 2758.9927 s solve total. Excluding it, the next largest solve is 1.2901 s (idx14465) and the next largest xz is 207,336 B (idx9742).

### Distributions

- m=|C12| -> tuples: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`
- nv -> tuples: `{"4985": 504, "5003": 2016, "5014": 3864, "5051": 5292, "5060": 3402, "5069": 672, "5078": 504, "5087": 504, "5152": 48, "5317": 1}`
- proof_mode: `{'deletion_free': 16807}`; drat_status: `{'VERIFIED': 16807}`; drat_exit: `{'0': 16807}`; status: `{'UNSAT_VERIFIED': 16807}`
- RAT core positive rows: 0; sum drat_rat_core = 0 (every verified proof core is RUP-only)

## 2. Target17 encoding and why it corresponds to a=17 trades

The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-32. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.

Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.

Clauses of `encode.build_instance(17, idx)`:

| id | constraint | role |
|---|---|---|
| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |
| B | fresh `CardEnc.equals(x_1..x_343, bound=16, top_id=343, mtotalizer)` | exact x count a-1=16 |
| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |
| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=9, top_id=4035+m, mtotalizer)` | exact y count a-8=9 (redundant consequence of A-D, kept as propagation aid) |

With P={line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+16=17 and |N|=8+9=17.

**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=17, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=16 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=9 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.

**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size17 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: summing outside-point incidences gives 8|y|=8*16-56=72=8*9, but bound9 is retained explicitly as a propagation aid.

For a=17 the numbers are 1+16=17 and 8+9=17 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target18. The equivalence is a paper argument plus finite audits/controls on the actual target17 CNF, not a proof-assistant formalization.

The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=17 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.

## 3. Controls, semantic tests and independent audits

### 3.1 Exact-byte encoder regressions (`control_audit.py`)

On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target18 equals tracked round32 `encode.py` (the immediately prior run); target19 equals tracked round31 `encode.py`; target23 and target24 equal tracked round27 `encode.py`; target22 equals tracked round28; target20 equals corrected tracked round29. Each of the 30 target/sample regression comparisons records identical clauses, identical metadata and equal CNF SHA256. The round33 fenced bounds are `x_bound=target-1=16`, `y_bound=target-8=9`, while regression targets retain their prior values (18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).

Diagnostic on the only on-disk tracked reference CNFs: a23_idx0_mtotalizer.cnf is 641268 bytes (SHA256 `15d5f7dabf8c709838fec3d0949e19771c78608d57d42192804efa6eb8c43764`, old pilot layout with nclauses 36672) while the final encoder emits 647205 bytes (SHA256 `a8415f2e76c7cb9b92912a191bf10937186c3301be72416e8b21edb7b6fefd07`, nclauses 36672), first differing byte 15124; this tracked round27 file predates the optimized layout and is not a byte reference. a24_idx7890_mtotalizer.cnf is 638550 bytes (SHA256 `733c60c57b688ab9462fe83343bef2561c7449f54952d05f9b925def75e6ec49`, old pilot layout with nclauses 36534) while the final encoder emits 644317 bytes (SHA256 `aa28d30d48baee6a4e106d4057938ed4708c53823e4221f5ac0eb57032ff642b`, nclauses 36534), first differing byte 15103. The target23/24 byte regressions against tracked round27 `encode.py` above are exact.

### 3.2 Target17 cardinality blocks and semantics across all ten m values

Representative tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. 
For each m the target17 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=16)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=9)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 16 is SAT with model x-count 16; every one of 3 selections of size 15 and 3 of size 17 is UNSAT. On the extracted y block: 3 selections of size 9 are SAT with model count 9; 3 of size 8 and 3 of size 10 are UNSAT. On the joint x+y blocks, (16,9) in two selection patterns is SAT with exact model counts (16,9); (15,9),(17,9),(16,8),(16,10) in two patterns are UNSAT. Base clauses A,C,D are identical across targets17,18,19,20,22,23,24 for each tuple while target17 x/y blocks differ from target18, target19, target20 and target23. Fresh x blocks for target17 bound16 and target18 bound17 both have 3,692 auxiliaries and 20,705 clauses but differ in content (`target17_x_block_differs_from_target18=true`).

| m | idx | nv | clauses | base clauses | x aux (3,692) / x clauses (20,705) | y aux | y clauses | x16/y9 | x15,17 / y8,10 |
|---:|---:|---:|---:|---:|---|---:|---:|---|---|
| 96 | 16 | 4,985 | 36,003 | 12,116 | 3,692 / 20,705 | 854 | 3,182 | SAT | UNSAT |
| 98 | 8 | 5,003 | 36,099 | 12,146 | 3,692 / 20,705 | 870 | 3,248 | SAT | UNSAT |
| 99 | 3 | 5,014 | 36,197 | 12,201 | 3,692 / 20,705 | 880 | 3,291 | SAT | UNSAT |
| 100 | 1 | 5,051 | 36,489 | 12,201 | 3,692 / 20,705 | 916 | 3,583 | SAT | UNSAT |
| 101 | 4 | 5,060 | 36,542 | 12,221 | 3,692 / 20,705 | 924 | 3,616 | SAT | UNSAT |
| 102 | 56 | 5,069 | 36,620 | 12,266 | 3,692 / 20,705 | 932 | 3,649 | SAT | UNSAT |
| 103 | 0 | 5,078 | 36,672 | 12,285 | 3,692 / 20,705 | 940 | 3,682 | SAT | UNSAT |
| 104 | 60 | 5,087 | 36,710 | 12,290 | 3,692 / 20,705 | 948 | 3,715 | SAT | UNSAT |
| 111 | 632 | 5,152 | 37,128 | 12,452 | 3,692 / 20,705 | 1,006 | 3,971 | SAT | UNSAT |
| 126 | 9219 | 5,317 | 38,329 | 12,782 | 3,692 / 20,705 | 1,156 | 4,842 | SAT | UNSAT |

| m | idx | crossers | target17 nv | nclauses | base clauses | base identical targets17/18/19/20/22/23/24 |
|---:|---:|---|---:|---:|---:|---|
| 96 | 16 | [1,13,19,22,29,36,45,52] | 4985 | 36,003 | 12,116 | yes |
| 98 | 8 | [1,13,19,22,29,36,44,51] | 5003 | 36,099 | 12,146 | yes |
| 99 | 3 | [1,13,19,22,29,36,43,53] | 5014 | 36,197 | 12,201 | yes |
| 100 | 1 | [1,13,19,22,29,36,43,51] | 5051 | 36,489 | 12,201 | yes |
| 101 | 4 | [1,13,19,22,29,36,43,54] | 5060 | 36,542 | 12,221 | yes |
| 102 | 56 | [1,13,19,22,29,37,44,50] | 5069 | 36,620 | 12,266 | yes |
| 103 | 0 | [1,13,19,22,29,36,43,50] | 5078 | 36,672 | 12,285 | yes |
| 104 | 60 | [1,13,19,22,29,37,44,54] | 5087 | 36,710 | 12,290 | yes |
| 111 | 632 | [1,13,19,22,30,41,49,52] | 5152 | 37,128 | 12,452 | yes |
| 126 | 9219 | [1,13,19,25,34,42,44,50] | 5317 | 38,329 | 12,782 | yes |

As an additional regression against the immediately prior encoder, the **target18** CNF was independently rebuilt at all ten m values with fresh bounds x=17 and y=10: every x block equals fresh bound17, every y block equals fresh bound10, x17 is SAT while x16/x18 are UNSAT, y10 is SAT while y9/y11 are UNSAT, and joint (17,10) is accepted while (16,10),(18,10),(17,9),(17,11) are rejected (10 further controls in `control_audit.json` under `target18_regression_samples`). Total **52 controls**, elapsed 75.80 s.

### 3.3 a24 positive control and forced projection

Target24 idx7890 (m=101, nv5060, 36534 clauses) solved SAT with 4,566 conflicts, 5,518 decisions, 1,040,720 propagations, 66 restarts (0.6135 s). Decoded P24 = `0, 64, 91, 95, 144, 148, 159, 168, 170, 176, 192, 225, 241, 268, 281, 291, 308, 313, 337, 352, 365, 374, 383, 391`; N24 = `1, 13, 19, 25, 31, 36, 43, 51, 70, 88, 151, 161, 163, 173, 178, 227, 270, 282, 306, 315, 355, 370, 373, 381`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence histogram {0:208,1:192}, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets.

No target17 forced-projection positive test was performed because no a17 SAT witness is known or expected: the full-run claim is that all 16,807 target17 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target17_forced_projection.available = false`.

### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)

- Geometry equals tracked round23/24/25 `geom.txt` in line order.
- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}.
- `crossers_for_idx(idx)` mismatches **0** against round23 a20 progress_final, round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].
- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m. m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- Positive-candidate r distribution `{"1": 2239488, "2": 1306368, "3": 435456, "4": 90720, "5": 12096, "6": 1008, "7": 48, "8": 1}`; outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples (these yield the unit not-x clauses of C).
- Elapsed 22.24 s; full JSON in `audit_tuples.json`.

### 3.5 Preflight (`preflight_round33.py`)

Fresh PySAT mtotalizer reference totals: x bound16 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound9 on m lits `top_id=4035+m`:

| m | y literals range | base_nv | y aux | y clauses | nv |
|---:|---|---:|---:|---:|---:|
| 96 | 4036..4131 | 4131 | 854 | 3182 | 4985 |
| 98 | 4036..4133 | 4133 | 870 | 3248 | 5003 |
| 99 | 4036..4134 | 4134 | 880 | 3291 | 5014 |
| 100 | 4036..4135 | 4135 | 916 | 3583 | 5051 |
| 101 | 4036..4136 | 4136 | 924 | 3616 | 5060 |
| 102 | 4036..4137 | 4137 | 932 | 3649 | 5069 |
| 103 | 4036..4138 | 4138 | 940 | 3682 | 5078 |
| 104 | 4036..4139 | 4139 | 948 | 3715 | 5087 |
| 111 | 4036..4146 | 4146 | 1006 | 3971 | 5152 |
| 126 | 4036..4161 | 4161 | 1156 | 4842 | 5317 |

A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `2fbc4728c0e23dc777a016200ea665f16533b545a8bd9bc0f94476710e0bc796`.

## 4. Full-run execution and provenance

Runner `run_all.py` (generalized from corrected tracked round32): each worker builds `encode.build_instance(17, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.

- Detached full run PID **27380**, launched 2026-12-27 23:49:39 JST; finished 2026-12-28 00:20:48 JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_20261228_002048.json`: `{"todo": 16807, "verified_this_run": 16807, "bad_attempts": 0, "bad_rows_count": 0, "still_missing": [], "still_missing_count": 0, "elapsed_s": 1868.6298179626465, "workers": 12, "chunk_size": 300, "stored_xz_bytes_this_run": 472440532, "raw_bytes_this_run": 2886369604}`.
- Run log `full/run_full.log`: start line + 673 progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0.
- Timing includes short single-core control/preflight/audit work overlapped early while the 12 proof workers ran; solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed 1868.63 s, mean throughput 8.99 rows/s, aggregate sum of solve_s 2758.9927 s and drat trims 6751.3520 s across parallel workers.
- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 162,195 B, xz 25,804 B, UNSAT_VERIFIED drat VERIFIED exit0) preceded and is superseded by the full run; `full/results.tsv` was reopened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.

## 5. Post-run integrity

1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total 472,440,532 B, raw total 2,886,369,604 B, proof files 16807, unexpected []. `results_sorted.tsv` SHA256 `1a8746ccbb46534d33cd44a161813b33ba71d806b75c6c3ba2aaf6cca8f2ccb7`. Summary `full/results_summary_all.json` (integrity+aggregate elapsed 33.13 s).
2. **reverify_sample.py**: selects 205 indices = every 100th index over the full range plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target17 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **205/205 VERIFIED, bad 0, 22.05 s**; details `full/reverify_sample.json`.
3. **postaudit_round33.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a17_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, 0.32 s.
4. **RAT core**: sum of `drat_rat_core` = 0; positive rows 0. Every verified core is RUP-only.

## 6. drat-trim provenance and smoke

- Source copied from tracked round32 `drat-trim.c`, SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`).
- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `f19aeedcf4679dffa55bb9b2d40ad4b3ece32172ee06938212a79ea6060bd320`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on the tracked round27 pilot smoke and all 16,807 target17 proofs plus the fresh sample.
- Pilot smoke `drat_trim_round27_pilot.log`: tracked round27 `a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat`, `s VERIFIED` (observed exit0). That tracked CNF is target23-shaped, not target17; it only smoke-tests the compiled checker. The target17 idx0 pilot is separately recorded in `full/run_pilot_idx0.log`.

## 7. Trusted base and scope

What is certified: for each of the 16,807 tuples, the exact target17 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target17 models and normalized partial-spread trades of size17; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target17 and target18 regression), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=17 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=17 (alongside the already tracked a19, a20, a21, a22 and a23 DRAT results and round32's a18 run); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 8. Scratch artifacts and SHA256

- `encode.py`: `56c059a0fb093fe21548b72ef21740c159f88ce2c8c3cd11e1f2598ebb542e6c`
- `run_all.py`: `aed31abdbaddc228adbb9b26bb40abe7f9c6d04426a8575a8659f2a587a41fad`
- `summarize.py`: `42626cce5f37305ceaa55378a0cb2e8cdf8790809d4424fc36ec1014d4b35f82`
- `reverify_sample.py`: `256f6cfa0527001ff7623412e2ce03e822503ecbc1d4e86a69b59fb83ebaf06e`
- `postaudit_round33.py`: `df5b277aa5df3a5ee5c8d28c193ad5d2506782847415c2be6953f849b162948b`
- `preflight_round33.py`: `739d45faf3bf8891b4cf9cb8d24a848744e11d24f98a32a6d5870d1028f55dc4`
- `control_audit.py`: `713337b0911ead506600e118d1c32c3da7fb921070862bde68ee517cb26f1ed2`
- `audit_tuples.py`: `18aa367232c04d28ab3f95940714fe1622a13160c61a07361ac9eea72d815429`
- `render_reports_round33.py`: `ae0eb4d3a9bb08c30004e47bb7c7e3e04db92ecae15367c604aa3962aad97135`
- `drat-trim.c`: `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `verify_found.py`: `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `common.py`: `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `drat-trim.exe`: `f19aeedcf4679dffa55bb9b2d40ad4b3ece32172ee06938212a79ea6060bd320`
- `full/results_sorted.tsv`: `1a8746ccbb46534d33cd44a161813b33ba71d806b75c6c3ba2aaf6cca8f2ccb7`
- `full/results.tsv`: `785c8695465ebdc494560e72384a51d11e1d0de77c4a52d3f2c6cb78c5a83282`
- `full/results_summary_all.json`: `2b4e6a70fd053d3949472a5c2f7a01ad1df8a7065c3e99596f7264fddcf11094`
- `full/reverify_sample.json`: `dbf5fcd6296a0c94d76eb245704efbeac9301cc9ffedc2b164597e597fd0fbc3`
- `full/run_full.log`: `ba1675ab7535abdf9dba0bfea6eb7d0716ef3a02dd1e93ba7b846e48b1ec621c`
- `full/run_summary_20261228_002048.json`: `19dfe51359f339d9ec2c4f1cce67603edb88d3f1d3e4fdeabb0efdbfd22e594d`
- `postaudit_round33.json`: `b3070ac4915d57978c39d797e580a6adc2882f47f856940f112741edaf447159`
- `control_audit.json`: `7d29fb0bb964278592531fd24dca14fb97c8b1995b0176e80a6927f53bfc60bf`
- `audit_tuples.json`: `b8e3de305dda6aa04c3ec6b2d1bc74693584125056d38e9873378cbc4c48487b`
- `preflight_round33.json`: `599c483339d0e096d10b9f1630f97db9379294e863bf091a995788cd47869b0a`
