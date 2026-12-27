# Round37 report: machine-checked DRAT for all 16,807 target13 partial-spread tuple encodings

## 1. Result

For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-36), the fixed-tuple direct CNF for target **a=13** with exact x-cardinality bound **a-1=12** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=5** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.

| metric | total | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve seconds | 3252.3752 | 0.1935 | 0.1635 | 0.0205 | 2.7027 |
| drat-trim seconds | 8409.5590 | 0.5004 | 0.4380 | 0.2120 | 3.2560 |
| conflicts | 16,660,407 | 991.2779 | 940 | 123 | 4,419 |
| decisions | 20,683,036 | 1230.6203 | 1,172 | 166 | 5,153 |
| propagations | 4,818,692,457 | 286707.4705 | 273,354 | 46,856 | 1,216,625 |
| restarts | 471,893 | 28.0772 | 25 | 0 | 125 |
| proof total lines | 325,133,715 | 19345.1368 | 19,093 | 1,277 | 42,434 |
| proof addition lines | 136,338,120 | 8111.9843 | 8,111 | 988 | 14,944 |
| proof deletion lines | 188,795,595 | 11233.1526 | 10,928 | 43 | 27,490 |
| raw proof bytes | 2,383,911,840 | 141840.4141 | 140,535 | 13,904 | 351,524 |
| xz proof bytes | 393,947,064 | 23439.4636 | 22,948 | 3,052 | 70,752 |
| drat core clauses | 50,114,614 | 2981.7703 | 2,988 | 693 | 5,853 |
| drat core lemmas | 13,207,784 | 785.8502 | 735 | 52 | 3,778 |
| drat lemmas | 136,354,927 | 8112.9843 | 8,112 | 989 | 14,945 |
| drat resolution steps | 556,916,929 | 33136.0105 | 30,841 | 2,961 | 160,758 |
| drat RAT lemmas in core | 0 | 0.0000 | 0 | 0 | 0 |
| drat redundant literals | 7,200,781 | 428.4394 | 371 | 8 | 3,185 |
| worker wall seconds | 30003.9775 | 1.7852 | 1.3320 | 0.6902 | 17.3490 |

Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **393,947,064 bytes (375.70 MiB)**, raw 2,383,911,840 bytes (2273.48 MiB).

### Hardest tuples

| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |
|---:|---|---|
| 1 | idx14021: 70,752 B, 3,036 conflicts, 0.5294 s | idx8036: 2.7027 s, 1,229 conflicts, 23,440 B |
| 2 | idx4417: 70,168 B, 3,089 conflicts, 0.4511 s | idx7986: 2.5739 s, 586 conflicts, 16,104 B |
| 3 | idx6818: 68,416 B, 4,419 conflicts, 0.7061 s | idx8211: 2.4199 s, 2,040 conflicts, 35,224 B |
| 4 | idx12175: 68,316 B, 2,482 conflicts, 0.3301 s | idx8010: 2.3770 s, 937 conflicts, 29,444 B |
| 5 | idx9226: 68,212 B, 2,623 conflicts, 0.3778 s | idx8012: 2.3206 s, 431 conflicts, 20,908 B |

The solve-hardest tuple is idx8036 (23,440 B xz, 2.7027 s = 0.08% of the 3252.3752 s solve total); the largest-xz tuple is idx14021 (70,752 B xz = 0.02% of stored xz bytes, 3,036 conflicts, 0.5294 s solve).

### Distributions

- m=|C12| -> tuples: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`
- nv -> tuples: `{"4985": 504, "5003": 2016, "5014": 3864, "5051": 5292, "5060": 3402, "5069": 672, "5078": 504, "5087": 504, "5152": 48, "5317": 1}`
- proof_mode: `{'deletion_free': 16807}`; drat_status: `{'VERIFIED': 16807}`; drat_exit: `{'0': 16807}`; status: `{'UNSAT_VERIFIED': 16807}`
- RAT core positive rows: 0; sum drat_rat_core = 0 (every verified proof core is RUP-only)

## 2. Target13 encoding and why it corresponds to a=13 trades

The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-36. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.

Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.

Clauses of `encode.build_instance(13, idx)`:

| id | constraint | role |
|---|---|---|
| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |
| B | fresh `CardEnc.equals(x_1..x_343, bound=12, top_id=343, mtotalizer)` | exact x count a-1=12 |
| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |
| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=5, top_id=4035+m, mtotalizer)` | exact y count a-8=5 (redundant consequence of A-D, kept as propagation aid) |

With P={line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+12=13 and |N|=8+5=13.

**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=13, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=12 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=5 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.

**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size13 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: summing outside-point incidences gives 8|y|=8*12-56=96-56=40=8*5, but bound5 is retained explicitly as a propagation aid.

For a=13 the numbers are 1+12=13 and 8+5=13 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target14 (two fewer than target15). The equivalence is a paper argument plus finite audits/controls on the actual target13 CNF, not a proof-assistant formalization.

The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=13 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.

## 3. Controls, semantic tests and independent audits

### 3.1 Exact-byte encoder regressions (`control_audit.py`)

On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target14 equals tracked round36 `encode.py` (the immediately prior main encoder); target15 equals tracked round35 `encode.py`; target16 equals tracked round34 `encode.py`; target17 equals tracked round33 `encode.py`; target18 equals tracked round32 `encode.py`; target19 equals tracked round31 `encode.py`; target23 and target24 equal tracked round27 `encode.py`; target22 equals tracked round28; target20 equals corrected tracked round29. Each of the 50 target/sample regression comparisons records identical clauses, identical metadata and equal CNF SHA256 (`regression_target14_vs_tracked_round36` through `regression_target24_vs_tracked_round27` in `control_audit.json`). The round37 fenced bounds are `x_bound=target-1=12`, `y_bound=target-8=5`, while regression targets retain their prior values (14:13/6, 15:14/7, 16:15/8, 17:16/9, 18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).

Diagnostic on the only on-disk tracked reference CNFs: `a23_idx0_mtotalizer.cnf` is 641268 bytes (old pilot layout with nclauses 36672) while the final encoder emits 647205 bytes (nclauses 36672), first differing byte 15124; `a24_idx7890_mtotalizer.cnf` is 638550 bytes (old pilot layout nclauses 36534) while the final encoder emits 644317 bytes (nclauses 36534), first differing byte 15103. These tracked round27 files are not byte references; the target23/24 byte regressions against tracked round27 `encode.py` outputs above are exact.

### 3.2 Target13 cardinality blocks and semantics across all ten m values

Representative tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. For each m the target13 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=12)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=5)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 12 is SAT with model x-count 12; every one of 3 selections of size 11 and 3 of size 13 is UNSAT. On the extracted y block: 3 selections of size 5 are SAT with model count 5; 3 of size 4 and 3 of size 6 are UNSAT. On the joint x+y blocks, (12,5) in two selection patterns is SAT with exact model counts (12,5); (11,5),(13,5),(12,4),(12,6) in two patterns are UNSAT. Base clauses A,C,D are identical across targets13,14,15,16,17,18,19,20,22,23,24 for each tuple while target13 x/y blocks differ from each of the other ten targets. Fresh x blocks for target13 bound12, target14 bound13, target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (all 15 pairs).

| m | idx | nv | clauses | base clauses | x aux / x clauses | y aux | y clauses | x12/y5 | x11,13 / y4,6 |
|---:|---:|---:|---:|---:|---|---:|---:|---|---|
| 96 | 16 | 4,985 | 36,003 | 12,116 | 3,692 / 20,705 | 854 | 3,182 | SAT | UNSAT |
| 98 | 8 | 5,003 | 36,099 | 12,146 | 3,692 / 20,705 | 870 | 3,248 | SAT | UNSAT |
| 99 | 3 | 5,014 | 36,189 | 12,201 | 3,692 / 20,705 | 880 | 3,283 | SAT | UNSAT |
| 100 | 1 | 5,051 | 36,489 | 12,201 | 3,692 / 20,705 | 916 | 3,583 | SAT | UNSAT |
| 101 | 4 | 5,060 | 36,542 | 12,221 | 3,692 / 20,705 | 924 | 3,616 | SAT | UNSAT |
| 102 | 56 | 5,069 | 36,620 | 12,266 | 3,692 / 20,705 | 932 | 3,649 | SAT | UNSAT |
| 103 | 0 | 5,078 | 36,672 | 12,285 | 3,692 / 20,705 | 940 | 3,682 | SAT | UNSAT |
| 104 | 60 | 5,087 | 36,710 | 12,290 | 3,692 / 20,705 | 948 | 3,715 | SAT | UNSAT |
| 111 | 632 | 5,152 | 37,128 | 12,452 | 3,692 / 20,705 | 1,006 | 3,971 | SAT | UNSAT |
| 126 | 9219 | 5,317 | 38,339 | 12,782 | 3,692 / 20,705 | 1,156 | 4,852 | SAT | UNSAT |

| m | idx | crossers | target13 nv | nclauses | base clauses | base identical targets13-20,22-24 |
|---:|---:|---|---:|---:|---:|---|
| 96 | 16 | [1, 13, 19, 22, 29, 36, 45, 52] | 4985 | 36,003 | 12,116 | yes |
| 98 | 8 | [1, 13, 19, 22, 29, 36, 44, 51] | 5003 | 36,099 | 12,146 | yes |
| 99 | 3 | [1, 13, 19, 22, 29, 36, 43, 53] | 5014 | 36,189 | 12,201 | yes |
| 100 | 1 | [1, 13, 19, 22, 29, 36, 43, 51] | 5051 | 36,489 | 12,201 | yes |
| 101 | 4 | [1, 13, 19, 22, 29, 36, 43, 54] | 5060 | 36,542 | 12,221 | yes |
| 102 | 56 | [1, 13, 19, 22, 29, 37, 44, 50] | 5069 | 36,620 | 12,266 | yes |
| 103 | 0 | [1, 13, 19, 22, 29, 36, 43, 50] | 5078 | 36,672 | 12,285 | yes |
| 104 | 60 | [1, 13, 19, 22, 29, 37, 44, 54] | 5087 | 36,710 | 12,290 | yes |
| 111 | 632 | [1, 13, 19, 22, 30, 41, 49, 52] | 5152 | 37,128 | 12,452 | yes |
| 126 | 9219 | [1, 13, 19, 25, 34, 42, 44, 50] | 5317 | 38,339 | 12,782 | yes |

As regression checks against the prior encoder, the **target14** CNF was rebuilt at all ten m values with fresh bounds x=13 and y=6: every x block equals fresh bound13, every y block equals fresh bound6, x13 is SAT while x12/x14 are UNSAT, y6 is SAT while y5/y7 are UNSAT, and joint (13,6) is accepted while (12,6),(14,6),(13,5),(13,7) are rejected (10 controls under `target14_regression_samples`). Likewise **target15** at all ten m values with fresh bounds x=14,y=7: x14 SAT while x13/x15 UNSAT, y7 SAT while y6/y8 UNSAT, joint (14,7) only; **target16** with x=15,y=8: x15 SAT while x14/x16 UNSAT, y8 SAT while y7/y9 UNSAT, joint (15,8) only; **target17** with x=16,y=9: x16 SAT while x15/x17 UNSAT, y9 SAT while y8/y10 UNSAT, joint (16,9) only; **target18** with x=17,y=10: x17 SAT while x16/x18 UNSAT, y10 SAT while y9/y11 UNSAT, joint (17,10) only. Total **112 controls**, elapsed 180.8000 s.

### 3.3 a24 positive control and forced projection

Target24 idx7890 (m=101, nv 5060, 36,534 clauses) solved SAT with 4,566 conflicts, 5,518 decisions, 1,040,720 propagations, 66 restarts (0.6462 s). Decoded P24 = `0, 64, 91, 95, 144, 148, 159, 168, 170, 176, 192, 225, 241, 268, 281, 291, 308, 313, 337, 352, 365, 374, 383, 391`; N24 = `1, 13, 19, 25, 31, 36, 43, 51, 70, 88, 151, 161, 163, 173, 178, 227, 270, 282, 306, 315, 355, 370, 373, 381`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets; `control_verify.log` retains the verifier output.

No target13 forced-projection positive test was performed because no a13 SAT witness is known or expected: the full-run claim is that all 16,807 target13 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target13_forced_projection.available = false`.

### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)

- Geometry equals tracked round23/24/25 `geom.txt` in line order.
- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}.
- `crossers_for_idx(idx)` mismatches **0** against round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].
- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m.
- m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- Positive-candidate r distribution `{"1": 2239488, "2": 1306368, "3": 435456, "4": 90720, "5": 12096, "6": 1008, "7": 48, "8": 1}`; outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples (these yield the unit not-x clauses of C).
- Elapsed 22.05 s; full JSON in `audit_tuples.json`.

### 3.5 Preflight (`preflight_round37.py`)

Fresh PySAT mtotalizer reference totals: x bound12 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound5 on m lits `top_id=4035+m`:

| m | y literals range | base_nv | y aux | y clauses | nv |
|---:|---|---:|---:|---:|---:|
| 96 | 4036..4131 | 4131 | 854 | 3,182 | 4985 |
| 98 | 4036..4133 | 4133 | 870 | 3,248 | 5003 |
| 99 | 4036..4134 | 4134 | 880 | 3,283 | 5014 |
| 100 | 4036..4135 | 4135 | 916 | 3,583 | 5051 |
| 101 | 4036..4136 | 4136 | 924 | 3,616 | 5060 |
| 102 | 4036..4137 | 4137 | 932 | 3,649 | 5069 |
| 103 | 4036..4138 | 4138 | 940 | 3,682 | 5078 |
| 104 | 4036..4139 | 4139 | 948 | 3,715 | 5087 |
| 111 | 4036..4146 | 4146 | 1006 | 3,971 | 5152 |
| 126 | 4036..4161 | 4161 | 1156 | 4,852 | 5317 |

A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `653bf20268f45e288eca20b9e6e1a723aff44d539ff5c7be31814c490ee04d23`.

## 4. Full-run execution and provenance

Runner `run_all.py` (generalized from corrected tracked round36): each worker builds `encode.build_instance(13, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.

- Detached full run PID **24356**, launched 2026-12-28 03:09:51 JST; finished 2026-12-28 03:54:23 JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_20261228_035423.json`: `{"todo": 16807, "verified_this_run": 16807, "bad_attempts": 0, "bad_rows": [], "bad_rows_count": 0, "still_missing": [], "still_missing_count": 0, "elapsed_s": 2672.1240453720093, "workers": 12, "chunk_size": 300, "stored_xz_bytes_this_run": 393947064, "raw_bytes_this_run": 2383911840}`.
- Run log `full/run_full.log`: start line + 673 progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0; 57 pool generations observed.
- Timing includes the single-core control/preflight/audit work overlapped with the proof workers (and any concurrent unrelated workload on the shared host); solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed 2672.12 s, mean throughput 6.29 rows/s, aggregate sum of solve_s 3252.3752 s and drat trims 8409.5590 s across parallel workers.
- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 161,896 B, xz 28,212 B, elapsed 2.1199 s, verified_this_run=1, bad_attempts=0; summary retained as `full/pilot_run_summary_20261228_030810.json`) preceded and is superseded by the full run; `full/results.tsv` was opened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.

## 5. Post-run integrity

1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total 393,947,064 B, raw total 2,383,911,840 B, proof files 16,807, unexpected []. `results_sorted.tsv` SHA256 `bafc4ea56a1aa9b81342a258188e699638e40aa6bc9b4ea4cdda41a93accc6cc`. Summary `full/results_summary_all.json` (integrity+aggregate elapsed 54.44 s).
2. **reverify_sample.py**: selects 217 indices = every 100th index over the full range plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target13 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **217/217 VERIFIED, bad 0, 21.83 s**; details `full/reverify_sample.json`.
3. **postaudit_round37.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a13_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, 0.51 s.
4. **RAT core**: sum of `drat_rat_core` = 0; positive rows 0. Every verified core is RUP-only.

## 6. drat-trim provenance and smoke

- Source copied from tracked round36 `drat-trim.c`, SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`) and tracked round35/round36 copies.
- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `309d2f4e1f0e1edf1fad1a2dda1f360be96d40b9ed71c5248d3bd462b6c486e7`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on the tracked round27 pilot smoke and all 16,807 target13 proofs plus the fresh sample.
- Pilot smoke `drat_trim_round27_pilot.log`: tracked round27 `a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat`, `s VERIFIED` (observed exit0). That tracked CNF is target23-shaped, not target13; it only smoke-tests the compiled checker. The target13 idx0 pilot is separately recorded in `full/run_pilot_idx0.log`.

## 7. Trusted base and scope

What is certified: for each of the 16,807 tuples, the exact target13 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target13 models and normalized partial-spread trades of size13; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target13 and target14/target15/target16/target17/target18 regression), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=13 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=13 (alongside the already tracked a14, a15, a16, a17, a18, a19, a20, a21, a22 and a23 DRAT results, including round36's a14 run); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 8. Scratch artifacts and SHA256

- `encode.py`: `9121f1609e4fdf10071b0aa6a22c319507a1c5304dc48afce1f578f4834e508f`
- `run_all.py`: `7b58ce21d397dfddf6dc3aef6b1e8a3417558fdf886958a74a7fac1c9d8ab477`
- `summarize.py`: `8f17f6006c27c7ca949898c56e32c881dd535f390d449678e705876b935baab2`
- `reverify_sample.py`: `9fb58eae1250b231c4a42ce7146b586e66c9197fec6570def39b9867327fa744`
- `postaudit_round37.py`: `ea454f2d88e8df6f5d4d90b006be054474fd11c464a78a05a04a11e958be95f7`
- `preflight_round37.py`: `d1575caa06262d6d995ab535ba68fa1ef1ae4e03589493794484903261ab6e4f`
- `control_audit.py`: `f09b94bc2403d2ee76e8a03efab0b14ca273c554818b463b8fb9f10a21e36176`
- `audit_tuples.py`: `0e8f9bd5d618ba8ac156356f4be163235e3317ea8c75d274f58bc5a6ae9f23da`
- `render_reports_round37.py`: `5c5c7bcfebeda3867650476438bd5502b411d1337721eead0a7668090119d553`
- `drat-trim.c`: `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `verify_found.py`: `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `common.py`: `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `drat-trim.exe`: `309d2f4e1f0e1edf1fad1a2dda1f360be96d40b9ed71c5248d3bd462b6c486e7`
- `full/results_sorted.tsv`: `bafc4ea56a1aa9b81342a258188e699638e40aa6bc9b4ea4cdda41a93accc6cc`
- `full/results.tsv`: `edd23da80b1a4fee299779ea82242b8c1014172f000e3a348a7fa3ebc6bd666d`
- `full/results_summary_all.json`: `af9a33b4f46d509ef4c12b8c4c0950225d504093c2e99d5c5df6d61d9e5032d5`
- `full/reverify_sample.json`: `f234844bede335bb8ccde452ff76f39a25364f692fc5395bd88bc3706b168c9c`
- `full/run_full.log`: `1ef828851028535277cb25dc516f1511e9692ecfa9f33a79ebf6e0c976f2ec5f`
- `full/run_summary_20261228_035423.json`: `a275c30c569e310852ef17ec4f6b8fea70004c59dae64b2136091cd1c679ad69`
- `postaudit_round37.json`: `a36eb4d81ef8938b47f130cefaf5f7ff2525ac7c4693c6822efb2bc105074e60`
- `control_audit.json`: `0464b14c2e806d417c2d1642b68a0eeaa597ad9e7140e1f47e8b5790bb662bcf`
- `audit_tuples.json`: `7210a007ee57f618961149ed9203e6f1a08cf6277b8ca252b687e37f8475e2af`
- `preflight_round37.json`: `1403d5bad6e9bf1e37bb9adf97f5cb0a3c5838a38a5b964cf841a9040186d0ed`
- `control_a24_idx7890_decoded.json`: `e58163b0d1cf0bb11c304fb73ae239c2524d740311fb5a8b76d357bbab51a343`
- `control_a24_idx7890_verify_input.json`: `e364bdbc7f28b2056369bb2d8db76e385d71d2f04db93aa99e46f28817b8a1be`

_Rendered 2026-12-28 03:56:59 from final audited artifacts in 0.14 s._
