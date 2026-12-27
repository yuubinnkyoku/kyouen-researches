# core-completion-round32 (task-152; scratch only)

Exact third-completion search for high-overlap cores `C=s∩t` of lex-first tracked
`known10080` pairs, via CP-SAT residual models; extended to all 69 lex-first K3542
witnesses.  No tracked edits, no commits.  All files are new under this directory.

## Result summary

| item | result |
|---|---|
| requested top ten overlaps | `c = 76,72,68,67,65,64,63,62,61,60` |
| top ten third completions | **none**: each core has exactly the two known completions `s,t` (`INFEASIBLE` after excluding both known residuals) |
| `c=76` pair `(0,2)` independent proof | candidate graph is connected bipartite (48 lines/192 edges, colour classes 24+24 = `P,N`) ⇒ exactly `2^1=2` completions |
| positive controls | with known residuals allowed, all top ten return exactly the 2 distinct known residuals (`OPTIMAL`); single-exclusion controls return the other one |
| all 69 lex-first cores | **49 exact** (43 `INFEASIBLE`, 6 `OPTIMAL`), **2 bounded `FEASIBLE`**, **18 `UNKNOWN`** |
| cores with extra completions | 8: `c=52,35,32,28,25,23,21,8` |
| additional completions found | **12** = 9 other literal `known10080` covers + **3 outside literal `known10080`** |
| 3 outside-literal covers | valid 100-line load-2, non-B-fixed, profile `H_A` |
| orbit membership of 3 | **all hit `known1428`** under tracked Sp transvection walk (steps 42,888 / 82,018 / 177,752) ⇒ known-orbit transports, **not new orbit/asymmetric** |

**Verdict:** exact two-only for every requested top-ten core; no genuinely new
orbit/profile/asymmetric cover.  Three new explicit non-B-fixed covers outside the
literal B-fixed `known10080` list were found and independently verified, but positive
walk membership places them in the existing known orbit.

## Crucial pilot caution

An early pilot forgot `enumerate_all_solutions=True`, so OR-Tools reported only one of
the two known residuals (and duplicated it with multiple workers).  That produced a
spurious instant `INFEASIBLE` and a misleading duplicate log.  Root flagged it; cause
was isolated in `scripts/debug_enum.py` and `scripts/debug_exclusions.py`.  The superseded
JSONs are archived in `logs/superseded_pilots/` and **must not be cited**.  All final runs
use `--enumerate --workers 1`; `solve_cores.py` now rejects multi-worker enumeration.

## Files

| path | role |
|---|---|
| `REPORT.md` | full method, c=76 elementary proof, controls/pilot pitfall, status/classification tables, candidate certificates, limits, reproduce commands |
| `results/summary.json` | compact machine-readable verdict and counts |
| `results/status_by_core.tsv` / `.json` | all 69 cores: overlap, lex pair, residual size, candidate count, CP-SAT status, exact vs bounded, timing/branches/conflicts, additional solutions and their classification (known10080 index or outside-known walk hit) |
| `results/third_top10_enum_60s.json` | top-ten excluded-both runs |
| `results/third_remaining59_enum_15s.json` | remaining 59 excluded-both runs |
| `results/control_include_known_top10_enum_30s.json` | positive controls top ten exactly two known residuals |
| `results/control_include_known_enum_30s.json` | earlier positive-control run for top five |
| `results/validation_raw.json` | independent geometry/membership validation of every returned completion (12) |
| `results/candidates_new_explicit.json` | **3 outside-known10080 valid covers**: lines, residual X, full hex, SHA-256, B diagnostics, H_A profile, spwalk hit/terminal |
| `results/additional_known10080_completions.json` | 9 additional completions that are other literal known10080 masks |
| `results/outside_known_covers_hex.txt` | three cover masks input to spwalk |
| `results/spwalk_membership.tsv` | positive walk hits and terminal 100-line masks |
| `results/independent_verification.json` | clean-room `wplane.build(7)` re-verification: 3 candidates, 9 known-other completions, 138 known-residual controls; all checks true |
| `results/input_hashes.txt` | SHA-256 of tracked inputs and compile artifact |
| `scripts/explore.py` | geometry/core/candidate statistics for all overlaps |
| `scripts/c76_colorproof.py` | independent connected-bipartite proof for c=76 |
| `scripts/solve_cores.py` | CP-SAT residual solver/enumerator with validates, exclusions, solution cap, JSON output |
| `scripts/validate_completions.py` | manual/matrix load, residual, known10080/B-fixed/profile validation |
| `scripts/finalize_candidates.py` | certificates, terminal membership check, status union, TSV/JSON summary |
| `scripts/independent_verify.py` | clean-room wplane rebuild and re-verification of candidates/controls |
| `scripts/debug_enum.py`, `debug_exclusions.py` | pilot-bug isolation and single-exclusion controls |
| `scripts/patch_solver.py`, `patch_finalize.py` | small scratch patch records |
| `logs/` | stdout/stderr of runs, control logs, superseded pilots |
| `bin/spwalk.exe` | scratch build of tracked `spwalk.c`; only generated binary |

Total scratch size ≈ 0.64 MB / 44 files (< 100 MB).  Tracked tree untouched by this task.

## Reproduce (repository root)

```powershell
python scratch/core-completion-round32/scripts/explore.py
python scratch/core-completion-round32/scripts/c76_colorproof.py
python scratch/core-completion-round32/scripts/solve_cores.py --cores 76,72,68,67,65,64,63,62,61,60 --time 60 --workers 1 --enumerate --out scratch/core-completion-round32/results/third_top10_enum_60s.json
python scratch/core-completion-round32/scripts/solve_cores.py --cores 76,72,68,67,65,64,63,62,61,60 --time 30 --workers 1 --enumerate --include-known --out scratch/core-completion-round32/results/control_include_known_top10_enum_30s.json
python scratch/core-completion-round32/scripts/solve_cores.py --cores 59,58,57,56,55,54,53,52,51,50,49,48,47,46,45,44,43,42,41,40,39,38,37,36,35,34,33,32,31,30,29,28,27,26,25,24,23,22,21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1 --time 15 --workers 1 --enumerate --max-solutions 10 --out scratch/core-completion-round32/results/third_remaining59_enum_15s.json
python scratch/core-completion-round32/scripts/validate_completions.py
gcc -O3 -march=native -fopenmp -o scratch/core-completion-round32/bin/spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/src/spwalk.c
scratch/core-completion-round32/bin/spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/out/transvections.bin research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt scratch/core-completion-round32/results/outside_known_covers_hex.txt 20000000 180300 16
python scratch/core-completion-round32/scripts/finalize_candidates.py
python scratch/core-completion-round32/scripts/independent_verify.py
```

See `REPORT.md` for definitions, evidence and exact/bounded limits.
