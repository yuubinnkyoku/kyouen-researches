# Round35 report: machine-checked DRAT for all 16,807 target15 partial-spread tuple encodings

## 1. Result

For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-34), the fixed-tuple direct CNF for target **a=15** with exact x-cardinality bound **a-1=14** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=7** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.

| metric | total | mean | median | min | max |
|---|---:|---:|---:|---:|---:|
| solve seconds | 2976.8191 | 0.1771 | 0.1670 | 0.0551 | 3.5437 |
| drat-trim seconds | 7276.8510 | 0.4330 | 0.4190 | 0.1950 | 2.2640 |
| conflicts | 19,033,087 | 1,132.5 | 1,056.0 | 302.0 | 19,109.0 |
| decisions | 23,630,116 | 1,406.0 | 1,331.0 | 369.0 | 23,520.0 |
| propagations | 5,326,570,821 | 316,925.7 | 297,397.0 | 85,251.0 | 6,323,898.0 |
| restarts | 625,530 | 37.2 | 35.0 | 0.0 | 334.0 |
| proof total lines | 333,419,857 | 19,838.2 | 19,251.0 | 2,314.0 | 128,955.0 |
| proof addition lines | 148,120,662 | 8,813.0 | 8,632.0 | 1,894.0 | 59,286.0 |
| proof deletion lines | 185,299,195 | 11,025.1 | 10,570.0 | 420.0 | 69,669.0 |
| raw proof bytes | 2,702,592,831 | 160,801.6 | 154,580.0 | 23,390.0 | 2,001,397.0 |
| xz proof bytes | 443,269,392 | 26,374.1 | 25,084.0 | 6,084.0 | 389,892.0 |
| drat core clauses | 50,662,733 | 3,014.4 | 2,971.0 | 1,606.0 | 8,854.0 |
| drat core lemmas | 14,890,790 | 886.0 | 807.0 | 218.0 | 14,103.0 |
| drat lemmas | 148,137,469 | 8,814.0 | 8,633.0 | 1,895.0 | 59,287.0 |
| drat resolution steps | 590,378,681 | 35,127.0 | 31,152.0 | 8,787.0 | 697,452.0 |
| drat RAT lemmas in core | 0 | 0.0 | 0.0 | 0.0 | 0.0 |
| drat redundant literals | 8,119,358 | 483.1 | 385.0 | 48.0 | 11,667.0 |
| worker wall seconds | 23064.1102 | 1.3723 | 1.2182 | 0.6603 | 9.3390 |

Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **443,269,392 bytes (422.73 MiB)** raw 2,702,592,831 bytes (2577.39 MiB).

### Hardest tuples

| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |
|---:|---|---|
| 1 | idx9219: 389,892 B, 19,109 conflicts, 3.5437 s | idx9219: 3.5437 s, 19,109 conflicts, 389,892 B |
| 2 | idx11677: 190,056 B, 6,637 conflicts, 1.5162 s | idx11677: 1.5162 s, 6,637 conflicts, 190,056 B |
| 3 | idx5813: 181,140 B, 5,097 conflicts, 1.0947 s | idx9121: 1.1427 s, 5,211 conflicts, 139,764 B |
| 4 | idx9224: 165,000 B, 5,057 conflicts, 0.9796 s | idx9254: 1.1118 s, 5,264 conflicts, 156,164 B |
| 5 | idx6947: 162,620 B, 5,244 conflicts, 1.0307 s | idx4417: 1.0949 s, 5,567 conflicts, 162,352 B |

The solve-hardest tuple idx9219 (m=126) is also the largest-xz tuple: it accounts for 0.09% of stored xz bytes and 3.5437 s of the 2976.8191 s solve total. Excluding it, the next largest solve is 1.5162 s (idx11677) and the next largest xz is 190,056 B (idx11677).

### Distributions

- m=|C12| -> tuples: `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`
- nv -> tuples: `{"4985": 504, "5003": 2016, "5014": 3864, "5051": 5292, "5060": 3402, "5069": 672, "5078": 504, "5087": 504, "5152": 48, "5317": 1}`
- proof_mode: `{'deletion_free': 16807}`; drat_status: `{'VERIFIED': 16807}`; drat_exit: `{'0': 16807}`; status: `{'UNSAT_VERIFIED': 16807}`
- RAT core positive rows: 0; sum drat_rat_core = 0 (every verified proof core is RUP-only)

## 2. Target15 encoding and why it corresponds to a=15 trades

The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-34. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.

Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.

Clauses of `encode.build_instance(15, idx)`:

| id | constraint | role |
|---|---|---|
| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |
| B | fresh `CardEnc.equals(x_1..x_343, bound=14, top_id=343, mtotalizer)` | exact x count a-1=14 |
| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |
| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |
| E | fresh `CardEnc.equals(y_l : l in C12, bound=7, top_id=4035+m, mtotalizer)` | exact y count a-8=7 (redundant consequence of A-D, kept as propagation aid) |

With P={line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+14=15 and |N|=8+7=15.

**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=15, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=14 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=7 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.

**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size15 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: summing outside-point incidences gives 8|y|=8*14-56=112-56=56=8*7, but bound7 is retained explicitly as a propagation aid.

For a=15 the numbers are 1+14=15 and 8+7=15 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target16 (two fewer than target17). The equivalence is a paper argument plus finite audits/controls on the actual target15 CNF, not a proof-assistant formalization.

The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=15 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.

## 3. Controls, semantic tests and independent audits

### 3.1 Exact-byte encoder regressions (`control_audit.py`)

On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target16 equals tracked round34 `encode.py` (the immediately prior round); target17 equals tracked round33 `encode.py`; target18 equals tracked round32 `encode.py`; target19 equals tracked round31 `encode.py`; target23 and target24 equal tracked round27 `encode.py`; target22 equals tracked round28; target20 equals corrected tracked round29. Each of the 40 target/sample regression comparisons records identical clauses, identical metadata and equal CNF SHA256. The round35 fenced bounds are `x_bound=target-1=14`, `y_bound=target-8=7`, while regression targets retain their prior values (16:15/8, 17:16/9, 18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).

Diagnostic on the only on-disk tracked reference CNFs: a23_idx0_mtotalizer.cnf is 641268 bytes (SHA256 `15d5f7dabf8c709838fec3d0949e19771c78608d57d42192804efa6eb8c43764`, old pilot layout with nclauses 36672) while the final encoder emits 647205 bytes (SHA256 `a8415f2e76c7cb9b92912a191bf10937186c3301be72416e8b21edb7b6fefd07`, nclauses 36672), first differing byte 15124; this tracked round27 file predates the optimized layout and is not a byte reference. a24_idx7890_mtotalizer.cnf is 638550 bytes (SHA256 `733c60c57b688ab9462fe83343bef2561c7449f54952d05f9b925def75e6ec49`, old pilot layout with nclauses 36534) while the final encoder emits 644317 bytes (SHA256 `aa28d30d48baee6a4e106d4057938ed4708c53823e4221f5ac0eb57032ff642b`, nclauses 36534), first differing byte 15103. The target23/24 byte regressions against tracked round27 `encode.py` above are exact.

### 3.2 Target15 cardinality blocks and semantics across all ten m values

Representative tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. 
For each m the target15 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=14)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=7)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 14 is SAT with model x-count 14; every one of 3 selections of size 13 and 3 of size 15 is UNSAT. On the extracted y block: 3 selections of size 7 are SAT with model count 7; 3 of size 6 and 3 of size 8 are UNSAT. On the joint x+y blocks, (14,7) in two selection patterns is SAT with exact model counts (14,7); (13,7),(15,7),(14,6),(14,8) in two patterns are UNSAT. Base clauses A,C,D are identical across targets15,16,17,18,19,20,22,23,24 for each tuple while target15 x/y blocks differ from each of the eight other targets. Fresh x blocks for target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (`target15_x_block_differs_from_target16=true`, `target15_x_block_differs_from_target17=true`, `target15_x_block_differs_from_target18=true`, `target16_x_block_differs_from_target17=true`, `target16_x_block_differs_from_target18=true`, `target17_x_block_differs_from_target18=true`).

| m | idx | nv | clauses | base clauses | x aux (3,692) / x clauses (20,705) | y aux | y clauses | x14/y7 | x13,15 / y6,8 |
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

| m | idx | crossers | target15 nv | nclauses | base clauses | base identical targets15-20,22-24 |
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

As additional regressions against the prior encoders, the **target16** CNF was rebuilt at all ten m values with fresh bounds x=15 and y=8: every x block equals fresh bound15, every y block equals fresh bound8, x15 is SAT while x14/x16 are UNSAT, y8 is SAT while y7/y9 are UNSAT, and joint (15,8) is accepted while (14,8),(16,8),(15,7),(15,9) are rejected (10 controls in `control_audit.json` under `target16_regression_samples`). Likewise the **target17** CNF was independently rebuilt at all ten m values with fresh bounds x=16 and y=9: every x block equals fresh bound16, every y block equals fresh bound9, x16 is SAT while x15/x17 are UNSAT, y9 is SAT while y8/y10 are UNSAT, and joint (16,9) is accepted while (15,9),(17,9),(16,8),(16,10) are rejected (10 controls under `target17_regression_samples`). Likewise the **target18** CNF was rebuilt at all ten m values with fresh bounds x=17 and y=10: x17 SAT while x16/x18 UNSAT, y10 SAT while y9/y11 UNSAT, joint (17,10) accepted and (16,10),(18,10),(17,9),(17,11) rejected (10 controls under `target18_regression_samples`). Total **82 controls**, elapsed 144.09 s.

### 3.3 a24 positive control and forced projection

Target24 idx7890 (m=101, nv5060, 36534 clauses) solved SAT with 4,566 conflicts, 5,518 decisions, 1,040,720 propagations, 66 restarts (0.6159 s). Decoded P24 = `0, 64, 91, 95, 144, 148, 159, 168, 170, 176, 192, 225, 241, 268, 281, 291, 308, 313, 337, 352, 365, 374, 383, 391`; N24 = `1, 13, 19, 25, 31, 36, 43, 51, 70, 88, 151, 161, 163, 173, 178, 227, 270, 282, 306, 315, 355, 370, 373, 381`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence histogram {0:208,1:192}, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets.

No target15 forced-projection positive test was performed because no a15 SAT witness is known or expected: the full-run claim is that all 16,807 target15 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target15_forced_projection.available = false`.

### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)

- Geometry equals tracked round23/24/25 `geom.txt` in line order.
- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sources {"prefix_exactCalls0_proven": 8294, "pback_fixed.exe(dmask.zero) list rerun": 1890, "resume_fixed_exactCover": 6623}.
- `crossers_for_idx(idx)` mismatches **0** against round23 a20 progress_final, round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].
- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m. m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`.
- Positive-candidate r distribution `{"1": 2239488, "2": 1306368, "3": 435456, "4": 90720, "5": 12096, "6": 1008, "7": 48, "8": 1}`; outside points with zero y candidates: 34,560 point-tuple incidences in 11,220 tuples (these yield the unit not-x clauses of C).
- Elapsed 23.62 s; full JSON in `audit_tuples.json`.

### 3.5 Preflight (`preflight_round35.py`)

Fresh PySAT mtotalizer reference totals: x bound14 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound7 on m lits `top_id=4035+m`:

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

A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `babdd501989b8ba02e4a9c016d9b2b288d1c9681c3e48f392e87828b0431fe74`.

## 4. Full-run execution and provenance

Runner `run_all.py` (generalized from corrected tracked round34): each worker builds `encode.build_instance(15, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.

- Detached full run PID **24900**, launched 2026-12-28 01:24:36 JST; finished 2026-12-28 01:58:09 JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_20261228_015809.json`: `{"todo": 16807, "verified_this_run": 16807, "bad_attempts": 0, "bad_rows_count": 0, "still_missing": [], "still_missing_count": 0, "elapsed_s": 2013.3447360992432, "workers": 12, "chunk_size": 300, "stored_xz_bytes_this_run": 443269392, "raw_bytes_this_run": 2702592831}`.
- Run log `full/run_full.log`: start line + 673 progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0.
- Timing includes short single-core control/preflight/audit work overlapped early while the 12 proof workers ran; solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed 2013.34 s, mean throughput 8.35 rows/s, aggregate sum of solve_s 2976.8191 s and drat trims 7276.8510 s across parallel workers.
- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 148,601 B, xz 23,524 B, UNSAT_VERIFIED drat VERIFIED exit0) preceded and is superseded by the full run; `full/results.tsv` was reopened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.

## 5. Post-run integrity

1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total 443,269,392 B, raw total 2,702,592,831 B, proof files 16807, unexpected []. `results_sorted.tsv` SHA256 `ddd6c147592c8a8d029559bbf8a79505b0e34ccdbdb91662053b0d61b1a40e89`. Summary `full/results_summary_all.json` (integrity+aggregate elapsed 31.38 s).
2. **reverify_sample.py**: selects 200 indices = every 100th index over the full range plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target15 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **200/200 VERIFIED, bad 0, 17.14 s**; details `full/reverify_sample.json`.
3. **postaudit_round35.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a15_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, 0.31 s.
4. **RAT core**: sum of `drat_rat_core` = 0; positive rows 0. Every verified core is RUP-only.

## 6. drat-trim provenance and smoke

- Source copied from tracked round34 `drat-trim.c`, SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, identical to tracked round33 `drat-trim.c` and equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`).
- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `d922bedcd8db689f2594f4dd23a7dc970e3636bea816a4fe47dc72ddb485914f`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on the tracked round27 pilot smoke and all 16,807 target15 proofs plus the fresh sample.
- Pilot smoke `drat_trim_round27_pilot.log`: tracked round27 `a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat`, `s VERIFIED` (observed exit0). That tracked CNF is target23-shaped, not target15; it only smoke-tests the compiled checker. The target15 idx0 pilot is separately recorded in `full/run_pilot_idx0.log`.

## 7. Trusted base and scope

What is certified: for each of the 16,807 tuples, the exact target15 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target15 models and normalized partial-spread trades of size15; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target15 and target16/target17/target18 regression), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=15 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=15 (alongside the already tracked a16, a17, a18, a19, a20, a21, a22 and a23 DRAT results, including round34's a16 run); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.

## 8. Scratch artifacts and SHA256

- `encode.py`: `2069121493cdfbf6e42537912dff67c062fd96a1ba5149ffcc28b99c97772357`
- `run_all.py`: `3c77cee91f8242c111df665fddad4fba4649405592ee16556603bdd48d03232b`
- `summarize.py`: `bbd398ee2ea7111a1bc1b4638ca3d52bc82551475f59a0907521bdfe4079cec0`
- `reverify_sample.py`: `b77e9c7357268bb6d22c69e6a5c33c038ac1375fe43bd423c803482338812d59`
- `postaudit_round35.py`: `ce8070f2188c687f649f989654aa59b24ce02df67e2b32e402d640bdbcea1567`
- `preflight_round35.py`: `9c9bd72303b48aa2bfee88f89dd99ecbea154b6dee539280588277eaf38bace4`
- `control_audit.py`: `cb315d80b1c41a5e5c944c55da1cc367637330e373051a041c493155c2971f3c`
- `audit_tuples.py`: `32cab373335042909a583b58255fa230efe8f3ca85b54842834d6b381f6b579f`
- `render_reports_round35.py`: `e401029544ef5388bfa31ee23a9c44fbb4ce81dc306b5bd9d8d17cadebead90a`
- `drat-trim.c`: `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`
- `verify_found.py`: `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `common.py`: `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `drat-trim.exe`: `d922bedcd8db689f2594f4dd23a7dc970e3636bea816a4fe47dc72ddb485914f`
- `full/results_sorted.tsv`: `ddd6c147592c8a8d029559bbf8a79505b0e34ccdbdb91662053b0d61b1a40e89`
- `full/results.tsv`: `55d3c29ca022fea3677f15882d6c524f25a1a53a0dcb3fda16ad685057c3d95c`
- `full/results_summary_all.json`: `6996f72fbd66b3020bc4b955afb9d3a22c922e6ba4e3da47d5910bc95a106fdc`
- `full/reverify_sample.json`: `a7daa760cb1c2041edecd60d3c6edddedc4e854d9c8dc4fd938299da57b38e56`
- `full/run_full.log`: `78e11434205b8bc61810d99dddc75a8ef5398faaf307c33e51a53fa320533f9b`
- `full/run_summary_20261228_015809.json`: `3304610c66977a609e0df7bee1962342798523e7506c41df0b3546fb3f0a01d3`
- `postaudit_round35.json`: `af6e83968264d5d687b797fbede231b0ceadd760bc17de8187f26b044d5f4ce6`
- `control_audit.json`: `808117c6057e42be861790aa293a80b7e4699bd716484816527cfe4355e81355`
- `audit_tuples.json`: `24d5e574c5e43b588c431957e6a7f1bd64d61d86f5c3494cbef81c7396f1e3e5`
- `preflight_round35.json`: `ffef04b7dfbb95768288eed572b86574e4a32a282f02910cb7e78b02d9e0bd37`
