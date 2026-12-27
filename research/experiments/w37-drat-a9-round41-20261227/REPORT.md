# Round41 report: machine-checked DRAT for all 16,807 target9 partial-spread tuple encodings

## 1. Result

For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-40), the fixed-tuple direct CNF for target **a=9** with exact x-cardinality bound **a-1=8** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=1** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.

| metric | total | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve seconds | 303.1040 | 0.0180 | 0.0099 | 0.0056 | 0.4161 |
| drat-trim seconds | 12197.4600 | 0.7257 | 0.4330 | 0.2350 | 3.1990 |
| conflicts | 227,275 | 13.5226 | 14 | 2 | 30 |
| decisions | 270,227 | 16.0782 | 16 | 1 | 48 |
| propagations | 81,266,361 | 4835.2687 | 4,777 | 1,505 | 11,350 |
| restarts | 80 | 0.0048 | 0 | 0 | 2 |
| proof total lines | 35,484,810 | 2111.3114 | 1,891 | 793 | 6,796 |
| proof addition lines | 25,589,384 | 1522.5432 | 1,538 | 791 | 3,087 |
| proof deletion lines | 9,895,426 | 588.7681 | 436 | 0 | 3,709 |
| raw proof bytes | 249,891,965 | 14868.3266 | 13,650 | 6,367 | 40,538 |
| xz proof bytes | 45,664,436 | 2716.9891 | 2,568 | 936 | 6,796 |
| drat core clauses | 2,940,525 | 174.9584 | 174 | 100 | 300 |
| drat core lemmas | 206,299 | 12.2746 | 12 | 2 | 27 |
| drat lemmas | 25,606,191 | 1523.5432 | 1,539 | 792 | 3,088 |
| drat resolution steps | 12,288,811 | 731.1722 | 716 | 115 | 1,968 |
| drat RAT lemmas in core | 0 | 0.0000 | 0 | 0 | 0 |
| drat redundant literals | 125,710 | 7.4796 | 6 | 0 | 60 |
| worker wall seconds | 32241.5443 | 1.9183 | 1.0381 | 0.6276 | 19.5475 |

Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **45,664,436 bytes (43.55 MiB)**, raw 249,891,965 bytes (238.32 MiB).

### Hardest tuples

| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |
|---:|---|---|
| 1 | idx13133: 6,796 B, 20 conflicts, 0.2177 s | idx11921: 0.4161 s, 15 conflicts, 2,488 B |
| 2 | idx3716: 6,732 B, 13 conflicts, 0.0073 s | idx14168: 0.3304 s, 17 conflicts, 2,720 B |
| 3 | idx6947: 6,604 B, 20 conflicts, 0.0121 s | idx12764: 0.3184 s, 14 conflicts, 2,376 B |
| 4 | idx632: 6,580 B, 16 conflicts, 0.0082 s | idx13725: 0.3053 s, 10 conflicts, 2,268 B |
| 5 | idx6296: 6,576 B, 16 conflicts, 0.0086 s | idx12623: 0.3045 s, 9 conflicts, 3,356 B |

The solve-hardest tuple is idx11921 (2,488 B xz, 0.4161 s = 0.14% of the 303.1040 s solve total); the largest-xz tuple is idx13133 (6,796 B xz = 0.01% of stored xz bytes, 20 conflicts, 0.2177 s solve).

### Distributions

- m=|C12| -> tuples: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`
- nv -> tuples: `{"4558": 504, "4568": 2016, "4574": 3864, "4593": 5292, "4598": 3402, "4603": 672, "4608": 504, "4613": 504, "4649": 48, "4739": 1}`
- proof_mode: `{'deletion_free': 16807}`; drat_status: `{'VERIFIED': 16807}`; drat_exit: `{'0': 16807}`; status: `{'UNSAT_VERIFIED': 16807}`
- RAT core positive rows: 0; sum drat_rat_core = 0 (every verified proof core is RUP-only)

## 2. Target9 encoding and why it corresponds to a=9 trades

The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-40. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.

Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.

Clauses of `encode.build_instance(9, idx)`:

| id | constraint | role |
|---|---|---|
| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |
| B | fresh `CardEnc.equals(x_1..x_343, bound=8, top_id=343, mtotalizer)` | exact x count a-1=8 |
| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |
| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=1, top_id=4035+m, mtotalizer)` | exact y count a-8=1 (redundant consequence of A-D, kept as propagation aid) |

With P= {line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+8=9 and |N|=8+1=9.

**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=9, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=8 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=1 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.

**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size9 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: the 56 Z0 points account for exactly 56 x-line incidences, so summing outside-point incidences gives 8|x|-56 = 8*8-56 = 8 = 8*1 = 8|y|; bound1 is nevertheless retained explicitly as a propagation aid.

For a=9 the numbers are 1+8=9 and 8+1=9 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target10. The equivalence is a paper argument plus finite audits/controls on the actual target9 CNF, not a proof-assistant formalization.

The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=9 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.

## 3. Controls, semantic tests and independent audits

### 3.1 Exact-byte encoder regressions (`control_audit.py`)

On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target10 equals tracked round40 `encode.py`; target11 equals tracked round39 `encode.py`; target12 equals tracked round38 `encode.py`; target13 equals tracked round37; target14 equals tracked round36; target15 tracked round35; target16 tracked round34; target17 tracked round33; target18 tracked round32; target19 tracked round31; target23 and target24 tracked round27; target22 tracked round28; target20 corrected tracked round29. Each of the 70 target/sample regression comparisons records identical clauses, metadata and CNF SHA256, and targets13..24 also equal tracked round38 outputs. The round41 fenced bounds are `x_bound=target-1=8`, `y_bound=target-8=1` for target9, while target10 and regression targets retain their prior values (10:9/2, 11:10/3, 12:11/4, 13:12/5, 14:13/6, 15:14/7, 16:15/8, 17:16/9, 18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).

Diagnostic on the only on-disk tracked reference CNFs: `a23_idx0_mtotalizer.cnf` is 641268 bytes (old pilot layout nclauses 36672) while the final encoder emits 647205 bytes (nclauses 36672), first differing byte 15124; `a24_idx7890_mtotalizer.cnf` is 638550 bytes (old pilot layout nclauses 36534) while the final encoder emits 644317 bytes (nclauses 36534), first differing byte 15103. These tracked round27 files are not byte references; the target23/24 byte regressions against tracked round27 `encode.py` outputs above are exact.

### 3.2 Target9 cardinality blocks and semantics across all ten m values

Representative tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. For each m the target9 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=8)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=1)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 8 is SAT with model x-count 8; every one of 3 selections of size 7 and 3 of size 9 is UNSAT. On the extracted y block: 3 selections of size 1 are SAT with model count 1; 3 of size 0 and 3 of size 2 are UNSAT. On the joint x+y blocks, (8,1) in two selection patterns is SAT with exact model counts (8,1); (7,1),(9,1),(8,0),(8,2) in two patterns are UNSAT. Base clauses A,C,D are identical across targets9,10,11,12,13,14,15,16,17,18,19,20,22,23,24 for each tuple while target9 x/y blocks differ from each of the other thirteen targets. Fresh x blocks for target9 bound8, target10 bound9, target11 bound10, target12 bound11, target13 bound12, target14 bound13, target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (all 45 pairs).

| m | idx | nv | clauses | base clauses | x aux / x clauses | y aux | y clauses | x8/y1 | x7,9 / y0,2 |
|---:|---:|---:|---:|---:|---|---:|---:|---|---|
| 96 | 16 | 4,558 | 34,420 | 12,116 | 3,692 / 20,705 | 427 | 1,599 | SAT | UNSAT |
| 98 | 8 | 4,568 | 34,484 | 12,146 | 3,692 / 20,705 | 435 | 1,633 | SAT | UNSAT |
| 99 | 3 | 4,574 | 34,557 | 12,201 | 3,692 / 20,705 | 440 | 1,651 | SAT | UNSAT |
| 100 | 1 | 4,593 | 34,707 | 12,201 | 3,692 / 20,705 | 458 | 1,801 | SAT | UNSAT |
| 101 | 4 | 4,598 | 34,744 | 12,221 | 3,692 / 20,705 | 462 | 1,818 | SAT | UNSAT |
| 102 | 56 | 4,603 | 34,806 | 12,266 | 3,692 / 20,705 | 466 | 1,835 | SAT | UNSAT |
| 103 | 0 | 4,608 | 34,842 | 12,285 | 3,692 / 20,705 | 470 | 1,852 | SAT | UNSAT |
| 104 | 60 | 4,613 | 34,864 | 12,290 | 3,692 / 20,705 | 474 | 1,869 | SAT | UNSAT |
| 111 | 632 | 4,649 | 35,153 | 12,452 | 3,692 / 20,705 | 503 | 1,996 | SAT | UNSAT |
| 126 | 9219 | 4,739 | 35,921 | 12,782 | 3,692 / 20,705 | 578 | 2,434 | SAT | UNSAT |

As regression checks against the prior encoders, the **target10** CNF (tracked round40 main) was rebuilt at all ten m values with fresh bounds x=9 and y=2: x9 SAT while x8/x10 UNSAT, y2 SAT while y1/y3 UNSAT, joint (9,2) only. Likewise **target11** with x=10,y=3; **target12** with x=11,y=4; **target13** with x=12,y=5; **target14** with x=13,y=6; **target15** with x=14,y=7; **target16** with x=15,y=8; **target17** with x=16,y=9; **target18** with x=17,y=10; each only its designated pair is accepted. Total **172 controls**, elapsed 474.2200 s.

### 3.3 a24 positive control and forced projection

Target24 idx7890 (m=101, nv 5060, 36,534 clauses) solved SAT with 4,566 conflicts, 5,518 decisions, 1,040,720 propagations, 66 restarts (0.8213 s). Decoded P24 = `0, 64, 91, 95, 144, 148, 159, 168, 170, 176, 192, 225, 241, 268, 281, 291, 308, 313, 337, 352, 365, 374, 383, 391`; N24 = `1, 13, 19, 25, 31, 36, 43, 51, 70, 88, 151, 161, 163, 173, 178, 227, 270, 282, 306, 315, 355, 370, 373, 381`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets; `control_verify.log` retains the verifier output.

No target9 forced-projection positive test was performed because no a9 SAT witness is known or expected: the full-run claim is that all 16,807 target9 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target9_forced_projection.available = false`.

### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)

- Geometry equals tracked round23/24/25 `geom.txt` in line order.
- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}.
- `crossers_for_idx(idx)` mismatches **0** against round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].
- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m.
- m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- Positive-candidate r distribution `{"1": 2239488, "2": 1306368, "3": 435456, "4": 90720, "5": 12096, "6": 1008, "7": 48, "8": 1}`; outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples (these yield the unit not-x clauses of C).
- Elapsed 29.59 s; full JSON in `audit_tuples.json`.

### 3.5 Preflight (`preflight_round41.py`)

Fresh PySAT mtotalizer reference totals: x bound8 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound1 on m lits `top_id=4035+m`:

| m | y literals range | base_nv | y aux | y clauses | nv |
|---:|---|---:|---:|---:|---:|
| 96 | 4036..4131 | 4131 | 427 | 1,599 | 4558 |
| 98 | 4036..4133 | 4133 | 435 | 1,633 | 4568 |
| 99 | 4036..4134 | 4134 | 440 | 1,651 | 4574 |
| 100 | 4036..4135 | 4135 | 458 | 1,801 | 4593 |
| 101 | 4036..4136 | 4136 | 462 | 1,818 | 4598 |
| 102 | 4036..4137 | 4137 | 466 | 1,835 | 4603 |
| 103 | 4036..4138 | 4138 | 470 | 1,852 | 4608 |
| 104 | 4036..4139 | 4139 | 474 | 1,869 | 4613 |
| 111 | 4036..4146 | 4146 | 503 | 1,996 | 4649 |
| 126 | 4036..4161 | 4161 | 578 | 2,434 | 4739 |

A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata from the frozen encoder; it was computed after the detached run was launched, concurrently with early proof workers and independently of their outputs; combined ordered-row-hash SHA256 `58b87d2e4525fbd48eb5dadf3b45144e17f206564336e81df4428d13c4f6f990`.

## 4. Full-run execution and provenance

Runner `run_all.py` (generalized from tracked round40): each worker builds `encode.build_instance(9, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.

- Detached full run PID **34544**, launched 2026-12-28 06:50:31 JST; finished 2026-12-28 07:39:14 JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_20261228_073914.json`: `{"todo": 16807, "verified_this_run": 16807, "bad_attempts": 0, "bad_rows": [], "bad_rows_count": 0, "still_missing": [], "still_missing_count": 0, "elapsed_s": 2923.2982680797577, "workers": 12, "chunk_size": 300, "stored_xz_bytes_this_run": 45664436, "raw_bytes_this_run": 249891965}`.
- Run log `full/run_full.log`: start line + 673 progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0; 57 pool generations observed.
- Timing includes the single-core control/preflight/audit work overlapped with the proof workers (and any concurrent unrelated workload on the shared host); solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed 2923.30 s, mean throughput 5.75 rows/s, aggregate sum of solve_s 303.1040 s and drat trims 12197.4600 s across parallel workers.
- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 7,590 B, xz 1,324 B, elapsed 3.0776 s, verified_this_run=1, bad_attempts=0, chunk_size=300; summary retained as `full/pilot_run_summary_20261228_065022.json`) preceded and is superseded by the full run; `full/results.tsv` was opened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.

## 5. Post-run integrity

1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total 45,664,436 B, raw total 249,891,965 B, proof files 16,807, unexpected []. `results_sorted.tsv` SHA256 `23d7ed81f2e4bca9058373b44c786c9a78c866a3c5b2d8bf9eca9675e8938936`. Summary `full/results_summary_all.json` (aggregate/report elapsed 83.47 s).
2. **reverify_sample.py**: selects 220 indices = every 100th index over the full range plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target9 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **220/220 VERIFIED, bad 0, 18.8 s**; details `full/reverify_sample.json`.
3. **postaudit_round41.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a9_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, 0.52 s.
4. **RAT core**: sum of `drat_rat_core` = 0; positive rows 0. Every verified core is RUP-only.

## 6. drat-trim provenance and smoke

- Source copied from tracked round40 `drat-trim.c`, SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`) and tracked round35/36/37/38/39/40 copies.
- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `82621505c3c30c693ac2fe2ca9ca039a9adc4be173494e03599562fb4a69b9d5`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on all 16,807 target9 proofs plus the fresh sample.

## 7. Trusted base and scope

What is certified: for each of the 16,807 tuples, the exact target9 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target9 models and normalized partial-spread trades of size9; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target9 and target10..18 regressions), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=9 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=9 (alongside the already tracked a10..a23 DRAT results, rounds27-40); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 8. Scratch artifacts and SHA256

- `encode.py`: `c52dfa686e9883d75f1a4f4c39dfc952ed85fdf2e427fccbb3591c84c07bce74`
- `run_all.py`: `0e4a654eff8ed8274dfc9a14e4822fbb3f82b342a37e447c549c3bcca71adfba`
- `summarize.py`: `25748b43f8dd39a682a4e79a8d75193bc3f86f833239311159dfd2b9ee4a9001`
- `reverify_sample.py`: `35ae8de8ade4eb8d2e1b7913d34b095323b0e714f2340a45a0299ed579290e7e`
- `postaudit_round41.py`: `c220e315d6cad52ee4699cab8808f3679173098bf564bb3bb88723fea0566ecd`
- `preflight_round41.py`: `fdbe448442a7b1e9dbadf54997ddeecad0aba830efda8199b39f2d536ff34fe9`
- `control_audit.py`: `2316b0039707440fba7e6e544b17e79c69c14da059b6c63250b0adcd64fd0f56`
- `audit_tuples.py`: `1f162169ac0bc11de144a8f2369499ec877dcc77443f2d5fcf626557dab7914b`
- `render_reports_round41.py`: `4694fb4c390264ab8e6bb033acdcc17c99bb1f793ccfa752f44553a87e294d62`
- `drat-trim.c`: `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `verify_found.py`: `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `common.py`: `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `drat-trim.exe`: `82621505c3c30c693ac2fe2ca9ca039a9adc4be173494e03599562fb4a69b9d5`
- `full/results_sorted.tsv`: `23d7ed81f2e4bca9058373b44c786c9a78c866a3c5b2d8bf9eca9675e8938936`
- `full/results.tsv`: `ac25725d02f2ed938cd2cc84308fa4dbe3556c52f5bebde7fd479733d804f7b8`
- `full/results_summary_all.json`: `ccd0fedc8e6cb4e0b859049e1c8a8aabb0a555aa30502ddfefad1a764e359288`
- `full/reverify_sample.json`: `828ba083dff18474134f060ff581b73b46071a82b3e6d13e798d655a35c47a02`
- `full/run_full.log`: `adc1f23f69f0908ac3a995b64851482b7e8902a30e0d98245a106d9104b02619`
- `full/run_summary_20261228_073914.json`: `9eb514986babd4c5797d4fe2f26b8f29494479ac73e08032d1d6367ae0595c38`
- `full/run_pilot_idx0.log`: `951aeb72906b0573af91f4200654bc720abe0f6e1fd04dd1e31061192cb973ff`
- `full/pilot_run_summary_20261228_065022.json`: `ad5712e58d5f33a4524d391ab87c5c94550cfdf7e066f6aa6fdfcb1b023de00e`
- `postaudit_round41.json`: `41dd3912d1d2d7323db2efe8b15a29b59b985c0688858d8399460e6d6fa5e0a0`
- `control_audit.json`: `70717347f8bad0e326bcdfd0ddc2ce25990dd5549c063a587ce636aec984b42e`
- `audit_tuples.json`: `cce73f0b001d489d09bbc8b9917874a2e34ac283991d51ccd15ef86d6a5f5d03`
- `preflight_round41.json`: `06a0b62c8b426b1392d637760ec53e08513355cd8c57b1f276d94810a04ed459`
- `control_verify.log`: `6915acc5688dd80d417d55e2d7aea4f06eb2b232386ab2760a1e8895ad71241d`
- `control_a24_idx7890_decoded.json`: `778dba9289343f89d45ed22d063a1bf76b70cff451959cbec9dce091c4b083be`
- `control_a24_idx7890_verify_input.json`: `e364bdbc7f28b2056369bb2d8db76e385d71d2f04db93aa99e46f28817b8a1be`

_Rendered 2026-12-28 07:40:59 from final audited artifacts in 0.18 s._
