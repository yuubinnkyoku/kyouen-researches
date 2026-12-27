# Round29 a20 DRAT: all 16,807 normalized partial-spread a=20 tuples machine-checked UNSAT

Scratch worker record for task-134 (root curates the tracked durable record and cleans proof bodies). All artifacts of this round live only under gitignored `scratch/drat-a20-round29`; no tracked file was edited and no commit was made.

## Final result

| quantity | value |
|---|---:|
| tuples / indices | 16,807 (`0..16806`) |
| `UNSAT_VERIFIED` ledger rows | **16,807 / 16,807** |
| independent drat-trim `VERIFIED`, exit 0 | **16,807 / 16,807** |
| SAT / proof failure / missing / bad attempts | **0 / 0 / 0 / 0** |
| proof mode | **16,807 / 16,807 deletion-free additions-only** |
| RAT core positive rows | **0** (sum RAT lemmas in core 0) |
| solve sum | 2841.9577 s (mean 0.1691 s, median 0.1494 s, max 20.6989 s idx9219) |
| conflicts sum | 21,360,461 (mean 1270.9, max 206,370 idx9219) |
| additions-only raw proof bytes | 1,552,777,605 (1480.84 MiB) |
| xz-6 compressed proof bytes | 368,503,436 (351.43 MiB) |
| drat-trim time sum | 6347.1640 s (mean 0.3777 s, median 0.3610 s, max 20.7120 s idx9219) |
| all-artifact integrity rehash | checked 16,807, bad **0** |
| deterministic fresh drat-trim sample | 203 / 203 VERIFIED, bad 0, 86.2100 s |
| postaudit | 16,807/16,807 rows metadata-valid; 76/76 pre-run CNF snapshots equal worker CNFs |

Final aggregate/integrity: `full/results_summary_all.json`. Sorted ledger: `full/results_sorted.tsv` SHA256 `eecfa0d1498fa0e4018b98d527f646005979bb4b3fc270b2ebdaf18d11fd1856`. Completion-order ledger `full/results.tsv` has the same 16,807 rows (SHA256 `66b26c0abdef0b651fd03cc59fb04a9c913ee484d9bf58e1c4abd8f58097af7e`).

## Encoding

Generalized the tracked round28 target22 encoder to target **a=20**. Fixed tuple K=(1,13,19,a,b,c,d,e) (the same 16,807 crossers as rounds23-28). Let Skew0 be the 343 lines skew to line0 and C12 the m lines skew to line0 and every crosser (m=|C12| in {96,98,99,100,101,102,103,104,111,126}).

- `x_l` over the 343 lines of Skew0 encodes P\{line0}: **exact cardinality 19 = a−1** (fresh PySAT mtotalizer, bound 19, aux 3,692, 20,722 clauses).
- `y_l` over the m lines of C12 encodes N_extra: **exact cardinality 12 = a−8** (fresh mtotalizer bound 12 per m; aux 854..1,156, clauses 3,182..4,852).
- Variable layout: `1..343` x; `344..4035` x-cardinality auxiliaries; `4036..4035+m` y in sorted C12 order; then y-cardinality auxiliaries; `nv = 4131+m+y_aux(m) = 4985..5317`.
- Constraints: **A** every point of Z0 (56 off-line0 points of the crossers) is on exactly one selected x-line; **B** exact x count 19; **C** at each of the 336 outside points AMO over its 7 x-lines, AMO over its y-lines, and mutual implications x_l -> OR y through p / y_m -> OR x through p (an outside point with no y candidate therefore yields unit ¬x clauses); **D** x_l and y_l disjoint on C12; **E** exact y count 12, redundant by A-D and retained as propagation aid.
- P={line0}∪x and N=K∪y then have 20 lines each. The general direct-selection correspondence (round22-27 reports) applies verbatim with target parameter 20, matching tracked round23 a20 `TARGET=20 NN=12`; the encoding equivalence is a mathematical argument plus this round's finite audits and SAT controls, not Lean-formalized.

## Controls/audits (all OK)

- `control_audit.log` / `control_audit.json`: **30 checks OK** (39.04 s). target23 and target24 clauses+metadata byte-identical to tracked round27 encoder, and target22 identical to tracked round28 encoder, on idx 0,1,100,7890,16806. For target20 at all ten m values (representative tuples 16,8,3,1,4,56,0,60,632,9219): actual x block equals fresh `CardEnc.equals(bound=19)` mtotalizer, y block equals fresh `equals(bound=12)`; **x count 19 SAT, counts 18 and 20 UNSAT** (three selections each); **y count 12 SAT, counts 11 and 13 UNSAT**; joint cardinality blocks accept (19,12) and reject (18,12),(20,12),(19,11),(19,13); base clauses A,C,D identical across targets20/22/23/24.
- `control_verify.log`: target24 idx7890 positive control SAT (0.5256 s, 4,566 conflicts) decoded P/N24 accepted by tracked round28 `verify_found.py` (partial spread, disjoint, equal incidence, pairwise skew, histogram {0:208,1:192}); decoded JSON `control_a24_idx7890_decoded.json` and verify input retained. Tracked round25 a24 FOUND witness also accepted under forced x/y projection and equals the tracked P,N sets.
- `audit_tuples.log` / `audit_tuples.json`: geometry equals tracked round23/24/25 geom.txt; all 16,807 tuples checked (22.46 s). The authoritative tracked round23 a20 sound-mix ledger `progress_final.tsv` (SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`) has 16,807 contiguous rows, found=0/capped=0/exactCalls=0 in every row, nodes sum 13,200,615,552, Dleaves sum 161,532, sources {'prefix_exactCalls0_proven': 8294, 'pback_fixed.exe(dmask.zero) list rerun': 1890, 'resume_fixed_exactCover': 6623}; encoder crossers mismatch **0** against round23 a20, round24 a21/a22 and round25 a23 ledgers; tracked round25 `audit_report.json` regression_a20 matched 13/13 rows against round23.
- `preflight_round29.log` / `preflight_round29.json`: freshly computed target20 mtotalizer totals and recorded **76** deterministic pre-run CNF snapshots spanning the full index range and all ten m values (combined row-hash SHA256 `bebb1071281e476e598cddc108c35f5212acf7d2e09ece1311f4716875ccb17b`).
- `postaudit_round29.log` / `postaudit_round29.json`: all 16,807 ledger rows have a20 additions-only proof paths, exact tuple crossers, the ten-value m distribution {'96': 504, '98': 2016, '99': 3864, '100': 5292, '101': 3402, '102': 672, '103': 504, '104': 504, '111': 48, '126': 1}, expected nv distribution, `nv=4035+m+y_aux(m)`, `nclauses=base_clauses+20,722+y_clauses(m)`, deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0 and RAT core 0; all 76 snapshot rows reproduce the worker's CNF SHA256/metadata exactly.
- `summarize.log`: exhaustive distinct coverage, all statuses VERIFIED, every one of 16,807 stored `.xz` proofs re-read, xz SHA256 recomputed, decompressed raw SHA256/length recomputed, format ending in `0` with no deletion lines and exact addition-line count checked: **checked 16,807, bad 0**, no unexpected files.
- `reverify_sample.log` / `full/reverify_sample.json`: deterministic 203-tuple sample (every 100th index plus pilot/control-adjacent and top10 xz/solve/conflicts/drat-time indices) regenerated CNF from `encode.py`, required equality with worker `cnf_sha256`, verified xz/raw hashes, and ran a fresh drat-trim: **203/203 VERIFIED, bad 0**, 86.2100 s.

## Full-run provenance and timing

One uninterrupted detached run: PID 31880 started **2026-12-27 18:30:39 JST** and ended **2026-12-27 18:59:23 JST** (summary `run_summary_20261227_185923.json`), elapsed **1724.50 s = 28.74 min**, **12 workers**, fresh bounded `ProcessPoolExecutor` **300**-tuple chunks (300 tasks per pool generation, at most 25 average tasks per worker lifetime; 57 generations for 16,807 tuples), throughput **9.75 rows/s**, stored xz 351.43 MiB / raw 1480.84 MiB, **0 alerts, 0 incomplete-chunk/retry lines** (`full/run_full.log`, `full/run_summary` file).

Before the full run, `full/run_pilot_idx0.log` records a separate single-worker pilot on idx0 (raw 94,501 B, xz 23,936 B, UNSAT_VERIFIED). The full run then rewrote `full/results.tsv` and atomically replaced the idx0 proof; only the full run's 16,807 rows are summarized/counted. No proof was counted unless CaDiCaL returned UNSAT and drat-trim returned exit0 + `s VERIFIED`.

**Hard tuple.** idx9219 (m=126, the unique m=126 tuple) dominates the tail: solve 20.6989 s, conflicts 206370, drat-trim 20.712 s, xz 3839928 B. See REPORT for top lists.

## Proof checker provenance

`drat-trim.c` is a copy of tracked round28/round27 source (SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`), equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`; upstream drat-trim commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`. Compiled locally with GCC 15.2.0: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary SHA256 `b75ce541d424dff0764924e5ed4349de52912f31f71d3b08b404bbed57226178` (184,530 B). Smoke-tested on the tracked round27 pilot CNF+additions-only proof: exit0, `s VERIFIED` (`drat_trim_round27_pilot.log`). All claims use this binary on every target20 proof.

## Scope and residual trust

This is machine-checked DRAT for all 16,807 exact target20 CNFs: each fixed-tuple encoding is UNSAT, and under the direct-selection correspondence no normalized partial-spread trade of size a=20 exists. It is conditional on the prior tracked round23 normalization/sound-mix computation producing exactly these 16,807 tuples, the mathematical soundness/completeness of the direct encoding plus this round's finite audits and a24 controls, and trusting PySAT's mtotalizer, CaDiCaL 1.9.5, PySAT proof conversion, xz/lzma, drat-trim and OS hashing. It is not a Lean/Coq formalization and does not reprove round23's backtracking certificate, a21/a22/a23 DRAT/LRAT, nonpartial/asymmetric trades, or any general-trade lower bound. Proof bodies are reproducible from the scripts but retained only in scratch pending root curation/cleanup.

## Scratch file map

- Encoder/runners: `encode.py`, `run_all.py`, `summarize.py`, `reverify_sample.py`, `preflight_round29.py`, `postaudit_round29.py`, `render_reports_round29.py`; controls/audits: `control_audit.py`, `audit_tuples.py`, `verify_found.py`, `common.py`; checker: `drat-trim.c`, `drat-trim.exe` (compiled from tracked source).
- Results: `full/results.tsv` (completion order), `full/results_sorted.tsv` (idx order), `full/results_summary_all.json`, `full/reverify_sample.json`, `full/run_full.log`, `full/run_summary_20261227_*.json`, `full/proofs/a20_idx00000..16806.additions.drat.xz` (16,807 files).
- Logs/reports: `control_audit.log/json`, `control_verify.log`, `control_a24_idx7890_decoded.json`, `control_a24_idx7890_verify_input.json`, `audit_tuples.log/json`, `preflight_round29.log/json`, `postaudit_round29.log/json`, `summarize.log`, `reverify_sample.log`, `drat_trim_round27_pilot.log`, `drat_compile.log`, `README.md`, `REPORT.md`.
- SHA256 at report render time: encode.py `90a636ef8aba48ca92fe5914520045a6f61dad82d7c8b28d6167a9dd910a9cec`, run_all.py `94ebc1f35d36134b9b39294ade6405a174c7d84d87fd9a97e0e9fbbeeb026251`, summarize.py `bf2217defe9952168c5d46f9a95f7dd1aa78c08d9cae6de6f985afecfae492e5`, reverify_sample.py `a1f470eb9eec3cac21d7414dbb559fad8bd536592eea8e311913d6b11cb7b24f`, postaudit_round29.py `20c85e2a1bc2d8aa676093c070fbc867437d43c99bcb50e6ea26332dd28d3eff`, preflight_round29.py `5853ee262abb3913fcb647fff194dc5397b9d7a252cb2ea86206ae9f345e3820`, control_audit.py `696e416ce6396650a79d639367969daf2ba512ebe0751e9171e91354cb1f484f`, audit_tuples.py `4c9a12e9608bf1a386e425104bf8948bb490cae0734c0d6b791625ae5de68c6c`, render_reports_round29.py `20c860af44a8b26ab3e4b9ac8eb9c8b8b987a2a144ebceea35b822a591f9e315`.

