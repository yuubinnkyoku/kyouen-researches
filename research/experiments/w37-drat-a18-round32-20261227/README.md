# Round32 a18 DRAT: all 16,807 normalized partial-spread a=18 tuples machine-checked UNSAT

Scratch worker record for task-153 (root curates the tracked durable record and cleans proof bodies). All artifacts of this round live only under gitignored `scratch/drat-a18-round32`; no tracked file was edited and no commit was made.

## Final result

| quantity | value |
|---|---:|
| tuples / indices | 16,807 (`0..16806`) |
| `UNSAT_VERIFIED` ledger rows | **16,807 / 16,807** |
| independent drat-trim `VERIFIED`, exit 0 | **16,807 / 16,807** |
| SAT / proof failure / missing / bad attempts | **0 / 0 / 0 / 0** |
| proof mode | **16,807 / 16,807 deletion-free additions-only** |
| RAT core positive rows | **0** (sum RAT lemmas in core 0) |
| solve sum | 2918.7584 s (mean 0.1737 s, median 0.1514 s, max 17.2346 s idx9219) |
| conflicts sum | 20,737,312 (mean 1233.8, max 162,863 idx9219) |
| additions-only raw proof bytes | 2,987,919,130 (2849.50 MiB) |
| xz-6 compressed proof bytes | 497,138,896 (474.11 MiB) |
| drat-trim time sum | 7031.2380 s (mean 0.4184 s, median 0.3850 s, max 12.7910 s idx9219) |
| all-artifact integrity rehash | checked 16,807, bad **0** |
| deterministic fresh drat-trim sample | 209 / 209 VERIFIED, bad 0, 25.1000 s |
| postaudit | 16,807/16,807 rows metadata-valid; 76/76 pre-run CNF snapshots equal worker CNFs |

Final aggregate/integrity: `full/results_summary_all.json`. Sorted ledger: `full/results_sorted.tsv` SHA256 `2ad2a1e198712eea9f5e7b9b12cb80f1c6647a795eff207c730566ab30dedff8`. Completion-order ledger `full/results.tsv` has the same 16,807 rows (SHA256 `5dc79c46482e800978063b2daec7966e4c252b09f7ea25ed558797f39e5b6407`).

## Encoding

Generalized the corrected tracked round31 target19 encoder to target **a=18** (fixed tuple map and layout unchanged). Fixed tuple K=(1,13,19,a,b,c,d,e) is the same 16,807 crossers as rounds23-31. Let Skew0 be the 343 lines skew to line0 and C12 the m lines skew to line0 and every crosser (m=|C12| in {96,98,99,100,101,102,103,104,111,126}).

- `x_l` over the 343 lines of Skew0 encodes P\{line0}: **exact cardinality 17 = a-1 = target-1** (fresh PySAT mtotalizer, bound 17, aux 3,692, 20,705 clauses, top 4,035).
- `y_l` over the m lines of C12 encodes N_extra: **exact cardinality 10 = a-8 = target-8** (fresh mtotalizer bound 10 per m; aux 854..1,156, clauses 3,182..4,842).
- Variable layout: `1..343` x; `344..4035` x-cardinality auxiliaries; `4036..4035+m` y in sorted C12 order; then y-cardinality auxiliaries; `nv = 4035+m+y_aux(m) = 4985..5317`.
- Constraints: **A** every point of Z0 (56 off-line0 points of the crossers) is on exactly one selected x-line; **B** exact x count 17; **C** at each of the 336 outside points AMO over its 7 x-lines, AMO over its y-lines, and mutual implications x_l -> OR y through p / y_m -> OR x through p (an outside point with no y candidate therefore yields unit not-x clauses); **D** not(x_l and y_l) for each l in C12; **E** exact y count 10, redundant by A-D and retained as propagation aid.
- P={line0} union x and N=K union y then have **1+17=18** and **8+10=18** lines respectively. The general direct-selection correspondence (round22-31 reports; normalization WLOG for every partial-spread trade with a>=8, tracked round25 normalization audit) applies verbatim with target parameter 18. The equivalence is a mathematical argument plus this round's finite audits and SAT controls, not Lean-formalized.

## Controls/audits (all OK)

- `control_audit.log` / `control_audit.json`: **37 checks OK** (52.26 s). DIMACS-byte regressions, each on idx 0,1,100,7890,16806: target19 vs tracked round31 encoder; target23 and target24 vs tracked round27 encoder; target22 vs tracked round28 encoder; target20 vs corrected tracked round29 encoder. For target18 at all ten m values (representative tuples 16,8,3,1,4,56,0,60,632,9219): actual x block equals fresh `CardEnc.equals(bound=17)` mtotalizer, y block equals fresh `equals(bound=10)`; **x count 17 SAT, counts 16 and 18 UNSAT** (three selections each); **y count 10 SAT, counts 9 and 11 UNSAT**; joint cardinality blocks accept only (17,10) and reject (16,10),(18,10),(17,9),(17,11); base clauses A,C,D identical across targets18/19/20/22/23/24; cardinality blocks differ from target19, target20 and target23.
- Only the two tracked round27 on-disk CNFs (`a23_idx0_mtotalizer.cnf`, `a24_idx7890_mtotalizer.cnf`) are earlier pilot-layout files and differ from final optimized encoder output (a23_idx0_mtotalizer.cnf: tracked 641268 bytes old pilot layout nclauses 36672 vs generated 647205 bytes nclauses 36672; a24_idx7890_mtotalizer.cnf: tracked 638550 bytes old pilot layout nclauses 36534 vs generated 644317 bytes nclauses 36534); the byte references for target23/24 regressions are the tracked round27 `encode.py` outputs, which match exactly.
- `control_verify.log`: target24 idx7890 positive control SAT (0.6119 s, 4,566 conflicts) decoded P/N24 accepted by tracked round28 `verify_found.py` (partial spread, disjoint, equal incidence, pairwise skew, histogram {0:208,1:192}); decoded JSON `control_a24_idx7890_decoded.json` and verify input retained. Tracked round25 a24 FOUND witness also accepted under forced x/y projection and equals the tracked P,N sets. No target18 forced-projection positive witness is claimed: none is known (and all 16,807 target18 instances are the UNSAT claim); the positive satisfiability control is target24.
- `audit_tuples.log` / `audit_tuples.json`: geometry equals tracked round23/24/25 geom.txt; all 16,807 tuples checked (22.98 s). The tracked round23 ledger `progress_final.tsv` (SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`) is the same 16,807-tuple map used for a20: contiguous rows, found=0/capped=0/exactCalls=0 in every row, nodes sum 13,200,615,552, Dleaves sum 161,532, sources {'prefix_exactCalls0_proven': 8294, 'pback_fixed.exe(dmask.zero) list rerun': 1890, 'resume_fixed_exactCover': 6623}; encoder crossers mismatch **0** against round23 a20, round24 a21/a22 and round25 a23 ledgers. Tracked round25 `audit_report.json` regression_a20 matched 13/13 rows against round23.
- `preflight_round32.log` / `preflight_round32.json`: freshly computed target18 mtotalizer totals and recorded **76** deterministic pre-run CNF snapshots spanning the full index range and all ten m values (combined row-hash SHA256 `58d0e66bee769f1b369cad4a341f2adb0f409cb6db37c372e9d8e069fb1c1432`).
- `postaudit_round32.log` / `postaudit_round32.json`: all 16,807 ledger rows have a18 additions-only proof paths, exact tuple crossers, the ten-value m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`, expected nv distribution, `nv = 4035+m+y_aux(m)`, `nclauses = base_clauses+20,705+y_clauses(m)`, deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded; all 76 snapshot rows reproduce the worker's CNF SHA256/metadata exactly.
- `summarize.log`: exhaustive distinct coverage, all statuses VERIFIED, every one of 16,807 stored `.xz` proofs re-read, xz SHA256 recomputed, decompressed raw SHA256/length recomputed, format ending in `0` with no deletion lines and exact addition-line count checked: **checked 16,807, bad 0**, no unexpected files.
- `reverify_sample.log` / `full/reverify_sample.json`: deterministic 209-tuple sample (every 100th index plus pilot/control-adjacent and top10 xz/solve/conflicts/drat-time indices) regenerated CNF from `encode.py`, required equality with worker `cnf_sha256`, verified xz/raw hashes, and ran a fresh drat-trim: **209/209 VERIFIED, bad 0**, 25.1000 s.

## Full-run provenance and timing

One uninterrupted detached run: PID 31568 started **2026-12-27 23:04:45 JST** and ended **2026-12-27 23:37:53 JST** (summary `run_summary_20261227_233754.json`), elapsed **1988.19 s = 33.14 min**, **12 workers**, fresh bounded `ProcessPoolExecutor` **300**-tuple chunks (at most 25 tasks per pool generation; 57 generations for 16,807 tuples), throughput **8.45 rows/s**, stored xz 474.11 MiB / raw 2849.50 MiB, **0 alerts, 0 incomplete-chunk/retry lines** (`full/run_full.log`, run summary file).

Before the full run, `full/run_pilot_idx0.log` records a separate single-worker pilot on idx0 (raw 182,747 B, xz 31,584 B, UNSAT_VERIFIED). The full run then rewrote `full/results.tsv` and atomically replaced the idx0 proof; only the full run's 16,807 rows are summarized/counted. No proof was counted unless CaDiCaL returned UNSAT and drat-trim returned exit0 + `s VERIFIED`.

**Hardest tuple by solve time.** idx9219 (m=126): solve 17.2346 s, conflicts 162,863, drat-trim 12.7910 s, xz 2,647,160 B (0.53% of stored xz bytes; 17.2 s of the 2918.8 s solve total). See REPORT for top lists.

## Proof checker provenance

`drat-trim.c` is a copy of the tracked round31 source (SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`), equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`; upstream drat-trim commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`. Compiled locally with GCC 15.2.0: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary SHA256 `bab949cbad0c04b4377ca959ce5618ca4ee6d8ff38bb7cbdc481fd821e6d7d0e` (184,530 B). Smoke-tested on the tracked round27 pilot CNF+additions-only proof: exit0, `s VERIFIED` (`drat_trim_round27_pilot.log`). All claims use this binary on every target18 proof.

## Scope and residual trust

This is machine-checked DRAT for all 16,807 exact target18 CNFs: each fixed-tuple encoding is UNSAT, and under the direct-selection correspondence no normalized partial-spread trade of size a=18 exists. It is conditional on the prior tracked round22-25 normalization/sound-mix computation (WLOG for partial-spread trades with a>=8) producing exactly these 16,807 tuples, the mathematical soundness/completeness of the direct encoding plus this round's finite audits and a24 controls, and trusting PySAT's mtotalizer, CaDiCaL 1.9.5, PySAT proof conversion, xz/lzma, drat-trim and OS hashing. It is not a Lean/Coq formalization and does not reprove round23's backtracking certificate nor the already tracked a19/a20/a21/a22/a23 DRAT results, nonpartial/asymmetric trades, or any general-trade lower bound; in particular it adds machine-checked DRAT coverage for a=18, it does not improve the conditional minimum trade size beyond the existing a24 example. Proof bodies are reproducible from the scripts but retained only in scratch pending root curation/cleanup.

## Scratch file map

- Encoder/runners: `encode.py`, `run_all.py`, `summarize.py`, `reverify_sample.py`, `preflight_round32.py`, `postaudit_round32.py`, `render_reports_round32.py`; controls/audits: `control_audit.py`, `audit_tuples.py`, `verify_found.py`, `common.py`; checker: `drat-trim.c`, `drat-trim.exe` (compiled from tracked source).
- Results: `full/results.tsv` (completion order), `full/results_sorted.tsv` (idx order), `full/results_summary_all.json`, `full/reverify_sample.json`, `full/run_full.log`, `full/run_summary_*.json`, `full/proofs/a18_idx00000..16806.additions.drat.xz` (16,807 files).
- Logs/reports: `control_audit.log/json`, `control_verify.log`, `control_a24_idx7890_decoded.json`, `control_a24_idx7890_verify_input.json`, `audit_tuples.log/json`, `preflight_round32.log/json`, `postaudit_round32.log/json`, `summarize.log`, `reverify_sample.log`, `drat_trim_round27_pilot.log`, `drat_compile.log`, `README.md`, `REPORT.md`.
- SHA256 at report render time: `encode.py` `cdeb67b75e4b0bf078e81d6b62faeeb522a5970d12cd4df59e271eeecf3bd5ef`, `run_all.py` `3a0651d71afc43559cd778d6d5fd8a90d07a532ae7d0ce156e05dc8d1da6a5cc`, `summarize.py` `8743b43b013ed9f539cb3e3eab5fcbdeda7b0c0da2f4ce6377f58f3987ebfb88`, `reverify_sample.py` `8c73fb4f96968fd60813166d1067ac966f761ba507765163fc839abed28da901`, `postaudit_round32.py` `d0099fad4c1872ae352883ddd5f6ff1f4582651bbe319f96a17f0a37fedac5a1`, `preflight_round32.py` `cde4a8f0694a5a27685c236c01c8d41922c07dc34a1a16e5883820eb748a2c77`, `control_audit.py` `dd7ebec2a89a2abdc1719887e275c897274a62bb07af84283a9c38ac27451909`, `audit_tuples.py` `b16b5676186ab70185eb3156510e82e38b183b316005c7ef3f195ade33a3c230`, `render_reports_round32.py` `376ff8a246f87e04d587f204092c2ca91d3a29a69577acda2b827af7f0b90533`.

