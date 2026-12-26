# Round12 XOR / constant-load intersection scan (task-53)

Date: 2026-12-26. Scratch-only study; **no tracked edits, no commits**. Everything
written by this task is under `scratch/xor-cover-round12/` (~8.8 MB).

## Result (NEGATIVE)

Exhaustive scan of **all 840,151,536 unordered pairs** of the **40,992 distinct
tracked m4 covers** (200 selected lines, every one of the 400 points on exactly
4 selected lines):

- **84,692 pairs have |A ∩ B| = 150.**
- For **every one** of those 84,692 pairs the exact intersection point loads
  `c_p = |A_p ∩ B_p|` were computed on all 400 points. **Zero pairs have
  `c_p = 3` for all p** (the condition for `H = A △ B` to be a 2-cover).
  There are 190 distinct load signatures; **every signature contains at least
  two distinct load values**, and none is `{3: 400}`.
- Therefore **no new 2-cover is produced** as `A △ B`, nor as `A ∩ B`, `A \ B`
  or `B \ A`, from any pair in the tracked m4 universe.
- **Auxiliary:** the global maximum intersection size is **176**, and there are
  **zero pairs with s > 176** anywhere in the universe. Hence no trade smaller
  than 24 (each side `200 - s` lines) exists between any two of these covers.
  This also holds for all pairs involving the round11 `r11new` 236 pool.
- `output/positives.jsonl` is empty (0 records); the positive/hit path never
  fired.

## Algebra of two m4 covers

Let `A, B` be m4 covers. For a point p let `c_p = |A_p ∩ B_p|` where `A_p` is
the set of lines of A through p. Since each cover has 200 lines and every line
has 8 points:

```
sum_p c_p = 8 |A ∩ B|,   and 400 points, average load c = c_avg = |A∩B|/50.
```

| constant c | |A∩B| | intersection | A \ B, B \ A | XOR A△B | useful? |
|---|---|---|---|---|---|
| 0 | 0 | empty | 200 lines load4 | 400 lines load8 | no |
| 1 | 50 | 1-cover (50-line ovoid) | 150 lines load3 | 300 lines load6 | not 2-cover |
| 2 | 100 | 2-cover | each 100 lines load2: A splits | 200 lines load4 | implies split m4, excluded for these unsplit covers |
| 3 | 150 | 150 lines load3 | each 50 lines load1 | **100 lines load2 = 2-cover** | **main target, none found** |
| 4 | 200 | A itself (needs A=B, absent since masks distinct) | empty | empty | m4 not 2-cover |

For general point loads, the XOR has `|(A△B)_p| = (4-c_p)+(4-c_p) = 8-2c_p`,
so a 2-cover requires `c_p = 3` at every point, hence `s = 150`. A pair with
`s = 150` only has mean load 3; it must be checked pointwise. All were checked.
The c=2 row is excluded logically (it would split an unsplit m4 cover into two
disjoint 100-line 2-covers); no empirical c=2 scan was needed. c=0,1,4 do not
give a 2-cover by the table.

## Inputs, validation, deduplication

All masks are 400-bit integers, bit `l` = line `l` of the tracked W(3,7)
geometry (`w37-m4-local-round6-20261226/geometry.json`; its line order equals
`wplane.build(7)["iso_lines"]`).

| raw pool | file | lines | unique | sha256(gz) |
|---|---|---:|---:|---|
| known | `w37-newtrades-round10/known27480_masks.txt.gz` | 27480 | 27480 | `bf0f4c9a…63472` |
| r9new | `w37-automorphic-switch-round9/output/new_covers_all1670_masks.txt.gz` | 1670 | 1670 | `04da2742…0624b` |
| r10new1670 | `w37-newtrades-round10/new1670_masks.txt.gz` | 1670 | 1670 | `1c839979…9ce86` |
| gen2 | `w37-switch-closure-round10/output/gen2_unique_masks_all.txt.gz` | 11524 | 11524 | `0dfd836a…5683b` |
| r11new | `w37-trade-apply-gen2-round11/output/outside_masks.txt.gz` | 236 | 236 | `846bdff9…fae2` |
| r10out174 | `w37-newtrades-round10/outside174_masks.txt.gz` | 174 | 174 | `a255276e…788ce` |
| r10tradeout | `w37-newtrades-round10/trade_switch_outside_masks.txt.gz` | 162 | 162 | `4f8bc15f…1fdea` |
| r10extra12 | `w37-newtrades-round10/closure_extra_masks.txt.gz` | 12 | 12 | `e158dcdc…e12a6` |
| y0recomb | `w37-y0-recombination-round11/output/all_masks_hex.txt.gz` | 40910 | 40910 | `96eeec8a…959b50` |

(full hashes are in `output/pools.json` / `output/results.json`.)

Observed overlaps / membership:

- `r10new1670 == r9new` (identical 1670 masks).
- `known`, `r9new`, `gen2` are pairwise disjoint; `r11new` is disjoint from all
  three (236 entirely new relative to them).
- `r10tradeout` (162) ⊂ `r10out174` (174): `r10tradeout = 78 gen2 + 12 r11new
  + 72 r10-only`.
- `r10extra12` (12) ⊂ `r10out174`, disjoint from `r10tradeout`: 2 of its masks
  are in `r11new`, the other 10 are r10-only. Thus
  `r10out174 = 78 gen2 + 12 r11new(in tradeout) + 2 r11new(in extra12)
  + 72 r10-only(in tradeout) + 10 r10-only(in extra12) = 174`.
- The parts of `r10out174`, `r10tradeout`, `r10extra12` outside
  `known ∪ r9new ∪ gen2 ∪ r11new` are **82 distinct masks** (72 in the
  trade/outside pools, 10 in `r10extra12`; none are in `y0recomb`).
- `y0recomb` is exactly the universe minus those 82 extra masks.

Disjoint partition of the deduplicated universe (40,992 masks):

| class | count | membership summary |
|---|---:|---|
| known | 27480 | known (+y0recomb) |
| r9new | 1670 | r9new = r10new1670 (+y0recomb) |
| gen2 | 11524 | 11446 gen2-only + 78 also in r10out174/r10tradeout |
| r11new | 236 | 222 only + 12 in r10out174/r10tradeout + 2 in r10out174/r10extra12 |
| r10out_extra | 82 | 72 r10out174/r10tradeout only + 10 r10out174/r10extra12 only |

Every one of the 40,992 masks was re-validated from geometry: bit count 200
and all 400 point loads exactly 4. (`build_pools.py`, 8.5 s.)

## Pair scan

`scan_pairs.c` (gcc `-O3 -march=native -fopenmp`, 16 threads) reads
`output/masks.bin` and computes `popcount((A&B) as 7 uint64 words)` for every
`i<j`. Runtime **1.46 s** for 840,151,536 pairs; the global histogram sums to
exactly `C(40992,2) = 840,151,536`. Raw output: `output/scan_summary.json`,
`output/pairs_sge150.bin` (372,082 records of every pair with s≥150).

Selected global histogram (full histogram in `results.json`, s ranges 0..176):

| s | 0 | 50 | 100 | 149 | 150 | 151 | 160 | 170 | 175 | 176 | 177..200 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pairs | 20496 | 84692 | 33322524 | 48186 | **84692** | 21772 | 7716 | 628 | 130 | 15378 | **0** |

### s = 150 pairs by disjoint source class

| class pair | pairs | class pair | pairs |
|---|---:|---|---:|
| known × known | 78918 | r9new × gen2 | 170 |
| known × r9new | 688 | r9new × r11new | 14 |
| known × gen2 | 4070 | r9new × r10out_extra | 14 |
| known × r11new | 22 | gen2 × gen2 | **540** |
| known × r10out_extra | 148 | gen2 × r11new | 42 |
| r9new × r9new | 34 | gen2 × r10out_extra | 30 |
| r11new × r11new | 0 | r11new × r10out_extra | 0 |
| r10out_extra × r10out_extra | 2 | **total** | **84692** |

The gen2×gen2 count **540** and gen2×r9new count **170** match the previously
reported figures, a first consistency check on the new scanner. Raw-pool pair
counts (with overlapping pools counted via set membership) are in
`output/results.json → s150_intersection_load_check.raw_pool_pair_counts`;
e.g. known×r11new 22, r9new×r11new 14, gen2×r11new 42,
r11new×r10out174 2, r11new×r10tradeout 2, r11new×r11new 0, r11new×y0recomb 78.

## Exact point-load verification of all s = 150 pairs

`verify_candidates.py`: for every one of the 84,692 pairs
`M = A & B` (assert |M|=150) and for each of the 400 points
`load[p] = popcount(M & mask_of_8_lines_through_p)`. Always `sum(load)=1200`.
Signature = sorted `(load, #points)` pairs.

- **190 distinct signatures**, all with ≥2 distinct load values.
- **0 constant signatures, 0 constant-3 pairs.**
- Most common examples (count, signature load:points):
  - 3096: `1:3, 2:78, 3:235, 4:84`
  - 2706: `1:3, 2:72, 3:247, 4:78`
  - 2678: `1:3, 2:81, 3:229, 4:87`
  - 2460: `2:75, 3:250, 4:75`
  - 1560: `0:2, 2:72, 3:248, 4:78`
  - extreme-looking but still nonconstant e.g. `2:100, 3:200, 4:100` (200 points at load3, 200 not).
- Hence `H = A △ B` never has 100 lines of point loads exactly 2. No
  `A\B`/`B\A` (each 50 lines) or intersection yields a 2-cover either.
- The complete signature table and per-class-pair breakdown are in
  `output/candidate_results.json` (the huge `nonconstant_signature_examples`
  field lists one example pair per signature).

`positives.jsonl` would contain, for each hit: A,B, intersection, H=A△B,
A\B, B\A masks in hex; sizes and load histograms of all pieces; verification
of `H` size100/all loads2 and both differences size50/all loads1; exact
2-cover profile; overlap with Y0; direct known1428 membership. It is empty.

## Auxiliary: r11new and s > 176 for smaller trades

Across the whole universe there are **no pairs with s > 176**; max = 176.
Thus no intersection difference of size < 24 can be extracted from any pair
here, including r11new against any pool.

For r11new (236 masks), by disjoint class (from `results.json → r11new_auxiliary`):

| other class | s = 150 | s ≥ 150 | s = 176 | s > 176 |
|---|---:|---:|---:|---:|
| known | 22 | 270 | 2 | 0 |
| r9new | 14 | 200 | 24 | 0 |
| gen2 | 42 | 446 | 214 | 0 |
| r11new self | 0 | 84 | 2 | 0 |
| r10out_extra | 0 | 58 | 40 | 0 |
| **total** | **78** | **1058** | **282** | **0** |

At s=176, `|A\B| = |B\A| = 24` and the two difference sides have the same point
load vector (`4-c_p`), giving an a24 trade witness. Since no pair anywhere has
s>176, no trade with fewer than 24 lines per side can be extracted from any
pair. r11new retains no s=150 pair with itself and none with the r10out-only
extras at s150. The same s176 structure also
appears among old pools (total 15,378 s176 pairs universe-wide); full per-size,
per-class counts s=150..176 are in `candidate_results.json → by_size_by_class_pair`.

## Known1428 reconstruction, profile readiness (for a future positive)

Because no candidate fired, no membership/random Sp transport was actually
needed. The downstream machinery was nevertheless built and self-tested:

- `reconstruct_known1428.py` (adapted from tracked near-split round10 script,
  output redirected to this scratch dir) reconstructs the pseudo-involution
  2-covers from tracked `w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log`:
  **1428 solutions, 1428 unique, all verified** (100 lines, every point load2),
  quotient line ordering identical to wplane. Known profile counts from
  independent `common.py`: **H_A 586, H_B 428, Y0_type 414**. Output
  `output/known1428_masks.json`.
- `selftest_profile.py` applies the candidate profile routine
  `profile_2cover()` to **all 1428** known masks. It reproduces
  **H_A 586 / H_B 428 / Y0_type 414** with the exact known skew histograms
  (`H_A {0:2356,1:1664,2:456,3:72,4:2}`, `H_B {0:2296,1:1744,2:476,3:32,4:2}`,
  `Y0_type {0:2422,1:1592,2:416,3:104,4:16}`), degree histogram `{8:100}`,
  400 adjacent pairs with adjacent common-neighbour `{0:400}`, 4550 skew pairs.
  This matches the independent `common.py` recomputation and verifies the
  profile code will label a known-profile hit correctly. (`output/profile_selftest.json`.)
- For any positive, verification would also record direct membership in these
  1428 masks and overlap_Y0; random Sp transport (e.g. 2400 transvection table)
  was not generated since there was no positive to classify.

## Independent audit of the scan

`audit_scan.py` is pure Python: it re-reads the **original tracked gzip pools**
(not `masks.bin`), recomputes intersections with Python `int.bit_count()`, and
compares against scanner outputs. **All 23 checks OK** (28.2 s,
`output/scan_audit.json`):

| check | pairs recomputed | s=150 | s≥150 | max s |
|---|---:|---:|---:|---:|
| r11new self (full histogram all sizes recorded) | 27,730 | 0 | 84 | 176 |
| r11new × r9new | 394,120 | 14 | 200 | 176 |
| r11new × gen2 | 2,719,664 | 42 | 446 | 176 |
| r11new × known | 6,485,280 | 22 | 270 | 176 |
| r9new self | 1,393,615 | 34 | 1366 | 176 |
| r9new × gen2 | 19,245,080 | 170 | 16504 | 176 |

Pair totals and every s150/s≥150 count match `verify_candidates.py`'s raw-pool
counts exactly. r11new self full histogram also confirms max 176 independently.
Together with the previously reported gen2×gen2 s150=540 / gen2×r9new s150=170
matches, the scanner output is cross-validated on both new pools.

## Scope and limitations

- Finite exact computation over the **40,992 tracked distinct m4 masks only**
  (known27480, r9new1670, gen2 11524, r11new236, plus 82 r10-only extras).
  Not a statement about all possible m4 covers of W(3,7).
- c=3 condition is necessary and sufficient for XOR to be a 2-cover; all
  s150 pairs checked pointwise with zero exceptions. No probabilistic search.
- c=2 intersection route was not brute-forced; excluded because it would
  require an already-split m4 cover, and all catalog m4 covers are unsplit
  (prior established property, per task briefing).
- c=1/s50 intersections, if constant, are 1-covers not 2-covers; not scanned.
- Negative result only: no new 2-cover, no new smaller-than-24 trade; it does
  not rule out other algebraic constructions (e.g. multi-cover combinations
  beyond pair XOR).

## Files / reproduce

Scripts (in `scratch/xor-cover-round12/`):

- `inspect_pools.py` — pool sizes, overlap/membership table, load validation.
- `build_pools.py` — validates all masks and writes `output/masks.bin`,
  `output/masks_hex.txt.gz`, `output/pools.json`.
- `scan_pairs.c` / `scan_pairs.exe` — exhaustive 840M-pair intersection scan.
  Build: `gcc -O3 -march=native -fopenmp -o scan_pairs.exe scan_pairs.c`.
- `reconstruct_known1428.py` — known1428 reconstruction from tracked log.
- `verify_candidates.py` — exact loads for all s150 pairs + positive pipeline.
- `audit_scan.py` — independent pure-Python audit on original gz pools.
- `selftest_profile.py` — profile implementation test on all 1428 known covers.
- `summarize_results.py` — writes final `output/results.json`.

Run from repo root:

```
python scratch/xor-cover-round12/build_pools.py
OMP_NUM_THREADS=16 scratch/xor-cover-round12/scan_pairs.exe scratch/xor-cover-round12/output/masks.bin scratch/xor-cover-round12/output/pairs_sge150.bin > scratch/xor-cover-round12/output/scan_summary.json
python scratch/xor-cover-round12/reconstruct_known1428.py
python scratch/xor-cover-round12/verify_candidates.py
python scratch/xor-cover-round12/audit_scan.py
python scratch/xor-cover-round12/selftest_profile.py
python scratch/xor-cover-round12/summarize_results.py
```

Outputs: `output/results.json` (concise final summary incl. full histogram),
`output/scan_summary.json`, `output/pairs_sge150.bin`,
`output/candidate_results.json`, `output/positives.jsonl` (empty),
`output/known1428_masks.json`, `output/profile_selftest.json`,
`output/scan_audit.json`, `output/pools.json`, `output/masks.bin`,
`output/masks_hex.txt.gz`. Total scratch dir ~8.8 MB (limit 200 MB).
No commits and no tracked edits.
