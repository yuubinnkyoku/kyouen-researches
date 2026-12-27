# task-118 REPORT — round26 full independent re-enumeration of a23 (a21/a22 also completed)

Date: 2026-12-27 (Asia/Tokyo). Scratch-only audit: **new files only under
`scratch/audit-full-round26/`** (17.48 MB including README/REPORT, far under 150 MB).
**No commits and no tracked edits.** Tracked inputs were read-only and their
hashes rechecked after the runs.

## 1. Verdict

**FULL INDEPENDENT REPRODUCTION — zero mismatches on every row.**

The tracked round25 audit's independent enumerator
(`research/experiments/w37-audit-backtrack-round25-20261227/indep_enumerator.cpp`,
a separate `std::bitset` implementation with geometry-derived tuples) was copied
byte-identically into scratch, compiled there **unmodified**, and run over
**all 16,807 a23 tuples**. Every one of the eight reported fields
(`crossers`, `nodes`, `leavesByK`, `completionsTried`, `Dleaves`, `exactCalls`,
`exactNodes`, `found`) plus `capped` equals the authoritative tracked worker
certificate `research/experiments/w37-partial-a23-round25-20261227/progress_final.tsv`
on **all 16,807/16,807 rows**. Normalized independent rows also equal the
tracked file textually in all ten data columns. Independently recomputed totals,
row classes and extrema equal the tracked a23 summary exactly.

Because each full run was inexpensive (~5 minutes wall on 16 processes), the
same unmodified binary was also run over **all 16,807 tuples for a21 and a22**;
both also match every row of their tracked certificates with zero mismatches.
(No target was left partial: a23, a21 and a22 are all complete full runs.)

| target | path of authoritative tracked certificate | rows | mismatches | status |
|---|---|---:|---:|---|
| **a23 (priority capstone)** | `research/experiments/w37-partial-a23-round25-20261227/progress_final.tsv` | 16,807 / 16,807 | **0** | **FULL MATCH** |
| a21 (bonus) | `research/experiments/w37-partial-general-round24-20261227/progress_final.tsv` | 16,807 / 16,807 | 0 | FULL MATCH |
| a22 (bonus) | `research/experiments/w37-partial-general-round24-20261227/progress_a22_final.tsv` | 16,807 / 16,807 | 0 | FULL MATCH |
| **all three** | — | **50,421 / 50,421** | **0** | **FULL MATCH** |

This remains a finite exhaustive **computational** confirmation, not a formal
proof; see section 8.

## 2. Provenance, build and geometry

| item | value |
|---|---|
| tracked source `indep_enumerator.cpp` | SHA256 `9bc623c74b99b3b94bc0394ab9d1829d82f23eb58c26fe369c729f9efa440e22` |
| scratch copy `indep_enumerator_tracked.cpp` | byte-identical, same SHA256 |
| compiler | MSYS2 `g++.exe (Rev8, Built by MSYS2 project) 15.2.0` |
| compile command | `g++ -O3 -std=c++17 -march=native -Wall -Wextra -o indep_unmodified.exe indep_enumerator_tracked.cpp` |
| compile result | exit 0, stderr 0 bytes, no warnings |
| scratch executable `indep_unmodified.exe` | SHA256 `63b39a45493679aee77422d711ac967543650ddb896c28f1222dfd10b9e8cc15` |
| geometry `scratch/audit-full-round26/geom.txt` | copy of tracked a23 `geom.txt`; SHA256 `2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88` |
| Python | 3.12.13 |
| host | AMD Ryzen 7 5800HS, 16 logical processors; Windows |

No source patch was made. The only scratch code is orchestration/comparison Python
(`run_full.py`, `compare_full.py`, `summarize_all.py`). Details in `build_info.txt`.

## 3. CLI inspection, benchmark and unmodified parallelization

Source inspection of the tracked CLI (`main`, lines 333–383): usage is
`indep_enumerator <geom.txt> <a20|a21|a22|a23|a24> [--noearly] idx...`.
It is single-threaded (no OpenMP/threads) and has **no range/start-end syntax**;
it runs only the explicit indices supplied as arguments and prints one `ROW` line
per index. Therefore adding range support was unnecessary: `run_full.py`
partitions the sorted index space `0..16806` into 16 balanced contiguous blocks
(7×1051 + 9×1050 = 16,807) and launches **16 independent single-threaded OS
processes of the unmodified executable**, each with its block as an explicit
argument list (~6.3k characters, far below the Windows 32k limit). Each process
writes its own stdout/stderr log; there is no shared output, file, or memory
between workers. Scratch contains both the byte-identical source and the exe.

Pre-run verification with the same unmodified exe:

- **Benchmark a23 idx0:** single-thread wall **0.314 s**, 1,057,134 nodes —
  predicts ~79 min single-thread for a23, ~5–6 min on 16 processes. Observed full
  wall was 326 s, consistent.
- **Unmodified control rows** a23 indices `0,4,7,6320,7890,9219`
  (`control_rows_unmodified.tsv`, total 1.42 s for all six): all fields equal the
  tracked rows. Sample values: idx0 nodes 1,057,134, leaves
  k19:3,k20:20,k21:112,k22:281, tried 416, D 756, invocations 1,037; idx4/7
  1,013,465/1,008,144 nodes, D 289; idx6320 895,789 nodes, D 112; idx7890
  1,005,314 nodes, D 231,106; idx9219 2,983,765 nodes, no leaves. `bench_idx0.tsv`.
- **a24 positive control** idx7890 with the same exe
  (`control_a24_idx7890_unmodified.tsv`): nodes 45,617; leaves
  k20:4,k21:14,k22:47,k23:75; tried 140; Dleaves 8,593; invocations 8,668 (=75+8593);
  exactCalls 1; exactNodes 16; found 1; FOUND P/N lists of size 24 equal the
  tracked `control24_progress.tsv.FOUND.json` exactly, P ending in line0. This
  confirms the scratch build reproduces the positive recursive path too.

Raw worker stdout is CRLF (normal Windows C++ text stdout); the comparison script
accepts pure CRLF logs and writes merged `rows_all_*` / `progress_all_*` with LF,
matching the LF-only tracked finals. All 48 worker `.err.log` files are 0 bytes.

## 4. Full a23 run and comparison

Run metadata (`run_a23.json`): UTC 2026-12-27T06:30:32Z → 06:35:58Z; **16 workers**;
**wall 326.359 s**; sum of per-worker wall times 5,112.316 s; min/max worker
311.758 s / 326.333 s; all exit codes 0; all stderr empty. Every worker log was
checked to contain exactly its contiguous range, with a valid
`mode a23 TARGET 23 NN 15 tuples 16807 noEarly 0` header.

Comparison (`full_independent_a23_comparison.json`, `compare_a23.log`):

| check | result |
|---|---|
| tracked rows / independent rows / rows compared | 16,807 / 16,807 / **16,807** |
| required 8-field mismatches (`crossers,nodes,leavesByK,completionsTried,Dleaves,exactCalls,exactNodes,found`) | **0** |
| `capped` mismatches (independent has no caps; tracked all 0; found=0 everywhere) | **0** |
| normalized columns 0–9 exact textual mismatches vs tracked `progress_final.tsv` | **0 / 16,807** |
| crosser tuples vs geometry-derived mixed-radix formula | 0 mismatches / 16,807 |
| worker partition problems / duplicate or missing indices | 0 / 0 |
| independent invariants: tried=sum(leaves); invocations=leaves[k22]+Dleaves | 0 violations |
| independent exactCalls/exactNodes/found/rec* fields all zero | 0 violations |
| independent aggregate vs tracked aggregate | identical on all keys |
| independent aggregate vs tracked `results_summary_a23.json` | all checks true |

**a23 totals (both sides identical):**

| quantity | value |
|---|---:|
| C-DFS nodes | **16,191,092,792** |
| C leaves k16 / k18 / k19 / k20 / k21 / k22 | 126 / 8,820 / 45,360 / 215,712 / 1,075,788 / 3,053,484 |
| total leaves = completionsTried | **4,399,290** |
| Dleaves | **67,606,812** |
| exactCoverN invocations = k22 leaves + Dleaves | **70,660,296** |
| exactCalls / exactNodes | **0 / 0** |
| capped / found | **0 / 0** |
| rows with leaves / any k&lt;22 leaf / Dleaves | 16,806 / 16,758 / 16,758 |
| rows with only k22 leaves / no leaf | 48 / 1 |
| leaf-key pattern counts | none:1; 16+18+19+20+21+22:126; 18+19+20+21+22:1,764; 19+20+21+22:4,452; 20+21+22:4,032; 20+22:672; 21+22:5,712; 22:48 |
| extrema | max nodes 2,983,765 @9219; min nodes 895,789 @6320; max Dleaves 231,106 @149; max total leaves 3,222 @149 (k18:26,k19:108,k20:366,k21:920,k22:1802) |

The tracked summary's max/min-node tuples, leaf totals by k, Dleaves,
invocations, row classes, `d0_leaves_k_eq_a_minus_1`, exact/found/capped and
completeness all match independently recomputed values. Per-k leaf distribution
statistics are also recorded in the JSON.

## 5. Bonus full a21 and a22 runs

Same executable, unmodified, same 16-block partition. Neither was required for
the a23 capstone priority; both completed in ~5 minutes and passed every check.

| quantity | a21 (TARGET21 NN13) | a22 (TARGET22 NN14) | a23 (TARGET23 NN15) |
|---|---:|---:|---:|
| rows compared / mismatches | 16,807 / **0** | 16,807 / **0** | 16,807 / **0** |
| normalized col0–9 text mismatches | 0 | 0 | 0 |
| C-DFS nodes | 14,270,914,021 | 15,270,782,727 | 16,191,092,792 |
| leaves k16 / k18 / k19 / k20 | 126 / 8,820 / 45,360 / 215,712 | same | same |
| leaves k21 / k22 | — / — | 1,075,788 / — | 1,075,788 / 3,053,484 |
| total leaves = completionsTried | 270,018 | 1,345,806 | 4,399,290 |
| Dleaves | 2,050,902 | 14,218,344 | 67,606,812 |
| invocations = leaves[k=a−1] + Dleaves | 2,266,614 | 15,294,132 | 70,660,296 |
| exactCalls / exactNodes / found / capped | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| rows with leaves / with k&lt;a−1 leaves / Dleaves | 11,046 / 6,342 / 6,342 | 16,758 / 11,046 / 11,046 | 16,806 / 16,758 / 16,758 |
| rows only k(a−1) leaves / no leaf | 4,704 / 5,761 | 5,712 / 49 | 48 / 1 |
| max nodes | 1,854,350 @9219 | 2,321,980 @9219 | 2,983,765 @9219 |
| min nodes | 789,639 @6320 | 844,862 @6320 | 895,789 @6320 |
| max Dleaves / max total leaves | 7,618 / 500 @149 | 51,960 / 1,420 @149 | 231,106 / 3,222 @149 |
| wall (16 processes) | **303.264 s** | **311.431 s** | **326.359 s** |
| UTC window | 06:37:13Z–06:42:16Z | 06:42:37Z–06:47:48Z | 06:30:32Z–06:35:58Z |
| sum per-worker walls; min/max worker | 4,680.490 s; 285.833/303.242 s | 4,868.085 s; 296.011/311.392 s | 5,112.316 s; 311.758/326.333 s |

The a21/a22 aggregates match their tracked round24 target summaries
(`results_summary_a21.json`, `results_summary_a22.json`) on all checked keys and
match their tracked final TSVs row-for-row. Combined totals across all three
targets: **50,421 rows compared, 0 mismatches, 45,732,789,540 nodes**, leaves
k16:378,k18:26,460,k19:136,080,k20:647,136,
k21:2,151,576,k22:3,053,484; total leaves = completionsTried **6,015,114**;
Dleaves **83,876,058**; invocations **88,221,042**; exactCalls/exactNodes/found 0;
sequential wall sum **941.054 s**; worker wall sum **14,660.891 s**.

## 6. Worker logs, wall times and hashes

All 16 workers per target exited 0 with empty stderr and contiguous ranges.
Ranges (identical for all three runs): workers 00–06 `[0,1051)` etc. — explicitly
`w00 [0,1051)`, `w01 [1051,2102)`, `w02 [2102,3153)`, `w03 [3153,4204)`,
`w04 [4204,5255)`, `w05 [5255,6306)`, `w06 [6306,7357)`, `w07 [7357,8407)`,
`w08 [8407,9457)`, `w09 [9457,10507)`, `w10 [10507,11557)`, `w11 [11557,12607)`,
`w12 [12607,13657)`, `w13 [13657,14707)`, `w14 [14707,15757)`,
`w15 [15757,16807)`.

Per-worker PID / wall seconds (full detail in `run_a*.json` and per-row counts in
comparison JSON):

| worker | a23 pid / wall s | a21 pid / wall s | a22 pid / wall s |
|---:|---|---|---|
| 00 | 33456 / 318.585 | 36448 / 292.494 | 37036 / 298.883 |
| 01 | 23832 / 318.573 | 11252 / 289.712 | 30556 / 296.011 |
| 02 | 9460 / 326.333 | 34240 / 303.242 | 4968 / 305.892 |
| 03 | 30336 / 319.554 | 24996 / 297.722 | 32708 / 311.392 |
| 04 | 6072 / 321.548 | 21536 / 289.929 | 15624 / 301.106 |
| 05 | 36272 / 322.289 | 12168 / 294.940 | 13976 / 302.850 |
| 06 | 35896 / 315.173 | 20952 / 293.174 | 12420 / 308.097 |
| 07 | 24412 / 325.267 | 25468 / 295.165 | 29392 / 297.783 |
| 08 | 26052 / 318.985 | 36520 / 292.646 | 3688 / 302.805 |
| 09 | 33072 / 317.966 | 9176 / 288.339 | 21188 / 306.796 |
| 10 | 21704 / 311.758 | 16560 / 294.121 | 6416 / 308.283 |
| 11 | 16232 / 321.947 | 34800 / 289.326 | 37396 / 309.761 |
| 12 | 7688 / 315.037 | 34396 / 298.350 | 35484 / 307.739 |
| 13 | 9200 / 314.496 | 5536 / 287.764 | 32792 / 296.090 |
| 14 | 11204 / 323.608 | 4472 / 287.734 | 24984 / 309.938 |
| 15 | 18220 / 321.196 | 32420 / 285.833 | 26012 / 304.660 |

All 48 raw `runs_a*/worker_*.tsv` logs are individually SHA256-hashed in
`SHA256SUMS.txt` (72 files total) and in each comparison JSON's
`hashes.workers_logs`; raw log sizes are ~73–95 KB. Raw worker logs are exactly
what the C++ binary printed (CRLF); merged files are LF.

### Principal SHA256 (all three targets plus build/inputs)

| artifact | SHA256 |
|---|---|
| tracked `indep_enumerator.cpp` = scratch copy | `9bc623c74b99b3b94bc0394ab9d1829d82f23eb58c26fe369c729f9efa440e22` |
| scratch `indep_unmodified.exe` (all 3 runs) | `63b39a45493679aee77422d711ac967543650ddb896c28f1222dfd10b9e8cc15` |
| `geom.txt` | `2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88` |
| tracked a23 `progress_final.tsv` | `ac34c4fba7916097e4b35bb00217603c871b3d9d739847115713590c0a1528e9` |
| independent `rows_all_a23.tsv` | `654dde47e2e4a973bec9b906a1eca9fa2f4ab8cb59842da7d9700e9745dd9b25` |
| independent `progress_all_a23.tsv` | `4318903e011fa911171df7692070e71b29ab45590bb3c291bc26bbe1f5532f42` |
| tracked a21 `progress_final.tsv` | `7acc56b6f126ba4413196c673280e9e6f60c6dc393703fe47464d1df118689e2` |
| independent `rows_all_a21.tsv` | `cf134c39461d3a72e3200e6dc6f48f84d59c14f46b20fc2efc16a621f5548654` |
| independent `progress_all_a21.tsv` | `97a9ed1040b96be0ff3549d0a62b2fd46b7d8710ec11e195e03a28ae0309ca2e` |
| tracked a22 `progress_a22_final.tsv` | `ce74adc26df6b5a7bfda32beab77c63a6ff02a1aa331278b3774b536c1664736` |
| independent `rows_all_a22.tsv` | `7b01a079708c78fc059e792aaf292b82d4364618d6bee933d4b6d0501f24f4cf` |
| independent `progress_all_a22.tsv` | `089db78c531b9a18ffeea40a2908b069484bb10fe701ca5413f337c01e313ce3` |

Tracked final hashes equal those recorded in the tracked target summaries. Our
input paths were verified unchanged after runs; `git status --short` for the three
tracked experiment directories is empty. (`scratch/` is ignored via `.gitignore:31`.)

## 7. What the comparison covers on every row

For each of the 50,421 target rows the parser independently checks:

1. tuple `crossers` (8 integers) equals the geometry-derived tuple for that
   mixed-radix index, and equals tracked;
2. `nodes`, `leavesByK` mapping (k→count), `completionsTried`, `Dleaves`,
   `exactCalls`, `exactNodes`, `found` equal tracked values;
3. tracked `capped` is 0; independent source has no caps, and found=0 on every
   row, so every row is exhaustive;
4. independent `completionsTried == sum(leavesByK)` and
   `invocations == leaves[k=a−1] + Dleaves`; all `exactCalls/exactNodes/found`
   and `--noearly`-only counters are zero;
5. normalized independent row's first ten columns equal tracked row's first ten
   columns as exact text (including trailing commas/leaf ordering);
6. worker partition: every index 0..16806 appears once, each worker's log is a
   contiguous block equal to its assigned range, no unexpected lines, exit 0,
   empty stderr.

All checks passed on every row for all three targets.

## 8. Scope, warnings and verdict

- **Computational, not formal.** This is a finite exhaustive computation with no
  DRAT/LRAT/Lean certificate. Full row-for-row agreement between two separate
  implementations (separate source, separate compile, `std::bitset` vs worker
  7-word bitsets, geometry-derived tuple order) is strong independent
  implementation confirmation. The enumerator intentionally follows the
  documented decomposition and DFS/search-order conventions so counters are
  comparable; it is not a different mathematical proof of the round22
  normalization or of the a≤20 prior chain. No claim is made beyond normalized
  partial-spread trades with disjoint sides.
- **a23 certificate provenance.** The authoritative tracker is the tracked round25
  worker certificate `.../w37-partial-a23-round25-20261227/progress_final.tsv`
  (SHA256 `ac34...`), matching `results_summary_a23.json`; the round25 audit
  previously matched only 12 sampled a23 rows with this independent enumerator.
  Round26 replaces that bounded sample with all 16,807 rows. The independent
  enumerator itself was not modified; its prior positive controls (a24 and a20)
  remain represented by the a24 control rerun here (section 3).
- **Counters.** `exactCalls=0` means zero exactCoverN invocations passed both early
  necessary tests into the recursive engine, while invocations are tens of
  millions (70,660,296 for a23); independent `invocations` matches exactly and
  equals d0 leaves + Dleaves on every row. `found=0` everywhere means negative
  exhaustive runs are not first-hit truncated. Positive-control truncation is
  irrelevant to these negatives.
- **Host contention.** Other agents/tasks were active on the machine during the
  runs (load varied). Wall times are observed numbers on this host, not a
  performance guarantee; all runs still completed in ~5 minutes each. No other
  worker's files/processes were touched; only this scratch directory was written.
- **No tracked changes.** This audit wrote only under `scratch/audit-full-round26/`
  and made no commits. Preexisting modifications unrelated to these paths (for
  example n11 CSVs shown by `git status` at start) were not touched.

## 9. Reproduction

From repository root in PowerShell:

```powershell
cd scratch/audit-full-round26
g++ -O3 -std=c++17 -march=native -Wall -Wextra -o indep_unmodified.exe indep_enumerator_tracked.cpp
.\indep_unmodified.exe geom.txt a23 0            # ~0.31 s benchmark
python run_full.py a23 --workers 16              # all 16,807 explicit-index rows, 16 processes
python compare_full.py a23                      # zero mismatch required for exit 0
python run_full.py a21 --workers 16; python compare_full.py a21
python run_full.py a22 --workers 16; python compare_full.py a22
python summarize_all.py                          # results_full_round26.json + SHA256SUMS.txt
```

## 10. Artifacts (all under `scratch/audit-full-round26/`)

- `README.md`, `REPORT.md`, `build_info.txt`, `results_full_round26.json`,
  `SHA256SUMS.txt`.
- `indep_enumerator_tracked.cpp`, `indep_unmodified.exe`,
  `compile_unmodified.err.log`, `geom.txt`.
- `run_full.py`, `run_a23.json`, `run_a21.json`, `run_a22.json`;
  `runs_a23/`, `runs_a21/`, `runs_a22/` (raw `worker_*.tsv` + empty `.err.log`).
- `rows_all_a23.tsv`, `progress_all_a23.tsv`, `rows_all_a21.tsv`,
  `progress_all_a21.tsv`, `rows_all_a22.tsv`, `progress_all_a22.tsv`.
- `compare_full.py`, `compare_a23.log`, `compare_a21.log`, `compare_a22.log`,
  `full_independent_a23_comparison.json`, `full_independent_a21_comparison.json`,
  `full_independent_a22_comparison.json`, `summarize_all.py`.
- `bench_idx0.tsv`, `control_rows_unmodified.tsv`,
  `control_a24_idx7890_unmodified.tsv` and matching `.err.log` files.

**Final verdict:** all 16,807 a23 rows are independently re-enumerated and match
the tracked worker certificate on every field; all 16,807 a21 and all 16,807 a22
rows match likewise (50,421/50,421 total, zero mismatches). This is full
independent implementation confirmation of the computational a23 capstone, not a
formal proof.
