# audit-a20-round27 — full independent re-enumeration of the a20 sound-mix certificate (task-123)

Scratch-only, gitignored audit (`scratch/audit-a20-round27/`). **No commits, no
tracked edits.** All new files are under this directory. The tracked round25
`indep_enumerator.cpp` was copied byte-for-byte and compiled with the same
unmodified g++ command as the round26 full audit, then run **unmodified** over
**all 16,807 a20 tuples** through 16 explicit-index processes.

## Result

**FULL INDEPENDENT REPRODUCTION. All 16,807 a20 rows match the tracked round23
final certificate (`progress_final.tsv`) in every field, zero mismatches.**
The a20 certificate is the sound mix of three tracked runs (prefix rows from the
first binary, resume rows from the fixed-exact-cover binary, and all 1,890
D-path-affected rows rerun with the fully fixed `dmask.zero()` binary). This
audit independently reproduces that mixed certificate row-for-row from one
homogeneous, unmodified independent enumerator, and separately re-derives the
mix from the three tracked raw logs.

| target | tracked rows | independent rows | rows compared | field mismatches | wall (16 processes) | independent nodes |
|---|---:|---:|---:|---:|---:|---:|
| **a20 (sound mix)** | 16,807 | 16,807 | **16,807 / 16,807** | **0** | **292.516 s** | **13,200,615,552** |
| a21 (round26, prior) | 16,807 | 16,807 | 16,807 / 16,807 | 0 | 303.264 s | 14,270,914,021 |
| a22 (round26, prior) | 16,807 | 16,807 | 16,807 / 16,807 | 0 | 311.431 s | 15,270,782,727 |
| a23 (round26, prior) | 16,807 | 16,807 | 16,807 / 16,807 | 0 | 326.359 s | 16,191,092,792 |
| **a20–a23 combined** | **67,228** | **67,228** | **67,228 / 67,228** | **0** | — | **58,933,405,092** |

Fields compared on every a20 row: `crossers`, `nodes`, `leavesByK`,
`completionsTried`, `Dleaves`, `exactCalls`, `exactNodes`, `found`, plus
`capped=0`. The ten data columns `idx..found` of the normalized independent
progress file equal the tracked final file **textually**, all 16,807 rows.
Geometry-derived crosser tuples equal both sides on all rows.

With round26's full independent a21/a22/a23 audits already recorded (0
mismatches), **all normalized partial-spread exclusions a20–a23 are now
independently reproduced over all 16,807 tuples each**. This is a finite
exhaustive computation, not a formal proof; scope limits are unchanged from
the tracked reports.

### a20 totals (independently recomputed from independent rows; identical to tracked)

| quantity | value |
|---|---:|
| tuples completed | **16,807 / 16,807** |
| C-DFS nodes | **13,200,615,552** |
| C leaves k16 / k18 / k19 | 126 / 8,820 / 45,360 |
| total C leaves = completionsTried | **54,306** |
| Dleaves | **161,532** |
| exactCoverN invocations (k19 leaves + Dleaves) | **206,892** |
| exactCalls / exactNodes | **0 / 0** |
| capped / found | **0 / 0** |
| rows with leaves / with k&lt;19 leaves / with Dleaves | 6,342 / 1,890 / 1,890 |
| rows with only k19 leaves / with no leaf | 4,452 / 10,465 |
| leaf-key patterns | none 10,465; k19 only 4,452; k18+k19 1,764; k16+k18+k19 126 |
| max nodes | 1,461,072 at idx 9219 |
| min nodes | 730,146 at idx 6278 |
| max Dleaves | 588, attained by 252 rows (smallest-index maximizer idx 149) |
| max total leaves | 134, attained by 252 rows (smallest-index maximizer idx 149; k18:26, k19:108) |

The tracked `results_summary.json` agrees on all recomputable totals, extrema,
row classes and source counts, including exact `Dleaves_final=161,532`.
`invocations` is not a tracked certificate column; the independent count
206,892 equals tracked implied `leaves[k19] + Dleaves = 45,360 + 161,532`.

## How it was run

- Tracked `research/experiments/w37-audit-backtrack-round25-20261227/indep_enumerator.cpp`
  has SHA256 `9bc623c74b99b3b94bc0394ab9d1829d82f23eb58c26fe369c729f9efa440e22`.
  Its scratch copy `indep_enumerator_tracked.cpp` is byte-identical.
- Compile (MSYS2 g++ 15.2.0, same command as round26):
  `g++ -O3 -std=c++17 -march=native -Wall -Wextra -o indep_unmodified.exe indep_enumerator_tracked.cpp`
  -> exit 0, zero stdout/stderr, executable SHA256 `ead1f26429a0e64bcfdc817b1ac6a89dcb01a8bfe1158af27958d9b3cbc63b1b`.
  It is a fresh rebuild of the unmodified source; its PE hash differs from the
  round26 scratch build (`63b39a45...`), so only source identity is claimed.
- Geometry: copy of tracked round23 `geom.txt`, SHA256
  `2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88`, equal to
  the round23 and round26 geometry files. Pencils are derived from geometry;
  zero tuple-formula mismatches on either side.
- CLI: `indep_enumerator <geom.txt> a20 [--noearly] idx...`; single-threaded,
  explicit index list only. Scratch `run_full.py` is a byte copy of the round26
  orchestrator. It partitions `0..16806` into 16 contiguous blocks
  **7×1051 + 9×1050 = 16,807** and launches 16 independent OS processes, one
  stdout log each, default `noEarly=0`.
- Worker ranges: `[0,1051)`, `[1051,2102)`, `[2102,3153)`, `[3153,4204)`,
  `[4204,5255)`, `[5255,6306)`, `[6306,7357)`, `[7357,8407)`, `[8407,9457)`,
  `[9457,10507)`, `[10507,11557)`, `[11557,12607)`, `[12607,13657)`,
  `[13657,14707)`, `[14707,15757)`, `[15757,16807)`. Each log contains exactly
  its contiguous block; union is all indices once. All 16 exit codes 0, all 16
  stderr logs 0 bytes. Wall 292.516 s; worker wall sum 4,539.460 s; slowest
  worker 292.381 s, fastest 272.835 s.
- `run_a20.json` records PIDs/ranges/wall times/hashes; `runs_a20/worker_*.tsv`
  are raw CRLF stdout logs (empty `.err.log` siblings). `rows_all_a20.tsv` is
  the LF-normalized merge of raw `ROW` lines; `progress_all_a20.tsv` is the
  independent result normalized to the tracked 11-column schema.

Pre-run controls (`controls_a20.py`, `controls_a20_round27.json`):
the unmodified exe reproduced a20 idx 0, 4, 7, 7890 in every tracked field —
nodes 855,872 / 826,857 / 820,512 / 808,803; idx4 and idx7 `k18:1,k19:2`,
tried 3, **Dleaves 7** (the dmask-affected value); idx7890 `k18:26,k19:108`,
tried 134, **Dleaves 588**. The a24 positive control on idx 7890 returned
FOUND with nodes 45,617, leaves k20:4,k21:14,k22:47,k23:75, tried 140,
Dleaves 8,593, exactCalls 1, exactNodes 16, found 1 — the known control counts.

## Tracked a20 schema adaptation and sound-mix audit

- Authoritative target: tracked round23 `progress_final.tsv` (16,807 rows +
  header, SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0`,
  matching the round23 REPORT). It has the same 11-column schema as the
  round26 targets, but is **pure CRLF** (round26's a21–a23 files were LF-only).
  Round26 `compare_full.py` has no a20 entry and asserts LF-only, so a scratch
  adaptation `compare_a20.py` was used; `compare_full.py` itself remains an
  unmodified copy in this directory. `compare_a20.py` reads either pure LF or
  pure CRLF, rejects mixed/bare CR, and uses the round23 summary keys.
- Independent `ROW` format differs by design: 15 fields with crossers without
  trailing comma and empty leavesByK as empty string. Normalization adds the
  trailing comma to crossers and renders empty leaves as `,`; `source` is an
  independently generated provenance label because the independent binary does
  not emit one. All ten computed columns then match tracked text exactly.
- Raw sound-mix provenance was re-parsed independently from the three tracked
  raw logs. Raw pback TSVs write an empty leavesByK cell as `""`; finalize
  renders it `,`; this canonicalization is the only raw-to-final text change.
  - `progress_buggy_exactcover.tsv`: 9,365 raw rows exactly idx 0..9364, SHA256
    `dffdda9045ab0bda8fd48da507000cf5159bf6df850dd89cdf48a8bc0c2211ef`.
  - `progress_resume.tsv`: 7,442 raw rows exactly idx 9365..16806, SHA256
    `819cba5cd8b1e1c74defdf33cd61aa1cd4de46b5204afe94b5ef0db0809b2ed8`.
  - `progress_fixed_affected.tsv`: 1,890 unique affected rows, SHA256
    `a7e0965b925e709b5dcf7148c758153acb3051c6bd833c95f5e96f18f98cfe06`.
  - Final provenance counts reproduced: `prefix_exactCalls0_proven` 8,294,
    `pback_fixed.exe(dmask.zero) list rerun` 1,890, `resume_fixed_exactCover`
    6,623. Every final row equals the appropriate raw row in all ten data
    columns (0 mismatches); every final `source` label matches its branch.
  - Affected set = all 1,890 rows with any k&lt;19 leaf; 1,071 come from the
    prefix region, 819 from the resume region. For these rows old (dmask-bug)
    vs fully fixed raw values agree on crossers/nodes/leaves/tried/capped/
    exactCalls/exactNodes/found (0 mismatches); only Dleaves changes:
    old sum 111,852 -> new sum 161,532, rows increased 1,721, equal 169,
    decreased 0. Unaffected kept rows have no k&lt;19 leaf, Dleaves 0,
    exactCalls 0; all raw rows have exactCalls=exactNodes=found=capped=0.
  - Thus the tracked final file is exactly the documented sound mix, and the
    independent full run matches every mixed row. No FOUND lines occur in any
    independent worker log; no found certificate exists.
- Tracked round24 metadata cross-check: its `a20` generalization regression
  matched the same 13 rows `[0..11, 7890]` against round23 final, and its
  `round23_a20_leaves` equals `{16:126, 18:8,820, 19:45,360}`. Our independent
  rows agree on those 13 and these totals; round24's sample is superseded by
  this full 16,807-row reproduction.

## Artifact integrity and verdict

- `results_a20_round27.json` records `all_ok=true`, `rows_compared=16807`,
  `mismatch_count=0`, `all_fields_equal=true`,
  `normalized_col0_9_exact_text_mismatch_count=0`, `problem_count=0`,
  invariant/zero-field violations 0, summary and round24 cross-checks all true,
  raw-provenance checks all true. `compare_a20.log` is its flat log.
- `SHA256SUMS.txt` lists principal artifacts; `build_info.txt` records toolchain.
- Scope/verdict: Under the round22 WLOG normalization, the exhaustive a20
  negative and its mixed certificate are now independently reproduced on all
  16,807 tuples by a separately compiled enumerator. Together with round26,
  every normalized partial-spread exclusion a20–a23 has a full independent
  re-enumeration with zero row/field mismatches. This remains finite exact
  computation, not a DRAT/LRAT/Lean formal proof, and does not extend to
  non-partial trades, other geometries or sizes outside a20–a23. No commits or
  tracked edits were made; pre-existing unrelated tracked modifications in the
  working tree were left untouched. Tracked changes made concurrently by other
  work during this task (other round27 experiments and knowledge items) are
  not artifacts of this scratch audit.

## Files

- `README.md`, `REPORT.md`, `build_info.txt`, `SHA256SUMS.txt`,
  `results_a20_round27.json`, `compare_a20.log`.
- `indep_enumerator_tracked.cpp`, `indep_unmodified.exe`,
  `compile_unmodified.{out,err}.log`, `geom.txt` — unmodified source, fresh
  build, geometry.
- `controls_a20.py`, `controls_a20_round27.json`,
  `controls_a{20,24}_unmodified.tsv`, `controls_a{20,24}_unmodified.err.log` —
  pre-run known controls.
- `run_full.py` (round26 copy), `run_a20.json`, `runs_a20/worker_*.tsv` and
  empty `.err.log` — 16 explicit-range raw worker outputs.
- `compare_full.py` (round26 copy), `compare_a20.py` (a20-adapted audit),
  `rows_all_a20.tsv`, `progress_all_a20.tsv`.

Reproduction from repo root (PowerShell):

```powershell
python scratch/audit-a20-round27/controls_a20.py
python scratch/audit-a20-round27/run_full.py a20 --workers 16
python scratch/audit-a20-round27/compare_a20.py
```

Full details: [REPORT.md](REPORT.md).
