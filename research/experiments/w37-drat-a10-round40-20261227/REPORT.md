# Round40 report: machine-checked DRAT for all 16,807 target10 partial-spread tuple encodings

## 1. Result

For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-39), the fixed-tuple direct CNF for target **a=10** with exact x-cardinality bound **a-1=9** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=2** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.

| metric | total | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve seconds | 336.8719 | 0.0200 | 0.0157 | 0.0079 | 0.3707 |
| drat-trim seconds | 8804.1744 | 0.5238 | 0.4490 | 0.2320 | 1.7990 |
| conflicts | 814,353 | 48.4532 | 46 | 9 | 196 |
| decisions | 942,605 | 56.0841 | 52 | 9 | 315 |
| propagations | 282,543,319 | 16811.0501 | 16,025 | 4,070 | 60,060 |
| restarts | 1,097 | 0.0653 | 0 | 0 | 10 |
| proof total lines | 39,661,406 | 2359.8147 | 2,155 | 676 | 6,784 |
| proof addition lines | 29,617,633 | 1762.2201 | 1,759 | 671 | 3,177 |
| proof deletion lines | 10,043,773 | 597.5946 | 442 | 0 | 3,712 |
| raw proof bytes | 289,170,662 | 17205.3705 | 16,161 | 5,643 | 42,543 |
| xz proof bytes | 59,546,956 | 3542.9854 | 3,444 | 968 | 7,924 |
| drat core clauses | 6,348,308 | 377.7181 | 361 | 166 | 1,074 |
| drat core lemmas | 678,772 | 40.3863 | 38 | 4 | 142 |
| drat lemmas | 29,634,440 | 1763.2201 | 1,760 | 672 | 3,178 |
| drat resolution steps | 44,030,612 | 2619.7782 | 2,499 | 255 | 8,491 |
| drat RAT lemmas in core | 0 | 0.0000 | 0 | 0 | 0 |
| drat redundant literals | 427,690 | 25.4471 | 20 | 0 | 200 |
| worker wall seconds | 24182.6738 | 1.4388 | 1.1032 | 0.6602 | 11.4745 |

Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **59,546,956 bytes (56.79 MiB)**, raw 289,170,662 bytes (275.77 MiB).

### Hardest tuples

| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |
|---:|---|---|
| 1 | idx12953: 7,924 B, 95 conflicts, 0.0199 s | idx11907: 0.3707 s, 95 conflicts, 3,040 B |
| 2 | idx15118: 7,484 B, 52 conflicts, 0.0138 s | idx8813: 0.1991 s, 60 conflicts, 4,864 B |
| 3 | idx2568: 7,428 B, 82 conflicts, 0.0186 s | idx12743: 0.1909 s, 39 conflicts, 2,560 B |
| 4 | idx632: 7,408 B, 41 conflicts, 0.0246 s | idx14763: 0.1852 s, 86 conflicts, 1,768 B |
| 5 | idx4590: 7,280 B, 47 conflicts, 0.0105 s | idx12840: 0.1675 s, 44 conflicts, 4,080 B |

The solve-hardest tuple is idx11907 (3,040 B xz, 0.3707 s = 0.11% of the 336.8719 s solve total); the largest-xz tuple is idx12953 (7,924 B xz = 0.01% of stored xz bytes, 95 conflicts, 0.0199 s solve).

### Distributions

- m=|C12| -> tuples: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`
- nv -> tuples: `{"4985": 504, "5003": 2016, "5014": 3864, "5051": 5292, "5060": 3402, "5069": 672, "5078": 504, "5087": 504, "5152": 48, "5317": 1}`
- proof_mode: `{'deletion_free': 16807}`; drat_status: `{'VERIFIED': 16807}`; drat_exit: `{'0': 16807}`; status: `{'UNSAT_VERIFIED': 16807}`
- RAT core positive rows: 0; sum drat_rat_core = 0 (every verified proof core is RUP-only)

## 2. Target10 encoding and why it corresponds to a=10 trades

The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-39. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.

Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.

Clauses of `encode.build_instance(10, idx)`:

| id | constraint | role |
|---|---|---|
| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |
| B | fresh `CardEnc.equals(x_1..x_343, bound=9, top_id=343, mtotalizer)` | exact x count a-1=9 |
| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |
| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=2, top_id=4035+m, mtotalizer)` | exact y count a-8=2 (redundant consequence of A-D, kept as propagation aid) |

With P= {line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+9=10 and |N|=8+2=10.

**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=10, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=9 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=2 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.

**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size10 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: summing outside-point incidences gives 8|y|=8*10-56=80-56=24=8*2, but bound2 is retained explicitly as a propagation aid.

For a=10 the numbers are 1+9=10 and 8+2=10 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target11. The equivalence is a paper argument plus finite audits/controls on the actual target10 CNF, not a proof-assistant formalization.

The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=10 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.

## 3. Controls, semantic tests and independent audits

### 3.1 Exact-byte encoder regressions (`control_audit.py`)

On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target11 equals tracked round39 `encode.py`; target12 equals tracked round38 `encode.py`; target13 equals tracked round37; target14 equals tracked round36; target15 tracked round35; target16 tracked round34; target17 tracked round33; target18 tracked round32; target19 tracked round31; target23 and target24 tracked round27; target22 tracked round28; target20 corrected tracked round29. Each of the 65 target/sample regression comparisons records identical clauses, metadata and CNF SHA256, and targets13..24 also equal tracked round38 outputs. The round40 fenced bounds are `x_bound=target-1=9`, `y_bound=target-8=2`, while regression targets retain their prior values (11:10/3, 12:11/4, 13:12/5, 14:13/6, 15:14/7, 16:15/8, 17:16/9, 18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).

Diagnostic on the only on-disk tracked reference CNFs: `a23_idx0_mtotalizer.cnf` is 641268 bytes (old pilot layout nclauses 36672) while the final encoder emits 647205 bytes (nclauses 36672), first differing byte 15124; `a24_idx7890_mtotalizer.cnf` is 638550 bytes (old pilot layout nclauses 36534) while the final encoder emits 644317 bytes (nclauses 36534), first differing byte 15103. These tracked round27 files are not byte references; the target23/24 byte regressions against tracked round27 `encode.py` outputs above are exact.

### 3.2 Target10 cardinality blocks and semantics across all ten m values

Representative tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. For each m the target10 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=9)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=2)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 9 is SAT with model x-count 9; every one of 3 selections of size 8 and 3 of size 10 is UNSAT. On the extracted y block: 3 selections of size 2 are SAT with model count 2; 3 of size 1 and 3 of size 3 are UNSAT. On the joint x+y blocks, (9,2) in two selection patterns is SAT with exact model counts (9,2); (8,2),(10,2),(9,1),(9,3) in two patterns are UNSAT. Base clauses A,C,D are identical across targets10,11,12,13,14,15,16,17,18,19,20,22,23,24 for each tuple while target10 x/y blocks differ from each of the other thirteen targets. Fresh x blocks for target10 bound9, target11 bound10, target12 bound11, target13 bound12, target14 bound13, target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (all 36 pairs).

| m | idx | nv | clauses | base clauses | x aux / x clauses | y aux | y clauses | x9/y2 | x8,10 / y1,3 |
|---:|---:|---:|---:|---:|---|---:|---:|---|---|
| 96 | 16 | 4,985 | 36,003 | 12,116 | 3,692 / 20,705 | 854 | 3,182 | SAT | UNSAT |
| 98 | 8 | 5,003 | 36,099 | 12,146 | 3,692 / 20,705 | 870 | 3,248 | SAT | UNSAT |
| 99 | 3 | 5,014 | 36,189 | 12,201 | 3,692 / 20,705 | 880 | 3,283 | SAT | UNSAT |
| 100 | 1 | 5,051 | 36,489 | 12,201 | 3,692 / 20,705 | 916 | 3,583 | SAT | UNSAT |
| 101 | 4 | 5,060 | 36,542 | 12,221 | 3,692 / 20,705 | 924 | 3,616 | SAT | UNSAT |
| 102 | 56 | 5,069 | 36,629 | 12,266 | 3,692 / 20,705 | 932 | 3,658 | SAT | UNSAT |
| 103 | 0 | 5,078 | 36,681 | 12,285 | 3,692 / 20,705 | 940 | 3,691 | SAT | UNSAT |
| 104 | 60 | 5,087 | 36,719 | 12,290 | 3,692 / 20,705 | 948 | 3,724 | SAT | UNSAT |
| 111 | 632 | 5,152 | 37,128 | 12,452 | 3,692 / 20,705 | 1,006 | 3,971 | SAT | UNSAT |
| 126 | 9219 | 5,317 | 38,339 | 12,782 | 3,692 / 20,705 | 1,156 | 4,852 | SAT | UNSAT |

As regression checks against the prior encoders, the **target11** CNF (tracked round39 main) was rebuilt at all ten m values with fresh bounds x=10 and y=3: x10 SAT while x9/x11 UNSAT, y3 SAT while y2/y4 UNSAT, joint (10,3) only. Likewise **target12** with x=11,y=4; **target13** with x=12,y=5; **target14** with x=13,y=6; **target15** with x=14,y=7; **target16** with x=15,y=8; **target17** with x=16,y=9; **target18** with x=17,y=10; each only its designated pair is accepted. Total **157 controls**, elapsed 423.4600 s.

### 3.3 a24 positive control and forced projection

Target24 idx7890 (m=101, nv 5060, 36,534 clauses) solved SAT with 4,566 conflicts, 5,518 decisions, 1,040,720 propagations, 66 restarts (0.9248 s). Decoded P24 = `0, 64, 91, 95, 144, 148, 159, 168, 170, 176, 192, 225, 241, 268, 281, 291, 308, 313, 337, 352, 365, 374, 383, 391`; N24 = `1, 13, 19, 25, 31, 36, 43, 51, 70, 88, 151, 161, 163, 173, 178, 227, 270, 282, 306, 315, 355, 370, 373, 381`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets; `control_verify.log` retains the verifier output.

No target10 forced-projection positive test was performed because no a10 SAT witness is known or expected: the full-run claim is that all 16,807 target10 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target10_forced_projection.available = false`.

### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)

- Geometry equals tracked round23/24/25 `geom.txt` in line order.
- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}.
- `crossers_for_idx(idx)` mismatches **0** against round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].
- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m.
- m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- Positive-candidate r distribution `{"1": 2239488, "2": 1306368, "3": 435456, "4": 90720, "5": 12096, "6": 1008, "7": 48, "8": 1}`; outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples (these yield the unit not-x clauses of C).
- Elapsed 31.48 s; full JSON in `audit_tuples.json`.

### 3.5 Preflight (`preflight_round40.py`)

Fresh PySAT mtotalizer reference totals: x bound9 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound2 on m lits `top_id=4035+m`:

| m | y literals range | base_nv | y aux | y clauses | nv |
|---:|---|---:|---:|---:|---:|
| 96 | 4036..4131 | 4131 | 854 | 3,182 | 4985 |
| 98 | 4036..4133 | 4133 | 870 | 3,248 | 5003 |
| 99 | 4036..4134 | 4134 | 880 | 3,283 | 5014 |
| 100 | 4036..4135 | 4135 | 916 | 3,583 | 5051 |
| 101 | 4036..4136 | 4136 | 924 | 3,616 | 5060 |
| 102 | 4036..4137 | 4137 | 932 | 3,658 | 5069 |
| 103 | 4036..4138 | 4138 | 940 | 3,691 | 5078 |
| 104 | 4036..4139 | 4139 | 948 | 3,724 | 5087 |
| 111 | 4036..4146 | 4146 | 1006 | 3,971 | 5152 |
| 126 | 4036..4161 | 4161 | 1156 | 4,852 | 5317 |

A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `e728e03c3603bc46b84d348254d87bbae71cab42e2808e1f44b861644fa4afad`.

## 4. Full-run execution and provenance

Runner `run_all.py` (generalized from tracked round39): each worker builds `encode.build_instance(10, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.

- Detached full run PID **18044**, launched 2026-12-28 05:58:22 JST; finished 2026-12-28 06:34:27 JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_20261228_063428.json`: `{"todo": 16807, "verified_this_run": 16807, "bad_attempts": 0, "bad_rows": [], "bad_rows_count": 0, "still_missing": [], "still_missing_count": 0, "elapsed_s": 2165.861522436142, "workers": 12, "chunk_size": 300, "stored_xz_bytes_this_run": 59546956, "raw_bytes_this_run": 289170662}`.
- Run log `full/run_full.log`: start line + 673 progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0; 57 pool generations observed.
- Timing includes the single-core control/preflight/audit work overlapped with the proof workers (and any concurrent unrelated workload on the shared host); solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed 2165.86 s, mean throughput 7.76 rows/s, aggregate sum of solve_s 336.8719 s and drat trims 8804.1744 s across parallel workers.
- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 14,967 B, xz 3,400 B, elapsed 5.5738 s, verified_this_run=1, bad_attempts=0, chunk_size=300; summary retained as `full/pilot_run_summary_20261228_055804.json`) preceded and is superseded by the full run; `full/results.tsv` was opened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.

## 5. Post-run integrity

1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total 59,546,956 B, raw total 289,170,662 B, proof files 16,807, unexpected []. `results_sorted.tsv` SHA256 `8bcef837e90b4d7ac9428871d3073873caed01c80c979124a10d775002a635d8`. Summary `full/results_summary_all.json` (aggregate/report elapsed 76.14 s).
2. **reverify_sample.py**: selects 219 indices = every 100th index over the full range plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target10 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **219/219 VERIFIED, bad 0, 18.39 s**; details `full/reverify_sample.json`.
3. **postaudit_round40.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a10_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, 0.55 s.
4. **RAT core**: sum of `drat_rat_core` = 0; positive rows 0. Every verified core is RUP-only.

## 6. drat-trim provenance and smoke

- Source copied from tracked round39 `drat-trim.c`, SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`) and tracked round35/36/37/38/39 copies.
- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `ee75056c6dad544b2cf425d75e2d5d9cbcde7778448c64845cd2f238bef1fe71`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on all 16,807 target10 proofs plus the fresh sample.

## 7. Trusted base and scope

What is certified: for each of the 16,807 tuples, the exact target10 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target10 models and normalized partial-spread trades of size10; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target10 and target11..18 regressions), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=10 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=10 (alongside the already tracked a11..a23 DRAT results, rounds27-39); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 8. Scratch artifacts and SHA256

- `encode.py`: `264d67bce87db6f2784213623f4ef3b2a1723d60ad810f60d59e0ba5be7fe9ca`
- `run_all.py`: `1650a54e8a6385bdbc99bd2407e7a29381c32acd7f2c893363ba7fef009dd2c8`
- `summarize.py`: `7f2947de972d6430e3097072db2c7abb0b158043cea2fc6b12b4e39171809002`
- `reverify_sample.py`: `d4254cbe7ea7f0dc6585d37f27fa99b16cd7e933721386d528a7843fa8402882`
- `postaudit_round40.py`: `ab2e81367758cddfef2c1f57e8e658e7a1da6048f57b01320c533e781850b44a`
- `preflight_round40.py`: `55a0309d306818e07d8570d6d034589f64a05da4a1ef3efd51695e42377d3016`
- `control_audit.py`: `52683968b08d379176e83b1bf9e6166738c028ddf3676a1c66e06fa43dd976d5`
- `audit_tuples.py`: `0e8f9bd5d618ba8ac156356f4be163235e3317ea8c75d274f58bc5a6ae9f23da`
- `render_reports_round40.py`: `57bc614e5686137ee5e54784667fdd6060c5391b8f6562d5937e176268172ae1`
- `drat-trim.c`: `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `verify_found.py`: `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `common.py`: `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `drat-trim.exe`: `ee75056c6dad544b2cf425d75e2d5d9cbcde7778448c64845cd2f238bef1fe71`
- `full/results_sorted.tsv`: `8bcef837e90b4d7ac9428871d3073873caed01c80c979124a10d775002a635d8`
- `full/results.tsv`: `87244f2b6c06d9a720de702bffbd279aa889379b320f3c6ed6a0d5dc875320ce`
- `full/results_summary_all.json`: `4250be41e6344494562666588580ed5c09a2a10a44cf51d2f8b2227533c2f47a`
- `full/reverify_sample.json`: `b4a8846848ce93f244d0858b18f9fae95ab43e89b4ffc4bf83a04dc87b82dbcc`
- `full/run_full.log`: `c91cfd1bd8fc42aeaa6698e3004f46dba10a9d4ccea61ef2568e1f1c64d31570`
- `full/run_summary_20261228_063428.json`: `6eccd2951a550203620c9259772aca69df041178a52a8be0d30558e5c6929ec3`
- `full/run_pilot_idx0.log`: `e408ce3e70d6fcf8099b0dc37744dc8e2f6d2434742dc1da7925bc45bb01c46b`
- `full/pilot_run_summary_20261228_055804.json`: `d9d1ab13d6e8b1afb6eccf64eba45f750c14c2649c1528f426de49116ba7eeb3`
- `postaudit_round40.json`: `7fc10752022a911049490ab501fd9499f858f247944859f0b7eb12a01ff00baa`
- `control_audit.json`: `28ab080f31247c1dd02db2af64e50b4d3a5aa8918abbe76d4e2d1d21e47c3908`
- `audit_tuples.json`: `6c74fcaa1c5749e45623d7feca4dfb5ac20dc2a717ea1eec0173ddd9d72a3599`
- `preflight_round40.json`: `05bf0d156954d249983782adf6e0027ac8b444f493d3401b66a978d9df1faa68`
- `control_verify.log`: `6915acc5688dd80d417d55e2d7aea4f06eb2b232386ab2760a1e8895ad71241d`
- `control_a24_idx7890_decoded.json`: `e0c2a1ac967d01f8a7f0a721fb55d28b7c620ad4b903ca9755025c40606fb654`
- `control_a24_idx7890_verify_input.json`: `e364bdbc7f28b2056369bb2d8db76e385d71d2f04db93aa99e46f28817b8a1be`

_Rendered 2026-12-28 06:37:03 from final audited artifacts in 0.25 s._
