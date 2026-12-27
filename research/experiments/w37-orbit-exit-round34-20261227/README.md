# scratch/orbit-exit-round34 — task-164 high-overlap orbit-exit probe

Scratch-only, no tracked edits/commits. Start with [REPORT.md](REPORT.md); machine summary
[summary.json](summary.json); independent audit [independent_verification.json](independent_verification.json).

## Bottom line

No new orbit / asymmetric / new-profile / Y0-disjoint cover found. Exact overlap scan of all
sampled orbit pairs (max orbit–orbit overlap 76) followed by exact residual CP-SAT completion
enumeration: all 26,762 pairs with overlap ≥53 have exactly their two endpoints as completions
(excluding both endpoints is `INFEASIBLE` on every core, no timeouts). At overlap 52, 31 cores
have 37 extra completions: 7 literal `known10080`, 30 outside sampled orbit39000/literal10080
(20 H_A + 10 Y0_type profiles); tracked spwalk hits literal `known1428` for **all 30/30**, so
all are known Sp-orbit transports.

## Files

| file | role |
|---|---|
| `parse_masks.py` | parse validation TSV + literal closure into exact 7×uint64 binaries/maps; checks duplicates |
| `scan_top.cpp`, `scan_top.exe` | exact OpenMP hardware-popcount scan OO + OK; outputs top lists, full ≥48 dumps, histogram |
| `scan_OO_top.tsv`, `scan_OK_top.tsv` | top-500 overlap pairs per stratum |
| `scan_OO_ge48.tsv`, `scan_OK_ge48.tsv` | every pair with overlap ≥48 (206,921 OO; 106,289 OK) |
| `scan_hist.tsv`, `scan.stdout`, `scan.err` | overlap histogram ≥30; scan totals/wall |
| `orbit_distinct_map.tsv`, `dup_pairs.json` | distinct index→original orbit id mapping; 4 duplicate occurrences |
| `orbit_distinct.u64/.npy`, `known10080.u64/.npy` | parsed words used by scanner/solver |
| `solve_cores_orbit.py` | exact residual CP-SAT enum model (round32 adaptation), parallel core driver, validation/classification |
| `results_c76.json`, `results_c61_72.json`, `results_c60.json`, `results_c59_full.json`, `results_c58.json`, `results_c57.json`, `results_c56.json`, `results_c55.json`, `results_c53_54.json`, `results_c52.json` | per-core results; `log_c*.txt` per-run logs |
| `control_include_known_c61plus_fixed.json`, `log_control_include_known_fixed.txt` | positive control: 433 cores, include endpoints → exactly two endpoint solutions each |
| `extract_candidates.py` | clean-room validation, B-diagnostics, skew-CN profile of 30 outside c52 completions |
| `c52_outside_candidates.json`, `c52_outside_hex.txt` | full certificates/lines/profiles/hashes for the 30 outside candidates |
| `spwalk.exe`, `spwalk_5m.stdout`, `spwalk_5m.stderr`, `spwalk_membership_summary.json` | compiled tracked spwalk run and per-candidate hit validation |
| `finalize_spwalk.py` | validates all terminal masks against tracked known1428 and clean-room load2 |
| `verify_orbit_exit.py`, `independent_verification.json`, `log_verification.txt` | independent clean-room/Python audit of masks, endpoints, residuals, all c52 solutions, ge48 pairs, controls |
| `build_summary.py`, `summary.json` | machine-readable rollup |

Superseded intermediates were removed: an invalid first control run (flag-forwarding bug,
always excluding endpoints) and a partial c=59 run based on top-500 only (superseded by the
full `results_c59_full.json`). No tracked file was modified by this worker.
