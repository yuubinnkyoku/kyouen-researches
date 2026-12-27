# Round36 task-171 — orbit-exit probe at overlap c48

Scratch-only (`scratch/orbit-exit-low36`, 45 files, 231.6 MB). No tracked file was edited and no commit was made. **c47 was not started**, per the lead's CPU-coordination instruction after c48 completed at 02:21:23 local.

## Headline

**No miss, new orbit, new profile class, asymmetric cover, or Y0-disjoint cover was found.**

* Exact CP-SAT residual enumeration solved **117,360 c48 cores** with no timeouts/`UNKNOWN`: **117,262 `INFEASIBLE` + 98 `OPTIMAL`**, all 98 `OPTIMAL` records being complete enumerations with `limit_hit=false`.
* The 98 feasible cores returned **120 additional occurrences, all 120 distinct masks**: 76 cores returned one extra, 22 returned two.
* **3** extras are literal members of tracked `known10080` (all from OK cores); **117** lie outside both the sampled 38,996-mask orbit and literal `known10080`.
* All 117 outside covers pass clean-room validation (100 distinct lines, point loads all 2), are non-B-fixed, and have known exact skew-common-neighbour profiles: **97 H_A** and **20 Y0_type** (`Y0_type` here denotes the histogram class, not Y0 itself). There is no H_B and no unmatched profile.
* Tracked `spwalk` positively maps **117/117** outside covers to a literal member of tracked `known1428` (misses 0; terminal masks revalidated as size-100 load-2 covers literally present in `known1428_hex.txt`). Hence all are known Sp(4,7)-orbit transports, not new orbits.

## 1. Inputs and exact scan

Inputs were recreated from tracked files only:

* `w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv` → 39,000 rows, 38,996 distinct masks, 4 duplicate occurrences (same as rounds 34/35).
* `w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json` → literal `known10080`.
* Tracked `parse_masks.py` and `scan_top.cpp` were copied unchanged from round34; `scan_top.exe` was compiled with `g++ -O3 -march=native -fopenmp`.

The regenerated `orbit_distinct.u64` (SHA-256 `5c429a83…aa523`), `known10080.u64` (`69a20df0…f15`), `scan_hist.tsv`, `scan_OO_top.tsv`, and `scan_OK_top.tsv` match the tracked round34 artifacts (the three tracked scan-file hashes are recorded in `independent_verification.json`). The exact scan took 1.06 s (process wall 1.87 s), 16 threads: C(38996,2)=760,324,510 OO pairs and 38,996×10,080=393,079,680 OK pairs; max OO overlap 76, max OK overlap 100.

| c | raw OO | raw OK | dropped OK both-literal | solved kept |
|---:|---:|---:|---:|---:|
| 48 | 77,572 | 39,931 | 143 | **117,360** |

No OO pair at c48 has both endpoints literal. The filter solves all OO pairs and all OK pairs except the 143 both-literal OK pairs; every solved pair therefore has at least one nonliteral orbit endpoint.

## 2. Exact CP-SAT enumeration

Tracked round35 `solve_cores_orbit.py` was copied unchanged. For a pair `(s,t)` with core `C=s∩t`, `r=100−c`, candidate lines avoid `C` and saturated points; constraints are `Σ_{l∋p} x_l = 2−inc_C(p)` and `Σ x_l=r`. The two endpoint residuals are excluded by `Σ_{l∈N}x_l≤r−1` and `Σ_{l∈T}x_l≤r−1`. Enumeration used `enumerate_all_solutions=True`, one solver worker per core, 16 parallel workers, per-core cap 5 s, max 100 solutions, seed 20261228.

| source | solved | INFEASIBLE | OPTIMAL | extras |
|---|---:|---:|---:|---:|
| OO | 77,572 | 77,495 | 77 | 99 outside (77 cores, some with 2 extras) |
| OK (nonliteral pairs kept) | 39,788 | 39,767 | 21 | 3 literal + 18 outside |
| **total** | **117,360** | **117,262** | **98** | **120 occurrences / 120 unique** |

Timing: max per-core solver elapsed **0.352 s**; sum solver elapsed **867.885 s**; driver wall **534.7 s** (process wall 554.6 s including startup). `limit_hit=false` on every record; every `OPTIMAL` has `enumeration_complete=true`; no `UNKNOWN` or error. The 16-worker driver was run foreground; an initial background launch stalled before dispatching tasks and was discarded, not used for any result. `log_c48.txt` is the final complete run.

No c47 result is claimed, since c47 was deliberately skipped.

## 3. Clean-room extraction and profiles

Tracked round35 `extract_multi.py` was copied unchanged. It rebuilt the geometry via tracked `wplane.build(7)`, checked every one of the 120 occurrences: residual size `r=52`, residual avoids core, `inc_C+inc_X==2` at all 400 points, union `U=C|X` has 100 distinct lines manually loading 2 at every point, `X` differs from both complete endpoints, and membership/classification matches the solver record.

* 120 occurrences = 120 unique masks; no duplicates across cores.
* Classification: `literal_known10080` = **3** (all OK: pairs `[714,5816]`, `[4988,9674]`, `[37781,1458]`); `orbit39000_nonliteral` = **0**; outside both = **117** unique/117 occurrences (OK 18, OO 99).
* Every outside candidate is non-B-fixed under tracked `line_perm_B.npy`.
* Exact skew-common-neighbour histograms of the 117 outside covers: **H_A `{0:2356,1:1664,2:456,3:72,4:2}`: 97**; **Y0_type `{0:2422,1:1592,2:416,3:104,4:16}`: 20**. No other profile.

## 4. spwalk membership — 117/117 positive hits

Tracked `w37-cegar-asym-round19-20261226/src/spwalk.c` was compiled unchanged. It was run with tracked `transvections.bin` and tracked `known1428_hex.txt`, candidate list `c48_outside_hex.txt` (first-occurrence order), cap 5,000,000, seed 180302, 16 threads. `finalize_spwalk_multi.py` checked every terminal: 100 distinct lines, clean-room loads all 2, literal membership in `known1428_hex.txt`, and `hit_step>0`.

| candidates | hits | misses | hit step min | median | max | wall |
|---:|---:|---:|---:|---:|---:|---:|
| 117 | **117** | **0** | 2,275 | 70,350 | 561,530 | 0.670 s |

Profile/source breakdown of the hits: H_A 97, Y0_type 20; OK 18, OO 99. Because positive hits are constructive invertible transvection products ending at a literal `known1428` member, every outside cover is proved to be in the known Sp orbit. No new orbit/profile/asymmetric/Y0-disjoint cover was found.

## 5. Independent audit

`verify_low36.py` (adapted from tracked round35 `verify_low35.py`) is independent of extraction/finalization: it rereads raw `results_c48.json`, tracked geometry, raw scan dumps and raw spwalk stdout. It replayed all **117,360** records (raw pair totals and 143 dropped both-literal OK pairs, core overlap, endpoint residual sizes/disjointness, residual demands, endpoint exclusions), revalidated all **120** additional occurrences from raw solutions, checked the 117 outside candidates/profiles/non-B-fixed status against extracted artifacts, and revalidated all **117** spwalk terminal masks against literal `known1428`. Result `verified=true` in `independent_verification.json`, log `log_verification.txt`: totals **117,360 records, 120 occurrences, 117 unique outside, 117 spwalk hits**.

Honest limits: statuses are exact CP-SAT solver outputs (`INFEASIBLE` / complete-enumeration `OPTIMAL`), not DRAT proofs. No fresh `--include-known` control was rerun here; the solver script is unchanged tracked round35 code, and 98 cores returned feasible extras while all other cores were infeasible. The orbit input is a sampled 38,996-mask orbit, but every outside completion was positively sent to literal tracked `known1428`, so known-orbit membership is proved rather than inferred from unsampling. No claim is made about c47 or below, or about non-pairwise cores.

## 6. Compact artifacts and reproduce

Recommended compact artifacts for root curation (all in `scratch/orbit-exit-low36`):

* `REPORT.md`, `summary.json`, `independent_verification.json`
* `all_additional_occurrences.tsv` (120 occurrence rows + header)
* `outside_candidates_membership.tsv` (117 outside unique rows + header, with profiles/B flag/pairs/hit steps/terminal hex)
* `c48_outside_candidates.json`, `c48_outside_hex.txt`, `spwalk_membership_c48.json`
* `log_extract_c48.txt`, `log_finalize_spwalk_c48.txt`, `log_verification.txt`

Large raw audit intermediate kept only in scratch: `results_c48.json` (~212.6 MB); total scratch 231.6 MB (<600 MB).

From repository root:

```powershell
python scratch/orbit-exit-low36/parse_masks.py
g++ -O3 -march=native -fopenmp -o scratch/orbit-exit-low36/scan_top.exe scratch/orbit-exit-low36/scan_top.cpp
.\scratch\orbit-exit-low36\scan_top.exe scratch/orbit-exit-low36/orbit_distinct.u64 scratch/orbit-exit-low36/known10080.u64 500 scratch/orbit-exit-low36/scan scratch/orbit-exit-low36/orbit_distinct_map.tsv
python scratch/orbit-exit-low36/solve_cores_orbit.py --source BOTH --min-overlap 48 --max-overlap 48 --time 5 --workers 16 --max-solutions 100 --seed 20261228 --out scratch/orbit-exit-low36/results_c48.json
python scratch/orbit-exit-low36/extract_multi.py --results scratch/orbit-exit-low36/results_c48.json --tag c48
g++ -O3 -march=native -fopenmp -o scratch/orbit-exit-low36/spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/src/spwalk.c
.\scratch\orbit-exit-low36\spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/out/transvections.bin research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt scratch/orbit-exit-low36/c48_outside_hex.txt 5000000 180302 16 > scratch/orbit-exit-low36/spwalk_c48_5m.stdout 2> scratch/orbit-exit-low36/spwalk_c48_5m.stderr
python scratch/orbit-exit-low36/finalize_spwalk_multi.py --tag c48 --candidates c48_outside_candidates.json --stdout spwalk_c48_5m.stdout --stderr spwalk_c48_5m.stderr --out spwalk_membership_c48.json
python scratch/orbit-exit-low36/build_summary_low36.py
python scratch/orbit-exit-low36/verify_low36.py
```
