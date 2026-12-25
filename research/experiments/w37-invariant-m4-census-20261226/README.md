# w37-invariant-m4-census-20261226

Exhaustive / time-limited census of **all g-invariant m=4 line-side covers** of
W(3,7) for `p5_02`, `p3_00`, `p3_01`, `B_pseudo`, plus longer runs for
`A_inner_diag_a`, `A_inner_diag_b`, `C_outer`, `D_class4`.
Line indices are the 400 isotropic lines of `quotient.geometry(7)` (same
ordering as the tracked `w37-symmetric-m4-covers-20261226` covers and
`w37-nonsinger-m4-20261226` records; exact mask equality checked).

## Bottom line

1. **`p5_02`: COMPLETE and exact.** `quotient_search` exhausted the quotient
   tree in 1.20 s: **872** quotient solutions = 872 distinct 200-line sets
   (436 complement pairs). An independent OR-Tools CP-SAT
   `enumerate_all_solutions` run also terminated with **OPTIMAL, 872
   solutions, identical mask set**. Every cover was verified (200 distinct
   isotropic lines, loads `{4:400}`, direct g-invariance). **36 exact skew
   common-neighbour histogram classes, 36 coarse adjacency-spectrum classes
   (1:1)**. 12 covers (3 classes of 4) have the three Singer histogram
   profiles but none equals any of the stored known48 line sets; the tracked
   K3310 cover is solution idx **449**.
2. **`p3_00` and `p3_01`: PARTIAL only** (C enumerator manually cut at ~12 min
   wall; its log contains only the header, no `exhausted` status). Valid
   covers found: **2683** for `p3_00` and **10583** for `p3_01` (one truncated
   final buffered line discarded in each raw file). Complements were not yet
   enumerated (0 complement pairs), so every complement was added explicitly
   for testing. Both are lower bounds, not counts of all covers.
   - `p3_00`: 12 histogram classes (= 12 spectra); no Singer-profile match, no
     tracked cover found in the partial set.
   - `p3_01`: 317 histogram classes (= 317 spectra); no Singer-profile match,
     no tracked cover found in the partial set.
3. **Splits: ZERO for every tested cover.** HiGHS (200 binaries, 400
   equalities sum=2) and direct exactly-2-of-4 CaDiCaL195 CNF agree with zero
   disagreements and zero witnesses:
   - `p5_02`: 872/872 C (all complements are themselves in the 872):
     HiGHS infeasible 872, CaDiCaL UNSAT 872.
   - `p3_00`: 5366 tested (2683 C + 2683 unenumerated complements):
     infeasible 5366, UNSAT 5366.
   - `p3_01`: 21166 tested (10583 C + 10583 unenumerated complements):
     infeasible 21166, UNSAT 21166.
   - `B_pseudo` MILP-discovered closed set: 10/10 infeasible + UNSAT.
   - `C_outer` MILP-discovered closed set: 12/12 infeasible + UNSAT.
   - No candidate JSON was produced (`output/candidates/` absent).
4. **New positive existence results outside the four K3310 witnesses.**
   - **`B_pseudo` (order 4, g²=−I):** 600 s HiGHS MILP feasibility/no-good-cut
     run returned **5 distinct g-invariant m=4 covers** (tracked K3310 one is
     idx0, plus **4 new**); time-limited, so this is a discovered subset, not
     all covers. Complements give a closed set of 10 covers, 10 distinct
     histograms/spectra. The C enumerator found 0 solutions in its 12 min cut;
     this is NOT a non-existence result.
   - **`C_outer` (outer involution):** same 600 s MILP run returned **9
     distinct g-invariant m=4 covers** (all new, none tracked); complements
     give a closed set of 12 covers and 8 distinct histograms/spectra
     (6 discovered covers already have their complement among the 9). Also
     time-limited, not all covers.
   - **`A_inner_diag_a`, `A_inner_diag_b`, `D_class4`: UNKNOWN.** C enumerator
     600 s timeout with 0 solutions; 600 s HiGHS MILP timeout on first solve
     with 0 solutions. No existence or non-existence claimed.
   - Tracked K3310 four: `p5_02` appears among the 872; `B_pseudo` appears as
     MILP idx0; `p3_00`/`p3_01` tracked line sets are not among the partial C
     sets nor their complements (the DFS had not reached them before the cut).

## Methods

- **Inputs/orbits:** tracked `w37-quotient-exact-20261206/quotient.py`
  `model_for(name, matrix, q=7, m=4, side="lines")`; systems dumped in
  `output/systems/`. No forced variables (`forced=0`).
- **C enumerator:** tracked `w37-quotient-exact-20261206/quotient_search.c`
  compiled with `gcc -O3` into `scratch/` and run with `--sol-out`.
  `status exhausted` is the only exhaustive C verdict; killed runs have no
  status and are reported partial.
- **MILP:** `milp_enumerate.py`, HiGHS via `scipy.optimize.milp`, no-good cuts
  `sum_{k in S} x_k <= |S|-1` after each optimal solution; each solve exact
  equations checked; stops at `infeasible` (complete) or time limit (subset).
- **Independent check:** `cpsat_enumerate.py` OR-Tools CP-SAT
  `enumerate_all_solutions`, 1 worker, `symmetry_level=0`, `--time-limit 300`.
- **Splits:** `split_all.py` → `census_lib.split_test`: HiGHS 0/1 200 vars,
  400 eq sum=2 plus direct exactly-2-of-4 CaDiCaL195 CNF (200 vars, 4000
  clauses). Witnesses, if any, are verified as two disjoint 100-line 2-covers.
- **Pairs:** `pairs.py` / `global_pairs.py` compute the point-load vector of
  `A ∩ B` for every unordered pair of distinct closed covers. Since
  load(A)=load(B)=4, constant intersection load r implies
  load(A∪B)=8−r, load(A∖B)=load(B∖A)=4−r, load(Aᶜ∩Bᶜ)=r. r=2 would split A
  and B into two 100-line 2-covers; r=1/3 would give 1-/3-covers.

## `p5_02` complete census

- C: status `exhausted`, solutions 872, nodes 92191, entries 245207,
  conflicts 160724, max_depth 15, 1.202742 s; unique 872, duplicates 0,
  complement pairs 436, all complemented. All 872 pass quotient equations,
  200 distinct lines, `{4:400}` loads, direct matrix invariance; every graph
  has 2400 edges and 1600 triangles.
- CP-SAT: status `OPTIMAL`, complete, raw 872, unique 872, verified 872,
  277.20 s, branches 2275208, conflicts 30562; **mask set equals C's**.
  File `output/p5_02_cpsat.json`, `output/p5_02_cpsat_masks.txt.gz`.
- MILP no-good cuts (independent, timeboxed): 411 iterations, **410 distinct
  valid covers** found before the 650 s budget hit `solve_time_limit`
  (`complete_exhaustion:false`); all 410 are in the C-872 set, none duplicate.
  Not used as an exact count; C + CP-SAT are the two exhaustive proofs.
- Histogram/spectrum classes: 36 classes each, bijective (graph classes = 36).
  Class-size multiplicities: `4×3, 20×23, 40×10` (3×4+23×20+10×40=872).
  The three size-4 classes are exactly the three Singer histogram profiles
  (ids 23,31,35, four covers each). All 36 exact histograms and their 200-entry
  spectra are preserved in `output/p5_02_c_analysis.json.gz`; compact
  histogram lists are also in `output/census_summary.json`.
  None of the 872 equals any of the 48 stored known line sets; in particular
  the 12 Singer-profile covers are distinct line sets from the stored Singer
  12 (same skew histogram/coarse spectrum, not the same covers).
- Pairs (closed set 872): 379756 unordered pairs = 379320 nonconstant + 436
  constant r=0 (exactly the complement pairs); r=1,2,3 all zero. So no
  constant-load subset combination yields a new 1/2/3-cover or a split;
  disjoint pairs are only complement pairs whose union is all 400 lines
  (load 8, useless).

## Partial prime-order census

### `p3_00`

- C run start 05:01:43, manually stopped at ~12 min wall (~733 s; own 900 s
  limit never reached); log only header. Raw file 391803 bytes; valid complete
  records **2683**, last buffered line truncated/discarded. Unique 2683,
  duplicate 0. Complements enumerated 0; all 2683 added as explicit covers.
- All 2683 verified (loads `{4:400}`, g-invariance, 2400 edges, 1600
  triangles); Y0 overlap values range 29..71.
- 12 exact histogram classes = 12 spectrum classes; none Singer-profile, none
  tracked. Counts: `540,56,270,270,91,540,56,273,91,270,180,46`
  (multiplicities `46×1,56×2,91×2,180×1,270×3,273×1,540×2`); all 12 exact
  histograms are listed in `output/p3_00_c_analysis.json.gz`.
- Splits: 2683 C + 2683 complements = 5366 tested; HiGHS infeasible 5366,
  CaDiCaL UNSAT 5366, max HiGHS 0.927 s, max CaDiCaL 0.195 s, wall 210.9 s.
- Pairs (closed 5366): 14394295 = 14391612 nonconstant + 2683 constant r=0
  (one per complement pair), r=1/2/3 zero; wall 35.1 s.

### `p3_01`

- Same ~12 min cut; log only header. Raw 1587543 bytes; valid complete records
  **10583**, one truncated final line discarded; unique 10583, duplicate 0.
  Complements enumerated 0; all 10583 added explicitly. Not exhaustive.
- All 10583 verified; Y0 overlap min 27 max 70.
- **317** exact histogram classes = 317 spectrum classes = 317 graph classes;
  none Singer-profile, none tracked. Class-size multiplicities (size×number):
  `5×4,6×2,8×3,10×6,12×4,16×1,20×42,22×28,24×23,26×24,28×12,30×8,33×6,34×2,
  35×3,36×1,38×18,40×34,44×26,48×34,52×32,56×2,96×2` (sum 317 classes, 10583
  covers; odd multiplicities occur because complements are not yet in C).
  All 317 exact profiles are in `output/p3_01_c_analysis.json.gz` and the
  per-cover class IDs/hashes in `output/p3_01_c_covers.tsv.gz`.
- Splits: 10583 C + 10583 complements = 21166 tested; HiGHS infeasible 21166,
  CaDiCaL UNSAT 21166; max HiGHS 1.061 s, max CaDiCaL 0.274 s, wall 404.9 s.
- Pairs (closed 21166): 223989195 = 223978612 nonconstant + 10583 constant
  r=0 complement pairs; r=1/2/3 zero; wall 120.8 s.

## MILP-discovered covers (`B_pseudo`, `C_outer`) — subsets, not exhaustive

Both runs: `--time-budget 600 --solve-time-limit 600`, final status
`solve_time_limit`, `complete_exhaustion:false`. All returned covers verified
exactly and directly g-invariant; all have 200 distinct lines, loads
`{4:400}`, 2400 edges, 1600 triangles. Complements not returned by MILP were
added and classified; whole closed set was split-tested.

### `B_pseudo` (order 4)

- C enumerator: cut at ~12 min, 0 solutions, no status → lower bound 0.
- MILP: 6 iterations, **5 distinct covers** returned; solve seconds
  `[4.958, 28.894, 55.799, 208.403, 219.878]`, final iter6 stopped at limit
  72.836 s; total wall 600.02 s. Closed set = 10 covers (5 discovered + 5
  unenumerated complements).
- Discovered covers (idx, iter, sha256 prefix, overlap Y0, exact histogram):
  - idx0 iter1 `2d18e8d89a6be325` ov58 = **tracked K3310 `B_pseudo`**:
    `{0:388,1:1816,2:4516,3:5628,4:3546,5:1216,6:336,7:44,8:10}`
  - idx1 iter2 `58aa0df8ed834122` ov33:
    `{0:346,1:1934,2:4566,3:5323,4:3634,5:1378,6:296,7:21,8:2}`
  - idx2 iter3 `cb200e724c640c51` ov41:
    `{0:300,1:2069,2:4585,3:5204,4:3600,5:1343,6:361,7:36,8:2}`
  - idx3 iter4 `49fff226c40711d5` ov52:
    `{0:367,1:1957,2:4605,3:5362,4:3400,5:1379,6:363,7:62,8:5}`
  - idx4 iter5 `2657ff7ade34b550` ov53:
    `{0:344,1:1937,2:4556,3:5403,4:3516,5:1422,6:287,7:34,8:1}`
- Complement profiles (idx5..9; complements of idx0..4 respectively; overlaps
  Y0 42,67,59,48,47):
  - idx5 `24f367ce01e2…`:
    `{0:420,1:1960,2:4138,3:5720,4:3656,5:1288,6:290,7:24,8:4}`
  - idx6 `799a94409f62…`:
    `{0:344,1:1983,2:4455,3:5402,4:3594,5:1441,6:249,7:30,8:2}`
  - idx7 `f20a4bb62b74…` (complement of idx2/iter3, overlap **59**):
    `{0:354,1:1952,2:4609,3:5318,4:3480,5:1402,6:349,7:36}`
  - idx8 `0f3d6e60a604…`:
    `{0:358,1:1926,2:4747,3:5211,4:3436,5:1410,6:337,7:69,8:6}`
  - idx9 `a89589d26573…`:
    `{0:388,1:1856,2:4596,3:5341,4:3621,5:1371,6:299,7:28}`
- Closed set 10 covers: 10 histogram classes = 10 spectrum classes, all
  distinct, no Singer profile, tracked match only idx0 = K3310 B_pseudo.
- Splits: 10/10 (5 C + 5 complements) HiGHS infeasible, CaDiCaL UNSAT; max
  HiGHS 0.094 s, max CaDiCaL 0.016 s.
- **Cross-check with root's B zero-fixed parent (overlap Y0=59, profile
  beginning 332):** our complement of iter3 is idx7, also overlap Y0=59, but
  its exact skew histogram begins with 354, not 332. So root's parent is
  **not** our idx7 under the exact common-neighbour histogram convention used
  in K3310; it appears to be an additional B_pseudo-invariant cover beyond our
  5 discovered covers (or the profile abbreviations differ). Our discovered
  B profiles do not include a {332,…} histogram. Note complement overlapY0
  sums to 100 with its cover (root's 59 matches our iter3's 41), hence the
  natural guess was idx7, but exact counts distinguish them.

### `C_outer` (outer involution, order 2)

- C enumerator: status `time_limit`, 600 s, 0 solutions, nodes 31455226,
  entries 84171776, conflicts 60613915, max_depth 40 → no existence claim.
- MILP: 10 iterations, **9 distinct new covers** returned; solve seconds
  `[120.764,0.256,14.109,43.115,27.404,95.754,57.640,16.737,14.105]`; iter10
  limit 202.291 s; wall 600.02 s. Closed set = 12 covers (9 discovered + 3
  unenumerated complements; 6 discovered covers are 3 complement pairs).
- None tracked; Y0 overlaps of discovered covers: 51,49,46,54,55,62,49,45,48;
  closed set adds 38,51,52. 8 exact histogram classes over the closed 12
  (class counts `2,2,2,1,2,1,1,1`), spectrum classes 8, all distinct, none
  Singer-profile. All exact histograms are in
  `output/C_outer_milp_analysis.json.gz`; cover-to-class mapping in
  `output/C_outer_milp_covers.tsv.gz`.
- Splits: 12/12 covers (all discovered covers and all missing complements)
  HiGHS infeasible, CaDiCaL UNSAT; max HiGHS 0.145 s, max CaDiCaL 0.022 s.

## Unknown cells (timeouts, zero solutions found)

| cell | C enumerator 600 s | HiGHS MILP 600 s | verdict |
|---|---|---|---|
| `A_inner_diag_a` | time_limit, 0 sols, 23060920 nodes, depth33 | solve_time_limit on iter1, 0 sols | **unknown** |
| `A_inner_diag_b` | time_limit, 0 sols, 22966445 nodes, depth33 | solve_time_limit on iter1, 0 sols | **unknown** |
| `D_class4` | time_limit, 0 sols, 23061590 nodes, depth32 | solve_time_limit on iter1, 0 sols | **unknown** |

All three C logs explicitly say `# INCOMPLETE ... solution count is a lower
bound only`. Their MILP runs (`*_milp_enum.json.gz`, `*_milp_enum.log`) are
incomplete too. No claim of non-existence.

## Global pair scan

Union of every distinct cover in the closed tested sets: **27426** covers =
`p5_02` 872 + `p3_00` 2683 C + 2683 complements + `p3_01` 10583 C + 10583
complements + `B_pseudo` MILP 10 closed + `C_outer` MILP 12 closed; no line
mask occurs in two sources. All **376079025** unordered pairs scanned
(37.6 s, 10 workers):

- nonconstant intersection load: **376065312**
- constant r=0: **13713** = exactly `27426/2` complement pairs (disjoint
  lines; their union is all 400 lines with load 8, so no new cover)
- constant r=1, r=2, r=3: **0, 0, 0** → no 50-line 1-cover, no 100-line
  2-cover / split, no 150-line 3-cover from any pair intersection, union,
  difference or complement intersection across all covers tested here.
- This is exhaustive over the tested closed union only: `p3_00`/`p3_01` are
  partial C cuts and `B_pseudo`/`C_outer` are MILP subsets, so it is not a
  statement over all g-invariant m4 covers of those classes.

## Reproduction

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
$env:OMP_NUM_THREADS='1'; $env:OPENBLAS_NUM_THREADS='1'
cd research/experiments/w37-invariant-m4-census-20261226
python build_systems.py
New-Item -ItemType Directory -Force scratch | Out-Null
gcc -O3 -o scratch/quotient_search.exe ../w37-quotient-exact-20261206/quotient_search.c
# C enumerator per cell (generous limit; p5_02 exhausts in ~1.2 s)
.\scratch\quotient_search.exe output\systems\p5_02_lines_m4.txt --time-limit 900 --sol-out output\p5_02_c_solutions.txt
# p3_00/p3_01 were manually cut at 12 min; reproduce their partial records by rerunning with --time-limit 720
python analyze_c.py --cells p5_02 --workers 8
python split_all.py --cells p5_02 --workers 8
python pairs.py --cells p5_02 --workers 1 --out output/pair_analysis_p5_02.json
python cpsat_enumerate.py --cell p5_02 --time-limit 300
python milp_enumerate.py --cell p5_02 --time-budget 650 --solve-time-limit 90
# long MILP runs (600 s each), B_pseudo and C_outer produced solutions; A/D unknown
python milp_enumerate.py --cell B_pseudo --time-budget 600 --solve-time-limit 600
python analyze_milp.py --cells B_pseudo,C_outer --workers 4
python split_all.py --cells B_pseudo,C_outer --workers 4 --tag milp
python global_pairs.py --workers 10
python finalize.py   # compresses detail artifacts; deletes scratch manually
```

For `p3_00`/`p3_01` use the same commands (`analyze_c.py`, `split_all.py`,
`pairs.py --out pair_analysis_p3_00.json` etc.) on the valid complete lines
from the cut raw files; scripts tolerate one truncated final line.
`finalize.py` converted the split JSONs to summary JSON + gzipped per-cover
detail TSV; raw files gz-compressed. The uncompressed files are not required
to read the final results.

## Artifacts (total 3.74 MB, all under `output/`; no candidates found)

- `census_summary.json`: compact machine-readable summary of every cell,
  histogram classes (counts, Singer flag, exact histogram), split counts,
  pair counts and CP-SAT cross-check.
- Per-cover tables (`.tsv.gz`): `p5_02_c_covers.tsv.gz`,
  `p3_00_c_covers.tsv.gz`, `p3_01_c_covers.tsv.gz`,
  `B_pseudo_milp_covers.tsv.gz`, `C_outer_milp_covers.tsv.gz`:
  idx, 100-hex-line bitmap, canonical SHA-256 of sorted line indices, hist /
  spectrum / graph class IDs, tracked mark, complement idx, overlap Y0,
  edges/triangles/skew-pair count (plus discovery metadata for MILP covers).
- Full analyses (`.json.gz`): `*_c_analysis.json.gz` (p5_02,p3_00,p3_01),
  `*_milp_analysis.json.gz` (B_pseudo,C_outer), with all 36/12/317 exact
  histograms and 200-entry spectra.
- Raw C bitstrings: `*_c_solutions.txt.gz`; raw MILP line masks:
  `*_milp_solutions.txt.gz`; CP-SAT masks: `p5_02_cpsat_masks.txt.gz`.
- Split summaries `*_splits_summary.json` and per-cover detail
  `*_splits_detail.tsv.gz` (enumerated idx, mask, HiGHS status/seconds,
  CaDiCaL SAT/UNSAT/seconds, wall). No witnesses; no split candidates.
- Pair outputs: `pair_analysis_p5_02.json.gz`, `pair_analysis_p3_00.json.gz`,
  `pair_analysis_p3_01.json.gz`, `pair_analysis_global.json.gz`.
- MILP runs: `*_milp_enum.json.gz` (all optimal records, final status), small
  `.log` files; CP-SAT `p5_02_cpsat.json`; input systems
  `systems/*_lines_m4.txt` (generated by `build_systems.py`) and
  `systems_summary.json`.
- Scripts in this directory: `reps.py`, `census_lib.py`, `build_systems.py`,
  `analyze_c.py`, `analyze_milp.py`, `milp_enumerate.py`, `split_all.py`,
  `pairs.py`, `global_pairs.py`, `cpsat_enumerate.py`, `finalize.py`.
- No commits, no edits to tracked files; `__pycache__`, `scratch/` and temp
  MILP benchmark files removed.
