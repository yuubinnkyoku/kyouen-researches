# Round10 — second-generation automorphic trade switching against the augmented m4 catalog

**Bottom line.** Rebuilding the maximal tracked catalog (27,480 masks) from its tracked compressed sources and adjoining the 1,670 round9 new masks gives an augmented, complement-closed source catalog of **29,150 masks**. Eight independent random symplectic walk16 sweeps (seeds 20261227–20261234, 100,000 images each, **800,000 images total**) against that augmented catalog produced **17,112 valid switch events, all independently re-verified**. Of these, **15,360 events** yielded **11,524 distinct new m4 masks = 5,762 complement pairs outside the augmented catalog**, while **1,752 events** rediscovered masks already in the augmented catalog (872 events into known masks, 880 into round9 masks). Round9 masks themselves are switchable sources: 3,350 events (1,284 distinct round9 source covers) were switched from round9 covers. Every pooled new mask was profiled and split-tested individually: **147 exact skew-CN profiles** = 76 profiles already seen in round9, 6 profiles matching known-catalog profiles, and **65 NEW-ONLY profiles (1,510 masks) beyond known383 ∪ round9 76**. **No overlap-Y0 = 100 (or 0) was found**: overlaps of the 11,524 new masks span **27..73** (47 distinct values; canonical members 27..72). **All 11,524 new masks are UNSAT for splitting** under direct CaDiCaL195 exactly-2-of-4 CNF (46.15 s, 8 workers); **0 split witnesses**. Thus the round9 family is not isolated: the same two explicit a24 trades generate a large second generation of new m4 masks, mostly in the round9 profile types, a smaller set in known profile types, and 65 further exact profile classes, but no new 2-cover and no Y0 container.

All work was read-only on tracked files. Only new scratch files under `scratch/switch-closure-round10/` were written (≈24.7 MB total). No commits, no tracked edits. Sample results are lower bounds, not orbit classifications.

## 1. Augmented source catalog and verification

`build_augmented.py` reconstructs the known catalog with the same logic as tracked round9 `catalog_round9.py`, directly from tracked compressed/output files:

| Component | masks |
|---|---:|
| p5 closed (raw 872 already closed) | 872 |
| p3_00 closed (2,683 raw + complements) | 5,366 |
| p3_01 closed (10,583 raw + complements) | 21,166 |
| B_pseudo closed | 10 |
| C_outer closed | 12 |
| **five-source closed union** | **27,426** |
| known48 from NONS cover analysis | 48 |
| zero-fixed parent + complement | 2 |
| tracked_invariant_closed (4 witnesses + complements) | 8, of which 4 add new masks (2 in p5_closed, 2 in B_closed) |
| **known maximal catalog** | **27,480** |

- `known27480_masks.npy`: 27,480 distinct masks, all complement closed.
- Round9 masks loaded from tracked `output/new_covers_all1670_masks.txt.gz`: 1,670 distinct, complement closed. Their set equals the canonical/complement members in tracked `new_covers_canonical835.jsonl.gz` (835 records, SHA-256 rechecked for each canonical member).
- Intersection known ∩ round9 = **0**; augmented union = **29,150** distinct masks, complement closed (`augmented29150_masks.npy`).
- Every one of the 29,150 masks was independently checked from tracked `geometry.json`: 200 isotropic lines, each of the 400 points on exactly 4 chosen lines; bad = 0 (known 27,480 checked in 14.3 s, round9 1,670 in 0.9 s).
- Both tracked a24 trades were re-verified against geometry and the 2,400 symplectic transvections rebuilt (`prep_transvections.py` → `transvections_2400x400.npy`): each side is a 24-line partial spread over 192 points, sides disjoint with equal point incidences, intersection bipartite graph 8-regular and indecomposable. Geometry indexing equals wplane `iso_lines`.

Note: `augmented29150_masks.npy` is sorted numerically, so known and round9 rows are interleaved. Source/target region is therefore classified by mask membership in the known and round9 sets, never by row index.

## 2. Second-generation sweep

`sweep_round10.py`: for each image g (length-16 product of uniformly drawn symplectic transvections applied afresh to both sides of both trades), containment of each image side in an augmented cover is obtained by exact big-int intersections of precomputed per-line incidence bitsets over all 29,150 cover ids; the opposite side's disjointness is tested by mask AND. If `R^g ⊆ C`, `A^g ∩ C = ∅`, then `C' = C XOR (R^g ∪ A^g)` = `(C − R^g) ∪ A^g` (analogously with A/R swapped). Because g is a bijection and both trade sides are partial spreads with equal point incidences, every such switch is a valid m4 cover; this was not assumed but re-verified per event (below).

| seed | samples | walk | events | outside-aug events | new unique masks | → known | → round9 | sources known events | sources round9 events | rate/s |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 20261227 | 100,000 | 16 | 2,158 | 1,954 | 1,898 | 102 | 102 | 1,768 | 390 | 1390.0 |
| 20261228 | 100,000 | 16 | 2,208 | 1,964 | 1,894 | 122 | 122 | 1,744 | 464 | 1255.5 |
| 20261229 | 100,000 | 16 | 2,160 | 1,912 | 1,826 | 124 | 124 | 1,742 | 418 | 1388.6 |
| 20261230 | 100,000 | 16 | 2,160 | 1,928 | 1,848 | 116 | 116 | 1,738 | 422 | 1329.4 |
| 20261231 | 100,000 | 16 | 2,124 | 1,896 | 1,804 | 110 | 118 | 1,716 | 408 | 1467.2 |
| 20261232 | 100,000 | 16 | 2,032 | 1,840 | 1,776 | 96 | 96 | 1,634 | 398 | 1367.2 |
| 20261233 | 100,000 | 16 | 2,094 | 1,898 | 1,804 | 98 | 98 | 1,670 | 424 | 1360.5 |
| 20261234 | 100,000 | 16 | 2,176 | 1,968 | 1,900 | 104 | 104 | 1,750 | 426 | 1355.1 |
| **pooled** | **800,000** | 16 | **17,112** | **15,360** | **11,524 distinct** | **872** | **880** | **13,762** | **3,350** | — |

(A small `bench2k` 2,000-sample benchmark was used only to debug region labelling; it is excluded from all pooled numbers. Raw per-seed files are `result_gen2_s*.json`, `hits_gen2_s*.jsonl`, `new_unique_gen2_s*.txt`.)

### Independent event verification (`analyze_round10.py`)

All 17,112 events were re-derived from the tracked trades, geometry and stored transvection sequence: **17,112 verified, 0 bad**. For every event the verifier confirms: each mapped trade side is a 24-line partial spread and the two sides have equal point incidences; the source cover C is a valid m4 cover in the augmented catalog; removed and added image sides are respectively contained in / disjoint from C; `C' = (C & ~removed) | added` equals the stored mask; C' has 200 lines and loads `{4:400}`; region labels / augmented ids match membership in the rebuilt catalogs.

Pooled statistics:

| Statistic | Value |
|---|---:|
| random images g | 800,000 |
| valid switch events | **17,112** |
| events with C' outside augmented (second-generation new) | **15,360** |
| events with C' already in augmented (rediscoveries) | **1,752** |
| — into known catalog | 872 events, 544 distinct known masks |
| — into round9 new catalog | 880 events, 692 distinct round9 masks |
| distinct augmented rediscovered masks | **1,236** (544 known + 692 round9) |
| **distinct new-gen2 masks outside augmented** | **11,524 = 5,762 complement pairs** |
| new masks whose complement is also new | 11,524 / 11,524 |
| new masks seen in >1 of the 8 seeds | 2,850 |
| distinct augmented source covers switched | **2,790 known** (of 27,480), **1,284 round9** (of 1,670) |

Event breakdown:

- by trade: a24_first **10,650**, a24_second **6,462**.
- by orientation: `R_in_C` **8,556**, `A_in_C` **8,556** (exact complement pairing).
- by key: R1 **5,325**, A1 **5,325**, R2 **3,231**, A2 **3,231**.
- by source region → target region:
  - known → outside augmented: **12,890**
  - known → round9: **872**
  - round9 → known: **872**
  - round9 → outside augmented: **2,470**
  - round9 → round9: **8**
- new-mask event multiplicity (events outside augmented): 8,312 masks once, 2,674 twice, 466 three times, 58 four times, 14 five times (total 15,360 events).

So switching round9 new covers contributes 2,470 events to further new masks outside augmented, and known/round9 sources also return masks already in the union: the operation is not a one-way injection. In particular round9 masks are rediscovered from known sources (872 events) and from round9 sources (8 events), while round9 sources produce known masks (872 events).

### First canonical pair0 witness (seed 20261227, sample 62,867)

- New mask (`canonical_hex`, class 23, overlap_Y0=52; complement class 22, overlap_Y0=48):
  `0xe1f41b6bd34464d256f27255a2693656b6878662c2e5fc234636a3c378f2646234ed3ccaa4cc0fc5d364b1f2b9abd0df1b4`
- Event: trade first a24, orientation `R_in_C`, key `R1`, source region **round9**, source cover
  `0x269650f6bd34464d856bab2558a693356b6a5874263a5ee23169633c37c72706236697ccaa4c60fc5d35591f2b9abd0df1b4`,
  g transvection sequence `[1227,656,2210,186,2355,1908,605,1664,1043,1126,1262,764,31,1274,1704,263]`.
  This is a genuine second-generation switch: a round9-created cover is used as source to reach a mask outside known27,480 ∪ round9 1,670.

## 3. Exact graph profiles of all 11,524 gen2 masks

`profile_round10.py` computed, from first principles for **every mask separately** (both complement members, no complement-invariance assumption): 200 selected isotropic lines, loads `{4:400}`, line-collinearity graph on the 200 selected lines (adjacent iff share a point): **2,400 edges, 24-regular, 1,600 triangles, adjacent common-neighbour histogram exactly `{2:2400}`**, exact adjacent and skew common-neighbour histograms over all 17,500 skew pairs (bitmask definition identical to tracked round9 `compare_known_profiles.py`; self-test on tracked canonical pair0 reproduction matches stored canonical histogram and overlap). Profiles are compared as exact integer multisets:

- known reference: tracked round9 `profile_comparison.json` `known_profile_counts`: **383 profiles, 27,480 masks**;
- round9 reference: tracked `new_profiles_not_in_known_catalog`: **76 profiles, 1,670 masks**;
- these two reference sets are disjoint.

**Result: the 11,524 gen2 masks have 147 distinct exact skew-CN profiles.**

| Gen2 profile class status | profiles | masks | complement pairs |
|---|---:|---:|---:|
| matches one of round9's 76 profiles | **76** | **9,960** | 4,980 |
| matches one of known catalog's 383 profiles | **6** | **54** | 27 |
| **NEW-ONLY vs known383 ∪ round9 76** | **65** | **1,510** | **755** |
| **total** | **147** | **11,524** | **5,762** |

- All 76 round9 profile types reappear among gen2 masks; no profile outside the union of known383 and round976 except the 65 new-only classes.
- The 65 truly new profile classes cover 1,510 masks (13.1% of gen2 masks); each profile is absent from every profiled known catalog cover and every round9 cover, hence these masks are not isomorphic to any cover in those profiled sets. The union of profiled exact types is now at least **383 + 76 + 65 = 524** classes.
- The 6 known-profile matches: class 99 (20 gen2 masks; known count 80), class 100 (20; known 80), class 137 (4; known 56), class 138 (4; known 56), class 141 (3; known 48), class 142 (3; known 48). These 54 masks are outside the known catalog by construction; having the same skew histogram as some known covers does not make them catalog members nor prove isomorphism. They are not new profile classes.
- Largest NEW-ONLY classes: class 22 (105 masks; 53 canonical/52 complement), class 23 (105; 52/53), class 50 (65; 16/49), class 51 (65; 49/16), class 56 (63; 16/47), class 57 (63; 47/16), class 60 (59; 28/31), class 61 (59; 31/28), class 80 (46; 23/23), class 81/82 (42 each), etc. Full list with exact histograms, canonical/complement member counts, known/round9 counts, examples and example overlapY0 is in `profile_gen2_summary.json`; per-mask profiles are in `gen2_profiles_all.jsonl.gz`; all 5,762 complement pairs with both member profiles/overlaps are in `gen2_canonical_pairs.jsonl.gz`.
- **Complement nuance:** the skew-CN profile is **not invariant under complement in general**. On tracked round9 canonical pair0, the canonical member's profile equals the stored canonical gzip histogram (`{0:329,1:1936,2:4730,3:5150,4:3576,5:1431,6:341,7:7}`), while its complement has `{0:357,1:1848,2:4805,3:5186,4:3472,5:1509,6:310,7:13}` (both are among round9's 76 classes; round9 class counts include odd sizes). Thus statements that complements preserve this profile or that classes pair up exactly are not valid; every mask was profiled individually here. In gen2, both members of each of the 5,762 pairs still fall in the same status bucket (755 pairs both NEW-ONLY, 4,980 both round9-profile, 27 both known-profile), although the two members often occupy different class ids.

### Overlap with Y0

All 11,524 masks: `|C ∩ Y0|` has **min 27, max 73**, 47 distinct integer values, distribution symmetric about 50 in the tails:
`27:2, 28:2, 29:4, 30:8, 31:7, 32:6, 33:18, 34:25, 35:42, 36:59, 37:93, 38:146, 39:159, 40:213, 41:250, 42:344, 43:391, 44:490, 45:524, 46:593, 47:652, 48:661, 49:711, 50:724, 51:711, 52:661, 53:652, 54:593, 55:524, 56:490, 57:391, 58:344, 59:250, 60:213, 61:159, 62:146, 63:93, 64:59, 65:42, 66:25, 67:18, 68:6, 69:7, 70:8, 71:4, 72:2, 73:2`.
Canonical members (5,762 numeric-min representatives): min 27, max 72, 44 distinct values.

- **count overlap_Y0 = 100: 0. count overlap_Y0 = 0: 0.** No gen2 cover contains Y0 (and none is disjoint from Y0).
- Highest: two masks at overlap 73 (`0xd47a1ad6…`, `0x944d6876…`); eight masks at ≥72. Lowest: two at 27. Full histograms and top/bottom lists are in `profile_gen2_summary.json` → `overlap_Y0`.

## 4. Split test: all 11,524 masks UNSAT

`split_round10.py`: for each mask, 200 Boolean variables x_L for the selected lines; for each of the 400 points its four selected lines a,b,c,d get the direct exactly-two-of-four CNF: at-least-2 clauses `(a∨b∨c),(a∨b∨d),(a∨c∨d),(b∨c∨d)` and at-most-2 clauses `(¬a∨¬b∨¬c),(¬a∨¬b∨¬d),(¬a∨¬c∨¬d),(¬b∨¬c∨¬d)` — 200 variables, 3,200 clauses. Solved with pysat **Cadical195** (no conflict budget; full solve), 8 worker processes.

| tested | SAT | UNSAT | split witnesses | elapsed |
|---:|---:|---:|---:|---:|
| **11,524** | **0** | **11,524** | **0** | 46.15 s |

Both members of all 5,762 complement pairs were tested individually. A SAT model would have been decoded as the true-variable lines X (100 lines) and verified geometrically as a 2-cover with complement C\X a 2-cover; no SAT model occurred, so there are no split witnesses and no new 2-cover from this pool. Root's independent earlier test of seed 20261228's 1,894 new masks (also UNSAT) is a subset of this pooled result. `split_gen2_result.json` records all 11,524 UNSAT mask hexes; `split_gen2.log` records progress.

## 5. Files in `scratch/switch-closure-round10/`

Compact deliverables:

- `gen2_canonical_pairs.jsonl.gz` — **5,762 records**, one per complement pair: canonical (numeric min) hex + complement hex, SHA-256(400-bit little-endian), canonical 200 lines, point load hist, graph edge/degree/triangle and exact adjacent/skew CN histograms, canonical and complement profile class ids/statuses, both overlap_Y0 values, seed list. (Canonical member lines only; complement lines are its 400-bit complement.)
- `gen2_unique_masks_all.txt.gz` — all **11,524** new gen2 masks, hex one per line; uncompressed `new_gen2_all_unique_masks.txt` also present for tools.
- `gen2_profiles_all.jsonl.gz` — per-mask compact profile record (mask, skew_hist, adjacent_hist, overlap_Y0, class id).
- `gen2_all_verified_events.jsonl.gz` — all 17,112 verified events with source/target hex, regions, transvection sequence.
- `profile_gen2_summary.json` — 147 classes with status/counts/hists, new-only65, overlap statistics, reference counts.
- `analysis_gen2.json` — pooled verified statistics, per-seed table, pair matrix.
- `split_gen2_result.json` — tested/sat/unsat/splits and full UNSAT mask list; `split_gen2.log`.
- `catalog_stats.json`, `trades_verified_round9.json` — catalog construction and trade verification.

Code (all new, read-only on tracked; reproducible from repo root with `$env:PYTHONDONTWRITEBYTECODE='1'`):

- `build_augmented.py` — rebuild known27,480 from tracked compressed sources, load/verify round9 1,670, write augmented arrays.
- `prep_transvections.py` — copy of tracked round9 prep logic; verifies trades and builds `transvections_2400x400.npy`.
- `sweep_round10.py` — augmented fast sweep; writes per-seed `hits_*.jsonl`, `result_*.json`, `new_unique_*.txt`.
- `analyze_round10.py` — independent verification/aggregation of all events.
- `profile_round10.py` — exact per-mask graph profiles, comparison and compact gz outputs.
- `split_round10.py` — direct exactly-2-of-4 CaDiCaL195 split test.

Raw intermediates retained (small): `known27480_masks.npy` (1.5 MB), `new1670_masks.npy` (94 KB), `augmented29150_masks.npy` (1.6 MB), `transvections_2400x400.npy` (1.9 MB), per-seed `hits_gen2_*.jsonl` (≈6.5 MB total), `result_gen2_*.json`, `new_unique_gen2_*.txt`, logs. `bench2k.*` is the excluded benchmark. Total directory ≈24.7 MB (<200 MB). No tracked files were modified.

## 6. Limits / honest scope

- **Random sample only.** 800,000 images from walk length 16 with one fixed generator (seed per sweep) cover a tiny fraction of Sp(4,7) / of the possible switch closures. Counts 11,524 masks / 147 profiles / 65 new-only profiles are lower bounds from this sample, not an exhaustive orbit or closure classification. Multiplicity and seed overlap show sampling has not saturated (2,850 new masks recurred across seeds), so further images would likely add more masks.
- Only the two tracked explicit a24 trades were used (both orientations of both). Other trades, other walks/lengths or inverse constructions were not explored. Identity applicability was not re-run for augmented sources; random results stand alone.
- **No asymmetry / trivial-stabilizer claim** is made here. Profiles are coarse invariants: unequal skew histograms prove non-isomorphism to profiled covers, but equal histograms (including the 6 known-profile matches and the round9-profile matches) do not prove isomorphism. Whether any gen2 mask is asymmetric requires separate graph-automorphism work.
- **No Y0 containment and no split** was found in this sample; overlap 73 is the observed maximum. Absence here is bounded to the tested masks and does not decide fixed-Y0 extendability globally.
- Rediscovery counts are relative to our rebuilt known27,480 set (same count as round9) plus tracked round9 1,670; unknown covers outside this union are not classifiable as rediscoveries.
- Complement profile non-invariance noted above is a correction to round9's descriptive wording; it does not change round9 mask counts or UNSAT results. Known383 counts are reused from tracked root profile audit, not recomputed here.
