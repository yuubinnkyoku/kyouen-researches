# Round31 a19 DRAT: all 16,807 normalized partial-spread a=19 tuples machine-checked UNSAT

Scratch worker record for task-148 (root curates the tracked durable record and cleans proof bodies). All artifacts of this round live only under gitignored `scratch/drat-a19-round31`; no tracked file was edited and no commit was made.

## Final result

| quantity | value |
|---|---:|
| tuples / indices | 16,807 (`0..16806`) |
| `UNSAT_VERIFIED` ledger rows | **16,807 / 16,807** |
| independent drat-trim `VERIFIED`, exit 0 | **16,807 / 16,807** |
| SAT / proof failure / missing / bad attempts | **0 / 0 / 0 / 0** |
| proof mode | **16,807 / 16,807 deletion-free additions-only** |
| RAT core positive rows | **0** (sum RAT lemmas in core 0) |
| solve sum | 2652.9994 s (mean 0.1579 s, median 0.1399 s, max 19.8361 s idx9219) |
| conflicts sum | 20,296,113 (mean 1207.6, max 195,737 idx9219) |
| additions-only raw proof bytes | 1,448,271,200 (1381.18 MiB) |
| xz-6 compressed proof bytes | 345,981,804 (329.95 MiB) |
| drat-trim time sum | 6300.9420 s (mean 0.3749 s, median 0.3580 s, max 18.8970 s idx9219) |
| all-artifact integrity rehash | checked 16,807, bad **0** |
| deterministic fresh drat-trim sample | 200 / 200 VERIFIED, bad 0, 80.7800 s |
| postaudit | 16,807/16,807 rows metadata-valid; 76/76 pre-run CNF snapshots equal worker CNFs |

Final aggregate/integrity: `full/results_summary_all.json`. Sorted ledger: `full/results_sorted.tsv` SHA256 `8dbaf2762aaf7be28393acbba652cdbb8702605e288d0b2061b5ad3beb770551`. Completion-order ledger `full/results.tsv` has the same 16,807 rows (SHA256 `61e012cc8141c570b550956b6fccb80382c04266f654aedbcaed91aa181fac79`).

## Encoding

Generalized the corrected tracked round29 target20 encoder to target **a=19** (fixed tuple map and layout unchanged). Fixed tuple K=(1,13,19,a,b,c,d,e) is the same 16,807 crossers as rounds23-29. Let Skew0 be the 343 lines skew to line0 and C12 the m lines skew to line0 and every crosser (m=|C12| in {96,98,99,100,101,102,103,104,111,126}).

- `x_l` over the 343 lines of Skew0 encodes P\{line0}: **exact cardinality 18 = a-1 = target-1** (fresh PySAT mtotalizer, bound 18, aux 3,692, 20,722 clauses, top 4,035).
- `y_l` over the m lines of C12 encodes N_extra: **exact cardinality 11 = a-8 = target-8** (fresh mtotalizer bound 11 per m; aux 854..1,156, clauses 3,182..4,852).
- Variable layout: `1..343` x; `344..4035` x-cardinality auxiliaries; `4036..4035+m` y in sorted C12 order; then y-cardinality auxiliaries; `nv = 4131+m+y_aux(m) = 4985..5317`.
- Constraints: **A** every point of Z0 (56 off-line0 points of the crossers) is on exactly one selected x-line; **B** exact x count 18; **C** at each of the 336 outside points AMO over its 7 x-lines, AMO over its y-lines, and mutual implications x_l -> OR y through p / y_m -> OR x through p (an outside point with no y candidate therefore yields unit not-x clauses); **D** not(x_l and y_l) for each l in C12; **E** exact y count 11, redundant by A-D and retained as propagation aid.
- P={line0} union x and N=K union y then have **1+18=19** and **8+11=19** lines respectively. The general direct-selection correspondence (round22-29 reports; normalization WLOG for every partial-spread trade with a>=8, tracked round25 normalization audit) applies verbatim with target parameter 19. The equivalence is a mathematical argument plus this round's finite audits and SAT controls, not Lean-formalized.

## Controls/audits (all OK)

- `control_audit.log` / `control_audit.json`: **32 checks OK** (44.78 s). target23 and target24 DIMACS bytes equal the tracked round27 encoder; target22 equals tracked round28; target20 equals the corrected tracked round29 encoder, on idx 0,1,100,7890,16806 (5 samples each). For target19 at all ten m values (representative tuples 16,8,3,1,4,56,0,60,632,9219): actual x block equals fresh `CardEnc.equals(bound=18)` mtotalizer, y block equals fresh `equals(bound=11)`; **x count 18 SAT, counts 17 and 19 UNSAT** (three selections each); **y count 11 SAT, counts 10 and 12 UNSAT**; joint cardinality blocks accept only (18,11) and reject (17,11),(19,11),(18,10),(18,12); base clauses A,C,D identical across targets19/20/22/23/24; cardinality blocks differ from target20 and target23.
- `control_verify.log`: target24 idx7890 positive control SAT (0.5772 s, 4,566 conflicts) decoded P/N24 accepted by tracked round28 `verify_found.py` (partial spread, disjoint, equal incidence, pairwise skew, histogram {0:208,1:192}); decoded JSON `control_a24_idx7890_decoded.json` and verify input retained. Tracked round25 a24 FOUND witness also accepted under forced x/y projection and equals the tracked P,N sets. No target19 forced-projection positive witness is claimed: none is known (and all 16,807 target19 instances are the UNSAT claim); the positive satisfiability control is target24.
- `audit_tuples.log` / `audit_tuples.json`: geometry equals tracked round23/24/25 geom.txt; all 16,807 tuples checked (23.9 s). The tracked round23 ledger `progress_final.tsv` (SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`) is the same 16,807-tuple map used for a20: contiguous rows, found=0/capped=0/exactCalls=0 in every row, nodes sum 13,200,615,552, Dleaves sum 161,532, sources {'prefix_exactCalls0_proven': 8294, 'pback_fixed.exe(dmask.zero) list rerun': 1890, 'resume_fixed_exactCover': 6623}; encoder crossers mismatch **0** against round23 a20, round24 a21/a22 and round25 a23 ledgers. Tracked round25 `audit_report.json` regression_a20 matched 13/13 rows against round23.
- `preflight_round31.log` / `preflight_round31.json`: freshly computed target19 mtotalizer totals and recorded **76** deterministic pre-run CNF snapshots spanning the full index range and all ten m values (combined row-hash SHA256 `8a484925e3811b20ed9a37ca3eec8fc1999c918a5ecd1795dbacfe1d08d8dada`).
- `postaudit_round31.log` / `postaudit_round31.json`: all 16,807 ledger rows have a19 additions-only proof paths, exact tuple crossers, the ten-value m distribution `{"96": 504, "98": 2016, "99": 3864, "100": 5292, "101": 3402, "102": 672, "103": 504, "104": 504, "111": 48, "126": 1}`, expected nv distribution, `nv = 4035+m+y_aux(m)`, `nclauses = base_clauses+20,722+y_clauses(m)`, deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded; all 76 snapshot rows reproduce the worker's CNF SHA256/metadata exactly.
- `summarize.log`: exhaustive distinct coverage, all statuses VERIFIED, every one of 16,807 stored `.xz` proofs re-read, xz SHA256 recomputed, decompressed raw SHA256/length recomputed, format ending in `0` with no deletion lines and exact addition-line count checked: **checked 16,807, bad 0**, no unexpected files.
- `reverify_sample.log` / `full/reverify_sample.json`: deterministic 200-tuple sample (every 100th index plus pilot/control-adjacent and top10 xz/solve/conflicts/drat-time indices) regenerated CNF from `encode.py`, required equality with worker `cnf_sha256`, verified xz/raw hashes, and ran a fresh drat-trim: **200/200 VERIFIED, bad 0**, 80.7800 s.

## Full-run provenance and timing

One uninterrupted detached run: PID 21692 started **2026-12-27 19:46:32 JST** and ended **2026-12-27 20:14:57 JST** (summary `run_summary_20261227_201457.json`), elapsed **1705.44 s = 28.42 min**, **12 workers**, fresh bounded `ProcessPoolExecutor` **300**-tuple chunks (at most 25 tasks per pool generation; 57 generations for 16,807 tuples), throughput **9.85 rows/s**, stored xz 329.95 MiB / raw 1381.18 MiB, **0 alerts, 0 incomplete-chunk/retry lines** (`full/run_full.log`, run summary file).

Before the full run, `full/run_pilot_idx0.log` records a separate single-worker pilot on idx0 (raw 100,028 B, xz 24,520 B, UNSAT_VERIFIED). The full run then rewrote `full/results.tsv` and atomically replaced the idx0 proof; only the full run's 16,807 rows are summarized/counted. No proof was counted unless CaDiCaL returned UNSAT and drat-trim returned exit0 + `s VERIFIED`.

**Hardest tuple by solve time.** idx9219 (m=126): solve 19.8361 s, conflicts 195,737, drat-trim 18.8970 s, xz 3,511,484 B (1.01% of stored xz bytes; 19.8 s of the 2653.0 s solve total). See REPORT for top lists.

## Proof checker provenance

`drat-trim.c` is a copy of the tracked round29/round28/round27 source (SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`), equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`; upstream drat-trim commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`. Compiled locally with GCC 15.2.0: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary SHA256 `0da4a2bda499861ef4d455e40fb7bfa53eb6f1f5ec8b16c597f92d04cc53d7eb` (184,530 B). Smoke-tested on the tracked round27 pilot CNF+additions-only proof: exit0, `s VERIFIED` (`drat_trim_round27_pilot.log`). All claims use this binary on every target19 proof.

## Scope and residual trust

This is machine-checked DRAT for all 16,807 exact target19 CNFs: each fixed-tuple encoding is UNSAT, and under the direct-selection correspondence no normalized partial-spread trade of size a=19 exists. It is conditional on the prior tracked round22-25 normalization/sound-mix computation (WLOG for partial-spread trades with a>=8) producing exactly these 16,807 tuples, the mathematical soundness/completeness of the direct encoding plus this round's finite audits and a24 controls, and trusting PySAT's mtotalizer, CaDiCaL 1.9.5, PySAT proof conversion, xz/lzma, drat-trim and OS hashing. It is not a Lean/Coq formalization and does not reprove round23's backtracking certificate, the a20/a21/a22/a23 DRAT results, nonpartial/asymmetric trades, or any general-trade lower bound; in particular it adds machine-checked DRAT coverage for a=19, it does not improve the conditional minimum trade size beyond the existing a24 example. Proof bodies are reproducible from the scripts but retained only in scratch pending root curation/cleanup.

## Scratch file map

- Encoder/runners: `encode.py`, `run_all.py`, `summarize.py`, `reverify_sample.py`, `preflight_round31.py`, `postaudit_round31.py`, `render_reports_round31.py`; controls/audits: `control_audit.py`, `audit_tuples.py`, `verify_found.py`, `common.py`; checker: `drat-trim.c`, `drat-trim.exe` (compiled from tracked source).
- Results: `full/results.tsv` (completion order), `full/results_sorted.tsv` (idx order), `full/results_summary_all.json`, `full/reverify_sample.json`, `full/run_full.log`, `full/run_summary_20261227_*.json`, `full/proofs/a19_idx00000..16806.additions.drat.xz` (16,807 files).
- Logs/reports: `control_audit.log/json`, `control_verify.log`, `control_a24_idx7890_decoded.json`, `control_a24_idx7890_verify_input.json`, `audit_tuples.log/json`, `preflight_round31.log/json`, `postaudit_round31.log/json`, `summarize.log`, `reverify_sample.log`, `drat_trim_round27_pilot.log`, `drat_compile.log`, `README.md`, `REPORT.md`.
- SHA256 at report render time: `encode.py` `f788223dd14e84645e790f940773290cab34fdad0e66556a0771df49beb7f010`, `run_all.py` `164d4c42ca42a6ecbfb966b5aa5cb1972e0ec7df7d177ec1169a7364c8f339c4`, `summarize.py` `c739b85546423f694222b7ba1cca546c17ad6dd0ebb6293c173df48a51b743a3`, `reverify_sample.py` `a4670b927d565014e6eac3df12a41f236a30ed3a47b01ac051980b6d289520fc`, `postaudit_round31.py` `a3f59fb54a1061159d37cee772cbaf64a6b9ac736c3cefadb4c5819838e1b2fd`, `preflight_round31.py` `30ae6bf9f0694b14e5cbbb7a32865ba3e80772253f883969f4eb40268b09fafc`, `control_audit.py` `e9614c59b7640ed6fafc24ec766f25bbd6f39dcf3807221450a93a251d27fa9d`, `audit_tuples.py` `0b878b0093f0bfd13f5b4f711a7e41c0637cca3d329867be87437f4467eac0a7`, `render_reports_round31.py` `2160b1a6b2eb163a2102461b3a6774eec350bce4d43e22b190ae26234c180afd`.

