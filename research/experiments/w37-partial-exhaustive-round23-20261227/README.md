# partial-backtrack-round23 — normalized exact backtracking for partial-spread trade a=20 (task-103)

Scratch-only deliverable (`scratch/` is gitignored). No tracked edits, no commits.
All files are in `scratch/partial-backtrack-round23/` (about 3.1 MB total).

## Headline

- **Partial-spread trade with a=20 is INFEASIBLE (exhaustively excluded under the
  rigorous round22 normalization `P0=line0`, `N` contains lines `1,13,19`).**
  No FOUND, no capped tuple, no missing tuple: finite exact computation over all
  16,807 crosser completions.
- Final sound certificate: `progress_final.tsv` (16,807 rows, one per tuple,
  with a provenance/source column) and `results_summary.json`.
- Aggregate final counts: **13,200,615,552** C-side search nodes; **54,306**
  C-side covers (`k=16:126, k=18:8,820, k=19:45,360`); **54,306** completion
  tries; **161,532** D-leaves; `exactCalls=0`; `capped=0`; `found=0`.
- Positive control `pback_ctrl.exe` (same code parameterised to TARGET=24,
  NN=16) **FOUND** a 24-line partial trade at tuple 7,890; independently
  verified with `common.verify`: sizes 24/24, histogram {0:208,1:192},
  partial_spread true, disjoint true.

## Why the search is complete (short version; full proof in REPORT.md)

After normalization, fix the 8 N-lines crossing line0: lines 1,13,19 at points
0,1,2, and one of 7 lines through each of points 3,4,5,6,7 (lines 22..28,
29..35, 36..42, 43..49, 50..56). They are automatically pairwise skew, giving
exactly 7^5 = 16,807 tuples.

For a fixed tuple let Z0 be the 56 off-line0 points on these 8 crossers. Any
valid P side has line0 plus 19 lines skew to line0. Let C be the P-lines that
hit Z0, k=|C|; they cover Z0 exactly once and pairwise skew. The remaining
d=19-k P-lines D must be r=0 lines (skew to line0 and all 8 crossers, i.e. in
C12) and together with the 12 N-extra lines partition the 96-point set Z1
formed by NC (C's points outside Z0) and R (D's points). The C++ search
enumerates all C covers, all pairwise-skew D d-subsets disjoint from NC, and
tests exact cover of Z1 by 12 N-extra lines (C12 minus D, pairwise skew).
Both directions are proved in REPORT.md, so the enumeration is exact.

## Final run provenance (sound mix; see REPORT.md §5)

Three TSVs are combined by `finalize_results.py`; the first two are retained
as raw evidence and the final file carries a `source` column:

| indices | rows | binary / status | use in final certificate |
|---|---:|---|---|
| 0..9364 | 9,365 | first binary (`progress_buggy_exactcover.tsv`); every row `exactCalls=0` | 8,294 rows with NO k<19 leaf kept (`prefix_exactCalls0_proven`) |
| 9,365..16,806 | 7,442 | `pback_fixed.exe` (exactCoverN recursion fixed), `progress_resume.tsv` | 6,623 rows with NO k<19 leaf kept (`resume_fixed_exactCover`) |
| 1,890 affected indices | 1,890 | `pback_fixed.exe` with `dmask.zero()` final fix, `progress_fixed_affected.tsv` | all 1,890 authoritative (`pback_fixed.exe…list rerun`) |

"No k<19 leaf" means the D-enumeration path (the only code reading `dmask`)
was never entered; `exactCalls=0` means the old exactCoverN recursion was never
entered. Those two unreachable-bug arguments, plus the full rerun of all 1,890
tuples that could reach the D path, are why `progress_final.tsv` is sound.
This is **not** claimed to be one homogeneous fixed-binary run of all 16,807
tuples.

## Bugs found and fixed during the task (summary)

1. Tuple enumeration `e=50..55` omitted line 56: fixed to 50..56 before any run.
2. `allowed(forbid,l)` tested adjacency-set intersection instead of membership
   of l in the forbid line set: fixed before any real run; hint tuple then
   explored 808,803 nodes / 134 covers.
3. exactCoverN recursion reused a member pointer to the original Z1 instead of
   the local remainder: could only cause false negatives; `exactCalls=0` on all
   16,807 rows (never entered); fixed, then a24 control FOUND.
4. Uninitialized `dmask` (initial forbid bitset for D-enumeration): caused
   nondeterministic undercount of D-leaves only for completions with k<19.
   Fixed with `dmask.zero()`. All 1,890 tuples with any k<19 leaf rerun:
   nodes/leaves/completions identical in all 1,890, D-leaves rose
   111,852 -> 161,532 (1,721 rows increased, 169 equal, 0 decreased); no FOUND.
   Evidence of bug before fix: prefix differential check idx4 and idx7 differed
   only in Dleaves; same tuple gave 3/5/6 across runs, fixed binary gives 7
   deterministically single- and multi-threaded.
5. found-P output omitted line0/uninitialized last slot: fixed in final sources
   (`foundP[k]=0`); main run had no FOUND so no effect there, control now emits
   valid 24 lines and verifies ok.

## Files

- `common.py` — copied verifier/geometry helper (works from repo root).
- `geom.txt`, `dump_geom.py` — canonical quotient.geometry(7) lines x points.
- `pback.cpp`, `pback_fixed.exe` — final sound solver (TARGET a=20, NN=12).
  SHA256 pback.cpp `406a4f0317cfa52cc11d665364966befb37cbba330a39e812e10391c07335201`.
- `pback_ctrl.cpp`, `pback_ctrl.exe` — positive-control copy parameterised to
  TARGET=24 / NN=16 with widened arrays; not used for a20 claims.
- `progress_final.tsv` — authoritative 16,807-row certificate (sorted 0..16806).
- `results_summary.json` — aggregate + provenance/audit counts.
- `progress_buggy_exactcover.tsv`, `progress_resume.tsv`,
  `progress_fixed_affected.tsv` — raw run logs combined above.
- `finalize_results.py` — builds/audits final certificate and summary.
- `verify_found.py` — independent verifier for any FOUND JSONL (currently none).
- `verify_control24.py` — independent control verifier.
- `affected_indices.txt` — the 1,890 tuples rerun with fully fixed binary.
- `control24_progress.tsv`, `.FOUND.json`, `control24.log` — positive control.
- `pback_before_dmask_fix.cpp`, `pback_ctrl_before_dmask_fix.cpp` — forensic
  snapshots only; superseded, not evidence.
- Exploratory prototypes (not part of final search): `explore.py`, `debug.py`,
  `a24_subcheck.py`, `analyze_cliques.py`, `analyze_hits.py`, `rstats.py`,
  `pcovers.py`, `validate_a24.py`, `analyze_progress.py`.

## Reproduction (from repo root, PowerShell)

```powershell
# full fixed-binary rerun (about 16 min at 16 threads) or affected-only (~100 s)
$env:OMP_NUM_THREADS='16'
.\scratch\partial-backtrack-round23\pback_fixed.exe full 0 16807 0 0 0 scratch\partial-backtrack-round23\progress_full_fixed.tsv
.\scratch\partial-backtrack-round23\pback_fixed.exe list 0 0 0 0 0 scratch\partial-backtrack-round23\progress_fixed_affected.tsv scratch\partial-backtrack-round23\affected_indices.txt
python scratch\partial-backtrack-round23\finalize_results.py
.\scratch\partial-backtrack-round23\pback_ctrl.exe control24 7890 7891 0 0 0 scratch\partial-backtrack-round23\control24_progress.tsv
python scratch\partial-backtrack-round23\verify_control24.py
python scratch\partial-backtrack-round23\verify_found.py   # no FOUND certificate expected
```

Full details, proofs, per-run statistics, audit trail and scope limits:
[REPORT.md](REPORT.md).
