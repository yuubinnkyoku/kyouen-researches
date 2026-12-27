# Round35 task-167 — orbit-exit probe at overlaps c51, c50, c49

Scratch-only (`scratch/orbit-exit-low-round35`, 64 files, **284.4 MB**). No tracked file was edited; no commits.
Inputs were recreated from tracked files and the tracked round34 scripts were copied unchanged. Machine summary: [summary.json](summary.json); independent audit: [independent_verification.json](independent_verification.json).

## 0. Headline

**No new orbit, new profile, asymmetric cover, or Y0-disjoint cover was found.**

All three planned overlaps were completed exactly, with no timeouts or solution limits:

* **c51**: 29,175 pairs solved = 29,159 `INFEASIBLE` + 16 `OPTIMAL`; 16 additional completions beyond endpoints: 5 literal `known10080`, 11 outside both sampled sets.
* **c50**: 45,996 pairs solved = 45,939 `INFEASIBLE` + 57 `OPTIMAL`; 57 additional completions: 3 literal `known10080`, 54 outside both.
* **c49**: 74,432 pairs solved = 74,413 `INFEASIBLE` + 19 `OPTIMAL`; 19 additional occurrences = 18 unique covers: 2 literal `known10080`, 16 unique outside both (17 occurrences; one mask appears in two cores).

Every outside completion is a valid 100-line load-2 cover, is non-B-fixed, and has exact skew-common-neighbour profile **H_A** `{0:2356,1:1664,2:456,3:72,4:2}`. There are zero unmatched profiles and zero H_B / Y0_type extras at these three overlaps. Every one of the **81/81 unique outside completions** (82 occurrences) was positively sent by tracked `spwalk` to a literal member of tracked `known1428`, so all are known Sp-orbit transports.

## 1. Recreated inputs and exact scan

Tracked round34 scripts copied to scratch: `parse_masks.py`, `scan_top.cpp`, `solve_cores_orbit.py` (plus `extract_candidates.py`, `finalize_spwalk.py` retained as the unchanged source of the generalized multi-overlap scripts). `parse_masks.py` reproduced the 38,996-mask distinct orbit input (4 duplicate occurrences) and literal `known10080` from tracked round27 validation TSV + tracked round17 closure. `scan_top.cpp` was compiled with `g++ -O3 -march=native -fopenmp`; the regenerated `scan_hist.tsv`, `scan_OO_top.tsv`, `scan_OK_top.tsv` are **byte-identical** to tracked round34 copies (SHA-256 recorded in `summary.json`).

Round35 inherited the round34 pair filter: all orbit–orbit pairs are solved; OK pairs are solved unless both endpoints are literal `known10080`. Raw scan counts at these overlaps and the exact both-literal OK pairs dropped:

| overlap | raw OO | raw OK | dropped OK both-literal | solved (kept) |
|---:|---:|---:|---:|---:|
| 51 | 19,234 | 10,013 | 72 | 29,175 |
| 50 | 30,531 | 15,545 | 80 | 45,996 |
| 49 | 49,334 | 25,166 | 68 | 74,432 |

No OO pair at these overlaps has both endpoints literal. Hence every solved pair has at least one nonliteral orbit endpoint.

## 2. Exact residual CP-SAT enumeration

Model is unchanged tracked round34 `solve_cores_orbit.py`: for a pair `(s,t)` with `C=s∩t`, `r=100−c`, candidate lines avoid `C` and saturated points, constraints are `Σ_{l∋p}x_l = 2−inc_C(p)` and `Σ x_l=r`; the two complete endpoint residuals `s\C`, `t\C` are excluded by `Σ_{l∈N}x_l ≤ r−1` and `Σ_{l∈T}x_l ≤ r−1`. A returned solution may reuse individual endpoint lines but is distinct from both endpoints. Enumeration used `enumerate_all_solutions=True`, one solver worker per core, 16 parallel cores, per-core cap **5 s**, max 100 solutions, seed 20261228. Every core had `limit_hit=false`; every `OPTIMAL` record is a complete enumeration and every `INFEASIBLE` record is a solver infeasibility with zero solutions. No `UNKNOWN`.

| overlap | solved | OO solved (INF/OPT) | OK solved (INF/OPT) | total INF | total OPT | cores with sols | additional occurrences | unique covers | literal `known10080` | orbit39000-only | outside both |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 51 | 29,175 | 19,234 (19,224/10) | 9,941 (9,935/6) | 29,159 | 16 | 16 | 16 | 16 | 5 | 0 | 11 |
| 50 | 45,996 | 30,531 (30,491/40) | 15,465 (15,448/17) | 45,939 | 57 | 57 | 57 | 57 | 3 | 0 | 54 |
| 49 | 74,432 | 49,334 (49,323/11) | 25,098 (25,090/8) | 74,413 | 19 | 19 | 19 | 18 | 2 | 0 | 16 unique (17 occ) |
| **total** | **149,603** | | | **149,511** | **92** | **92** | **92** | **91** | **10** | **0** | **81 unique (82 occ)** |

Every OPTIMAL core returned exactly one extra completion. Global distinct additional covers: 91 (10 literal + 81 outside; no cross-overlap duplicates). Timing:

| overlap | time cap | max per-core elapsed | sum solver elapsed | driver wall |
|---:|---:|---:|---:|---:|
| 51 | 5 s | 0.336 s | 115.408 s | 88.7 s |
| 50 | 5 s | 0.112 s | 177.839 s | 135.9 s |
| 49 | 5 s | 0.106 s | 317.325 s | 226.6 s |

## 3. Clean-room validation and classification of extras

`extract_multi.py` independently read every returned solution, rebuilt the 400×8 geometry via tracked `wplane.build(7)`, and for each of the 92 occurrences checked: residual `X` has size `r` and no line in `C`; `residual loads + inc_C == 2` at all 400 points; `U=C|X` has 100 distinct lines with manual point loads all 2 and popcount 100; `X` is not either complete endpoint residual; membership/classification matches literal `known10080` and sampled orbit39000. All assertions passed.

* **Literal extras**: 5 at c51, 3 at c50, 2 at c49 (10 distinct total), all from OK cores and already members of tracked `known10080`; not new.
* **Orbit39000-only extras**: zero at all three overlaps.
* **Outside both**: 11 at c51 (unique sources: 1 OK, 10 OO), 54 at c50 (14 OK, 40 OO), 16 unique at c49 (6 OK, 10 OO; 17 occurrences). All are non-B-fixed under tracked `line_perm_B.npy` and all have exact skew-common-neighbour histogram H_A.
* **c49 duplicate occurrence**: one outside mask with prefix `400920a222620121205210c9…` (full hex/SHA-256 in `c49_outside_candidates.json`) is returned from both `OK [7233,649]` and `OO [2364,7233]`; both occurrences have identical residual `X` and hence the same `U=C|X`. It is validated once, counted once among the 16 outside candidates, and hits `known1428` in 85,837 steps. It is a known-orbit cover observed twice, not two distinct covers.

## 4. spwalk membership — all outside candidates hit known1428

Compiled unchanged tracked `w37-cegar-asym-round19-20261226/src/spwalk.c` (`g++ -O3 -march=native -fopenmp`) with tracked `transvections.bin`, tracked `known1428_hex.txt`, each overlap's outside hex list (first-occurrence order), cap 5,000,000, seed 180302, 16 threads. `finalize_spwalk_multi.py` checked every candidate hit `hit_step>0`, terminal mask has 100 distinct lines with manual loads all 2, and terminal hex is literally in tracked `known1428_hex.txt`; positive hit is a constructive invertible transvection product mapping the candidate to a known literal cover, proving known Sp-orbit membership.

| overlap | outside candidates run | hits literal `known1428` | misses | hit step min | median | max | wall |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 51 | 11 | **11/11** | 0 | 331 | 58,548 | 465,628 | 0.932 s |
| 50 | 54 | **54/54** | 0 | 1,303 | 89,592 | 658,868 | 0.375 s |
| 49 | 16 | **16/16** | 0 | 2,729 | 102,141 | 291,497 | 0.292 s |
| **total** | **81** | **81/81** | **0** | **331** | **89,592** | **658,868** | |

All terminal masks passed clean-room load-2 validation and literal `known1428` membership. Therefore none of the outside completions is a new orbit, new profile class, asymmetric cover, or Y0-disjoint solution; all belong to the known Sp orbit.

## 5. Audit, caveats, and reproduce

`verify_low35.py` is independent of the extraction/finalization scripts: it rereads all three raw `results_*.json` files and tracked geometry, replays all 149,603 records (pair/core overlap, endpoint residual sizes/disjointness, residual demands, endpoint-exclusion inequalities), revalidates all 92 additional occurrences from raw solutions, checks extracted candidates/profiles against raw masks, reparses every spwalk stdout and revalidates terminals against `known1428`. Result: `verified=true` in `independent_verification.json`, log `log_verification.txt`; totals 149,603 records, 92 occurrences, 81 unique outside, 81 spwalk hits. It also confirms regenerated scan files equal tracked round34 hashes.

Initial debugging note: `extract_multi.py` first asserted that an extra residual is linewise disjoint from endpoint residuals; that was an over-strict test of my own extraction script, not a solver/bit-order/hex problem. Endpoint exclusions remove only complete endpoint selections; after replacing it with exact residual-demand and `X≠R_s,R_t` checks, all 92 occurrences validated. The raw CP-SAT results were never modified.

Honest limits: statuses are exact CP-SAT `INFEASIBLE` / complete-enumeration `OPTIMAL` solver outputs, not DRAT proofs. Per-core cap was 5 s but no core needed more than 0.336 s and no limit was hit. No fresh `--include-known` control was rerun in round35: the model and solver script are unchanged tracked round34 code, round34 validated it by 433 endpoint-inclusion controls, and here 92 cores returned feasible extra completions while all other cores were infeasible. The orbit input is a sampled 38,996-mask orbit rather than the full Sp orbit; however every outside completion was positively mapped by spwalk to literal `known1428`, so membership is proved, not merely unsampled. No claim is made about c≤48 or about non-pairwise-intersection cores.

Artifacts for root curation (compact): `summary.json`, `all_additional_occurrences.tsv` (all 92 occurrences with classification/hash/profile/B flag), `outside_candidates_membership.tsv` (81 unique outside covers with occurrences, hit steps, terminal hex), per-overlap `c*_outside_candidates.json`, `spwalk_membership_c*.json`, `independent_verification.json`, and this report. Large raw intermediates total ~260 MB (`results_c49.json` 127 MB, `results_c50.json` 78 MB, `results_c51.json` 49 MB), kept only in scratch; scratch total 284.4 MB (<500 MB).

From repository root:

```powershell
python scratch/orbit-exit-low-round35/parse_masks.py
g++ -O3 -march=native -fopenmp -o scratch/orbit-exit-low-round35/scan_top.exe scratch/orbit-exit-low-round35/scan_top.cpp
.\scratch\orbit-exit-low-round35\scan_top.exe scratch/orbit-exit-low-round35/orbit_distinct.u64 scratch/orbit-exit-low-round35/known10080.u64 500 scratch/orbit-exit-low-round35/scan scratch/orbit-exit-low-round35/orbit_distinct_map.tsv
python scratch/orbit-exit-low-round35/solve_cores_orbit.py --source BOTH --min-overlap 51 --max-overlap 51 --time 5 --workers 16 --max-solutions 100 --out scratch/orbit-exit-low-round35/results_c51.json
python scratch/orbit-exit-low-round35/solve_cores_orbit.py --source BOTH --min-overlap 50 --max-overlap 50 --time 5 --workers 16 --max-solutions 100 --out scratch/orbit-exit-low-round35/results_c50.json
python scratch/orbit-exit-low-round35/solve_cores_orbit.py --source BOTH --min-overlap 49 --max-overlap 49 --time 5 --workers 16 --max-solutions 100 --out scratch/orbit-exit-low-round35/results_c49.json
python scratch/orbit-exit-low-round35/extract_multi.py --results scratch/orbit-exit-low-round35/results_c51.json --tag c51
python scratch/orbit-exit-low-round35/extract_multi.py --results scratch/orbit-exit-low-round35/results_c50.json --tag c50
python scratch/orbit-exit-low-round35/extract_multi.py --results scratch/orbit-exit-low-round35/results_c49.json --tag c49
g++ -O3 -march=native -fopenmp -o scratch/orbit-exit-low-round35/spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/src/spwalk.c
.\scratch\orbit-exit-low-round35\spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/out/transvections.bin research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt scratch/orbit-exit-low-round35/c51_outside_hex.txt 5000000 180302 16 > scratch/orbit-exit-low-round35/spwalk_c51_5m.stdout 2> scratch/orbit-exit-low-round35/spwalk_c51_5m.stderr
.\scratch\orbit-exit-low-round35\spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/out/transvections.bin research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt scratch/orbit-exit-low-round35/c50_outside_hex.txt 5000000 180302 16 > scratch/orbit-exit-low-round35/spwalk_c50_5m.stdout 2> scratch/orbit-exit-low-round35/spwalk_c50_5m.stderr
.\scratch\orbit-exit-low-round35\spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/out/transvections.bin research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt scratch/orbit-exit-low-round35/c49_outside_hex.txt 5000000 180302 16 > scratch/orbit-exit-low-round35/spwalk_c49_5m.stdout 2> scratch/orbit-exit-low-round35/spwalk_c49_5m.stderr
python scratch/orbit-exit-low-round35/finalize_spwalk_multi.py --tag c51 --candidates c51_outside_candidates.json --stdout spwalk_c51_5m.stdout --stderr spwalk_c51_5m.stderr --out spwalk_membership_c51.json
python scratch/orbit-exit-low-round35/finalize_spwalk_multi.py --tag c50 --candidates c50_outside_candidates.json --stdout spwalk_c50_5m.stdout --stderr spwalk_c50_5m.stderr --out spwalk_membership_c50.json
python scratch/orbit-exit-low-round35/finalize_spwalk_multi.py --tag c49 --candidates c49_outside_candidates.json --stdout spwalk_c49_5m.stdout --stderr spwalk_c49_5m.stderr --out spwalk_membership_c49.json
python scratch/orbit-exit-low-round35/build_summary_low35.py
python scratch/orbit-exit-low-round35/verify_low35.py
```
