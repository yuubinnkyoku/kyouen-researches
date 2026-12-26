# REPORT — task-42 intersections, trades and new covers from new1670

Date: 2026-12-26 (Asia/Tokyo). Scope: scratch/newtrades-round10 only; no commits,
no tracked edits. All geometry indexing checked identical to `wplane.build(7)`.

## 1. Catalog reconstruction and mask verification

`build_catalog.py` follows the tracked round9 reconstruction: five closed source
sets plus known48, zero-fixed pair, and invariant witnesses/complements.

| group | raw | closed |
|---|---:|---:|
| known48 (`w37-nonsinger-m4.../cover_analysis.json`) | 48 | 48 |
| p5 (`p5_02_c_covers.tsv.gz`) | 872 | 872 |
| p3_00 (`p3_00_c_covers.tsv.gz`) | 2,683 | 5,366 |
| p3_01 (`p3_01_c_covers.tsv.gz`) | 10,583 | 21,166 |
| B_pseudo (`B_pseudo_milp_covers.tsv.gz`) | 10 | 10 |
| C_outer (`C_outer_milp_covers.tsv.gz`) | 12 | 12 |
| tracked invariant witnesses (4 json present; C witness absent) | 4 | 8 |
| zero-fixed parent + complement | 2 | 2 |

Overlaps: p5_closed ∩ tracked_invariant_closed = 2, B_closed ∩
tracked_invariant_closed = 2. Maximal union = **27,480**; every mask has 200
bits and point load histogram `{4:400}` (`known_verify_bad=0`).

`new_covers_all1670_masks.txt.gz`: 1,670 lines, 1,670 unique masks, zero overlap
with known27480, every mask 200 bits and loads `{4:400}` (`new_verify_bad=0`).

## 2. Pairwise intersection histograms (exact Python int bit_count)

Total pairs: 1,393,615 new-new unordered distinct + 45,891,600 new-known ordered
cross = 47,285,215.

| s | new-new count | new-known count |
|---:|---:|---:|
| 176 | 16 | 1,670 |
| 172 | 2 | 20 |
| 169 | 6 | 0 |
| 168 | 2 | 0 |
| 167 | 0 | 10 |
| 166 | 66 | 0 |
| 165 | 2 | 82 |
| 164 | 0 | 16 |
| 163 | 16 | 0 |
| 162 | 6 | 26 |
| 161 | 74 | 14 |
| 160 | 94 | 24 |
| 150 | 34 | 688 |
| 100 | 61,128 | 1,820,852 |
| 50 | 34 | 688 |
| 24 | 16 | 1,670 |
| 0 | 835 | 0 |

(Full 0..200 histograms are in `hist_scan.json`; counts are symmetric about
s=100. Max is 176 in both, so no s>176 / direct trade side a<24.)

Interpretation of s=176:

- new-known has 1,670 pairs, one per new cover, matching the construction
  `|C ∩ C'| = |C| - |trade side| = 200 - 24 = 176` for the source known cover.
- new-new has 16 pairs at 176, i.e. pairs of distinct new covers differing by
  an a24 trade.
- `gt176_pairs.json` records empty lists for both classes.

## 3. Connected-component trade decomposition

For each pair (C1,C2), P=C1\C2 and N=C2\C1 are disjoint, each size a=200-s, and
have equal point-incidence vectors because both covers load every point 4. The
bipartite line-intersection graph on P∪N has vertices lines and edges when two
lines of opposite sides share a point. Every connected component is itself a
trade: any opposite-side line meeting a point of a component lies in the same
component, so component point loads from both sides are equal. `decompose_high.py`
constructs this graph, BFS-components it, and explicitly verifies for every
component: equal side cardinality, disjointness, and point-incidence vector
equality over all 400 points. It also independently asserts global P,N
incidence equality.

### 3.1 Main threshold s>=150

6,264 records: 1,366 new-new + 4,898 new-known. **Every record has exactly one
connected component** (the partition list contains only single-part tuples).
Counts by trade side size a (one row per observed a; equal to 200-s):

| a | pairs | a | pairs | a | pairs | a | pairs |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 50 | 722 | 49 | 450 | 48 | 614 | 47 | 304 |
| 46 | 212 | 45 | 346 | 44 | 290 | 43 | 626 |
| 42 | 294 | 41 | 260 | 40 | 118 | 39 | 88 |
| 38 | 32 | 37 | 16 | 36 | 16 | 35 | 84 |
| 34 | 66 | 33 | 10 | 32 | 2 | 31 | 6 |
| 28 | 22 | 24 | 1,686 | | | | |

No a=25..27,29,30 pairs. Occurrences a=24 = 1,670 new-known + 16 new-new.
**No component below a=24. No disconnected pair. No intermediate component-
subset switch left the catalog.**

Distinct trade keys use canonical unordered side masks `(min(P,N),max(P,N))`:

| size a | distinct keys |
|---:|---:|
| 24 | 729 |
| 28 | 10 |
| 31 | 2 |
| 32 | 1 |
| 33 | 5 |
| 34 | 29 |
| 35 | 42 |
| 36 | 8 |
| 37 | 7 |
| 38 | 16 |
| 39 | 44 |
| 40 | 59 |
| 41 | 129 |
| 42 | 147 |
| 43 | 313 |
| 44 | 145 |
| 45 | 171 |
| 46 | 106 |
| 47 | 152 |
| 48 | 256 |
| 49 | 225 |
| 50 | 359 |
| **total** | **2,955** |

The two tracked base a24 trade keys (`a24_normalized_hint.json`,
`a24_second_trade.json`) are not literally present among the 729 observed keys.
This only says the observed masks differ from those two representatives at
identity; these trades arise from Sp images in the round9 random walk, and no
claim is made that they are in new Sp orbits. Occurrence counts sum to 6,264.

### 3.2 Sensitivity s=140..149

34,492 additional pairs (862 new-new + 33,630 new-known) were decomposed with
the same verified routine. **Every one is again a single connected component**,
sizes a=51..60:

`a: count` = 51:938, 52:1,436, 53:1,640, 54:2,038, 55:2,526, 56:3,424,
57:3,772, 58:4,368, 59:6,182, 60:8,168. Disconnected/small pairs 0; outside
catalog intermediates 0.

Thus across all **40,756 pairs with s>=140**, every difference is connected;
the minimum component side size encountered anywhere is 24. This is not a
claim about pairs with s<140 or about existence of arbitrary trades.

## 4. Applying discovered trades to the augmented catalog — 162 new covers

Every distinct component trade has verified equal point-incidence sides P,N.
For any m4 cover C with P⊆C and N∩C=∅ (or swapped), C' = C △ (P∪N) is again an
m4 cover: its point load is `4 - load_P + load_N = 4`. `trade_switching.py`
tests all 2,955 trades against all 29,150 covers.

| quantity | value |
|---|---:|
| trades applied | 2,955 |
| applicable events | 12,930 |
| events with known27480 source | 5,038 |
| events with new1670 source | 7,892 |
| events targeting known27480 | 4,990 |
| events targeting new1670 | 7,630 |
| events targeting outside 29,150 | **310** |
| distinct outside-catalog masks | **162** (=81 complement pairs) |

Endpoint events are the original pair witnesses (two per occurrence, ~12,528
occurrences); the excess events show these trade masks also align with
additional covers in the catalog beyond the originating endpoints, which is
what produces the outside targets. Multiple events can produce the same target,
hence 310 events -> 162 distinct masks.

Per trade size (events / targets outside):

| a | events | target outside |
|---:|---:|---:|
| 24 | 3,624 | 252 |
| 28 | 58 | 14 |
| 31 | 26 | 2 |
| 37 | 76 | 4 |
| 40 | 254 | 18 |
| 42 | 594 | 6 |
| 46 | 426 | 2 |
| 50 | 1,484 | 12 |

All other sizes had zero outside targets (but many in-catalog endpoints).
Distinct outside masks by responsible trade size: a24:126, a28:10, a31:2,
a37:4, a40:6, a42:2, a50:12 (sum162).

Independent verification (`verify_trade_switch_outside.py`, separate code path):
reads raw masks, rebuilds geometry and asserts equality with wplane, checks each
trade's side sizes/disjointness/incidence equality, checks source loads4 and
containment/disjointness, computes target point loads directly. Result:
**verified_bad=0; all_loads4=true; all_not_in_catalog=true; complement_closed;
81 complement pairs.** First witness sources: known46, new116.

### 4.1 Profiles, Y0 overlap, splitting

`profile_new162.py` recomputes for each of the 162 masks: 200 lines, load4,
line-collinearity graph 2,400 edges, 24-regular, triangle count and skew
common-neighbour histogram (17,500 nonadjacent pairs). **Triangle correction:**
the first draft used `sum(adj_hist.values())//3 = 2400//3 = 800`, but that sums
counts, not common-neighbour totals. Correct formula
`sum(cn * count[cn] for adjacent pairs)//3` gives **1600 triangles for all162**
(2*2400/3), matching root's independent graph computation (all1600 concurrent
at the 400 points, 4 per point). `new162_profiles.json` was regenerated;
masks/edges/skew histograms were unaffected.

- Distinct skew-CN profiles among 162: **53**.
- 100 covers form **29 profile classes unseen** in tracked known383 U round9
  new-only76; 40 covers match 12 round9 new-only classes; 22 covers match 12
  known-catalog histogram classes.
- Overlap with Y0: min **35**, max **65**, none100. Histogram in
  `new162_profiles.json` (35:1,36:2,37:1,38:4,40:4,41:2,42:6,43:9,44:2,45:3,
  46:8,47:5,48:12,49:13,50:18,51:13,52:12,53:5,54:8,55:3,56:2,57:9,58:6,59:2,
  60:4,62:4,63:1,64:2,65:1).
- Root/lead independently confirmed all162 unique, loads4, direct CaDiCaL
  exactly-2-of-4 split test **162/162 UNSAT, zero split witnesses**.

## 5. Second-generation switching closure — 12 more covers

`closure_switching.py` applies the same 2,955 trades to the 162-cover frontier,
then repeats on newly found covers until saturation.

| wave | frontier | applicable events | outside events | new distinct covers | all from |
|---:|---:|---:|---:|---:|---|
| 1 | 162 | 406 | 16 | **12** | size24 trades (existing trade ids) |
| 2 | 12 | 16 | 0 | 0 | — |

The 12 extras are 6 complement pairs and are independently re-verified by
`verify_closure_extra.py` (same separate reconstruction): 12/12 loads4,
outside known27480 U new1670 U base162, complement-closed. Combined with the
162, `outside174_masks.txt.gz` has **174** masks, closed under complement and
disjoint from the original 29,150 catalog. The extra 12 have not yet been
profiled, Y0-overlap classified, or CaDiCaL split-tested in this task.

An exploratory intersection tail scan of the 162 against known27480, new1670,
and itself (`extra_scan_quick.json`) also found max176 and no s>176; high-pair
counts s>=150 were 474/322/42 respectively, not decomposed and not used for trade
claims. Constant-load tests were not repeated for the new covers.

## 6. Constant point-load scan (original new1670 and Y0)

For two m4 covers, each point has 4+4=8 incidences. If intersection load equals
constant r, summing gives `8|A∩B| = 400r`, hence `|A∩B| = 50r`, r∈{0,1,2,3,4}.
Distinct pairs exclude r=4 (would require identical masks). s=0 is the r=0
complement case. Thus only s∈{50,100,150} require testing. `is_const` checks
every selected line's 8 point increments against r with early rejection and
rollback; since total load is exactly 400r, all counts ≤r implies all equal r.

For constant r, derived point loads:

| r | both=A∩B | neither=comp(A∪B) | A-only/B-only | XOR | comp(XOR) |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 (size50) | 1 (size50) | 3 | 6 (size300) | 2 (size100) = 2-cover |
| 2 | 2 (size100)=2-cover | 2 (size100)=2-cover | 2 | 4 (size200) | 4 (size200) |
| 3 | 3 (size150) | 1 (size50) | 1 | 2 (size100)=2-cover | 6 (size300) |

(m4-m4 pair; all incidence sums check line count times8.)

Tested candidates and hits:

| pair class | s=50 | s=100 | s=150 | constant hits |
|---|---:|---:|---:|---:|
| new-new | 34 | 61,128 | 34 | 0 |
| new-known | 688 | 1,820,852 | 688 | 0 |
| new-Y0 (overlap s=50 only) | 100 | — | — | 0 |
| known-Y0 (overlap s=50 only) | 1,708 | — | — | 0 |
| **total nonzero candidates** | | | | **1,885,232** |

Additionally new-new s=0 has 835 pairs, each asserted to be an exact complement
pair (`m_i xor m_j = FULL`), so constant load0 trivial; new-known s=0 is 0.
No constant intersection hits occurred. Therefore:

- no intersection of two m4 covers in these pair sets is itself a 2-cover or
  3-cover or a spread;
- no XOR / union / complement-XOR derived 2-cover with constant loads;
- for Y0 (verified 100 lines, loads all2), new-Y0 overlap range is **28..72**
  and known-Y0 overlap range **27..73**; s=50 candidates (100 new, 1,708 known)
  are nonconstant, so no fixed-Y0 containment/split and no `C xor Y0` m4 cover
  was produced from original new1670 or known catalog.

This is a finite negative over exactly those checked pairs. It does not assert
non-existence elsewhere, nor does it cover the newly found 162/174 covers.

## 7. Limits and handoff

- All positives are explicit finite witness masks with source cover and trade id;
  root has independently checked the base162. Masks are compactly saved gz.
- 162 (and 12 extras) are **covers outside the tracked known27480 catalog and
  round9 new1670**, not a claim that they are absent from some unenumerated
  symmetric family. 100 of the162 additionally have skew-CN profiles unseen in
  the tracked383 U round976; the extra12 are unprofiled.
- No smaller trade (side <24) was found; direct s>176 absent, and every s>=140
  difference is connected of side≥24. Lower-s differences were not exhaustively
  decomposed.
- Root's split UNSAT verdicts are quoted separately as external verification.
- Scratch cleaned of `__pycache__`, `.npy` intermediates and LIVE partial files;
  total directory <3 MB, well under 200 MB.
