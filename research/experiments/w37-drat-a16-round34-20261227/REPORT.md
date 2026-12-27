# Round34 report: machine-checked DRAT for all 16,807 target16 partial-spread tuple encodings

## 1. Result

For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-33), the fixed-tuple direct CNF for target **a=16** with exact x-cardinality bound **a-1=15** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=8** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.

| metric | total | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve seconds | 3008.1296 | 0.1790 | 0.1651 | 0.0581 | 5.5121 |
| drat-trim seconds | 7230.6780 | 0.4302 | 0.4010 | 0.1980 | 3.5110 |
| conflicts | 20,305,369 | 1,208.1 | 1,134.0 | 344.0 | 39,249.0 |
| decisions | 24,476,726 | 1,456.3 | 1,385.0 | 411.0 | 49,988.0 |
| propagations | 5,614,372,572 | 334,049.7 | 317,061.0 | 96,066.0 | 9,739,188.0 |
| restarts | 429,025 | 25.5 | 23.0 | 0.0 | 997.0 |
| proof total lines | 329,729,053 | 19,618.6 | 18,853.0 | 13,700.0 | 189,996.0 |
| proof addition lines | 151,285,526 | 9,001.3 | 8,769.0 | 6,289.0 | 85,336.0 |
| proof deletion lines | 178,443,527 | 10,617.2 | 10,023.0 | 7,123.0 | 104,660.0 |
| raw proof bytes | 2,871,770,839 | 170,867.5 | 163,711.0 | 116,086.0 | 3,694,717.0 |
| xz proof bytes | 473,372,776 | 28,165.2 | 26,704.0 | 15,152.0 | 764,048.0 |
| drat core clauses | 50,564,626 | 3,008.5 | 2,969.0 | 1,551.0 | 10,852.0 |
| drat core lemmas | 15,018,206 | 893.6 | 813.0 | 220.0 | 26,619.0 |
| drat lemmas | 151,302,333 | 9,002.3 | 8,770.0 | 6,290.0 | 85,337.0 |
| drat resolution steps | 595,348,798 | 35,422.7 | 31,267.0 | 8,366.0 | 1,324,428.0 |
| drat RAT lemmas in core | 0 | 0.0 | 0.0 | 0.0 | 0.0 |
| drat redundant literals | 8,822,303 | 524.9 | 422.0 | 62.0 | 23,461.0 |
| worker wall seconds | 23293.2357 | 1.3859 | 1.1781 | 0.6661 | 13.0496 |

Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **473,372,776 bytes (451.44 MiB)** raw 2,871,770,839 bytes (2738.73 MiB).

### Hardest tuples

| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |
|---:|---|---|
| 1 | idx9219: 764,048 B, 39,249 conflicts, 5.5121 s | idx9219: 5.5121 s, 39,249 conflicts, 764,048 B |
| 2 | idx16413: 170,464 B, 5,346 conflicts, 0.8897 s | idx7111: 2.0829 s, 2,921 conflicts, 65,888 B |
| 3 | idx13621: 170,432 B, 5,144 conflicts, 1.1009 s | idx7507: 1.3078 s, 2,789 conflicts, 60,104 B |
| 4 | idx13631: 166,492 B, 5,707 conflicts, 1.0874 s | idx7552: 1.1172 s, 1,456 conflicts, 26,124 B |
| 5 | idx8974: 164,764 B, 5,337 conflicts, 1.0517 s | idx13621: 1.1009 s, 5,144 conflicts, 170,432 B |

The solve-hardest tuple idx9219 (m=126) is also the largest-xz tuple: it accounts for 0.16% of stored xz bytes and 5.5121 s of the 3008.1296 s solve total. Excluding it, the next largest solve is 2.0829 s (idx7111) and the next largest xz is 170,464 B (idx16413).

### Distributions

- m=|C12| -> tuples: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`
- nv -> tuples: `{"4985": 504, "5003": 2016, "5014": 3864, "5051": 5292, "5060": 3402, "5069": 672, "5078": 504, "5087": 504, "5152": 48, "5317": 1}`
- proof_mode: `{'deletion_free': 16807}`; drat_status: `{'VERIFIED': 16807}`; drat_exit: `{'0': 16807}`; status: `{'UNSAT_VERIFIED': 16807}`
- RAT core positive rows: 0; sum drat_rat_core = 0 (every verified proof core is RUP-only)

## 2. Target16 encoding and why it corresponds to a=16 trades

The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-33. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.

Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.

Clauses of `encode.build_instance(16, idx)`:

| id | constraint | role |
|---|---|---|
| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |
| B | fresh `CardEnc.equals(x_1..x_343, bound=15, top_id=343, mtotalizer)` | exact x count a-1=15 |
| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |
| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=8, top_id=4035+m, mtotalizer)` | exact y count a-8=8 (redundant consequence of A-D, kept as propagation aid) |

With P={line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+15=16 and |N|=8+8=16.

**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=16, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=15 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=8 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.

**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size16 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: summing outside-point incidences gives 8|y|=8*15-56=120-56=64=8*8, but bound8 is retained explicitly as a propagation aid.

For a=16 the numbers are 1+15=16 and 8+8=16 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target17. The equivalence is a paper argument plus finite audits/controls on the actual target16 CNF, not a proof-assistant formalization.

The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=16 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.

## 3. Controls, semantic tests and independent audits

### 3.1 Exact-byte encoder regressions (`control_audit.py`)

On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target17 equals tracked round33 `encode.py` (the immediately prior run); target18 equals tracked round32 `encode.py`; target19 equals tracked round31 `encode.py`; target23 and target24 equal tracked round27 `encode.py`; target22 equals tracked round28; target20 equals corrected tracked round29. Each of the 35 target/sample regression comparisons records identical clauses, identical metadata and equal CNF SHA256. The round34 fenced bounds are `x_bound=target-1=15`, `y_bound=target-8=8`, while regression targets retain their prior values (17:16/9, 18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).

Diagnostic on the only on-disk tracked reference CNFs: a23_idx0_mtotalizer.cnf is 641268 bytes (SHA256 `15d5f7dabf8c709838fec3d0949e19771c78608d57d42192804efa6eb8c43764`, old pilot layout with nclauses 36672) while the final encoder emits 647205 bytes (SHA256 `a8415f2e76c7cb9b92912a191bf10937186c3301be72416e8b21edb7b6fefd07`, nclauses 36672), first differing byte 15124; this tracked round27 file predates the optimized layout and is not a byte reference. a24_idx7890_mtotalizer.cnf is 638550 bytes (SHA256 `733c60c57b688ab9462fe83343bef2561c7449f54952d05f9b925def75e6ec49`, old pilot layout with nclauses 36534) while the final encoder emits 644317 bytes (SHA256 `aa28d30d48baee6a4e106d4057938ed4708c53823e4221f5ac0eb57032ff642b`, nclauses 36534), first differing byte 15103. The target23/24 byte regressions against tracked round27 `encode.py` above are exact.

### 3.2 Target16 cardinality blocks and semantics across all ten m values

Representative tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. 
For each m the target16 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=15)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=8)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 15 is SAT with model x-count 15; every one of 3 selections of size 14 and 3 of size 16 is UNSAT. On the extracted y block: 3 selections of size 8 are SAT with model count 8; 3 of size 7 and 3 of size 9 are UNSAT. On the joint x+y blocks, (15,8) in two selection patterns is SAT with exact model counts (15,8); (14,8),(16,8),(15,7),(15,9) in two patterns are UNSAT. Base clauses A,C,D are identical across targets16,17,18,19,20,22,23,24 for each tuple while target16 x/y blocks differ from each of the seven other targets. Fresh x blocks for target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (`target16_x_block_differs_from_target17=true`, `target16_x_block_differs_from_target18=true`, `target17_x_block_differs_from_target18=true`).

| m | idx | nv | clauses | base clauses | x aux (3,692) / x clauses (20,705) | y aux | y clauses | x15/y8 | x14,16 / y7,9 |
|---:|---:|---:|---:|---:|---|---:|---:|---|---|
| 96 | 16 | 4,985 | 35,995 | 12,116 | 3,692 / 20,705 | 854 | 3,174 | SAT | UNSAT |
| 98 | 8 | 5,003 | 36,099 | 12,146 | 3,692 / 20,705 | 870 | 3,248 | SAT | UNSAT |
| 99 | 3 | 5,014 | 36,189 | 12,201 | 3,692 / 20,705 | 880 | 3,283 | SAT | UNSAT |
| 100 | 1 | 5,051 | 36,489 | 12,201 | 3,692 / 20,705 | 916 | 3,583 | SAT | UNSAT |
| 101 | 4 | 5,060 | 36,542 | 12,221 | 3,692 / 20,705 | 924 | 3,616 | SAT | UNSAT |
| 102 | 56 | 5,069 | 36,620 | 12,266 | 3,692 / 20,705 | 932 | 3,649 | SAT | UNSAT |
| 103 | 0 | 5,078 | 36,672 | 12,285 | 3,692 / 20,705 | 940 | 3,682 | SAT | UNSAT |
| 104 | 60 | 5,087 | 36,710 | 12,290 | 3,692 / 20,705 | 948 | 3,715 | SAT | UNSAT |
| 111 | 632 | 5,152 | 37,128 | 12,452 | 3,692 / 20,705 | 1,006 | 3,971 | SAT | UNSAT |
| 126 | 9219 | 5,317 | 38,329 | 12,782 | 3,692 / 20,705 | 1,156 | 4,842 | SAT | UNSAT |

| m | idx | crossers | target16 nv | nclauses | base clauses | base identical targets16-20,22-24 |
|---:|---:|---|---:|---:|---:|---|
| 96 | 16 | [1,13,19,22,29,36,45,52] | 4985 | 35,995 | 12,116 | yes |
| 98 | 8 | [1,13,19,22,29,36,44,51] | 5003 | 36,099 | 12,146 | yes |
| 99 | 3 | [1,13,19,22,29,36,43,53] | 5014 | 36,189 | 12,201 | yes |
| 100 | 1 | [1,13,19,22,29,36,43,51] | 5051 | 36,489 | 12,201 | yes |
| 101 | 4 | [1,13,19,22,29,36,43,54] | 5060 | 36,542 | 12,221 | yes |
| 102 | 56 | [1,13,19,22,29,37,44,50] | 5069 | 36,620 | 12,266 | yes |
| 103 | 0 | [1,13,19,22,29,36,43,50] | 5078 | 36,672 | 12,285 | yes |
| 104 | 60 | [1,13,19,22,29,37,44,54] | 5087 | 36,710 | 12,290 | yes |
| 111 | 632 | [1,13,19,22,30,41,49,52] | 5152 | 37,128 | 12,452 | yes |
| 126 | 9219 | [1,13,19,25,34,42,44,50] | 5317 | 38,329 | 12,782 | yes |

As additional regressions against the immediately prior encoders, the **target17** CNF was independently rebuilt at all ten m values with fresh bounds x=16 and y=9: every x block equals fresh bound16, every y block equals fresh bound9, x16 is SAT while x15/x17 are UNSAT, y9 is SAT while y8/y10 are UNSAT, and joint (16,9) is accepted while (15,9),(17,9),(16,8),(16,10) are rejected (10 controls in `control_audit.json` under `target17_regression_samples`). Likewise the **target18** CNF was rebuilt at all ten m values with fresh bounds x=17 and y=10: x17 SAT while x16/x18 UNSAT, y10 SAT while y9/y11 UNSAT, joint (17,10) accepted and (16,10),(18,10),(17,9),(17,11) rejected (10 controls under `target18_regression_samples`). Total **67 controls**, elapsed 106.12 s.

### 3.3 a24 positive control and forced projection

Target24 idx7890 (m=101, nv5060, 36534 clauses) solved SAT with 4,566 conflicts, 5,518 decisions, 1,040,720 propagations, 66 restarts (0.5733 s). Decoded P24 = `0, 64, 91, 95, 144, 148, 159, 168, 170, 176, 192, 225, 241, 268, 281, 291, 308, 313, 337, 352, 365, 374, 383, 391`; N24 = `1, 13, 19, 25, 31, 36, 43, 51, 70, 88, 151, 161, 163, 173, 178, 227, 270, 282, 306, 315, 355, 370, 373, 381`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence histogram {0:208,1:192}, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets.

No target16 forced-projection positive test was performed because no a16 SAT witness is known or expected: the full-run claim is that all 16,807 target16 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target16_forced_projection.available = false`.

### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)

- Geometry equals tracked round23/24/25 `geom.txt` in line order.
- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}.
- `crossers_for_idx(idx)` mismatches **0** against round23 a20 progress_final, round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].
- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m. m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- Positive-candidate r distribution `{"1": 2239488, "2": 1306368, "3": 435456, "4": 90720, "5": 12096, "6": 1008, "7": 48, "8": 1}`; outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples (these yield the unit not-x clauses of C).
- Elapsed 22.84 s; full JSON in `audit_tuples.json`.

### 3.5 Preflight (`preflight_round34.py`)

Fresh PySAT mtotalizer reference totals: x bound15 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound8 on m lits `top_id=4035+m`:

| m | y literals range | base_nv | y aux | y clauses | nv |
|---:|---|---:|---:|---:|---:|
| 96 | 4036..4131 | 4131 | 854 | 3174 | 4985 |
| 98 | 4036..4133 | 4133 | 870 | 3248 | 5003 |
| 99 | 4036..4134 | 4134 | 880 | 3283 | 5014 |
| 100 | 4036..4135 | 4135 | 916 | 3583 | 5051 |
| 101 | 4036..4136 | 4136 | 924 | 3616 | 5060 |
| 102 | 4036..4137 | 4137 | 932 | 3649 | 5069 |
| 103 | 4036..4138 | 4138 | 940 | 3682 | 5078 |
| 104 | 4036..4139 | 4139 | 948 | 3715 | 5087 |
| 111 | 4036..4146 | 4146 | 1006 | 3971 | 5152 |
| 126 | 4036..4161 | 4161 | 1156 | 4842 | 5317 |

A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `a79e6641adcaa5946356ec15bc29b0262891b154cb513bdcfd19a0e80f3de525`.

## 4. Full-run execution and provenance

Runner `run_all.py` (generalized from corrected tracked round33): each worker builds `encode.build_instance(16, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.

- Detached full run PID **29284**, launched 2026-12-28 00:31:56 JST; finished 2026-12-28 01:06:09 JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_20261228_010609.json`: `{"todo": 16807, "verified_this_run": 16807, "bad_attempts": 0, "bad_rows_count": 0, "still_missing": [], "still_missing_count": 0, "elapsed_s": 2053.3425481319427, "workers": 12, "chunk_size": 300, "stored_xz_bytes_this_run": 473372776, "raw_bytes_this_run": 2871770839}`.
- Run log `full/run_full.log`: start line + 673 progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0.
- Timing includes short single-core control/preflight/audit work overlapped early while the 12 proof workers ran; solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed 2053.34 s, mean throughput 8.19 rows/s, aggregate sum of solve_s 3008.1296 s and drat trims 7230.6780 s across parallel workers.
- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 183,169 B, xz 30,324 B, UNSAT_VERIFIED drat VERIFIED exit0) preceded and is superseded by the full run; `full/results.tsv` was reopened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.

## 5. Post-run integrity

1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total 473,372,776 B, raw total 2,871,770,839 B, proof files 16807, unexpected []. `results_sorted.tsv` SHA256 `37e8f1bf463f52c5d9f0c02d932e711713821b1b5c2a001b2fcb734aeb7dcb25`. Summary `full/results_summary_all.json` (integrity+aggregate elapsed 28.60 s).
2. **reverify_sample.py**: selects 203 indices = every 100th index over the full range plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target16 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **203/203 VERIFIED, bad 0, 17.40 s**; details `full/reverify_sample.json`.
3. **postaudit_round34.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a16_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, 0.41 s.
4. **RAT core**: sum of `drat_rat_core` = 0; positive rows 0. Every verified core is RUP-only.

## 6. drat-trim provenance and smoke

- Source copied from tracked round33 `drat-trim.c`, SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`).
- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `d682483cd981951b2d8a931d7eb543190606423a8eaca75d4fe6c358d2a112a7`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on the tracked round27 pilot smoke and all 16,807 target16 proofs plus the fresh sample.
- Pilot smoke `drat_trim_round27_pilot.log`: tracked round27 `a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat`, `s VERIFIED` (observed exit0). That tracked CNF is target23-shaped, not target16; it only smoke-tests the compiled checker. The target16 idx0 pilot is separately recorded in `full/run_pilot_idx0.log`.

## 7. Trusted base and scope

What is certified: for each of the 16,807 tuples, the exact target16 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target16 models and normalized partial-spread trades of size16; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target16 and target17/target18 regression), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=16 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=16 (alongside the already tracked a17, a18, a19, a20, a21, a22 and a23 DRAT results); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 8. Scratch artifacts and SHA256

- `encode.py`: `c18a6f3e06363e596aa231de0c2e48dbff9047b37a17c401674bf0a39a6bd860`
- `run_all.py`: `8d372d94d7157157008f74ec9e59099d6a4541b99d17a50e6073097695ec1f56`
- `summarize.py`: `d411236f5425f491785ea9a5516434dcd28205323d05f957f385cadf029dfc6c`
- `reverify_sample.py`: `c2c4493729175d33ad8aa185d765c882c3979742f7cb5fae40ee116dba506f1c`
- `postaudit_round34.py`: `3a6461d1c89aa4b0ce863ae4f8082d24f764f12b27f905377c4db26d11f62cc3`
- `preflight_round34.py`: `3daf6c1acff3a57c4963a93820a082d0f4af44a9967cd596b0e64317aa1ae099`
- `control_audit.py`: `e5e66a806c5ebca8495c3e55373a6c6ffbed6da76c5707b6cf9b1f005d223e44`
- `audit_tuples.py`: `e6981c40c01d6d2e6ff8543cdd8f8647a1c7dadfe368b8ee4843cc28560f8d0e`
- `render_reports_round34.py`: `9f40944ffe808092f7624e6bbb2156403e1fa60cd9600853fed3bc6072eb4921`
- `drat-trim.c`: `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `verify_found.py`: `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `common.py`: `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `drat-trim.exe`: `d682483cd981951b2d8a931d7eb543190606423a8eaca75d4fe6c358d2a112a7`
- `full/results_sorted.tsv`: `37e8f1bf463f52c5d9f0c02d932e711713821b1b5c2a001b2fcb734aeb7dcb25`
- `full/results.tsv`: `033a96e482ebfc0fb921bcb943e5d19a1fbe256a0e68b9f64b2f61c538b2a24a`
- `full/results_summary_all.json`: `c0b7c69862bada970bd09eaf9f3e62794af95187b5f549a91c9822a908f14cc3`
- `full/reverify_sample.json`: `80734c1134bcb41f246a7e147938b92894060ea846725ec4c16ebfc4eee730b0`
- `full/run_full.log`: `2bea655ab465fd366ebaf537d41aebe7f7a8785b2995c63904a2326aef2fe88d`
- `full/run_summary_20261228_010609.json`: `a9f023643411f12af7ed262131a0f5543a5fbd500bd2c16ba553d81dcbdf5152`
- `postaudit_round34.json`: `9eb7822a41d87422e1169d2a42f3dea77dcb8bbef10149fe396b38527e9c0392`
- `control_audit.json`: `599d51d4b4783692d5506d0b0688119f4febfd86f49eb686b52022e14799245e`
- `audit_tuples.json`: `f72f16c013fdd2d5475f8beba8ab990d6693f31a40f6db1f85c4cdcf30374c17`
- `preflight_round34.json`: `fb4483c7dee89be71020b6de4260d1108278de96cb3e901bf6c35869bddb2f69`
