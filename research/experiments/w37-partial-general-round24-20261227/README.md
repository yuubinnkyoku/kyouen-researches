# partial-general-round24 — homogeneous exact backtracking for partial-spread trades a=21 and a=22 (task-108)

Scratch-only deliverable (`scratch/` is gitignored). **No tracked edits, no commits.**
All files are in `scratch/partial-general-round24/` (about 7.2 MB, under the 150 MB cap).

## Headline

**Both a=21 and a=22 partial-spread trades are INFEASIBLE (exhaustively excluded under
the rigorous round22 normalization `P0=line0`, `N∋{1,13,19}`).** Both targets were
settled not by a partial/timeboxed run but by one **complete homogeneous run of a single
fully fixed binary** (`pback_general.exe`, built from `pback_general.cpp`) over all
`7^5 = 16,807` crosser tuples, 16 threads each.

| target | TARGET / NN | tuples | wall elapsed | C-side nodes | C leaves by k | completionsTried | Dleaves | exactCoverN calls | exactCalls | exactNodes | capped | found |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| a=20 (round23, reference only) | 20 / 12 | 16,807 | mixed runs, see round23 §5 | 13,200,615,552 | k16:126, k18:8,820, k19:45,360 | 54,306 | 161,532 | not reported | 0 | 0 | 0 | 0 |
| **a=21** | **21 / 13** | **16,807/16,807** | **1,008.82 s** | **14,270,914,021** | k16:126, k18:8,820, k19:45,360, k20:215,712 | **270,018** | **2,050,902** | **2,266,614** | **0** | **0** | **0** | **0** |
| **a=22** | **22 / 14** | **16,807/16,807** | **892.773 s** | **15,270,782,727** | k16:126, k18:8,820, k19:45,360, k20:215,712, k21:1,075,788 | **1,345,806** | **14,218,344** | **15,294,132** | **0** | **0** | **0** | **0** |

(The a20 row is round23 background only and is not this task's result; see the tracked
round23 REPORT. The round24 a20 regression on the generalized binary is separate and
described below.)

Key facts for round24:

- **a21**: `progress_final.tsv` = authoritative 16,807-row certificate (sorted idx 0..16806,
  one `source` column). `results_summary_a21.json`.
- **a22**: `progress_a22_final.tsv` = authoritative 16,807-row certificate.
  `results_summary_a22.json`.
- **`results_summary.json`** is the combined machine-readable summary for a21 + a22,
  including both per-target summaries, combined totals, controls, audit status and
  artifact hashes.
- **No FOUND certificate exists for a21 or a22**; the only `*.FOUND.json` in the directory
  is the a24 positive control. There is no capped tuple and no missing tuple.
- `exactCalls=0`, `exactNodes=0`: in every one of the 2,266,614 (a21) and 15,294,132
  (a22) exactCoverN invocations, the **sound early necessary checks** rejected before
  the recursive exact-cover engine was entered. The negatives therefore do not depend
  on the recursion's deeper search; they depend on (i) the exhaustive C/D enumeration and
  (ii) the elementary necessary conditions `nc >= NN` and every Z1 point being covered
  by at least one candidate line (see REPORT §3).
- **Fresh positive control** on the very same generalized binary, mode `a24`
  (TARGET=24, NN=16), tuple index 7,890: **FOUND**; counts identical to round23
  (nodes 45,617; leaves k20:4,k21:14,k22:47,k23:75; completions 140; Dleaves 8,593;
  exactCalls 1; exactNodes 16). Independently re-verified with `common.verify`:
  sizes [24,24], incidence {0:208,1:192}, partial_spread=true, disjoint=true,
  pairwise skew both sides, crossings at points 0..7 exactly
  `(1,0),(13,1),(19,2),(25,3),(31,4),(36,5),(43,6),(51,7)`, P contains line0.
- **a20 regression**: the same generalized binary in mode `a20` reproduces the tracked
  round23 final certificate exactly (all fields) on 13 sampled indices
  `0..11` and `7890`, including the formerly `dmask`-affected rows idx4 and idx7
  (Dleaves 7 each), idx7890 (nodes 808,803, Dleaves 588), and found0/capped0.
- **Determinism**: independent single-thread reruns of indices `0..11` and `7890`
  for both a21 and a22 match the 16-thread full-run rows exactly in every field.
- **Audit** (`audit_round24.py` → `audit_report.json`, `ok=true`): geometry equals
  independent `common.get_geom()`; all 16,807 tuples independently checked for skew and
  crossings; raw progress equals finalized progress; stdout log totals equal summary
  totals; structural leaf consistency across a20→a21→a22; only the control FOUND file.

## Why the search is complete for general a (short version; full proof in REPORT.md)

Normalization (round22, same for every a≥8): fix the 8 N-lines crossing line0 as lines
1,13,19 at points 0,1,2 and one of 7 lines through each of points 3..7. They are pairwise
skew, giving exactly `7^5=16,807` tuples. For a fixed tuple let Z0 be the 56 off-line0
points on the 8 crossers.

For target `a=TARGET`, `NN=a-8`: any normalized partial-spread trade P,N has

- P = `{line0} ∪ C ∪ D`, where C is the set of P-lines hitting Z0. C covers Z0 exactly
  once, is pairwise skew, `k=|C|`, and `NC = points(C)\Z0` has size `8k-56`.
- D is the remaining `d = a-1-k` P-lines with r=0, i.e. lines in `C12` (skew to line0 and
  all 8 crossers), pairwise skew and point-disjoint from NC. `|R|=|points(D)|=8d`.
- Z1 = NC ∪ R has size `8k-56+8d = 8(a-1)-56 = 8(a-8) = 8*NN`.
- The remaining `NN=a-8` N-lines (`N_extra`) are in C12, exclude D, are pairwise skew,
  and partition Z1 exactly; equivalently they form an exact cover of Z1 by NN lines.

Conversely any C,D,N_extra satisfying these conditions yield a valid normalized
partial-spread trade of size a. Thus the C++ enumeration is exact and both directions
hold. For a=21 the new eligible leaf size is k=20 (d=0, direct exact cover of NC of
size 8×13=104); for a=22 it is k=21 (d=0, cover of NC of size 8×14=112), while all
smaller-k leaves additionally enumerate one more D line. The observed leaf counts show
exactly this extension (REPORT §5).

## Artifacts

- `pback_general.cpp`, `pback_general.exe` — final generalized solver. Mode selected
  explicitly: `a20` (20/12), `a21` (21/13), `a22` (22/14), `a24`/`control24` (24/16);
  `MAXT=24` arrays; `assert(NN==TARGET-8)`; `assert(Z1.popcount()==8*NN)` at every
  exact-cover entry; no debug stderr; scale of arrays and pruning checked (REPORT §4).
  SHA256 exe `18e3a1eaf6ceed9db0a3835eb6a0567b410bdb3b52ff632decd8929bf124b966`;
  source `4b2c6ef3b792cdee99af80c53c8c76f30e97f1df4793098e98d264866ecb3dd4`.
- `pback_ctrl.cpp` — unmodified reference copy of the tracked round23 control source
  (not used for any run). `diff_vs_round23_pback_ctrl.txt` shows every change made for
  round24 (mode dispatch, MAXT naming, asserts, removal of debug prints).
- `geom.txt`, `common.py` — copied from tracked round23; geometry independently checked
  against `common.get_geom()`.
- `progress_a21.tsv`, `progress_a22.tsv` — raw per-tuple TSV written by the runs
  (out-of-order completion, flushed per row). `progress_final.tsv` (a21) and
  `progress_a22_final.tsv` (a22) — sorted authoritative certificates with `source`.
- `results_summary_a21.json`, `results_summary_a22.json`, `results_summary.json` (combined).
- `run_a21.log`, `run_a22.log`, `run_a21.pid`, `run_a22.pid` — run provenance.
- `finalize_results.py` — audits per-row invariants and aggregates from raw TSV (never
  trusts stdout), writes final certificate + per-target summary; `build_combined.py`
  merges per-target summaries/audit into `results_summary.json`.
- `verify_found.py` — generalized independent FOUND certificate verifier (any
  a in {20,21,22,24}) using `common.verify` plus explicit checks.
- `control24_progress.tsv`, `control24_progress.tsv.FOUND.json`, `control24.log` — fresh
  a24 positive control run of `pback_general.exe`.
- `regress_a20_prefix12.tsv/.log`, `regress_a20_hint.tsv/.log` — a20 regression sample.
- `regress_a21_single_*`, `regress_a22_single_*` — single-thread determinism reruns.
- `audit_round24.py`, `audit_report.json`, `audit_run.log` — independent audit suite.
- `analyze_run.py` — read-only in-progress aggregate helper used during monitoring.
- `round23_control24_ref.json`, `round23_control24_ref.log`,
  `round23_results_summary_ref.json` — copies of tracked round23 reference evidence
  used only for the control comparison.
- `finalize_a21.log`, `finalize_a22.log` — finalize output transcripts.

## Scope and conditional reading (do not overclaim)

- Settled here, computationally and exactly under the round22 WLOG normalization:
  **no normalized partial-spread trade with a=21; no normalized partial-spread trade
  with a=22.** Each is a complete finite enumeration of all 16,807 normalized tuples
  with a single homogeneous fully fixed binary, `found=0`, `capped=0`, `missing=[]`.
- **Conditional lower bound a≥23**: combining round23's exhaustive exclusion of a=20
  (and prior tracked exclusions for smaller sizes, not reproved here) with these a=21
  and a=22 exclusions, there is no partial-spread trade of size ≤22 under the same
  normalization. Since the independently verified a=24 hint exists
  (`a24_hint_normalized.json`; fresh control here), the smallest possible
  partial-spread trade size below 24 is **a=23**. Partial **a=23 is the only size open
  below 24** in this chain; it is not decided by this task (a separate a23 pool was
  running concurrently per lead). Nothing here settles a≤19 or a=23.
- No claim about non-partial trades, other geometries, or general signed-kernel support;
  no DRAT/LRAT proof log was produced. The negative rests on the exact C++ enumeration,
  the completeness argument, per-row invariants, the positive control, regression and
  determinism checks described in REPORT.md.

## Reproduction (from repo root, PowerShell)

```powershell
$dst = 'scratch/partial-general-round24'
g++ -O3 -march=native -fopenmp -o "$dst/pback_general.exe" "$dst/pback_general.cpp"

# positive control (fresh run; removes old FOUND file first if any)
Remove-Item "$dst/control24_progress.tsv.FOUND.json" -ErrorAction SilentlyContinue
$env:OMP_NUM_THREADS = '1'
& "$dst/pback_general.exe" a24 7890 7891 0 0 0 "$dst/control24_progress.tsv"
python "$dst/verify_found.py" "$dst/control24_progress.tsv.FOUND.json"

# a20 regression sample
& "$dst/pback_general.exe" a20 0 12 0 0 0 "$dst/regress_a20_prefix12.tsv"
& "$dst/pback_general.exe" a20 7890 7891 0 0 0 "$dst/regress_a20_hint.tsv"

# determinism samples (single thread, compared to the 16-thread full rows)
foreach ($tag in 'a21','a22') {
  & "$dst/pback_general.exe" $tag 0 12 0 0 0 "$dst/regress_${tag}_single_prefix12.tsv"
  & "$dst/pback_general.exe" $tag 7890 7891 0 0 0 "$dst/regress_${tag}_single_hint.tsv"
}

# full homogeneous runs (16 threads; ~15-17 min each on the shared host)
$env:OMP_NUM_THREADS = '16'
& "$dst/pback_general.exe" a21 0 16807 0 0 0 "$dst/progress_a21.tsv" > "$dst/run_a21.log" 2> "$dst/run_a21.err.log"
& "$dst/pback_general.exe" a22 0 16807 0 0 0 "$dst/progress_a22.tsv" > "$dst/run_a22.log" 2> "$dst/run_a22.err.log"

python "$dst/finalize_results.py" a21
python "$dst/finalize_results.py" a22
python "$dst/audit_round24.py"
python "$dst/build_combined.py"
```

See REPORT.md for exact observed timings, logs and controls.

Full proof, implementation audit, bug history, per-run statistics and controls:
[REPORT.md](REPORT.md).
