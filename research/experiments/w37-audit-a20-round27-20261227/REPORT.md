# task-123 REPORT — full independent re-enumeration of the a20 certificate

## 1. Headline

**The tracked round23 a20 sound-mix certificate is independently reproduced on
all 16,807 tuples, with zero field mismatches and exact textual equality of all
ten data columns on every row.** The audit used the tracked round25
`indep_enumerator.cpp` copied byte-for-byte into new scratch
`scratch/audit-a20-round27/`, compiled fresh with the unmodified round26 g++
command, and run unmodified (single-threaded, default `noEarly=0`, no source
patch) as 16 independent OS processes each given one explicit contiguous index
block. All 16,807 rows were produced in one homogeneous independent run, even
though the tracked a20 final file is a documented mix of three earlier runs.

With round26's already recorded full independent a21/a22/a23 runs (each 16,807
rows, zero mismatches), **all four normalized partial-spread exclusions
a20–a23 are now independently reproduced over every tuple**:

| target | source of full independent run | rows / rows | mismatches | independent nodes |
|---|---|---:|---:|---:|
| a20 | this audit, round27 | 16,807 / 16,807 | **0** | 13,200,615,552 |
| a21 | tracked round26 audit | 16,807 / 16,807 | 0 | 14,270,914,021 |
| a22 | tracked round26 audit | 16,807 / 16,807 | 0 | 15,270,782,727 |
| a23 | tracked round26 audit | 16,807 / 16,807 | 0 | 16,191,092,792 |
| total | | **67,228 / 67,228** | **0** | **58,933,405,092** |

Only a20 was executed here; a21–a23 figures are cited from the tracked round26
record. Scratch-only work: no commits, no tracked edits, only new files under
`scratch/audit-a20-round27/` (about 5.4 MiB, well below the 150 MB cap).

## 2. Inputs inspected and tracked state

Required tracked inputs were read before running:

- `w37-audit-full-round26-20261227/{README.md,run_full.py,compare_full.py}` —
  round26 procedure and scripts; its `indep_enumerator_tracked.cpp` and
  `geom.txt` were copied into scratch.
- `w37-partial-exhaustive-round23-20261227/{README.md,REPORT.md,results_summary.json,progress_final.tsv}`
  — authoritative a20 certificate, aggregate summary and sound-mix provenance.
- Tracked `w37-audit-backtrack-round25-20261227/indep_enumerator.cpp` — canonical
  independent enumerator (round26's scratch copy was itself byte-identical to
  this file).
- `w37-partial-general-round24-20261227/results_summary.json` and README/REPORT
  references — prior a20 regression sample (13 rows) cross-reference only.

Key tracked hashes (all verified in this audit):

| tracked artifact | SHA256 |
|---|---|
| `indep_enumerator.cpp` (round25) | `9bc623c74b99b3b94bc0394ab9d1829d82f23eb58c26fe369c729f9efa440e22` |
| round23 `geom.txt` | `2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88` |
| round23 `progress_final.tsv` (a20) | `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0` |
| round23 `results_summary.json` | `696a6aad767736910bc0ab9516f1310cb7bc763d5046144311ec0eca736fca54` |
| round23 `progress_buggy_exactcover.tsv` | `dffdda9045ab0bda8fd48da507000cf5159bf6df850dd89cdf48a8bc0c2211ef` |
| round23 `progress_resume.tsv` | `819cba5cd8b1e1c74defdf33cd61aa1cd4de46b5204afe94b5ef0db0809b2ed8` |
| round23 `progress_fixed_affected.tsv` | `a7e0965b925e709b5dcf7148c758153acb3051c6bd833c95f5e96f18f98cfe06` |

The worktree already contained unrelated tracked modifications under
`research/experiments/n11-*` before this task; they were left untouched. Scratch
is covered by `.gitignore:31` (`scratch/`); `git ls-files` confirms no scratch
file is tracked.

### a20 tracked row format

`progress_final.tsv` has 16,807 rows plus header, 11 columns:

```
idx  crossers  nodes  capped  leavesByK  completionsTried  Dleaves  exactCalls  exactNodes  found  source
```

Rows are sorted 0..16806, unique. Unlike the LF-only tracked a21/a22/a23 files
handled by round26 `compare_full.py`, the a20 file is **pure CRLF** on all
16,808 lines (raw byte SHA256 is the round23 REPORT hash above). Examples:

```
0     1,13,19,22,29,36,43,50,  855872 0 k19:3,       3   0   0 0 0 prefix_exactCalls0_proven
4     1,13,19,22,29,36,43,54,  826857 0 k18:1,k19:2, 3   7   0 0 0 pback_fixed.exe(dmask.zero) list rerun
7     1,13,19,22,29,36,44,50,  820512 0 k18:1,k19:2, 3   7   0 0 0 pback_fixed.exe(dmask.zero) list rerun
7890  1,13,19,25,31,36,43,51,  808803 0 k18:26,k19:108, 134 588 0 0 0 pback_fixed.exe(dmask.zero) list rerun
16806 1,13,19,28,35,42,49,56,  828929 0 k19:4,       4   0   0 0 0 resume_fixed_exactCover
```

Empty `leavesByK` in final is `,`; nonempty entries are comma-terminated,
ascending k. `crossers` has a trailing comma. Raw pback logs instead leave an
empty leaves cell as `""`.

## 3. Copy, build and invocation

- Copied unmodified into scratch: `indep_enumerator_tracked.cpp`, `geom.txt`,
  `run_full.py`, `compare_full.py` from round26 audit.
- Source copy SHA256 `9bc623c...` = tracked round25 source SHA256; byte length
  15,716. Geometry copy SHA256 `2678e28...` = tracked round23 geom = round26
  geom.
- Compile command (MSYS2 g++ 15.2.0, zero warnings):
  `g++ -O3 -std=c++17 -march=native -Wall -Wextra -o indep_unmodified.exe indep_enumerator_tracked.cpp`
  in scratch. Exit 0, stdout 0 bytes, stderr 0 bytes. Fresh executable SHA256
  `ead1f26429a0e64bcfdc817b1ac6a89dcb01a8bfe1158af27958d9b3cbc63b1b`, 190,742
  bytes. It is a separate rebuild from round26's scratch exe
  (`63b39a45...`); no binary identity is claimed, only unchanged source and
  reproduced behavior.
- `run_full.py` is the unmodified round26 orchestrator; it already accepts
  `a20`. CLI of the enumerator is `indep_enumerator <geom.txt> a20 [--noearly] idx...`.
  Default is `noEarly=0`; the independent binary is single-threaded and has no
  range syntax, so each worker receives every index of its block as an
  explicit command-line argument (~6.3k chars, far below Windows limit).
- 16 worker ranges, generated as balanced contiguous blocks (7×1051 + 9×1050):

| worker | indices (inclusive) | count |
|---:|---|---:|
| 00 | 0..1050 | 1051 |
| 01 | 1051..2101 | 1051 |
| 02 | 2102..3152 | 1051 |
| 03 | 3153..4203 | 1051 |
| 04 | 4204..5254 | 1051 |
| 05 | 5255..6305 | 1051 |
| 06 | 6306..7356 | 1051 |
| 07 | 7357..8406 | 1050 |
| 08 | 8407..9456 | 1050 |
| 09 | 9457..10506 | 1050 |
| 10 | 10507..11556 | 1050 |
| 11 | 11557..12606 | 1050 |
| 12 | 12607..13656 | 1050 |
| 13 | 13657..14706 | 1050 |
| 14 | 14707..15756 | 1050 |
| 15 | 15757..16806 | 1050 |

Run metadata (`run_a20.json`): UTC 07:16:39Z–07:21:32Z; wall 292.516 s;
sum of worker walls 4,539.460 s; slowest worker 292.381 s, fastest 272.835 s;
all 16 exit codes 0; all 16 stderr logs 0 bytes. Each worker stdout is pure
CRLF (C++ Windows text mode); raw ROW lines merged to LF `rows_all_a20.tsv`.
No `FOUND` line appeared in any worker log.

## 4. Pre-run controls

`controls_a20.py` ran the freshly built unmodified exe before the full run and
saved raw outputs `controls_a20_unmodified.tsv`, `controls_a24_unmodified.tsv`.

| control | nodes | leaves | tried | Dleaves | exactCalls/Nodes | found | versus tracked/known |
|---|---:|---|---:|---:|---|---:|---|
| a20 idx0 | 855,872 | k19:3 | 3 | 0 | 0/0 | 0 | all data fields equal tracked final |
| a20 idx4 | 826,857 | k18:1,k19:2 | 3 | **7** | 0/0 | 0 | all data fields equal (fixed dmask value) |
| a20 idx7 | 820,512 | k18:1,k19:2 | 3 | **7** | 0/0 | 0 | all data fields equal (fixed dmask value) |
| a20 idx7890 | 808,803 | k18:26,k19:108 | 134 | **588** | 0/0 | 0 | all data fields equal (hint tuple) |
| a24 idx7890 positive | 45,617 | k20:4,k21:14,k22:47,k23:75 | 140 | 8,593 | 1/16 | 1 | matches known round23/round26 control counts |

Independent invocations for a20 controls: idx0 3, idx4 9, idx7 9, idx7890 696;
a24 control 8,668 (=k23 leaves 75 + Dleaves 8,593). a24 emits its FOUND record
and is only a positive engine control, not an a20 solution. All control runs
exit 0 with 0-byte stderr.

## 5. Full independent results and row-by-row comparison

`compare_a20.py` parses all 16 worker logs independently and compares to
tracked round23 final. It is an a20 adaptation of round26 `compare_full.py`
(which remains as an unmodified copy in scratch). Adaptations: a20 tracked path
and summary schema, CRLF-aware tracked parsing, raw-provenance audit, round24
metadata cross-check.

Structural validation:

- tracked rows 16,807, set exactly 0..16806, no duplicates; independent rows
  16,807, same exact set; worker logs exactly 16 names `worker_00.tsv`..
  `worker_15.tsv`; each contains exactly its expected contiguous range; union
  covers every index once; stderr all empty.
- row header lines all `mode a20 TARGET 20 NN 12 tuples 16807 noEarly 0`.
- geometry parsed as 400 lines × 8 points; crossers derived from pencils of
  line0 points 3..7 plus fixed 1,13,19. Formula agrees on all 16,807 rows for
  both tracked and independent (0 mismatches); independent crosser lists also
  canonical.

Row-wise result over **all 16,807/16,807 rows**:

| check | mismatches / violations |
|---|---:|
| `crossers`, `nodes`, `leavesByK`, `completionsTried`, `Dleaves`, `exactCalls`, `exactNodes`, `found` field values | **0 mismatches** |
| tracked `capped` must be 0 (independent has no cap) | 0 violations |
| normalized independent columns 0..9 textual equality to tracked | **0 of 16,807 differ** |
| normalized numeric columns consistency | 0 |
| independent invariants: tried=sum(leaves); invocations=leaves[k19]+Dleaves; Dleaves>0 implies a k&lt;19 leaf | 0 violations |
| independent zero fields: exactCalls, exactNodes, found, recCallsAll, recNodesAll, recSolutionsAll | 0 violations |
| missing/extra/duplicate/tuple/noncontiguous problems | 0 |

Independent `ROW` has 15 fields (no trailing comma on crossers, no trailing
comma on leaves, extra `invocations`, rec counters); normalization to tracked
schema adds trailing commas, renders empty leaves as `,`, adds `capped=0` and a
descriptive independent `source` label. The binary does not emit a source
column; source/provenance of tracked is checked separately against raw logs in
section 6.

### Totals: tracked vs independent

| quantity | tracked recomputed | independent recomputed | equal |
|---|---:|---:|---|
| rows | 16,807 | 16,807 | yes |
| total nodes | 13,200,615,552 | 13,200,615,552 | yes |
| leaves k16 | 126 | 126 | yes |
| leaves k18 | 8,820 | 8,820 | yes |
| leaves k19 | 45,360 | 45,360 | yes |
| total leaves = completionsTried | 54,306 = 54,306 | 54,306 = 54,306 | yes |
| Dleaves | 161,532 | 161,532 | yes |
| exactCoverN invocations | implied 45,360+161,532 = **206,892** | **206,892** | yes |
| exactCalls / exactNodes | 0 / 0 | 0 / 0 | yes |
| found / capped | 0 / 0 | 0 / 0 | yes |
| rows with leaves | 6,342 | 6,342 | yes |

Aggregate mismatch list is empty. Tracked summary cross-check: all 19 row/total
checks true (`tuples_expected`, `tuples_completed`, `missing=[]`, `found=[]`,
total nodes, exact leaves_by_k, total leaves, completionsTried,
Dleaves_final, exactCalls, exactNodes, tuples_capped, found_count,
rows_with_leaves, rows_with_klt19_leaves=1890, rows_with_Dleaves=1890,
max_nodes_tuple=[1461072,9219], min_nodes_tuple=[730146,6278], source_counts).

Extrema (same from tracked and independent; ties broken by smallest index):

- max nodes 1,461,072 at idx 9219 (unique maximum); min nodes 730,146 at idx
  6278 (unique minimum).
- max Dleaves 588, attained by 252 rows; smallest-index maximizer idx 149.
- max total leaves 134, attained by the same 252 rows; at idx 149 split
  k18:26,k19:108. (idx 7890 is one of these rows with Dleaves 588.)

Row classes from independent (identical tracked):

- k19-only leaves: 4,452 rows; k18+k19: 1,764; k16+k18+k19: 126; no leaf:
  10,465. Total rows with any leaf 6,342; with any k&lt;19 leaf 1,890; with
  Dleaves&gt;0 1,890.
- leaf distribution: k16 occurs only as 1 per row on 126 rows (total 126);
  k18 on 1,890 rows (total 8,820; per-row min 1, max 26; frequencies 1 on
  1,008 rows, 2 on 630, 26 on 252); k19 on 6,342 rows (total 45,360; per-row
  min 1, max 108; most common 1 on 3,024 rows, then 2/4 on 1,008 each, 3 on
  504, 8/108 on 252 each, 6 on 168, 36 on 126).

## 6. Raw provenance / sound-mix audit (independent of finalize)

Tracked round23 final is not one homogeneous run. Its three raw TSVs were read
directly and checked:

1. Raw `progress_buggy_exactcover.tsv` (first binary) contains exactly indices
   0..9364 (9,365 rows; unordered on disk). Raw `progress_resume.tsv`
   (exact-cover-fixed, before dmask fix) contains exactly 9365..16806 (7,442
   rows). Raw `progress_fixed_affected.tsv` contains 1,890 unique rows, all
   drawn from the union of the first two.
2. For each final idx: if idx is in the fixed-affected set, its authoritative
   raw row is the fixed-affected row; otherwise prefix idx&lt;9365 comes from
   buggy-prefix raw, and resume idx&gt;=9365 comes from resume raw. Counts
   reproduce the documented mix exactly:

   | final source | rows | idx origin |
   |---|---:|---|
   | `prefix_exactCalls0_proven` | 8,294 | buggy prefix, unaffected only |
   | `pback_fixed.exe(dmask.zero) list rerun` | 1,890 | all affected rows (1,071 from prefix region + 819 from resume region) |
   | `resume_fixed_exactCover` | 6,623 | resume region, unaffected only |
   | total | **16,807** | |

3. Every final row's ten data columns equal the selected raw row after the one
   documented canonicalization (raw empty leaves cell `""` -> final `,`), and
   every final `source` string equals the selected branch label: **0
   mismatches** across all 16,807 rows. So the tracked sound mix is exactly as
   declared, with no missing/extra/overwritten-by-wrong-branch rows.
4. Unaffected rows never read the buggy D path: every final row not in the
   affected set has no k&lt;19 leaf, Dleaves=0 and exactCalls=0. Every raw row
   in all three logs has exactCalls=exactNodes=found=capped=0.
5. For the 1,890 affected rows, old raw row (prefix or resume before
   `dmask.zero()`) vs new fully-fixed raw row: crossers, nodes, leavesByK,
   completionsTried, capped, exactCalls, exactNodes, found agree on all 1,890
   (0 mismatches). Only Dleaves changes:
   - old affected Dleaves sum 111,852 -> fixed sum **161,532**;
   - 1,721 rows increased, 169 equal, 0 decreased.
   These reproduce `sound_coverage` in tracked `results_summary.json`,
   including `invariance_checks_failed=0`, prefix rows 9,365,
   prefix_all_exactCalls0 true, kept prefix 8,294, kept resume 6,623, affected
   rerun 1,890. All 12 sound-coverage checks are true.
6. The independent homogeneous full run independently yields the same final
   rows as this sound mix, including fixed Dleaves=7 at idx4/idx7, 588 at hint
   idx7890, total 161,532. Thus the dmask correction is confirmed on every
   affected row and the unreachable-bug argument on every unaffected row by a
   separate implementation, without relying on the tracked binaries.

### Round24 a20 cross-reference

Tracked round24 `results_summary.json` (`a20_regression_against_round23_final_certificate`)
records 13 sampled a20 rows `[0..11,7890]` matched against round23 final, with
idx4/idx7 Dleaves 7, idx7890 nodes 808,803 / Dleaves 588, all found0/capped0;
`round23_a20_leaves` there is `{19:45360,18:8820,16:126}`. All these metadata
checks are true against our independent rows; this audit supersedes the sample
with full 16,807-row coverage.

## 7. Scope, limitations and integrity

- This confirms the normalized partial-spread a20 negative exhaustively by a
  second separately compiled implementation over all 16,807 tuples, and
  confirms the tracked mixed certificate row-for-row. It is a finite exhaustive
  computation with per-row counts, not a DRAT/LRAT/Lean formal proof. It relies
  on the round22 WLOG normalization and the same documented C/D/exact-cover
  decomposition and DFS counter conventions; it does not reprove smaller sizes
  or the normalization, and makes no claim about non-partial trades, other
  geometries or a&gt;23.
- No commits, no tracked edits, no files written outside
  `scratch/audit-a20-round27/`. Scratch size about 5.4 MiB, far below 150 MB.
  Other tracked changes that appeared concurrently during this task (other
  round27 experiments, scouting/audit directories and knowledge items) were
  made outside this task and are not relied on as evidence here.
- `results_a20_round27.json` is the machine-readable audit record:
  `all_ok=true`, `rows_compared=16807`, `mismatch_count=0`,
  `all_fields_equal=true`, `normalized_col0_9_exact_text_mismatch_count=0`,
  `normalized_numeric_mismatch_count=0`, `indep_invariant_violation_count=0`,
  `indep_zero_field_violation_count=0`, `problem_count=0`,
  `tuple_formula_mismatch_count=0`, summary/round24/raw-provenance/hash checks
  all true, `run_metadata.all_exit_zero=true`, `all_err_empty=true`.
- Independent artifacts: `rows_all_a20.tsv` SHA256
  `58657bfc1a8f414e7c9d9be315de83ccd4a34ba35032ee76b2f2754047f6216a`;
  normalized `progress_all_a20.tsv` SHA256
  `16d95fd61cdd9c105e7b1613d3403bcd895490b716563d2460fa4673c21b95da`.
  `compare_a20.log` is the flat audit log; `SHA256SUMS.txt` pins artifacts;
  `build_info.txt` records toolchain.

## 8. Reproduction (repo root, PowerShell)

```powershell
# fresh scratch copy of tracked source and scripts (if not already present)
$dst = 'scratch/audit-a20-round27'
New-Item -ItemType Directory -Force -Path $dst | Out-Null
Copy-Item research/experiments/w37-audit-backtrack-round25-20261227/indep_enumerator.cpp "$dst/indep_enumerator_tracked.cpp"
Copy-Item research/experiments/w37-partial-exhaustive-round23-20261227/geom.txt "$dst/geom.txt"
Copy-Item research/experiments/w37-audit-full-round26-20261227/run_full.py "$dst/run_full.py"
Copy-Item research/experiments/w37-audit-full-round26-20261227/compare_full.py "$dst/compare_full.py"
g++ -O3 -std=c++17 -march=native -Wall -Wextra -o "$dst/indep_unmodified.exe" "$dst/indep_enumerator_tracked.cpp"

# run / audit (scripts expect to live in scratch/audit-a20-round27)
python scratch/audit-a20-round27/controls_a20.py
python scratch/audit-a20-round27/run_full.py a20 --workers 16
python scratch/audit-a20-round27/compare_a20.py
```

The full run took 292.5 s wall with 16 workers on this Windows/MSYS2 machine;
no tracked command was launched and no tracked file was written.
