# Round37 task-176 — exact orbit-exit third completions at overlap c47

Scratch-only deliverable: `scratch/orbit-exit-c47-round37`. No tracked file was edited and no commit was made. Total scratch size 678.2 MB (<800 MB; raw `results_c47.json` is 330.7 MB / 315.3 MiB; shard intermediate copies are scratch-only).

## Headline

**The exact c47 solve is complete: all 180,434 residual cores were solved once, with no `UNKNOWN`, timeout, limit hit, or error. No spwalk miss, unmatched profile, outside B-fixed/asymmetric cover, or new outside-known-orbit cover was found.**

One new *classification occurrence* relative to c48 appeared and is not a new orbit: **1 additional completion is a nonliteral member of the sampled `orbit39000`** (profile `Y0_type`, non-B-fixed, OO pair `[5782,23797]`). A separate spwalk on it also hit `known1428` and maps it to known PSp orbit **O2**. It was reported to the lead immediately at extraction.

* Exact CP-SAT statuses: **180,434 cores = 180,310 `INFEASIBLE` + 124 `OPTIMAL`**, 0 errors. Every one of the 124 `OPTIMAL` cores is a complete enumeration with exactly one additional solution.
* **124 additional occurrences = 122 distinct cover masks**:
  * **4 occurrences / 2 unique** literal `known10080` covers (both masks each occurred twice, from OK pairs);
  * **1 unique** nonliteral sampled-orbit cover (`orbit39000`, occurrence count 1);
  * **119 unique / 119 occurrences** outside both sampled `orbit39000` and literal `known10080`.
* Outside-119 clean-room validation: all 100 distinct lines with manual point loads all 2, residual size 53, all non-B-fixed. Profiles: **105 H_A + 14 Y0_type**, 0 H_B, 0 unmatched.
* Tracked `spwalk`: **119/119 outside candidates positive-hit literal `known1428`**, misses **0** (steps min/median/max **739 / 68,276 / 674,460**; wall **0.834 s**). Every outside candidate is therefore a constructive known-orbit transport.
* Positive-hit six-orbit classification using the tracked round36 census of the reached `known1428` seed: **O1 6, O2 8, O3 0, O4 42, O5 0, O6 63**. All 119 are profile-consistent (O1/O2 ↔ Y0_type, O4/O6 ↔ H_A).
* Independent `verify_c47.py`: **`verified=true`, `clean_expected_outcome=true`** after replaying all 180,434 raw records, recomputing raw counts/profiles and revalidating all extracted/spwalk/six-orbit artifacts.

## 1. Inputs, scripts and scan at threshold 47

Inputs were recreated only from tracked files:

* `w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv`: 39,000 rows, **38,996 distinct masks**, 4 duplicate occurrences (orbit IDs `5516:21815, 9126:27019, 6729:29251, 9041:31494`).
* `w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`: **10,080** literal known masks.
* Tracked round34 `parse_masks.py` and `scan_top.cpp` were copied to scratch. Tracked round35 `solve_cores_orbit.py`, `extract_multi.py`, `finalize_spwalk_multi.py` and round36 verifier were copied; the task's "round35 parse_masks" is actually tracked in `w37-orbit-exit-round34-20261227`.
* Regenerated `orbit_distinct.u64` SHA-256 `5c429a83…aa523` and `known10080.u64` `69a20df0…f15` match round36's recorded hashes. `scan_hist.tsv`, `scan_OO_top.tsv`, `scan_OK_top.tsv` are **byte-identical** to tracked round34.

Tracked `scan_top.cpp` collects only overlap ≥48, so the scratch copy was necessarily adapted: `THR 48→47`, dump names `*_ge47.tsv`; the scratch `solve_cores_orbit.py` reads those two dump names instead of `*_ge48.tsv`. Model/seed/caps are unchanged. The full scan took 1.6 s process wall (0.831 s scan wall with 16 threads), max overlaps OO 76, OK 100.

| c | raw OO | raw OK | dropped OK both-literal | solved kept |
|---:|---:|---:|---:|---:|
| 47 | 119,183 | 61,401 | 150 | **180,434** |

All OO pairs are solved; dropped OK pairs are those where both the orbit39000 endpoint and its literal endpoint are in `known10080`.

## 2. Exact CP-SAT enumeration and operational recovery

Model (tracked round35 `solve_pair`): for pair `(s,t)`, core `C=s∩t`, `r=100−47=53`; candidates avoid `C` and saturated points; constraints are `Σ_{l∋p}x_l=2−inc_C(p)`, `Σx_l=r`, with both endpoint residuals excluded as complete selections (`≤r−1`). Enumeration is `enumerate_all_solutions=True`, one solver worker per core, time cap 5 s, max 100 solutions, seed 20261228.

| source | solved | INFEASIBLE | OPTIMAL | additional solutions |
|---|---:|---:|---:|---:|
| OO | 119,183 | 119,091 | 92 | 92 |
| OK (at least one nonliteral orbit endpoint) | 61,251 | 61,219 | 32 | 32 |
| **total** | **180,434** | **180,310** | **124** | **124** |

All 124 `OPTIMAL` records have `enumeration_complete=true`, `limit_hit=false`; `UNKNOWN`/error count 0. Max per-core solver elapsed **0.716 s**; sum reported solver elapsed **1,742.262 s**. `summary.json` records aggregate real driver wall **1,381.1 s** from first real shard launch 03:19:05 to merge 03:42:06.

### Honest execution history (none of the failed launches contributed a result)

1. **03:07:45 tracked `ProcessPoolExecutor` launch hung, 0 cores solved.** This was the known round36 background-launch failure mode. `log_hung_processpool.txt` shows pair setup completed (`pairs=180434`). At 03:16 py-spy showed the main thread already inside `as_completed(total_futures=180434)` while all 16 workers were idle and the executor manager thread spun in `_ThreadWakeup.clear` (`multiprocessing.connection` poll). No futures returned; `results_c47.json` was never written. The tree was killed; wrapper wall 618.5 s. This is why the original 03:35 timebox was tight; the lead extended it to 03:48.
2. **03:19:05–03:28 original tracked `solve_pair` in 16 independent synchronous OS shards.** Each shard was one deterministic index `idx % 16`; this avoided `ProcessPoolExecutor` and streamed progress. It checkpointed **94,400 cores** (71 OPTIMAL) using the tracked solver unchanged.
3. **03:30:28–03:34:37 optimized-equivalent `solve_fast.py` resume.** `solve_fast.py` changes only point-constraint construction: each point has just 8 incident lines precomputed once, instead of scanning all candidates again for each of 400 points. Variables, constraint order, exclusions, parameters, solutions and output schema are identical. Equivalence was checked old-vs-new on 18 sampled cores including 12 actual c47 OPTIMAL cores: all statuses, full solutions, candidates, residuals and completeness flags matched. The fast pass advanced persisted checkpoints from 94,400 to 173,803.
4. **Transient checkpoint replace errors.** While fast shards were writing atomic checkpoints, monitoring reads of shard JSON caused Windows `PermissionError [WinError 5]` on `os.replace` for shards 04/10/13. Their computed records were intact; newer `.tmp` checkpoints were recovered (04: 9200→9400, 10: 7200→7400, 13: 10800→11000). The scratch writer now retries sharing violations. Only those three shards were resumed (**03:38:26–03:41:05**) and completed the remaining **6,031 cores**. All shard processes exit 0.
5. **03:42:02–03:42:06 merge** produced canonical `results_c47.json`: 180,434 records, 180,434 unique `(source,overlap,pair_i,pair_j)` keys, all 16 shard metadata `complete=true`, 0 errors. Overall, 94,400 records came from the tracked original solver and 86,034 from the equivalence-checked fast solver; independent verification replays every merged record from disk.

Raw per-phase logs remain under `shards/log_shard_*.txt`, `shards/log_fast_*.txt`, `shards/log_final_*.txt`; aggregate timing is `log_c47.txt`.

## 3. Clean-room extraction, duplicates and profiles

Tracked round35 `extract_multi.py` was unchanged. It rebuilt geometry with tracked `wplane.build(7)` and asserted for every occurrence: residual size 53, avoids core, `inc_C+inc_X==2` at all 400 points, union has 100 distinct lines with manual point loads all 2, both endpoints excluded as complete residuals, classification matches solver. All 124 occurrences passed.

| class | occurrences | unique masks | notes |
|---|---:|---:|---|
| literal_known10080 | 4 | 2 | both masks duplicated across two OK cores; both literal masks B-fixed |
| orbit39000_nonliteral | 1 | 1 | sampled-orbit Y0_type, non-B-fixed, OO `[5782,23797]` |
| OUTSIDE_sampled_orbit_and_literal | 119 | 119 | all non-B-fixed; OK 28 + OO 91 |
| **total** | **124** | **122** | |

Duplicates (identical mask, different core occurrences):

* `602048425801a8028881190185400a41…` (full hex in `all_additional_occurrences.tsv`): OK `[23056,7645]` and OK `[23056,7669]`; literal, H_A, B-fixed true.
* `0460a09898104090909280a4100c30c2…`: OK `[33496,566]` and OK `[33496,5746]`; literal, H_A, B-fixed true.

The unique orbit39000-only extra:

* full mask `3088c0505042501490501280449482c010c050889118094040a190d0202840950521010c40c03141482480170060c46405c0`
* source OO `[5782,23797]`; profile `Y0_type` exact `{0:2422,1:1592,2:416,3:104,4:16}`; skew pairs 4550; non-B-fixed. It is **already in the sampled known orbit39000**, so not a new orbit; separate spwalk gives hit step **28,746** and terminal seed orbit **O2** (`spwalk_membership_c47_orbitonly.json`).

Exact skew-common-neighbour histograms of the 119 outside covers:

* **H_A** `{0:2356,1:1664,2:456,3:72,4:2}`: **105**
* **Y0_type** `{0:2422,1:1592,2:416,3:104,4:16}`: **14**
* H_B 0, unmatched 0. Every profile has 4,550 skew line pairs (4,950 total pairs − 400 adjacent pairs from the load-2 cover).

## 4. spwalk membership and known six-PSp-orbit classification

Tracked round19 `spwalk.c` was compiled unchanged (`g++ -O3 -march=native -fopenmp`). It used tracked `transvections.bin`, tracked `known1428_hex.txt`, candidate file `c47_outside_hex.txt` (119 masks in first-occurrence order), cap 5,000,000, seed 180302, 16 threads. Tracked round35 `finalize_spwalk_multi.py` was unchanged and checked each terminal: 100 distinct lines, clean-room loads all 2, literal membership in `known1428`, `hit_step>0`.

| candidates | positive hits | misses | hit step min / median / max | wall |
|---:|---:|---:|---|---:|
| 119 | **119** | **0** | **739 / 68,276 / 674,460** | **0.834 s** |

Profile/source breakdown: H_A 105, Y0_type 14; OK 28, OO 91. Because each positive hit is a constructive invertible transvection product ending at a literal `known1428` member, every outside candidate is proved to lie in the PSp orbit of its reached seed.

**Six-orbit annotation (`annotate_hit_orbits.py`).** Per K3566, `known1428` spans six disjoint known PSp orbits O1–O6; a positive hit proves membership in the orbit of the terminal seed, not one common orbit. Using tracked round36 `out/union_membership_49191.tsv` rows 0..10079 (literal masks in closure order) mapped the 1,428 seeds as O1 192, O2 222, O3 220, O4 258, O5 208, O6 328. The orbit label is looked up from the terminal seed, never guessed from profile alone.

| reached-seed orbit | outside hits | profile consistency | source OK / OO |
|---|---:|---|---:|
| O1 | 6 | Y0_type 6 | 1 / 5 |
| O2 | 8 | Y0_type 8 | 0 / 8 |
| O3 | 0 | — | 0 / 0 |
| O4 | 42 | H_A 42 | 11 / 31 |
| O5 | 0 | — | 0 / 0 |
| O6 | 63 | H_A 63 | 16 / 47 |
| **total** | **119** | **119/119 consistent** | **28 / 91** |

The single orbit39000-only extra hits a seed in **O2**. Thus all 119 outside transports and the sampled-orbit extra are known six-orbit members. O3/O5 zero counts describe hits in this c47 outside set, not emptiness of those known orbits. Positive hits establish known-orbit membership only; bounded spwalk misses, had any occurred, would not prove a new orbit.

## 5. Independent audit

`verify_c47.py` is independent of extraction/finalization/summary:

* replayed all **180,434** raw records from `results_c47.json` against tracked `wplane.build(7)`: overlap/core, endpoint residual disjointness, residual demands, complete endpoint exclusions, solution sizes, manual loads all 2, membership classifications, completeness/no limit hits;
* recounted raw OO/OK c47 rows and both-literal drops from `scan_*_ge47.tsv`; rechecked byte identity of hist/top with tracked round34;
* recomputed exact skew profiles for all 119 outside masks independently and matched extracted JSON/checksums/occurrences;
* parsed raw `spwalk_c47_5m.stdout` afresh and revalidated all 119 terminals and six-orbit mappings against the tracked census, including seed-orbit counts and profile consistency;
* checked duplicate/unique counts and `c47_orbitonly` raw hit separately.

Final `independent_verification.json`: `verified=true`, `clean_expected_outcome=true`; totals **180,434 solved records, 124 occurrences, 4 literal occurrences (2 unique), 1 orbit39000-only unique, 119 outside unique, 119 spwalk hits, 0 misses, 0 unmatched profiles, 0 outside B-fixed**. `orbit39000_only_is_known_not_new_orbit=true`.

## 6. Limits

* Statuses are exact CP-SAT solver outputs (`INFEASIBLE` / complete-enumeration `OPTIMAL`), not exported DRAT proofs.
* Only overlap **c47** was run (no c46 or below), only BOTH-source pairs with at least one nonliteral orbit endpoint. Other overlap/cut types remain open.
* `orbit39000` is the sampled 38,996-distinct-mask orbit, not the full known cover universe. The six-orbit labels rely on the tracked round36 full-BFS census; no new BFS was rerun here.
* All outside candidates have positive constructive known-seed hits, so this round found no new orbit/asymmetric/trivial-stabilizer cover. It does not prove absence of other PSp orbits outside the known six or in the full 2-cover universe, nor anything about fixed-Y0 E0 covers (not tested).
* The optimized scratch solver and shard/runner code are round37 infrastructure; canonical extraction/finalization used tracked round35 copies and the independent audit replayed all raw merged records.

## 7. Compact artifacts and reproduction

Recommended for root curation (all in `scratch/orbit-exit-c47-round37`):

* Report/summary: `REPORT.md`, `summary.json`, `independent_verification.json`
* Data: `all_additional_occurrences.tsv` (124 rows + header), `outside_candidates_membership.tsv` (119 rows + header), `c47_all_additional.json`, `c47_nonliteral_candidates.json`, `c47_outside_candidates.json`, `c47_outside_hex.txt`, `c47_orbitonly_candidates.json`, `c47_orbitonly_hex.txt`, `dup_pairs.json`
* spwalk: `spwalk_c47_5m.stdout`, `spwalk_c47_5m.stderr`, `spwalk_membership_c47.json`, `spwalk_c47_orbitonly_5m.stdout`, `spwalk_c47_orbitonly_5m.stderr`, `spwalk_membership_c47_orbitonly.json`
* Logs: `log_extract_c47.txt`, `log_verification.txt`, `log_build_summary.txt`, `log_c47.txt`, `log_hung_processpool.txt`, `scan.stdout`, `scan.err`
* Scripts: `parse_masks.py`, `scan_top.cpp`, `solve_cores_orbit.py`, `solve_fast.py`, `solve_c47_shards.py`, `solve_c47_shards_fast.py`, `merge_c47_shards.py`, `extract_multi.py`, `finalize_spwalk_multi.py`, `annotate_hit_orbits.py`, `build_summary_c47.py`, `verify_c47.py` (plus verbatim tracked reference copies `build_summary_low35.py`, `verify_low35.py`, `verify_low36.py`).
* Scratch-only large audit inputs: `results_c47.json`, `shards/`, `.npy/.u64`, binaries, diagnostic `_pyspy`/`pipcache`. Shard files duplicate the raw records for crash recovery; root need not retain them.

From repository root (using `python` with numpy/ortools and `g++`):

```powershell
$d='scratch/orbit-exit-c47-round37'
python "$d/parse_masks.py"
g++ -O3 -march=native -fopenmp -o "$d/scan_top.exe" "$d/scan_top.cpp"
& ".\$d\scan_top.exe" "$d/orbit_distinct.u64" "$d/known10080.u64" 500 "$d/scan" "$d/orbit_distinct_map.tsv"
g++ -O3 -march=native -fopenmp -o "$d/spwalk.exe" research/experiments/w37-cegar-asym-round19-20261226/src/spwalk.c
# Solver was run as 16 deterministic synchronous shards; see shards/*.log and log_c47.txt.
python "$d/extract_multi.py" --results "$d/results_c47.json" --tag c47
& ".\$d\spwalk.exe" research/experiments/w37-cegar-asym-round19-20261226/out/transvections.bin research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt "$d/c47_outside_hex.txt" 5000000 180302 16 1> "$d/spwalk_c47_5m.stdout" 2> "$d/spwalk_c47_5m.stderr"
python "$d/finalize_spwalk_multi.py" --tag c47 --candidates c47_outside_candidates.json --stdout spwalk_c47_5m.stdout --stderr spwalk_c47_5m.stderr --out spwalk_membership_c47.json
python "$d/annotate_hit_orbits.py" --tag c47
# optional orbit39000-only control uses spwalk_membership_c47_orbitonly.json / c47_orbitonly_* files
python "$d/build_summary_c47.py"
python "$d/verify_c47.py"
```
