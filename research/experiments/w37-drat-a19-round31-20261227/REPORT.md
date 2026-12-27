# Round31 report: machine-checked DRAT for all 16,807 target19 partial-spread tuple encodings

## 1. Result

For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-29), the fixed-tuple direct CNF for target **a=19** with exact x-cardinality bound **a-1=18** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=11** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.

| metric | total | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve seconds | 2652.9994 | 0.1579 | 0.1399 | 0.0298 | 19.8361 |
| drat-trim seconds | 6300.9420 | 0.3749 | 0.3580 | 0.1540 | 18.8970 |
| conflicts | 20,296,113 | 1207.6 | 1087.0 | 276.0 | 195737.0 |
| decisions | 24,380,699 | 1450.6 | 1326.0 | 313.0 | 227208.0 |
| propagations | 5,374,224,388 | 319761.1 | 278409.0 | 75608.0 | 29426416.0 |
| restarts | 399,615 | 23.8 | 19.0 | 0.0 | 3344.0 |
| proof total lines | 141,636,503 | 8427.2 | 6620.0 | 1396.0 | 515204.0 |
| proof addition lines | 65,643,206 | 3905.7 | 3182.0 | 753.0 | 256771.0 |
| proof deletion lines | 75,993,297 | 4521.5 | 3392.0 | 586.0 | 258433.0 |
| raw proof bytes | 1,448,271,200 | 86170.7 | 69777.0 | 20684.0 | 16671795.0 |
| xz proof bytes | 345,981,804 | 20585.6 | 17332.0 | 5244.0 | 3511484.0 |
| drat core clauses | 51,119,945 | 3041.6 | 3001.0 | 1534.0 | 13323.0 |
| drat core lemmas | 15,771,797 | 938.4 | 817.0 | 195.0 | 157542.0 |
| drat lemmas | 65,660,013 | 3906.7 | 3183.0 | 754.0 | 256772.0 |
| drat resolution steps | 625,325,738 | 37206.3 | 31723.0 | 7502.0 | 7151766.0 |
| drat RAT lemmas in core | 0 | 0.0 | 0.0 | 0.0 | 0.0 |
| drat redundant literals | 9,326,415 | 554.9 | 439.0 | 46.0 | 106350.0 |
| worker wall seconds | 18813.8773 | 1.1194 | 0.9467 | 0.5167 | 55.2783 |

Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **345,981,804 bytes (329.95 MiB)** raw 1,448,271,200 bytes (1381.18 MiB).

### Hardest tuples

| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |
|---:|---|---|
| 1 | idx9219: 3,511,484 B, 195,737 conflicts, 19.8361 s | idx9219: 19.8361 s, 195,737 conflicts, 3,511,484 B |
| 2 | idx7909: 238,216 B, 7,705 conflicts, 1.8787 s | idx7909: 1.8787 s, 7,705 conflicts, 238,216 B |
| 3 | idx6744: 236,712 B, 7,373 conflicts, 1.5319 s | idx13486: 1.7842 s, 2,577 conflicts, 45,172 B |
| 4 | idx11946: 236,040 B, 6,531 conflicts, 1.2595 s | idx6300: 1.5606 s, 7,063 conflicts, 210,256 B |
| 5 | idx4220: 232,804 B, 6,535 conflicts, 1.5065 s | idx953: 1.5469 s, 6,478 conflicts, 227,404 B |

The solve-hardest tuple idx9219 (m=126) is also the largest-xz tuple: it accounts for 1.01% of stored xz bytes and 19.8 s of the 2653.0 s solve total. Excluding it, the next largest solve is 1.8787 s (idx7909) and the next largest xz is 238,216 B (idx7909).

### Distributions

- m=|C12| -> tuples: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`
- nv -> tuples: `{"4985": 504, "5003": 2016, "5014": 3864, "5051": 5292, "5060": 3402, "5069": 672, "5078": 504, "5087": 504, "5152": 48, "5317": 1}`
- proof_mode: `{'deletion_free': 16807}`; drat_status: `{'VERIFIED': 16807}`; drat_exit: `{'0': 16807}`; status: `{'UNSAT_VERIFIED': 16807}`
- RAT core positive rows: 0; sum drat_rat_core = 0 (every verified proof core is RUP-only)

## 2. Target19 encoding and why it corresponds to a=19 trades

The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-29. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.

Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.

Clauses of `encode.build_instance(19, idx)`:

| id | constraint | role |
|---|---|---|
| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |
| B | fresh `CardEnc.equals(x_1..x_343, bound=18, top_id=343, mtotalizer)` | exact x count a-1=18 |
| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |
| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=11, top_id=4035+m, mtotalizer)` | exact y count a-8=11 (redundant consequence of A-D, kept as propagation aid) |

With P={line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+18=19 and |N|=8+11=19.

**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=19, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=18 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=11 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.

**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size19 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: summing outside-point incidences gives 8|y|=8(a-1)-56=8(a-8) (using A for the 56 Z0 incidences), but bound11 is retained explicitly as a propagation aid.

For a=19 the numbers are 1+18=19 and 8+11=19 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one fewer x-line and one fewer y-line than target20. The equivalence is a paper argument plus finite audits/controls on the actual target19 CNF, not a proof-assistant formalization.

The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=19 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.

## 3. Controls, semantic tests and independent audits

### 3.1 Exact-byte encoder regressions (`control_audit.py`)

On idx 0,1,100,7890,16806, our scratch `encode.py` generated DIMACS bytes identical to the tracked references: target23 and target24 equal tracked round27 `encode.py`; target22 equals tracked round28; target20 equals corrected tracked round29. Each of the 20 target/sample comparisons records identical clauses, identical metadata and equal CNF SHA256. The fenced target19 bounds were `x_bound=target-1=18`, `y_bound=target-8=11`, while all other targets retain their prior values (20: 19/12, 22: 21/14, 23/24: 22/15).

### 3.2 Target19 cardinality blocks and semantics across all ten m values

Representative tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. 
For each m the target19 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=18)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=11)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 18 is SAT with model x-count 18; every one of 3 selections of size 17 and 3 of size 19 is UNSAT. On the extracted y block: 3 selections of size 11 are SAT with model count 11; 3 of size 10 and 3 of size 12 are UNSAT. On the joint x+y blocks, (18,11) in two selection patterns is SAT with exact model counts (18,11); (17,11),(19,11),(18,10),(18,12) in two patterns are UNSAT. Base clauses A,C,D are identical across targets19,20,22,23,24 for each tuple while target19 x/y blocks differ from both target20 and target23. Total **32 controls** (timing 44.78 s).

| m | idx | nv | clauses | base clauses | x aux (3,692) / x clauses (20,722) | y aux | y clauses | x18/y11 | x17,19 / y10,12 |
|---:|---:|---:|---:|---:|---|---:|---:|---|---|
| 96 | 16 | 4,985 | 36,020 | 12,116 | 3692 / 20722 | 854 | 3182 | SAT | UNSAT |
| 98 | 8 | 5,003 | 36,116 | 12,146 | 3692 / 20722 | 870 | 3248 | SAT | UNSAT |
| 99 | 3 | 5,014 | 36,206 | 12,201 | 3692 / 20722 | 880 | 3283 | SAT | UNSAT |
| 100 | 1 | 5,051 | 36,506 | 12,201 | 3692 / 20722 | 916 | 3583 | SAT | UNSAT |
| 101 | 4 | 5,060 | 36,568 | 12,221 | 3692 / 20722 | 924 | 3625 | SAT | UNSAT |
| 102 | 56 | 5,069 | 36,646 | 12,266 | 3692 / 20722 | 932 | 3658 | SAT | UNSAT |
| 103 | 0 | 5,078 | 36,698 | 12,285 | 3692 / 20722 | 940 | 3691 | SAT | UNSAT |
| 104 | 60 | 5,087 | 36,736 | 12,290 | 3692 / 20722 | 948 | 3724 | SAT | UNSAT |
| 111 | 632 | 5,152 | 37,154 | 12,452 | 3692 / 20722 | 1006 | 3980 | SAT | UNSAT |
| 126 | 9219 | 5,317 | 38,356 | 12,782 | 3692 / 20722 | 1156 | 4852 | SAT | UNSAT |

| m | idx | crossers | target19 nv | nclauses | base clauses | base identical targets19/20/22/23/24 |
|---:|---:|---|---:|---:|---:|---|
| 96 | 16 | [1, 13, 19, 22, 29, 36, 45, 52] | 4985 | 36,020 | 12,116 | yes |
| 98 | 8 | [1, 13, 19, 22, 29, 36, 44, 51] | 5003 | 36,116 | 12,146 | yes |
| 99 | 3 | [1, 13, 19, 22, 29, 36, 43, 53] | 5014 | 36,206 | 12,201 | yes |
| 100 | 1 | [1, 13, 19, 22, 29, 36, 43, 51] | 5051 | 36,506 | 12,201 | yes |
| 101 | 4 | [1, 13, 19, 22, 29, 36, 43, 54] | 5060 | 36,568 | 12,221 | yes |
| 102 | 56 | [1, 13, 19, 22, 29, 37, 44, 50] | 5069 | 36,646 | 12,266 | yes |
| 103 | 0 | [1, 13, 19, 22, 29, 36, 43, 50] | 5078 | 36,698 | 12,285 | yes |
| 104 | 60 | [1, 13, 19, 22, 29, 37, 44, 54] | 5087 | 36,736 | 12,290 | yes |
| 111 | 632 | [1, 13, 19, 22, 30, 41, 49, 52] | 5152 | 37,154 | 12,452 | yes |
| 126 | 9219 | [1, 13, 19, 25, 34, 42, 44, 50] | 5317 | 38,356 | 12,782 | yes |

### 3.3 a24 positive control and forced projection

Target24 idx7890 (m=101, nv5060, 36534 clauses) solved SAT with 4,566 conflicts, 5,518 decisions, 1,040,720 propagations, 66 restarts (0.5772 s). Decoded P24 = `0, 64, 91, 95, 144, 148, 159, 168, 170, 176, 192, 225, 241, 268, 281, 291, 308, 313, 337, 352, 365, 374, 383, 391`; N24 = `1, 13, 19, 25, 31, 36, 43, 51, 70, 88, 151, 161, 163, 173, 178, 227, 270, 282, 306, 315, 355, 370, 373, 381`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence histogram {0:208,1:192}, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets.

No target19 forced-projection positive test was performed because no a19 SAT witness is known or expected: the full-run claim is that all 16,807 target19 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target19_forced_projection.available = false`.

### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)

- Geometry equals tracked round23/24/25 `geom.txt` in line order.
- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}.
- `crossers_for_idx(idx)` mismatches **0** against round23 a20 progress_final, round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].
- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m. m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- Positive-candidate r distribution `{"1": 2239488, "2": 1306368, "3": 435456, "4": 90720, "5": 12096, "6": 1008, "7": 48, "8": 1}`; outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples (these yield the unit not-x clauses of C).

### 3.5 Preflight (`preflight_round31.py`)

Fresh PySAT mtotalizer reference totals: x bound18 on 343 lits `top_id=343`: aux3692, clauses20,722, xtop4035. For each m, y bound11 on m lits `top_id=4035+m`:

| m | y literals range | base_nv | y aux | y clauses | nv |
|---:|---|---:|---:|---:|---:|
| 96 | 4036..4131 | 4131 | 854 | 3182 | 4985 |
| 98 | 4036..4133 | 4133 | 870 | 3248 | 5003 |
| 99 | 4036..4134 | 4134 | 880 | 3283 | 5014 |
| 100 | 4036..4135 | 4135 | 916 | 3583 | 5051 |
| 101 | 4036..4136 | 4136 | 924 | 3625 | 5060 |
| 102 | 4036..4137 | 4137 | 932 | 3658 | 5069 |
| 103 | 4036..4138 | 4138 | 940 | 3691 | 5078 |
| 104 | 4036..4139 | 4139 | 948 | 3724 | 5087 |
| 111 | 4036..4146 | 4146 | 1006 | 3980 | 5152 |
| 126 | 4036..4161 | 4161 | 1156 | 4852 | 5317 |

A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `8a484925e3811b20ed9a37ca3eec8fc1999c918a5ecd1795dbacfe1d08d8dada`.

## 4. Full-run execution and provenance

Runner `run_all.py` (generalized from corrected tracked round29): each worker builds `encode.build_instance(19, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.

- Detached full run PID **21692**, launched 2026-12-27 19:46:32 JST; finished 20:14:57 JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_20261227_201457.json`: `{"todo": 16807, "verified_this_run": 16807, "bad_attempts": 0, "bad_rows_count": 0, "still_missing": [], "still_missing_count": 0, "elapsed_s": 1705.4363403320312, "workers": 12, "chunk_size": 300, "stored_xz_bytes_this_run": 345981804, "raw_bytes_this_run": 1448271200}`.
- Run log `full/run_full.log`: start line + 673 progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0.
- Timing includes short single-core control/preflight/audit work overlapped early while the 12 proof workers ran; solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed 1705.44 s, mean throughput 9.85 rows/s, aggregate sum of solve_s 2653.00 s and drat trims 6300.94 s across parallel workers.
- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 100,028 B, xz 24,520 B, UNSAT_VERIFIED drat VERIFIED exit0) preceded and is superseded by the full run; `full/results.tsv` was reopened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.

## 5. Post-run integrity

1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total 345,981,804 B, raw total 1,448,271,200 B, proof files 16807, unexpected []. `results_sorted.tsv` SHA256 `8dbaf2762aaf7be28393acbba652cdbb8702605e288d0b2061b5ad3beb770551`. Summary `full/results_summary_all.json`.
2. **reverify_sample.py**: selects 200 indices = every 100th index over the full range plus 0,1,7855,7873,7874,7886,7890,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target19 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **200/200 VERIFIED, bad 0, 80.78 s**; details `full/reverify_sample.json`.
3. **postaudit_round31.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a19_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, 0.37 s.
4. **RAT core**: sum of `drat_rat_core` = 0; positive rows 0. Every verified core is RUP-only.

## 6. drat-trim provenance and smoke

- Source copied from tracked round29 `drat-trim.c`, SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, equal to tracked round28/round27 and tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`).
- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `0da4a2bda499861ef4d455e40fb7bfa53eb6f1f5ec8b16c597f92d04cc53d7eb`. Its hash differs from the round29 scratch build hash recorded in the tracked round29 README (same source hash and flags), as expected for path/toolchain-dependent builds; correctness is evidenced by the checker's `s VERIFIED` outputs on the tracked round27 pilot smoke and all 16,807 target19 proofs plus the fresh sample.
- Pilot smoke `drat_trim_round27_pilot.log`: tracked round27 `a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat`, `s VERIFIED`, exit0. That tracked CNF is target23 shaped, not target19; it only smoke-tests the compiled checker. The target19 idx0 pilot is separately recorded in `full/run_pilot_idx0.log`.

## 7. Trusted base and scope

What is certified: for each of the 16,807 tuples, the exact target19 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target19 models and normalized partial-spread trades of size19; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=19 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=19; it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, does not reprove a20/a21/a22/a23 DRAT or fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 8. Scratch artifacts and SHA256

- `encode.py`: `f788223dd14e84645e790f940773290cab34fdad0e66556a0771df49beb7f010`
- `run_all.py`: `164d4c42ca42a6ecbfb966b5aa5cb1972e0ec7df7d177ec1169a7364c8f339c4`
- `summarize.py`: `c739b85546423f694222b7ba1cca546c17ad6dd0ebb6293c173df48a51b743a3`
- `reverify_sample.py`: `a4670b927d565014e6eac3df12a41f236a30ed3a47b01ac051980b6d289520fc`
- `postaudit_round31.py`: `a3f59fb54a1061159d37cee772cbaf64a6b9ac736c3cefadb4c5819838e1b2fd`
- `preflight_round31.py`: `30ae6bf9f0694b14e5cbbb7a32865ba3e80772253f883969f4eb40268b09fafc`
- `control_audit.py`: `e9614c59b7640ed6fafc24ec766f25bbd6f39dcf3807221450a93a251d27fa9d`
- `audit_tuples.py`: `0b878b0093f0bfd13f5b4f711a7e41c0637cca3d329867be87437f4467eac0a7`
- `render_reports_round31.py`: `2160b1a6b2eb163a2102461b3a6774eec350bce4d43e22b190ae26234c180afd`
- `drat-trim.c`: `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `lrat-check.c`: `6283834a55a39b2b879ee18e7542ad3e969eba564eee5e4ec28cdf39d68a95d0`
- `verify_found.py`: `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `common.py`: `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `drat-trim.exe` (compiled): `0da4a2bda499861ef4d455e40fb7bfa53eb6f1f5ec8b16c597f92d04cc53d7eb`
- `full/results_sorted.tsv`: `8dbaf2762aaf7be28393acbba652cdbb8702605e288d0b2061b5ad3beb770551`
- `full/results.tsv`: `61e012cc8141c570b550956b6fccb80382c04266f654aedbcaed91aa181fac79`
- `full/results_summary_all.json`: `3f92286f727e3629dbec0a787835762641fe5c3c324cc0b8f7edeb5275504019`
- `full/reverify_sample.json`: `714062ce5f398a411c704618240d05f1aaf1b11f8423ee7bf2eab813fd6e1ee0`
- `full/run_full.log`: `948c1ffcc7626bcf66ed9f5cccb18d089bd6421a271693fe7bf366503cb5418a`; `run_summary_20261227_201457.json`: `3ceb581e74cdcc7976ce1e58dc1351dc20bff90754822382f9df2650558e7309`
- `postaudit_round31.json`: `113617b74ab57f233a53613d4effc060fbb03589970396d7efce6af5d3847ff0`; `control_audit.json`: `15580e07f218ca1188151da7732d0fbf6190861ce134603344ed2bea0c062e61`; `audit_tuples.json`: `f8051697f52547e7467952ad3685fba80b2febe623bd7b5e1e56999aab550252`; `preflight_round31.json`: `e5b73342343273384984fbc7112bfa476e96c9c2426b39dea40053e9a9b8c452`

