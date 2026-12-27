# Round39 report: machine-checked DRAT for all 16,807 target11 partial-spread tuple encodings

## 1. Result

For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-38), the fixed-tuple direct CNF for target **a=11** with exact x-cardinality bound **a-1=10** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=3** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.

| metric | total | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve seconds | 636.8149 | 0.0379 | 0.0311 | 0.0097 | 0.5759 |
| drat-trim seconds | 7541.4030 | 0.4487 | 0.4100 | 0.2090 | 3.0210 |
| conflicts | 2,716,196 | 161.6110 | 147 | 20 | 665 |
| decisions | 3,397,015 | 202.1191 | 179 | 22 | 909 |
| propagations | 899,472,456 | 53517.7281 | 49,120 | 8,348 | 201,932 |
| restarts | 44,403 | 2.6419 | 0 | 0 | 44 |
| proof total lines | 56,471,087 | 3359.9742 | 2,305 | 584 | 31,971 |
| proof addition lines | 35,315,378 | 2101.2303 | 1,861 | 564 | 9,355 |
| proof deletion lines | 21,155,709 | 1258.7439 | 492 | 1 | 23,069 |
| raw proof bytes | 424,711,988 | 25269.9463 | 20,042 | 5,139 | 149,348 |
| xz proof bytes | 88,012,780 | 5236.6740 | 4,588 | 1,036 | 24,008 |
| drat core clauses | 13,804,190 | 821.3358 | 783 | 253 | 2,270 |
| drat core lemmas | 1,848,824 | 110.0032 | 98 | 5 | 548 |
| drat lemmas | 35,332,185 | 2102.2303 | 1,862 | 565 | 9,356 |
| drat resolution steps | 117,569,525 | 6995.2713 | 6,383 | 446 | 27,709 |
| drat RAT lemmas in core | 0 | 0.0000 | 0 | 0 | 0 |
| drat redundant literals | 1,441,779 | 85.7844 | 69 | 0 | 659 |
| worker wall seconds | 20609.0390 | 1.2262 | 0.9782 | 0.6133 | 10.8642 |

Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **88,012,780 bytes (83.94 MiB)**, raw 424,711,988 bytes (405.04 MiB).

### Hardest tuples

| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |
|---:|---|---|
| 1 | idx7699: 24,008 B, 308 conflicts, 0.0866 s | idx5273: 0.5759 s, 372 conflicts, 13,228 B |
| 2 | idx2475: 23,936 B, 305 conflicts, 0.0817 s | idx5239: 0.5752 s, 362 conflicts, 14,176 B |
| 3 | idx2495: 23,836 B, 308 conflicts, 0.0723 s | idx10428: 0.5614 s, 301 conflicts, 5,592 B |
| 4 | idx13704: 23,836 B, 307 conflicts, 0.0649 s | idx10425: 0.4987 s, 437 conflicts, 18,904 B |
| 5 | idx4049: 23,792 B, 317 conflicts, 0.0686 s | idx10605: 0.4860 s, 347 conflicts, 19,404 B |

The solve-hardest tuple is idx5273 (13,228 B xz, 0.5759 s = 0.09% of the 636.8149 s solve total); the largest-xz tuple is idx7699 (24,008 B xz = 0.03% of stored xz bytes, 308 conflicts, 0.0866 s solve).

### Distributions

- m=|C12| -> tuples: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`
- nv -> tuples: `{"4985": 504, "5003": 2016, "5014": 3864, "5051": 5292, "5060": 3402, "5069": 672, "5078": 504, "5087": 504, "5152": 48, "5317": 1}`
- proof_mode: `{'deletion_free': 16807}`; drat_status: `{'VERIFIED': 16807}`; drat_exit: `{'0': 16807}`; status: `{'UNSAT_VERIFIED': 16807}`
- RAT core positive rows: 0; sum drat_rat_core = 0 (every verified proof core is RUP-only)

## 2. Target11 encoding and why it corresponds to a=11 trades

The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-38. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.

Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.

Clauses of `encode.build_instance(11, idx)`:

| id | constraint | role |
|---|---|---|
| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |
| B | fresh `CardEnc.equals(x_1..x_343, bound=10, top_id=343, mtotalizer)` | exact x count a-1=10 |
| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |
| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=3, top_id=4035+m, mtotalizer)` | exact y count a-8=3 (redundant consequence of A-D, kept as propagation aid) |

With P={line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+10=11 and |N|=8+3=11.

**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=11, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=10 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=3 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.

**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size11 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: summing outside-point incidences gives 8|y|=8*11-56=88-56=32=8*3, but bound3 is retained explicitly as a propagation aid.

For a=11 the numbers are 1+10=11 and 8+3=11 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target12. The equivalence is a paper argument plus finite audits/controls on the actual target11 CNF, not a proof-assistant formalization.

The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=11 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.

## 3. Controls, semantic tests and independent audits

### 3.1 Exact-byte encoder regressions (`control_audit.py`)

On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target12 equals tracked round38 `encode.py`; target13 equals tracked round37; target14 equals tracked round36; target15 tracked round35; target16 tracked round34; target17 tracked round33; target18 tracked round32; target19 tracked round31; target23 and target24 tracked round27; target22 tracked round28; target20 corrected tracked round29. Each of the 60 target/sample regression comparisons records identical clauses, metadata and CNF SHA256, and targets13..24 also equal tracked round38 outputs. The round39 fenced bounds are `x_bound=target-1=10`, `y_bound=target-8=3`, while regression targets retain their prior values (12:11/4, 13:12/5, 14:13/6, 15:14/7, 16:15/8, 17:16/9, 18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).

Diagnostic on the only on-disk tracked reference CNFs: `a23_idx0_mtotalizer.cnf` is 641268 bytes (old pilot layout nclauses 36672) while the final encoder emits 647205 bytes (nclauses 36672), first differing byte 15124; `a24_idx7890_mtotalizer.cnf` is 638550 bytes (old pilot layout nclauses 36534) while the final encoder emits 644317 bytes (nclauses 36534), first differing byte 15103. These tracked round27 files are not byte references; the target23/24 byte regressions against tracked round27 `encode.py` outputs above are exact.

### 3.2 Target11 cardinality blocks and semantics across all ten m values

Representative tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. For each m the target11 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=10)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=3)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 10 is SAT with model x-count 10; every one of 3 selections of size 9 and 3 of size 11 is UNSAT. On the extracted y block: 3 selections of size 3 are SAT with model count 3; 3 of size 2 and 3 of size 4 are UNSAT. On the joint x+y blocks, (10,3) in two selection patterns is SAT with exact model counts (10,3); (9,3),(11,3),(10,2),(10,4) in two patterns are UNSAT. Base clauses A,C,D are identical across targets11,12,13,14,15,16,17,18,19,20,22,23,24 for each tuple while target11 x/y blocks differ from each of the other twelve targets. Fresh x blocks for target11 bound10, target12 bound11, target13 bound12, target14 bound13, target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (all 28 pairs).

| m | idx | nv | clauses | base clauses | x aux / x clauses | y aux | y clauses | x10/y3 | x9,11 / y2,4 |
|---:|---:|---:|---:|---:|---|---:|---:|---|---|
| 96 | 16 | 4,985 | 36,003 | 12,116 | 3,692 / 20,705 | 854 | 3,182 | SAT | UNSAT |
| 98 | 8 | 5,003 | 36,099 | 12,146 | 3,692 / 20,705 | 870 | 3,248 | SAT | UNSAT |
| 99 | 3 | 5,014 | 36,189 | 12,201 | 3,692 / 20,705 | 880 | 3,283 | SAT | UNSAT |
| 100 | 1 | 5,051 | 36,489 | 12,201 | 3,692 / 20,705 | 916 | 3,583 | SAT | UNSAT |
| 101 | 4 | 5,060 | 36,542 | 12,221 | 3,692 / 20,705 | 924 | 3,616 | SAT | UNSAT |
| 102 | 56 | 5,069 | 36,620 | 12,266 | 3,692 / 20,705 | 932 | 3,649 | SAT | UNSAT |
| 103 | 0 | 5,078 | 36,681 | 12,285 | 3,692 / 20,705 | 940 | 3,691 | SAT | UNSAT |
| 104 | 60 | 5,087 | 36,719 | 12,290 | 3,692 / 20,705 | 948 | 3,724 | SAT | UNSAT |
| 111 | 632 | 5,152 | 37,128 | 12,452 | 3,692 / 20,705 | 1,006 | 3,971 | SAT | UNSAT |
| 126 | 9219 | 5,317 | 38,339 | 12,782 | 3,692 / 20,705 | 1,156 | 4,852 | SAT | UNSAT |

As regression checks against the prior encoders, the **target12** CNF was rebuilt at all ten m values with fresh bounds x=11 and y=4: x11 SAT while x10/x12 UNSAT, y4 SAT while y3/y5 UNSAT, joint (11,4) only. Likewise **target13** with x=12,y=5; **target14** with x=13,y=6; **target15** with x=14,y=7; **target16** with x=15,y=8; **target17** with x=16,y=9; **target18** with x=17,y=10; each only its designated pair is accepted. Total **142 controls**, elapsed 355.1800 s.

### 3.3 a24 positive control and forced projection

Target24 idx7890 (m=101, nv 5060, 36,534 clauses) solved SAT with 4,566 conflicts, 5,518 decisions, 1,040,720 propagations, 66 restarts (0.7705 s). Decoded P24 = `0, 64, 91, 95, 144, 148, 159, 168, 170, 176, 192, 225, 241, 268, 281, 291, 308, 313, 337, 352, 365, 374, 383, 391`; N24 = `1, 13, 19, 25, 31, 36, 43, 51, 70, 88, 151, 161, 163, 173, 178, 227, 270, 282, 306, 315, 355, 370, 373, 381`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets; `control_verify.log` retains the verifier output.

No target11 forced-projection positive test was performed because no a11 SAT witness is known or expected: the full-run claim is that all 16,807 target11 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target11_forced_projection.available = false`.

### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)

- Geometry equals tracked round23/24/25 `geom.txt` in line order.
- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}.
- `crossers_for_idx(idx)` mismatches **0** against round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].
- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m.
- m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- Positive-candidate r distribution `{"1": 2239488, "2": 1306368, "3": 435456, "4": 90720, "5": 12096, "6": 1008, "7": 48, "8": 1}`; outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples (these yield the unit not-x clauses of C).
- Elapsed 29.05 s; full JSON in `audit_tuples.json`.

### 3.5 Preflight (`preflight_round39.py`)

Fresh PySAT mtotalizer reference totals: x bound10 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound3 on m lits `top_id=4035+m`:

| m | y literals range | base_nv | y aux | y clauses | nv |
|---:|---|---:|---:|---:|---:|
| 96 | 4036..4131 | 4131 | 854 | 3,182 | 4985 |
| 98 | 4036..4133 | 4133 | 870 | 3,248 | 5003 |
| 99 | 4036..4134 | 4134 | 880 | 3,283 | 5014 |
| 100 | 4036..4135 | 4135 | 916 | 3,583 | 5051 |
| 101 | 4036..4136 | 4136 | 924 | 3,616 | 5060 |
| 102 | 4036..4137 | 4137 | 932 | 3,649 | 5069 |
| 103 | 4036..4138 | 4138 | 940 | 3,691 | 5078 |
| 104 | 4036..4139 | 4139 | 948 | 3,724 | 5087 |
| 111 | 4036..4146 | 4146 | 1006 | 3,971 | 5152 |
| 126 | 4036..4161 | 4161 | 1156 | 4,852 | 5317 |

A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `ff6218667852a3bc75270ed1c2202593e0dcccfb0443398414c6cc2d06e7b719`.

## 4. Full-run execution and provenance

Runner `run_all.py` (generalized from tracked round38): each worker builds `encode.build_instance(11, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.

- Detached full run PID **30044**, launched 2026-12-28 05:16:53 JST; finished 2026-12-28 05:47:21 JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_20261228_054721.json`: `{"todo": 16807, "verified_this_run": 16807, "bad_attempts": 0, "bad_rows": [], "bad_rows_count": 0, "still_missing": [], "still_missing_count": 0, "elapsed_s": 1828.2735424041748, "workers": 12, "chunk_size": 300, "stored_xz_bytes_this_run": 88012780, "raw_bytes_this_run": 424711988}`.
- Run log `full/run_full.log`: start line + 673 progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0; 57 pool generations observed.
- Timing includes the single-core control/preflight/audit work overlapped with the proof workers (and any concurrent unrelated workload on the shared host); solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed 1828.27 s, mean throughput 9.19 rows/s, aggregate sum of solve_s 636.8149 s and drat trims 7541.4030 s across parallel workers.
- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 9,765 B, xz 2,284 B, elapsed 3.0073 s, verified_this_run=1, bad_attempts=0, chunk_size=300; summary retained as `full/pilot_run_summary_20261228_051643.json`) preceded and is superseded by the full run; `full/results.tsv` was opened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.

## 5. Post-run integrity

1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total 88,012,780 B, raw total 424,711,988 B, proof files 16,807, unexpected []. `results_sorted.tsv` SHA256 `758b0357a5bcf7b98058928c855604a335dc7e863d696f47e979d2b51acb4862`. Summary `full/results_summary_all.json` (aggregate/report elapsed 59.74 s).
2. **reverify_sample.py**: selects 221 indices = every 100th index over the full range plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target11 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **221/221 VERIFIED, bad 0, 18.02 s**; details `full/reverify_sample.json`.
3. **postaudit_round39.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a11_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, 0.62 s.
4. **RAT core**: sum of `drat_rat_core` = 0; positive rows 0. Every verified core is RUP-only.

## 6. drat-trim provenance and smoke

- Source copied from tracked round37 `drat-trim.c`, SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`) and tracked round35/36/37/38 copies.
- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `9ae27d23ced2315e70481bf66d9acd61354fb368cc25de2b7dc4fc06a0c45419`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on all 16,807 target11 proofs plus the fresh sample.

## 7. Trusted base and scope

What is certified: for each of the 16,807 tuples, the exact target11 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target11 models and normalized partial-spread trades of size11; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target11 and target12..18 regressions), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=11 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=11 (alongside the already tracked a12..a23 DRAT results, rounds27-38); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 8. Scratch artifacts and SHA256

- `encode.py`: `c20ee45a9b051db22c67dabb546368b4f109905585a2ec3c589797ef520f200f`
- `run_all.py`: `3ea46ec862020d7cf65929d867415b6e36c7493b7a43ad6a479a071d14d42208`
- `summarize.py`: `33f2f4ac1fe0f9b7eae44b6566de690b842dfc0987ccec43b4fb70b8ef74001e`
- `reverify_sample.py`: `f782afa33ef12fc975f647913cbfd096a901e734d6c092d2577984995a20a656`
- `postaudit_round39.py`: `655b84f814423585f6873faa755c1dec7d0df522a74c771f9f1d26a1195bd790`
- `preflight_round39.py`: `7c18c0d5d70beb54360162a06d25c67d83c1c9b337b444e1dbd4800f8f5c272d`
- `control_audit.py`: `fa9efae1abdab34afa5a2555baae1b5596635c82d03bbb5574011de614feb508`
- `audit_tuples.py`: `0e8f9bd5d618ba8ac156356f4be163235e3317ea8c75d274f58bc5a6ae9f23da`
- `render_reports_round39.py`: `006566e0617eae2492f24bd5ff6f25faf3481d8d0a690240905c72a8d4c3ffee`
- `drat-trim.c`: `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `verify_found.py`: `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `common.py`: `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `drat-trim.exe`: `9ae27d23ced2315e70481bf66d9acd61354fb368cc25de2b7dc4fc06a0c45419`
- `full/results_sorted.tsv`: `758b0357a5bcf7b98058928c855604a335dc7e863d696f47e979d2b51acb4862`
- `full/results.tsv`: `2d965b96122c431f11ee289d5af9080c888cae89f30f747d5b627e5884666f0b`
- `full/results_summary_all.json`: `6b4e40f71bb59786e4178dcf64370e53ef826cd3939b0cba4f3eb30ffc33b34f`
- `full/reverify_sample.json`: `8018f03df4bc1507992ba0fdd8f93604a4aac7aaa826d397bce180d61760467a`
- `full/run_full.log`: `d5aa9f1e3ef8df929b819723fd924302bafdbea723a126145baa2326b5e8afcf`
- `full/run_summary_20261228_054721.json`: `f3da74f0beb4e2aaa24082d35b25678c4da6f631af82714ece057fae5cda13f7`
- `full/run_pilot_idx0.log`: `86b7f092961fd93d38099dede5e0224e4733b61c036d2df083fd87a1cb7e139f`
- `full/pilot_run_summary_20261228_051643.json`: `500ff1416d6ecca5282a3d7f702bbeeed43c31bf8b23a3f053589b267d342a5c`
- `postaudit_round39.json`: `bc23c820239aa8ee54b57229981d8858ac033db83561d380ab92c1e19924dc26`
- `control_audit.json`: `b5bd560870f22b5e7b8a2d7c8971d4440c15097562d03504ca6130759bd6a6c5`
- `audit_tuples.json`: `85eb3cc381ad8ad9421767e775a94d4da76dc6069c8a10be018b9aec6493759a`
- `preflight_round39.json`: `898e9554ec9aa9bc770df6af30b6499807923574c2907a67f1d6f7aeaf7c3d6e`
- `control_verify.log`: `6915acc5688dd80d417d55e2d7aea4f06eb2b232386ab2760a1e8895ad71241d`
- `control_a24_idx7890_decoded.json`: `e902f20779b4baaa141795d041d5481d50ab8f053bde03cddf24192296282660`
- `control_a24_idx7890_verify_input.json`: `e364bdbc7f28b2056369bb2d8db76e385d71d2f04db93aa99e46f28817b8a1be`

_Rendered 2026-12-28 05:49:30 from final audited artifacts in 0.18 s._
