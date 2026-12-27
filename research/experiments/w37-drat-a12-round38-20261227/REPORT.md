# Round38 report: machine-checked DRAT for all 16,807 target12 partial-spread tuple encodings

## 1. Result

For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-37), the fixed-tuple direct CNF for target **a=12** with exact x-cardinality bound **a-1=11** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=4** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.

| metric | total | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve seconds | 1695.9703 | 0.1009 | 0.0853 | 0.0119 | 0.6733 |
| drat-trim seconds | 8863.9230 | 0.5274 | 0.4860 | 0.2230 | 1.9210 |
| conflicts | 8,563,295 | 509.5076 | 462 | 40 | 2,804 |
| decisions | 10,620,321 | 631.8987 | 574 | 51 | 3,271 |
| propagations | 2,645,456,116 | 157402.0418 | 143,945 | 17,108 | 751,084 |
| restarts | 207,145 | 12.3249 | 9 | 0 | 107 |
| proof total lines | 238,436,898 | 14186.7613 | 16,750 | 601 | 37,631 |
| proof addition lines | 99,021,404 | 5891.6763 | 6,886 | 560 | 12,976 |
| proof deletion lines | 139,415,494 | 8295.0850 | 9,903 | 8 | 25,603 |
| raw proof bytes | 1,573,749,803 | 93636.5683 | 109,669 | 6,841 | 352,117 |
| xz proof bytes | 252,320,120 | 15012.7994 | 16,440 | 1,604 | 70,764 |
| drat core clauses | 31,728,629 | 1887.8223 | 1,827 | 395 | 4,755 |
| drat core lemmas | 6,441,511 | 383.2636 | 343 | 17 | 2,614 |
| drat lemmas | 99,038,211 | 5892.6763 | 6,887 | 561 | 12,977 |
| drat resolution steps | 337,002,090 | 20051.2935 | 18,818 | 1,206 | 122,264 |
| drat RAT lemmas in core | 0 | 0.0000 | 0 | 0 | 0 |
| drat redundant literals | 3,920,582 | 233.2708 | 204 | 0 | 2,721 |
| worker wall seconds | 27519.1890 | 1.6374 | 1.4444 | 0.6308 | 10.6649 |

Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **252,320,120 bytes (240.63 MiB)**, raw 1,573,749,803 bytes (1500.84 MiB).

### Hardest tuples

| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |
|---:|---|---|
| 1 | idx8533: 70,764 B, 2,804 conflicts, 0.3594 s | idx16386: 0.6733 s, 1,074 conflicts, 22,724 B |
| 2 | idx10330: 44,940 B, 1,886 conflicts, 0.3414 s | idx1889: 0.6079 s, 1,281 conflicts, 29,408 B |
| 3 | idx2969: 38,152 B, 915 conflicts, 0.1405 s | idx16449: 0.5391 s, 1,092 conflicts, 24,592 B |
| 4 | idx7498: 37,708 B, 1,333 conflicts, 0.1672 s | idx16740: 0.5204 s, 1,275 conflicts, 26,220 B |
| 5 | idx5424: 36,552 B, 911 conflicts, 0.2271 s | idx6841: 0.5200 s, 1,388 conflicts, 28,836 B |

The solve-hardest tuple is idx16386 (22,724 B xz, 0.6733 s = 0.04% of the 1695.9703 s solve total); the largest-xz tuple is idx8533 (70,764 B xz = 0.03% of stored xz bytes, 2,804 conflicts, 0.3594 s solve).

### Distributions

- m=|C12| -> tuples: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`
- nv -> tuples: `{"4985": 504, "5003": 2016, "5014": 3864, "5051": 5292, "5060": 3402, "5069": 672, "5078": 504, "5087": 504, "5152": 48, "5317": 1}`
- proof_mode: `{'deletion_free': 16807}`; drat_status: `{'VERIFIED': 16807}`; drat_exit: `{'0': 16807}`; status: `{'UNSAT_VERIFIED': 16807}`
- RAT core positive rows: 0; sum drat_rat_core = 0 (every verified proof core is RUP-only)

## 2. Target12 encoding and why it corresponds to a=12 trades

The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-37. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.

Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.

Clauses of `encode.build_instance(12, idx)`:

| id | constraint | role |
|---|---|---|
| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |
| B | fresh `CardEnc.equals(x_1..x_343, bound=11, top_id=343, mtotalizer)` | exact x count a-1=11 |
| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |
| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=4, top_id=4035+m, mtotalizer)` | exact y count a-8=4 (redundant consequence of A-D, kept as propagation aid) |

With P={line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+11=12 and |N|=8+4=12.

**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=12, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=11 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=4 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.

**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size12 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: summing outside-point incidences gives 8|y|=8*12-56=96-56=40=8*4, but bound4 is retained explicitly as a propagation aid.

For a=12 the numbers are 1+11=12 and 8+4=12 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target13. The equivalence is a paper argument plus finite audits/controls on the actual target12 CNF, not a proof-assistant formalization.

The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=12 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.

## 3. Controls, semantic tests and independent audits

### 3.1 Exact-byte encoder regressions (`control_audit.py`)

On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target13 equals tracked round37 `encode.py`; target14 equals tracked round36; target15 tracked round35; target16 tracked round34; target17 tracked round33; target18 tracked round32; target19 tracked round31; target23 and target24 tracked round27; target22 tracked round28; target20 corrected tracked round29. Each of the 55 target/sample regression comparisons records identical clauses, metadata and CNF SHA256, and targets13..24 also equal tracked round37 outputs. The round38 fenced bounds are `x_bound=target-1=11`, `y_bound=target-8=4`, while regression targets retain their prior values (13:12/5, 14:13/6, 15:14/7, 16:15/8, 17:16/9, 18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).

Diagnostic on the only on-disk tracked reference CNFs: `a23_idx0_mtotalizer.cnf` is 641268 bytes (old pilot layout nclauses 36672) while the final encoder emits 647205 bytes (nclauses 36672), first differing byte 15124; `a24_idx7890_mtotalizer.cnf` is 638550 bytes (old pilot layout nclauses 36534) while the final encoder emits 644317 bytes (nclauses 36534), first differing byte 15103. These tracked round27 files are not byte references; the target23/24 byte regressions against tracked round27 `encode.py` outputs above are exact.

### 3.2 Target12 cardinality blocks and semantics across all ten m values

Representative tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. For each m the target12 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=11)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=4)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 11 is SAT with model x-count 11; every one of 3 selections of size 10 and 3 of size 12 is UNSAT. On the extracted y block: 3 selections of size 4 are SAT with model count 4; 3 of size 3 and 3 of size 5 are UNSAT. On the joint x+y blocks, (11,4) in two selection patterns is SAT with exact model counts (11,4); (10,4),(12,4),(11,3),(11,5) in two patterns are UNSAT. Base clauses A,C,D are identical across targets12,13,14,15,16,17,18,19,20,22,23,24 for each tuple while target12 x/y blocks differ from each of the other eleven targets. Fresh x blocks for target12 bound11, target13 bound12, target14 bound13, target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (all 21 pairs).

| m | idx | nv | clauses | base clauses | x aux / x clauses | y aux | y clauses | x11/y4 | x10,12 / y3,5 |
|---:|---:|---:|---:|---:|---|---:|---:|---|---|
| 96 | 16 | 4,985 | 36,003 | 12,116 | 3,692 / 20,705 | 854 | 3,182 | SAT | UNSAT |
| 98 | 8 | 5,003 | 36,099 | 12,146 | 3,692 / 20,705 | 870 | 3,248 | SAT | UNSAT |
| 99 | 3 | 5,014 | 36,189 | 12,201 | 3,692 / 20,705 | 880 | 3,283 | SAT | UNSAT |
| 100 | 1 | 5,051 | 36,489 | 12,201 | 3,692 / 20,705 | 916 | 3,583 | SAT | UNSAT |
| 101 | 4 | 5,060 | 36,542 | 12,221 | 3,692 / 20,705 | 924 | 3,616 | SAT | UNSAT |
| 102 | 56 | 5,069 | 36,620 | 12,266 | 3,692 / 20,705 | 932 | 3,649 | SAT | UNSAT |
| 103 | 0 | 5,078 | 36,672 | 12,285 | 3,692 / 20,705 | 940 | 3,682 | SAT | UNSAT |
| 104 | 60 | 5,087 | 36,719 | 12,290 | 3,692 / 20,705 | 948 | 3,724 | SAT | UNSAT |
| 111 | 632 | 5,152 | 37,128 | 12,452 | 3,692 / 20,705 | 1,006 | 3,971 | SAT | UNSAT |
| 126 | 9219 | 5,317 | 38,339 | 12,782 | 3,692 / 20,705 | 1,156 | 4,852 | SAT | UNSAT |

As regression checks against the prior encoders, the **target13** CNF was rebuilt at all ten m values with fresh bounds x=12 and y=5: x12 SAT while x11/x13 UNSAT, y5 SAT while y4/y6 UNSAT, joint (12,5) only. Likewise **target14** with x=13,y=6; **target15** with x=14,y=7; **target16** with x=15,y=8; **target17** with x=16,y=9; **target18** with x=17,y=10; each only its designated pair is accepted. Total **127 controls**, elapsed 385.2300 s.

### 3.3 a24 positive control and forced projection

Target24 idx7890 (m=101, nv 5060, 36,534 clauses) solved SAT with 4,566 conflicts, 5,518 decisions, 1,040,720 propagations, 66 restarts (1.2384 s). Decoded P24 = `0, 64, 91, 95, 144, 148, 159, 168, 170, 176, 192, 225, 241, 268, 281, 291, 308, 313, 337, 352, 365, 374, 383, 391`; N24 = `1, 13, 19, 25, 31, 36, 43, 51, 70, 88, 151, 161, 163, 173, 178, 227, 270, 282, 306, 315, 355, 370, 373, 381`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets; `control_verify.log` retains the verifier output.

No target12 forced-projection positive test was performed because no a12 SAT witness is known or expected: the full-run claim is that all 16,807 target12 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target12_forced_projection.available = false`.

### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)

- Geometry equals tracked round23/24/25 `geom.txt` in line order.
- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}.
- `crossers_for_idx(idx)` mismatches **0** against round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].
- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m.
- m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- Positive-candidate r distribution `{"1": 2239488, "2": 1306368, "3": 435456, "4": 90720, "5": 12096, "6": 1008, "7": 48, "8": 1}`; outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples (these yield the unit not-x clauses of C).
- Elapsed 28.78 s; full JSON in `audit_tuples.json`.

### 3.5 Preflight (`preflight_round38.py`)

Fresh PySAT mtotalizer reference totals: x bound11 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound4 on m lits `top_id=4035+m`:

| m | y literals range | base_nv | y aux | y clauses | nv |
|---:|---|---:|---:|---:|---:|
| 96 | 4036..4131 | 4131 | 854 | 3,182 | 4985 |
| 98 | 4036..4133 | 4133 | 870 | 3,248 | 5003 |
| 99 | 4036..4134 | 4134 | 880 | 3,283 | 5014 |
| 100 | 4036..4135 | 4135 | 916 | 3,583 | 5051 |
| 101 | 4036..4136 | 4136 | 924 | 3,616 | 5060 |
| 102 | 4036..4137 | 4137 | 932 | 3,649 | 5069 |
| 103 | 4036..4138 | 4138 | 940 | 3,682 | 5078 |
| 104 | 4036..4139 | 4139 | 948 | 3,724 | 5087 |
| 111 | 4036..4146 | 4146 | 1006 | 3,971 | 5152 |
| 126 | 4036..4161 | 4161 | 1156 | 4,852 | 5317 |

A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `4c62e36aa1e749862f713ee2a6fd151598e48b536169d541f305147dd4e581a3`.

## 4. Full-run execution and provenance

Runner `run_all.py` (generalized from tracked round37): each worker builds `encode.build_instance(12, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.

- Detached full run PID **2620**, launched 2026-12-28 04:11:00 JST; finished 2026-12-28 04:51:29 JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_20261228_045130.json`: `{"todo": 16807, "verified_this_run": 16807, "bad_attempts": 0, "bad_rows": [], "bad_rows_count": 0, "still_missing": [], "still_missing_count": 0, "elapsed_s": 2429.7456498146057, "workers": 12, "chunk_size": 300, "stored_xz_bytes_this_run": 252320120, "raw_bytes_this_run": 1573749803}`.
- Run log `full/run_full.log`: start line + 673 progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0; 57 pool generations observed.
- Timing includes the single-core control/preflight/audit work overlapped with the proof workers (and any concurrent unrelated workload on the shared host); solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed 2429.75 s, mean throughput 6.92 rows/s, aggregate sum of solve_s 1695.9703 s and drat trims 8863.9230 s across parallel workers.
- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 108,346 B, xz 15,540 B, elapsed 2.1002 s, verified_this_run=1, bad_attempts=0; summary retained as `full/pilot_run_summary_20261228_041051.json`) preceded and is superseded by the full run; `full/results.tsv` was opened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.

## 5. Post-run integrity

1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total 252,320,120 B, raw total 1,573,749,803 B, proof files 16,807, unexpected []. `results_sorted.tsv` SHA256 `bfac7720f22771e149194470ae37c5888debea56d44a22c8417b992574b01213`. Summary `full/results_summary_all.json` (aggregate/report elapsed 87.05 s).
2. **reverify_sample.py**: selects 219 indices = every 100th index over the full range plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target12 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **219/219 VERIFIED, bad 0, 67.55 s**; details `full/reverify_sample.json`.
3. **postaudit_round38.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a12_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, 1.75 s.
4. **RAT core**: sum of `drat_rat_core` = 0; positive rows 0. Every verified core is RUP-only.

## 6. drat-trim provenance and smoke

- Source copied from tracked round37 `drat-trim.c`, SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`) and tracked round35/36/37 copies.
- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `8b34236e7c9f665b5ddea1dc93a42e3686afbc7c9070de61b2c8b6a4a777cbf1`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on all 16,807 target12 proofs plus the fresh sample.

## 7. Trusted base and scope

What is certified: for each of the 16,807 tuples, the exact target12 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target12 models and normalized partial-spread trades of size12; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target12 and target13..18 regressions), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=12 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=12 (alongside the already tracked a13..a23 DRAT results, rounds27-37); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 8. Scratch artifacts and SHA256

- `encode.py`: `c0dcf1faaf9f20f792eb86dd2328f150757db6bc2412e98e408269708a70157d`
- `run_all.py`: `3946a852fcbdc7ea2bc1775560283e8fa517b7ef0d424907534c0ff5dfb4ccb5`
- `summarize.py`: `4cff605f355bf3db799f6fe1a41c66ccdc311c251a1c0eea47cfbc866f63bd3d`
- `reverify_sample.py`: `5e8a33b4a8bc0ad995305546f8b86ad8bd14478dff4742c3eb52bb4ffccf5aa9`
- `postaudit_round38.py`: `3883f70ac54740af9beafc720605aa45e77a152809e6c590981edead1d55b9c5`
- `preflight_round38.py`: `af4a00d618139c42dcf88d22d8d0511c914b97ec8ec61d512c092dfac1b463f6`
- `control_audit.py`: `3af3e710e4a8f78bbb7847df2babc76337a24de6d4bb45b804f032faf48e265c`
- `audit_tuples.py`: `0e8f9bd5d618ba8ac156356f4be163235e3317ea8c75d274f58bc5a6ae9f23da`
- `render_reports_round38.py`: `e41f9d0b17e0a10b3f64eff2ebc742354258f32ba3cb8347812e57693b808980`
- `drat-trim.c`: `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `verify_found.py`: `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `common.py`: `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `drat-trim.exe`: `8b34236e7c9f665b5ddea1dc93a42e3686afbc7c9070de61b2c8b6a4a777cbf1`
- `full/results_sorted.tsv`: `bfac7720f22771e149194470ae37c5888debea56d44a22c8417b992574b01213`
- `full/results.tsv`: `28a67cad09466c2dba7154a75aae94957d0f34aa83066320162eaca718af3e79`
- `full/results_summary_all.json`: `5a5ba1d3ed5ad7be14619cad3f4d1a45a0eae9b02133cfffcfc5c526809a720f`
- `full/reverify_sample.json`: `409636277cdb2a9574a40c269c169016fdae2959304ae930f436b7b2a1e0d20c`
- `full/run_full.log`: `9aa62cc354a799d1479d811b62678e33adc496c30e65c2bce8011283df3d9e97`
- `full/run_summary_20261228_045130.json`: `a919832c96f61e0b0ed977fcd9fbbad31f1fce2cd41f389e05d68d367481b552`
- `postaudit_round38.json`: `29d05ab127489cdb00bcd56e72a674a27ba9840b168256a906f495efaffe04f5`
- `control_audit.json`: `c24048bc3bb35e0d55c101b3ee8a84e8ffd184108a81fcbb1d01b414c283be90`
- `audit_tuples.json`: `de75f6d53ac95bcc58915ac42e238a13b650452085ad0d2f9df77473b4c3c283`
- `preflight_round38.json`: `63e1e8a104a924d2a82a1c24173db03bdaba8c81ee2b5e3a4d54c61687f1a6ec`
- `control_a24_idx7890_decoded.json`: `6d3b622aba297e53ca8f5f6515cad414c43aa3d044264452b53586ee49cc2b1b`
- `control_a24_idx7890_verify_input.json`: `e364bdbc7f28b2056369bb2d8db76e385d71d2f04db93aa99e46f28817b8a1be`

_Rendered 2026-12-28 05:05:03 from final audited artifacts in 0.27 s._
