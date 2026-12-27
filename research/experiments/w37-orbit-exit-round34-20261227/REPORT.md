# Round34 task-164 — orbit-exit probe on high-overlap pairs of sampled known-orbit 2-covers

Scratch-only (`scratch/orbit-exit-round34`, 54 files, ~101 MB). No tracked edits, no commits.
All inputs were read from tracked files; all writes are new files under this directory.

## 0. Headline

**No new orbit, new profile class, asymmetric, or Y0-disjoint cover was found.**

* A full exact scan of **760,324,510** orbit–orbit pairs and **393,079,680** orbit–literal
  pairs shows maximum non-identical overlap **76** in both strata (7 orbit–orbit pairs at 76;
  8 orbit–literal non-identical pairs at 76; exactly 7 orbit samples are literally identical to
  a member of `known10080`).
* For **all 26,762 pairs with overlap ≥ 53** (orbit–orbit and orbit–literal with at least one
  non-literal orbit endpoint), exact residual CP-SAT enumeration **excluding the two defining
  endpoints** returns `INFEASIBLE` on every core: each such core has **exactly two completions,
  its endpoints `s` and `t`**. There were **no timeouts** (maximum per-core elapsed 0.402 s;
  most are presolve-only, 0 branches).
* At overlap **52** (18,860 pairs: 12,531 orbit–orbit + 6,329 orbit–literal nonliteral–literal),
  18,829 cores are exact `INFEASIBLE` and 31 are exact enumerated `OPTIMAL`. Those 31 cores
  yield **37 additional completion covers** beyond their endpoints: 25 cores have one extra,
  6 cores have two extras.
  * **7 extras are literal members of tracked `known10080`** (not new).
  * **30 extras lie outside the sampled 38,996-cover orbit and outside literal `known10080`**:
    24 come from orbit–orbit cores, 6 from orbit–literal cores. All 30 are valid 100-line
    load-2 covers, all are non-B-fixed, and their exact skew-common-neighbour profiles are
    **20 × H_A** and **10 × Y0_type** (zero H_B or unmatched profiles).
  * **Decisive membership test:** the tracked transvection walk (`spwalk`) sends **all 30/30**
    of these covers into literal tracked `known1428` at steps **4,106 … 435,179** (median
    61,004), in 0.338 s wall time, cap 5,000,000. Every terminal mask is 100 distinct lines,
    has clean-room point loads all 2, and appears literally in tracked `known1428_hex.txt`.
    Hence every one of the 30 is an Sp(4,7)-transport of a known orbit cover: **existing
    orbit family, not new orbit / asymmetric / fixed-Y0**. Positive hits, unlike a failed walk
    cap, are a proof of known-orbit membership.

In short, high-overlap cores are rigid down to c=53; recombination starts at c=52 exactly as
it did for literal pairs in round32, but all additional covers found here are known orbit.

## 1. Inputs and format

| input | use |
|---|---|
| tracked `w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv` | 39,000 rows with `mask_hex` (the tracked `.u64.bin` is not present in the repo); parsed to 7 little-endian uint64 words per mask |
| tracked `w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json` | literal `known10080` masks |
| tracked `w37-orbit-flips-round27-20261227/out/known1428_hex.txt` | target list for spwalk |
| tracked `w37-cegar-asym-round19-20261226/out/transvections.bin` | 2400 symplectic transvection permutations for spwalk |
| tracked `w37-cegar-asym-round19-20261226/src/spwalk.c` | compiled unchanged to scratch `spwalk.exe` |
| tracked `w37-3ovoid-plane-20261205/wplane.py` (`build(7)`) | clean-room 400 lines × 8 points geometry |

Parsed orbit: 39,000 rows → **38,996 distinct masks** (4 duplicate occurrences:
`{5516:[21815], 9126:[27019], 6729:[29251], 9041:[31494]}`). Among the distinct masks,
**7 are literal `known10080`** and **38,989 are non-literal**; all are non-B-fixed except the
7 literal ones as recorded in round27. `scan_err`/`parse_masks.py` verified popcount100 and
`loads_all2=1` on every row; our independent verifier rechecked all 38,996 + 10,080 masks via
clean-room incidence (`wplane.build(7)`), all point loads exactly 2.

## 2. Exact overlap scan

`scan_top.cpp` (g++ `-O3 -march=native -fopenmp`, 16 threads) compares 7 uint64 words by
hardware popcount. Orbit indices below are **distinct indices**; `orbit_distinct_map.tsv`
maps each to the original `orbit_cover_id`.

* orbit–orbit: C(38996,2) = **760,324,510** pairs, wall 1.228 s.
* orbit–literal: 38,996 × 10,080 = **393,079,680** pairs (same scan), including 7 identical
  literal hits (overlap 100).
* Full output dumps retain every pair with overlap ≥ 48:
  OO **206,921**, OK **106,289** pairs (`scan_OO_ge48.tsv`, `scan_OK_ge48.tsv`).
* Top-500 lists: `scan_OO_top.tsv`, `scan_OK_top.tsv`; histogram ≥30: `scan_hist.tsv`.

Exact histogram tail (pairs):

| overlap | orbit–orbit | orbit–literal (all) |
|---:|---:|---:|
| 76 | 7 | 8 |
| 75 | 0 | 0 |
| 74 | 0 | 0 |
| 73 | 0 | 0 |
| 72 | 24 | 13 |
| 71 | 0 | 0 |
| 70 | 18 | 6 |
| 69 | 0 | 0 |
| 68 | 10 | 10 |
| 67 | 26 | 18 |
| 66 | 45 | 25 |
| 65 | 33 | 17 |
| 64 | 52 | 28 |
| 63 | 43 | 26 |
| 62 | 25 | 14 |
| 61 | 13 | 13 |
| 60 | 152 | 86 |
| 59 | 497 | 238 |
| 58 | 588 | 348 |
| 57 | 1278 | 701 |
| 56 | 1723 | 910 |
| 55 | 2956 | 1504 |
| 54 | 4131 | 2094 |
| 53 | 6098 | 3214 |
| 52 | 12531 | 6354 |
| 50 | 30531 | 15545 |
| 48 | 77572 | 39931 |
| 100 | 0 | 7 (identical masks) |

**Max orbit–orbit overlap = 76**, exactly 7 pairs:
`(4197,23593)=(4197,23594)`, `(6252,20765)`, `(6940,16658)=(6940,16658)`,
`(13437,14141)`, `(14083,27993)=(14083,27995)`, `(17002,33372)=(17002,33376)`,
`(23545,26930)=(23546,26931)` (distinct-index pair, original orbit ids in parentheses where
different). **Max non-identical orbit–literal overlap = 76**, 8 pairs, e.g.
orbit 11859 with known indices 360 and 4355; the other six involve literal orbit hits
18453, 37153, 37959. Pairs with overlap 77–99: **none**.

Independent scan check (`verify_orbit_exit.py`, 85.8 s): every one of the 206,921 + 106,289
dumped pairs was recomputed from the Python integer masks (`int.bit_count`) and matched its
reported overlap; both full files are correctly sorted and their first 500 rows equal the
top lists; per-overlap counts for 48–100 equal `scan_hist.tsv`. Entries below 48 rely on the
C++ scan only (not relevant to high-overlap conclusions).

## 3. CP-SAT residual model and exact results

`parse_masks.py` → `solve_cores_orbit.py` (adapted from tracked round32
`w37-core-completion-round32-20261227/scripts/solve_cores.py`). For a pair `(s,t)` with
overlap `c`, core `C=s∩t`, `r=100−c`:

* `A[p,l]` clean-room incidence; `d_p=2−inc_C(p)∈{0,1,2}`; candidate lines are those outside
  `C` avoiding all saturated points (`d_p=0`); one Boolean per candidate.
* Constraints: `Σ_{l∋p} x_l = d_p` for all active points, `Σ_l x_l = r`.
* Endpoint residuals `N=s\C`, `P=t\C` (each size `r`, disjoint, valid) are excluded by
  `Σ_{l∈N} x_l ≤ r−1` and `Σ_{l∈P} x_l ≤ r−1`; any returned solution is therefore a
  third-or-later completion distinct from both endpoints.
* Enumeration: `enumerate_all_solutions=True`, `num_search_workers=1`, per-core cap 5–30 s,
  callback records every solution; `limit_hit=false` and no timeout on all 45,622 records.
  `INFEASIBLE` is exact presolve/solver infeasibility; `OPTIMAL` means enumeration complete.

Pair universe solved: all pairs in the exact ≥48 dumps with overlap 52…76. The OK stratum
keeps pairs where at least one endpoint is a non-literal orbit transport (it drops only pairs
where both masks are literal `known10080`, i.e. literal–literal pairs; those were sampled in
round32 and are not orbit-involving). The OO stratum includes every orbit–orbit pair.

Per-overlap results (every solved pair, both strata):

| c | OO pairs | OK nonliteral pairs | total | INF | OPT |
|---:|---:|---:|---:|---:|---:|
| 76 | 7 | 2 | 9 | 9 | 0 |
| 72 | 24 | 1 | 25 | 25 | 0 |
| 70 | 18 | 6 | 24 | 24 | 0 |
| 68 | 10 | 5 | 15 | 15 | 0 |
| 67 | 26 | 14 | 40 | 40 | 0 |
| 66 | 45 | 25 | 70 | 70 | 0 |
| 65 | 33 | 17 | 50 | 50 | 0 |
| 64 | 52 | 22 | 74 | 74 | 0 |
| 63 | 43 | 22 | 65 | 65 | 0 |
| 62 | 25 | 12 | 37 | 37 | 0 |
| 61 | 13 | 11 | 24 | 24 | 0 |
| **≥61 subtotal** | 296 | 137 | **433** | 433 | 0 |
| 60 | 152 | 69 | 221 | 221 | 0 |
| 59 | 497 | 230 | 727 | 727 | 0 |
| 58 | 588 | 336 | 924 | 924 | 0 |
| 57 | 1278 | 665 | 1943 | 1943 | 0 |
| 56 | 1723 | 884 | 2607 | 2607 | 0 |
| 55 | 2956 | 1468 | 4424 | 4424 | 0 |
| 54 | 4131 | 2074 | 6205 | 6205 | 0 |
| 53 | 6098 | 3180 | 9278 | 9278 | 0 |
| **53–60 subtotal** | 17423 | 8906 | **26329** | 26329 | 0 |
| **≥53 total** | 17719 | 9043 | **26762** | **26762** | **0** |
| 52 | 12531 | 6329 | 18860 | 18829 | 31 |

For every `c≥53` core, the endpoints `N,P` are the **only** completions: the two-endpoint
inclusion control below confirms they are feasible, and excluding both yields exact
`INFEASIBLE`. Counts slightly below the raw histogram at 76/72 etc are exactly the dropped
literal–literal OK pairs (e.g. at 76, histogram OK=8 but one or more have literal orbit
endpoint; solved OK=2; at 72 histogram13 solved1; literal orbit hits are the 7 overlap-100
rows and their cores).

## 4. c=52 additional completions and their classification

At c=52 the model becomes less rigid: 31/18,860 cores return complete enumerated solution
sets beyond endpoints. No limit was hit (max core 0.16 s with solutions). Full details in
`results_c52.json`.

* **37 additional covers total** (25 cores × 1 + 6 cores × 2), all distinct masks.
* All 37 pass clean-room checks: 100 distinct lines, residual size `r=48` with loads exactly
  `d=2−inc_C`, clean-room point loads all 2, A-matrix loads all 2.
* Classification against tracked literal `known10080` and the sampled 38,996-mask orbit:
  * **7 literal `known10080` members** (all from OK cores, orbit endpoint nonliteral):
    cores `(10215,8975)`, `(20313,6178)`, `(27549,9062)`, `(30822,5092)`,
    `(32600,1723)`, `(34155,3935)`, `(38958,2154)`.
  * **30 outside both sampled collections**: 24 from OO cores, 6 from OK cores.
* The 30 outside candidates (full hex, lines, proofs: `c52_outside_candidates.json`,
  `c52_outside_hex.txt`; SHA-256 over 50-byte little-endian mask in JSON):
  * all **not B-fixed** under tracked `line_perm_B.npy` diagnostic (mixed pairs 46–85);
  * exact skew-common-neighbour histogram over non-intersecting pairs (4,950 pairs each):
    **20 × H_A** `{0:2356,1:1664,2:456,3:72,4:2}`,
    **10 × Y0_type** `{0:2422,1:1592,2:416,3:104,4:16}`;
    zero H_B `{0:2296,1:1744,2:476,3:32,4:2}`, zero unmatched profile.
  * Six cores `(5724,32306)`, `(8573,27085)`, `(13814,36860)`, `(29827,35497)`,
    `(30054,38735)`, `(33442,35023)` each supply two outside completions; the remaining
    18 cores supply one each.

### Orbit membership by tracked spwalk — all 30 hit known1428

Compiled unchanged tracked `w37-cegar-asym-round19-20261226/src/spwalk.c`
(`g++ -O3 -march=native -fopenmp`) with tracked `transvections.bin`, tracked
`known1428_hex.txt`, input list in candidate order, cap 5,000,000, seed 180302, 16 threads.
Output `spwalk_5m.stdout`, stderr `spwalk_5m.stderr`, validated by `finalize_spwalk.py` into
`spwalk_membership_summary.json`.

| result | value |
|---|---:|
| covers walked | 30 |
| hit literal `known1428` (hit_step>0) | **30 / 30** |
| hit step min / median / max | 4,106 / 61,004 / 435,179 |
| wall time | 0.338 s |
| terminal masks: 100 distinct lines, clean-room loads all 2 | 30 / 30 |
| terminal mask hex literally in tracked `known1428_hex.txt` | 30 / 30 |

A positive hit is an explicit invertible product of symplectic transvections mapping the
candidate to a literal known-orbit member, so each candidate lies in the known Sp orbit
(`known10080 ⊃ known1428`). Source/profile split: the 6 OK-origin candidates are all H_A;
the 24 OO-origin candidates comprise 14 H_A and 10 Y0_type. Every one hits the same known
target pool. Therefore **none of the
30 is a new orbit, new profile class, asymmetric cover, or Y0-disjoint solution**. They are
new explicit words relative to our sampled orbit/literal sets only.

## 5. Controls, caught mistakes, and verification status

**Positive controls.** For all 433 cores with overlap 61–76 (the exact pairs run in
`results_c76.json` + `results_c61_72.json`), rerunning the same model with endpoint
exclusions removed (`--include-known`) and enumeration on returns `OPTIMAL` with **exactly
two solutions**, equal to `N=s\C` and `P=t\C`, classification consistent, in all 433 cases
(`control_include_known_c61plus_fixed.json`). This confirms the model itself is feasible and
the excluded-both `INFEASIBLE` results are not model-building errors. A first control run
contained an orchestration bug: `--include-known` was not forwarded to worker processes, so
it silently reran the excluding model and returned `INFEASIBLE`; that invalid intermediate
was detected, the forwarding was fixed, and it is removed (not used as evidence).

**Independent verification (`verify_orbit_exit.py`, 85.8 s, `verified=true`).**
* Rebuilt clean-room `wplane.build(7)` (400×8 incidence), checked all 38,996 orbit masks and
  all 10,080 literal masks have popcount100 and loads all 2 from raw uint64 words.
* Recomputed every overlap ≥48 pair in Python integers (313,210 pairs) against the C++ dumps,
  top-500 ordering and histogram counts.
* Replayed every main-result record: endpoint masks, core overlap, point-demand equations,
  residual sizes/disjointness and residual loads, exact statuses; independently verified all
  37 c52 solution covers (lines, loads, residual loads, membership classification).
* Verified all 433 control records as above.
* Updated report: `independent_verification.json`; full log `log_verification.txt`.

No mismatch remains between the C++ scan, Python integer recomputation, CP-SAT status
records, clean-room cover checks, and spwalk terminal checks. (An earlier attempt at a full
all-overlap NumPy histogram was abandoned as too slow; it was replaced by the complete
Python integer recomputation of every overlap≥48 pair, which is stricter for the high-overlap
region actually used. The old process was killed; its result is not cited.)

**Honest limits.**
* Exact CP-SAT statuses are solver statuses, not DRAT/LRAT proofs. All statuses are
  `INFEASIBLE` or complete `OPTIMAL`; no `UNKNOWN`/timeout. Positive endpoint controls and
  clean-room validation support soundness.
* The orbit input is a sampled set of 38,996 known-orbit transports, not the entire Sp orbit;
  a cover absent from it is not thereby new. Here every outside completion was positively
  shown to be a known-orbit transport by spwalk hitting literal `known1428`.
* The OK stratum excludes literal–literal pairs (both endpoints in literal `known10080`);
  those were the subject of round32, not the orbit-involving focus here.
* c≤51 was not explored; pairs with overlap 73–75 and 77–99 do not exist in the scanned
  strata. No claim is made about triples/completions from cores not equal to pairwise
  intersections of the scanned covers.

## 6. Reproduce

From repository root (PowerShell, Python 3.12.13, OR-Tools 9.15.6755, NumPy 2.5.1,
g++ with OpenMP):

```powershell
python scratch/orbit-exit-round34/parse_masks.py
g++ -O3 -march=native -fopenmp -o scratch/orbit-exit-round34/scan_top.exe scratch/orbit-exit-round34/scan_top.cpp
.\scratch\orbit-exit-round34\scan_top.exe scratch/orbit-exit-round34/orbit_distinct.u64 scratch/orbit-exit-round34/known10080.u64 500 scratch/orbit-exit-round34/scan scratch/orbit-exit-round34/orbit_distinct_map.tsv
python scratch/orbit-exit-round34/solve_cores_orbit.py --source BOTH --min-overlap 76 --max-overlap 76 --time 30 --workers 16 --out scratch/orbit-exit-round34/results_c76.json
python scratch/orbit-exit-round34/solve_cores_orbit.py --source BOTH --min-overlap 61 --max-overlap 72 --time 8 --workers 16 --max-solutions 100 --out scratch/orbit-exit-round34/results_c61_72.json
python scratch/orbit-exit-round34/solve_cores_orbit.py --source BOTH --min-overlap 60 --max-overlap 60 --time 6 --workers 16 --max-solutions 100 --out scratch/orbit-exit-round34/results_c60.json
python scratch/orbit-exit-round34/solve_cores_orbit.py --source BOTH --min-overlap 59 --max-overlap 59 --time 6 --workers 16 --max-solutions 100 --out scratch/orbit-exit-round34/results_c59_full.json
python scratch/orbit-exit-round34/solve_cores_orbit.py --source BOTH --min-overlap 58 --max-overlap 58 --time 6 --workers 16 --max-solutions 100 --out scratch/orbit-exit-round34/results_c58.json
python scratch/orbit-exit-round34/solve_cores_orbit.py --source BOTH --min-overlap 57 --max-overlap 57 --time 5 --workers 16 --max-solutions 100 --out scratch/orbit-exit-round34/results_c57.json
python scratch/orbit-exit-round34/solve_cores_orbit.py --source BOTH --min-overlap 56 --max-overlap 56 --time 5 --workers 16 --max-solutions 100 --out scratch/orbit-exit-round34/results_c56.json
python scratch/orbit-exit-round34/solve_cores_orbit.py --source BOTH --min-overlap 55 --max-overlap 55 --time 5 --workers 16 --max-solutions 100 --out scratch/orbit-exit-round34/results_c55.json
python scratch/orbit-exit-round34/solve_cores_orbit.py --source BOTH --min-overlap 53 --max-overlap 54 --time 5 --workers 16 --max-solutions 100 --out scratch/orbit-exit-round34/results_c53_54.json
python scratch/orbit-exit-round34/solve_cores_orbit.py --source BOTH --min-overlap 52 --max-overlap 52 --time 5 --workers 16 --max-solutions 100 --out scratch/orbit-exit-round34/results_c52.json
python scratch/orbit-exit-round34/solve_cores_orbit.py --source BOTH --min-overlap 61 --max-overlap 76 --time 15 --workers 16 --max-solutions 100 --include-known --out scratch/orbit-exit-round34/control_include_known_c61plus_fixed.json
python scratch/orbit-exit-round34/extract_candidates.py
g++ -O3 -march=native -fopenmp -o scratch/orbit-exit-round34/spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/src/spwalk.c
.\scratch\orbit-exit-round34\spwalk.exe research/experiments/w37-cegar-asym-round19-20261226/out/transvections.bin research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt scratch/orbit-exit-round34/c52_outside_hex.txt 5000000 180302 16 > scratch/orbit-exit-round34/spwalk_5m.stdout 2> scratch/orbit-exit-round34/spwalk_5m.stderr
python scratch/orbit-exit-round34/finalize_spwalk.py
python scratch/orbit-exit-round34/verify_orbit_exit.py
python scratch/orbit-exit-round34/build_summary.py
```

The scan console line is in `scan.stdout`; `scan_hist.tsv` contains the full ≥30 histogram.
`summary.json` is the machine-readable bottom line.
