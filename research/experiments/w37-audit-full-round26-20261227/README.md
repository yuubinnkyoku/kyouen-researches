# audit-full-round26 — full independent re-enumeration of the a23 capstone (task-118)

Scratch-only, gitignored audit (`scratch/audit-full-round26/`, 17.48 MB, 131 files
including README/REPORT; well under 150 MB). **No commits, no tracked
edits.** Only new files here. The tracked round25 independent enumerator was
copied and compiled into this directory, then run **unmodified** (no source patch,
no OpenMP) over **all 16,807 tuples** for a23, and — as a bonus, because each
full run took only about 5 minutes — over all 16,807 tuples for a21 and a22 too.

## Result

**FULL INDEPENDENT REPRODUCTION. All 16,807 a23 rows match the tracked worker
certificate in every field, zero mismatches. The whole a23 capstone is therefore
independently confirmed row-for-row by a separate implementation
(`std::bitset`, geometry-derived tuples, separately compiled).**

| target | tracked rows | independent rows | rows compared | field mismatches | wall (16 processes) | independent nodes |
|---|---:|---:|---:|---:|---:|---:|
| **a23 (capstone)** | 16,807 | 16,807 | **16,807 / 16,807** | **0** | **326.359 s** | **16,191,092,792** |
| a21 (bonus full) | 16,807 | 16,807 | 16,807 / 16,807 | 0 | 303.264 s | 14,270,914,021 |
| a22 (bonus full) | 16,807 | 16,807 | 16,807 / 16,807 | 0 | 311.431 s | 15,270,782,727 |
| **combined** | **50,421** | **50,421** | **50,421 / 50,421** | **0** | 941.054 s sequential | **45,732,789,540** |

Fields compared on every row: `crossers`, `nodes`, `leavesByK`,
`completionsTried`, `Dleaves`, `exactCalls`, `exactNodes`, `found`, plus
`capped=0`. In addition the ten data columns of the normalized independent
progress file equal the tracked final file **textually**, all 50,421 rows.
Geometry-derived crosser tuples equal both files on all rows.

### a23 totals (independently recomputed from independent rows; identical to tracked)

| quantity | value |
|---|---:|
| tuples completed | **16,807 / 16,807** |
| C-DFS nodes | **16,191,092,792** |
| C leaves k16 / k18 / k19 / k20 / k21 / k22 | 126 / 8,820 / 45,360 / 215,712 / 1,075,788 / 3,053,484 |
| total C leaves = completionsTried | **4,399,290** |
| Dleaves | **67,606,812** |
| exactCoverN invocations (= k22 leaves + Dleaves) | **70,660,296** |
| exactCalls / exactNodes | **0 / 0** |
| capped / found | **0 / 0** |
| rows with leaves / with k&lt;22 leaves / with Dleaves | 16,806 / 16,758 / 16,758 |
| rows with only k22 leaves / with no leaf | 48 / 1 |
| max nodes | 2,983,765 at idx 9219 |
| min nodes | 895,789 at idx 6320 |
| max Dleaves | 231,106 at idx 149 |
| max total leaves | 3,222 at idx 149 (k18:26,k19:108,k20:366,k21:920,k22:1802) |

a21 and a22 totals, extrema, row classes and hashes are in [REPORT.md](REPORT.md)
and `results_full_round26.json`. All three match their tracked target summaries
on every checked aggregate (nodes, leaves by k, total leaves, completionsTried,
Dleaves, invocations, exactCalls, exactNodes, found, capped, row classes,
max/min-node tuples, completeness).

## How it was run

- Tracked `research/experiments/w37-audit-backtrack-round25-20261227/indep_enumerator.cpp`
  has SHA256 `9bc623c74b99b3b94bc0394ab9d1829d82f23eb58c26fe369c729f9efa440e22`.
  Its scratch copy `indep_enumerator_tracked.cpp` is byte-identical.
- CLI inspection: `indep_enumerator <geom.txt> <a20|a21|a22|a23|a24> [--noearly] idx...`.
  It is **single-threaded and has no range argument** — only an explicit index list.
  Therefore no modification was needed at all: `run_full.py` partitions
  `0..16806` into 16 contiguous blocks (7×1051 + 9×1050 = 16,807 indices) and
  launches 16 single-threaded OS processes of the **unmodified** executable, each
  with its block spelled out as explicit CLI indices (~6.3k character command
  line, far below the Windows limit). Each process writes its own stdout log; no
  shared state.
- Compile: MSYS2 g++ 15.2.0, `g++ -O3 -std=c++17 -march=native -Wall -Wextra -o indep_unmodified.exe indep_enumerator_tracked.cpp`,
  exit 0, zero warnings/stderr. Exe SHA256 `63b39a45493679aee77422d711ac967543650ddb896c28f1222dfd10b9e8cc15`.
- Geometry: copy of tracked a23 `geom.txt`, SHA256
  `2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88`.
- Before the full runs, the same unmodified exe was benchmarked on idx 0
  (0.314 s single-thread, 1,057,134 nodes) and checked on a23 indices
  0,4,7,6320,7890,9219, matching tracked rows in every field. The a24 positive
  control idx 7890 also reproduces tracked counts (`nodes 45,617`, leaves
  k20:4,k21:14,k22:47,k23:75, tried 140, D 8,593, exactCalls 1, exactNodes 16,
  found 1) and its exact P/N line lists including P ending in line0.

## Comparison and artifact integrity

- `indep_unmodified.exe geom.txt a23 <indices>` outputs `ROW` lines; `compare_full.py`
  parses all worker logs, checks the partition is contiguous/complete and every
  stderr log is 0 bytes, rebuilds the tracked 11-column schema as
  `progress_all_a<target>.tsv`, and compares every row. Worker logs are raw CRLF
  (C++ Windows text stdout); merged `rows_all_*` and `progress_all_*` are LF.
- Full comparison records: `full_independent_a23_comparison.json`,
  `full_independent_a21_comparison.json`, `full_independent_a22_comparison.json`
  (all `mismatch_count=0`, `all_fields_equal=true`,
  `normalized_col0_9_exact_text_mismatch_count=0`, `problem_count=0`,
  invariant/zero-field violations 0, summary cross-checks all true).
- Combined result: `results_full_round26.json`; hashes of 72 principal artifacts:
  `SHA256SUMS.txt`.

### Headline SHA256

| artifact | SHA256 |
|---|---|
| tracked `indep_enumerator.cpp` = scratch copy | `9bc623c74b99b3b94bc0394ab9d1829d82f23eb58c26fe369c729f9efa440e22` |
| scratch `indep_unmodified.exe` | `63b39a45493679aee77422d711ac967543650ddb896c28f1222dfd10b9e8cc15` |
| geom.txt | `2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88` |
| tracked a23 `progress_final.tsv` (authoritative) | `ac34c4fba7916097e4b35bb00217603c871b3d9d739847115713590c0a1528e9` |
| independent `rows_all_a23.tsv` | `654dde47e2e4a973bec9b906a1eca9fa2f4ab8cb59842da7d9700e9745dd9b25` |
| independent `progress_all_a23.tsv` | `4318903e011fa911171df7692070e71b29ab45590bb3c291bc26bbe1f5532f42` |
| tracked a21 `progress_final.tsv` | `7acc56b6f126ba4413196c673280e9e6f60c6dc393703fe47464d1df118689e2` |
| independent `rows_all_a21.tsv` | `cf134c39461d3a72e3200e6dc6f48f84d59c14f46b20fc2efc16a621f5548654` |
| independent `progress_all_a21.tsv` | `97a9ed1040b96be0ff3549d0a62b2fd46b7d8710ec11e195e03a28ae0309ca2e` |
| tracked a22 `progress_a22_final.tsv` | `ce74adc26df6b5a7bfda32beab77c63a6ff02a1aa331278b3774b536c1664736` |
| independent `rows_all_a22.tsv` | `7b01a079708c78fc059e792aaf292b82d4364618d6bee933d4b6d0501f24f4cf` |
| independent `progress_all_a22.tsv` | `089db78c531b9a18ffeea40a2908b069484bb10fe701ca5413f337c01e313ce3` |

## Scope / verdict

This removes the round25 audit's bounded-sample caveat: the entire a23 capstone
(W37 partial-spread trades a=23 negative under the round22 normalization and
prior chain) is now reproduced **on all 16,807 tuples** by a separately written
and separately compiled enumerator, not merely sampled. The same holds for a21
and a22. It remains a **finite exhaustive computation, not a formal proof**
(no DRAT/LRAT/Lean); the independent enumerator follows the same documented
decomposition and DFS counter conventions, so this is strong independent
implementation confirmation, not a second mathematical proof of the round22
normalization or prior a≤20 chain. No claim beyond normalized partial-spread
trades. Full warnings and methods: [REPORT.md](REPORT.md).

## Files

- `README.md`, `REPORT.md`, `build_info.txt`, `results_full_round26.json`,
  `SHA256SUMS.txt`.
- `indep_enumerator_tracked.cpp`, `indep_unmodified.exe`, `compile_unmodified.err.log`,
  `geom.txt` — untouched source/build/geometry.
- `run_full.py` — 16-process explicit-index orchestrator; `run_a23.json`,
  `run_a21.json`, `run_a22.json` — metadata, ranges, PIDs, per-worker wall times;
  `runs_a{23,21,22}/worker_*.tsv` + `.err.log` — raw worker outputs (empty errors).
- `compare_full.py`, `summarize_all.py`.
- `rows_all_a{23,21,22}.tsv` — merged raw `ROW` lines (16,807 each, LF).
- `progress_all_a{23,21,22}.tsv` — independent normalized 11-column progress files.
- `full_independent_a{23,21,22}_comparison.json` + `compare_a{23,21,22}.log`.
- `bench_idx0.tsv`, `control_rows_unmodified.tsv`,
  `control_a24_idx7890_unmodified.tsv` (+ `.err.log`) — pre-run benchmarks/controls.
