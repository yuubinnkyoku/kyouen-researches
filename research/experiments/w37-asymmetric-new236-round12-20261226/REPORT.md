# asym-new236-round12 — exact automorphism census of the 236 round11 newly added m4 covers

## 0. Bottom line

All **236 masks** in tracked
`w37-trade-apply-gen2-round11-20261226/output/outside_masks.txt.gz` (118 complement
pairs) were classified **completely and exhaustively on both graphs** — the 200-vertex
line-collinearity graph (adjacent = isotropic lines intersect) and the 600-vertex coloured
bipartite line–point incidence graph (200 line vertices colour 0 degree 8, 400 point
vertices colour 1 degree 4). No cap was hit, no row timed out, and no row is incomplete.

| exact Aut order | masks | complement pairs | line graph | coloured bip graph |
|---:|---:|---:|---:|---:|
| 1 (trivial stabiliser) | **136** | 68 | 136 | 136 |
| 2 | 72 | 36 | 72 | 72 |
| 4 | 26 | 13 | 26 | 26 |
| 24 | 2 | 1 | 2 | 2 |
| **total** | **236** | **118** | **236** | **236** |

* line vs bipartite order agreement: **236/236** masks; complete on both graphs **236/236**.
* all **118/118 complement pairs** have the same order on both members and both graphs:
  `1+1:68, 2+2:36, 4+4:13, 24+24:1`; mismatched/incomplete pairs: none.
* **Trivial stabiliser = 136 masks = 68 pairs.** Every one of them lies in six round11
  histogram classes that map to **six already-trivial classes among the prior 24 gen2
  trivial classes**. Hence **0 new trivial/asymmetric profile classes** beyond the prior 24.
  No trivial mask occurs in extra12-only, known383, round9-profile, or a previously
  non-trivial gen2 profile class.
* **136 new explicit asymmetric covers** are added to the tested tally (of which 134 are
  brand-new beyond all prior explicit covers and 2 rediscover pair55 from round10 base162).
  Updated tally over disjoint tested sets: `164 + 1646 + 136 = 1946` trivial masks
  (`82 + 823 + 68 = 973` pairs).
* **New exact order 24:** the two brand-new222 masks in known383 histogram classes `34,35`
  (one complement pair) have exact Aut order **24** on both graphs — larger than the prior
  round9 maximum 4 and gen2 maximum 8 in this census series. Both are proper, non-trivial,
  unsplit-agnostic explicit covers; no trivial class arises from them.

## 1. Inputs and audit

Source (read-only tracked): `research/experiments/w37-trade-apply-gen2-round11-20261226/`

* `output/outside_masks.txt.gz` — 236 hex masks (input order preserved as idx 0..235).
* `output/outside_targets.jsonl.gz` — complement, overlap_Y0, base162/extra12 flags.
* `output/profiles_new.jsonl.gz`, `output/profile_summary.json` — exact skew-CN profiles,
  round11 histogram-class ids and statuses.

Round12 input audit (`prep_new236.py`, all passed):

* 236 distinct masks; every mask is 200 distinct isotropic lines of W(3,7) with every one
  of the 400 points on exactly 4 selected lines (`common.check_cover`), i.e. exact m4 cover.
* 118 complement pairs, both members present; `overlap_Y0(mask)+overlap_Y0(complement)=100`
  for all 118 pairs; canonical = integer-smaller member, `pair_id` orders pairs by canonical
  integer. Complement closure verified.
* The round11 status buckets reproduced exactly:
  `gen2_new_only65_profile 174`, `round9_76_profile 48`, `extra12_only_profile 12`,
  `known383_profile 2`; 36 distinct histogram classes; no unseen profile class.
* Membership flags from tracked outside targets: **222 brand-new** beyond all prior explicit
  covers (known27,480 ∪ round9new1,670 ∪ gen2new11,524 ∪ base162 ∪ extra12),
  12 rediscoveries of base162 masks, 2 rediscoveries of extra12 masks (pair106, idx106/129).

## 2. Exact results by tracked status

Orders (line = bip in every row):

| round11 status | masks | classes | line Aut orders | trivial masks | trivial classes |
|---|---:|---:|---|---:|---|
| `gen2_new_only65_profile` | 174 | 22 | `{1:136, 2:36, 4:2}` | 136 | 0,1,15,17,26,28 |
| `round9_76_profile` | 48 | 10 | `{2:24, 4:24}` | 0 | — |
| `extra12_only_profile` | 12 | 2 | `{2:12}` | 0 | — |
| `known383_profile` | 2 | 2 | `{24:2}` | 0 | — |
| **all** | **236** | **36** | `{1:136, 2:72, 4:26, 24:2}` | **136** | six already-trivial classes |

Brand-new222 vs rediscovered14:

| subgroup | masks | orders | trivial masks | pairs touched |
|---|---:|---|---:|---:|
| brand-new222 | 222 | `{1:134, 2:60, 4:26, 24:2}` | 134 (=67 complete pairs) | 67 |
| rediscovered14 (base162 12 + extra12 2) | 14 | `{1:2, 2:12}` | 2 (=pair55 both members, base162) | 1 |
| all | 236 | `{1:136, 2:72, 4:26, 24:2}` | 136 | 68 |

Brand-new222 detail: gen2-new-only164 → `{1:134, 2:28, 4:2}`; round9-profile46 →
`{2:22, 4:24}`; extra12-only10 → all order2; known-profile2 → both order24.
Non-brand-new detail: pair55 (idx55/180, gen2-new-only classes28/26) is a trivial base162
rediscovery; pair106 (idx106/129, extra12 classes4/5) is an order2 extra12 rediscovery;
other ten base162 rediscoveries are order2.

Search-tree nodes: identical line vs bip on all 236/236 rows; all 201 except idx18,102
(order4, nodes205 each) and idx62,63 (order2, nodes203 each). Total C run wall 4.55 s on
12 threads, failures 0, `cpu_elapsed` max 0.477 s per mask.

## 3. All 36 round11 histogram classes

`prior gen2` gives the exact skew-CN histogram match in the tracked gen2 census (147
classes), its tracked gen2 order distribution and tracked gen2 trivial count/total.
`—` means the histogram did not occur among gen2 masks (extra12-only or known383).

| r11 cls | masks | status | prior gen2 class (order; trivial/total) | round11 orders | trivial |
|---:|---:|---|---|---|---:|
| 0 | 65 | gen2_new_only65_profile | 22 (1:105; 105/105) | 1:65 | 65 |
| 1 | 65 | gen2_new_only65_profile | 23 (1:105; 105/105) | 1:65 | 65 |
| 2 | 12 | round9_76_profile | 36 (4:94; 0/94) | 4:12 | 0 |
| 3 | 12 | round9_76_profile | 37 (4:94; 0/94) | 4:12 | 0 |
| 4 | 6 | extra12_only_profile | — | 2:6 | 0 |
| 5 | 6 | extra12_only_profile | — | 2:6 | 0 |
| 6 | 6 | gen2_new_only65_profile | 113 (2:12; 0/12) | 2:6 | 0 |
| 7 | 6 | gen2_new_only65_profile | 114 (2:12; 0/12) | 2:6 | 0 |
| 8 | 5 | round9_76_profile | 6 (2:264; 0/264) | 2:5 | 0 |
| 9 | 5 | round9_76_profile | 7 (2:264; 0/264) | 2:5 | 0 |
| 10 | 4 | round9_76_profile | 0 (2:736; 0/736) | 2:4 | 0 |
| 11 | 4 | round9_76_profile | 1 (2:736; 0/736) | 2:4 | 0 |
| 12 | 4 | gen2_new_only65_profile | 139 (2:4; 0/4) | 2:4 | 0 |
| 13 | 4 | gen2_new_only65_profile | 140 (2:4; 0/4) | 2:4 | 0 |
| 14 | 2 | gen2_new_only65_profile | 97 (2:25; 0/25) | 2:2 | 0 |
| 15 | 2 | gen2_new_only65_profile | 125 (1:8; 8/8) | 1:2 | 2 |
| 16 | 2 | gen2_new_only65_profile | 109 (2:14; 0/14) | 2:2 | 0 |
| 17 | 2 | gen2_new_only65_profile | 126 (1:8; 8/8) | 1:2 | 2 |
| 18 | 2 | gen2_new_only65_profile | 98 (2:25; 0/25) | 2:2 | 0 |
| 19 | 2 | gen2_new_only65_profile | 127 (2:7; 0/7) | 2:2 | 0 |
| 20 | 2 | gen2_new_only65_profile | 110 (2:14; 0/14) | 2:2 | 0 |
| 21 | 2 | round9_76_profile | 52 (2:65; 0/65) | 2:2 | 0 |
| 22 | 2 | gen2_new_only65_profile | 128 (2:7; 0/7) | 2:2 | 0 |
| 23 | 2 | round9_76_profile | 53 (2:65; 0/65) | 2:2 | 0 |
| 24 | 1 | gen2_new_only65_profile | 93 (2:32; 0/32) | 2:1 | 0 |
| 25 | 1 | gen2_new_only65_profile | 81 (4:42; 0/42) | 4:1 | 0 |
| 26 | 1 | gen2_new_only65_profile | 56 (1:63; 63/63) | 1:1 | 1 |
| 27 | 1 | gen2_new_only65_profile | 82 (4:42; 0/42) | 4:1 | 0 |
| 28 | 1 | gen2_new_only65_profile | 57 (1:63; 63/63) | 1:1 | 1 |
| 29 | 1 | gen2_new_only65_profile | 94 (2:32; 0/32) | 2:1 | 0 |
| 30 | 1 | gen2_new_only65_profile | 101 (2:19; 0/19) | 2:1 | 0 |
| 31 | 1 | round9_76_profile | 26 (2:101; 0/101) | 2:1 | 0 |
| 32 | 1 | round9_76_profile | 27 (2:101; 0/101) | 2:1 | 0 |
| 33 | 1 | gen2_new_only65_profile | 102 (2:19; 0/19) | 2:1 | 0 |
| 34 | 1 | known383_profile | — | 24:1 | 0 |
| 35 | 1 | known383_profile | — | 24:1 | 0 |

Observations:

* **36/36 round11 classes are homogeneous** in exact order on both graphs.
* The **32 classes matching a gen2 class all have the same order as that prior gen2 class**
  (32/32). The remaining four were not in the gen2 147: extra12-only classes4,5 have
  order2; known383 classes34,35 have order24. In particular order24 is not a contradiction
  to gen2 homogeneity — those histograms were absent from gen2.
* Trivial classes are exactly the six already-trivial classes `{22,23,125,126,56,57}`
  among the prior gen2 24. All other 30 classes have exact order >1 on every member.

## 4. Trivial stabiliser, complement pairing and new-class question

Trivial round11 classes and their structure:

| r11 classes | prior gen2 classes | trivial masks per r11 class | total masks | complete pairs | pair ids |
|---|---|---|---:|---:|---|
| 0 ↔ 1 | 22 ↔ 23 | 65 + 65 | 130 | 65 | all pairs whose indices fall in these two classes |
| 15 ↔ 17 | 125 ↔ 126 | 2 + 2 | 4 | 2 | pair14 (idx14 canonical class17, idx168 complement class15); pair67 |
| 26 ↔ 28 | 56 ↔ 57 | 1 + 1 | 2 | 1 | pair55 (idx55 canonical class28, idx180 complement class26) |
| **total** | **six classes** | **136 masks** | **136** | **68** | full list in `witnesses/index.json → trivial_pair_ids` |

* For every trivial pair **both** complement members are trivial (`68/68`); each class pair
  above swaps classes under complementation (e.g. cls0 canonical31/complement34, cls1
  canonical34/complement31).
* `overlap_Y0` of the 136 trivial masks spans **33..67** (none 0, none 100); full histogram
  in `census_summary.json → trivial_overlapY0`.
* Membership: **134 brand-new** (67 complete pairs) + **2 base162 rediscoveries** (pair55);
  0 extra12 rediscoveries. Both pair55 members are trivial; this pair was not in round9 or
  gen2, so it was not in the prior 1,810 asymmetric count.
* **Answer to the new-class question:** no trivial masks lie in extra12-only (classes4,5
  all order2), known383 (classes34,35 both order24), round9-profile non-trivial classes, or
  previously non-trivial gen2 classes. Therefore the round11 additions give **new explicit
  asymmetric covers but no new asymmetric profile class beyond the prior 24 gen2 trivial
  classes**. The trivial-histogram-class set is unchanged at 24.
* These are exact graph Aut counts on both graphs. Identity-only count1 on both graphs
  certifies trivial setwise stabiliser in `Aut(W(3,7))`; conversely order>1 is an exact
  graph Aut order and an upper bound for the geometric stabiliser.

### Witnesses

* `trivial_new236_hex.txt` — all 136 trivial mask hexes, idx order.
* `trivial_new236_aut.jsonl.gz` — all 136 with hex, SHA-256, class/prior class, status,
  overlap, flags, explicit 200 lines and both C Aut records.
* `witnesses/class{00,01,15,17,26,28}.json` — one representative per each of the six
  trivial round11 histogram classes, with mask, SHA-256, lines, both Aut records, prior
  gen2 class mapping and direct tracked-Python result. Representatives:
  idx0 (cls0, canonical, ov42, pair0), idx4 (cls1, canonical, ov53, pair4),
  idx168 (cls15, complement, ov42, pair67), idx14 (cls17, canonical, ov52, pair14),
  idx180 (cls26, complement, ov54, pair55), idx55 (cls28, canonical, ov46, pair55).
  All six were directly enumerated by tracked Python IR: identity only, count1,
  `complete=true`, nodes201 on both graphs. `witnesses/index.json` records this and the
  note that none is a new trivial profile class.

## 5. Notable exact order 24 pair (known383 profiles)

Both graphs exhaustively report count24, complete, nodes201 for both members of pair42:

* canonical idx42 `0x3abb896d4e22ba67386f43984f66f115d15531de3c167b8612f653e83cb38717959a4b523aa8fe435e7054564c92c54e0b87`
  (r11 class34, overlap_Y0 55);
* complement idx193 `0xc5447692b1dd4598c790bc67b0990eea2eaace21c3e98479ed09ac17c34c78e86a65b4adc55701bca18faba9b36d3ab1f478`
  (r11 class35, overlap_Y0 45).

Both are among the brand-new222 explicit covers and match known383 skew-CN histograms
(not masks in gen2/r9/known). Order24 exceeds the prior maximum exact graph Aut order seen
in round9 (4) and gen2 (8). The exact group structure/geometric collineation content of
these graph automorphisms was not investigated; no asymmetric claim is attached to them.

## 6. Independent validation of port, input format and results

1. **Same-source integrity.** Scratch `ir_aut.c` and `common.py` are verbatim copies of the
   tracked round11 files; SHA-256 equal (C `F4BBD8B5…A472A0F`, common `75C6857F…EBE2595`).
2. **C against known tracked masks (25 held-out gen2 masks).** `prep_new236.py` rebuilt
   `tasks_validation.bin` from tracked `census_gen2_all.tsv` /
   `results/c_gen2_all.jsonl`, picking 5 masks of each exact order 1,2,4,6,8 across gen2
   indices (including rows with nodes203,209). A fresh gcc build of scratch `ir_aut.exe`
   run on this freshly prepared binary agreed with the tracked gen2 C reference on
   **25/25 masks** for count, complete flag and search-tree nodes on **both** graphs
   (`results/validation_vs_tracked_gen2.tsv`, `results/c_validation.jsonl`; C wall0.63 s).
   This confirms compiled-port behaviour and binary/geometry input format on known
   non-trivial and trivial orders.
3. **Tracked Python custom IR on a deterministic sample of the new236.**
   `verify_python_sample.py` copied the tracked Python enumerator verbatim (`common.py`)
   and ran it on both graphs for **one representative of every (round11 class, C order)**:
   **36 masks = all 36 classes**, covering every observed order 1,2,4,24 and all four status
   buckets (canonical preferred). Result: **36/36 exact agreement with C on count, complete
   flag and search-tree nodes on both graphs**, Python all complete, orders
   `{1,2,4,24}`; 19.02 s wall on 12 workers, cap64 (`results/python_sample.jsonl`,
   `results/python_sample.log`). This independently confirms every trivial class result
   and every nontrivial class order, including both order24 members.
4. **Witness direct confirmation.** The six trivial-class representatives are within that
   Python sample (rows idx0,4,168,14,180,55); all identity-only count1 nodes201 both graphs.

## 7. Updated asymmetric tally

| tested disjoint explicit set | trivial masks | pairs | trivial profile classes |
|---|---:|---:|---|
| round9 new1,670 (tracked round10 census) | 164 | 82 | 10 (round9 classes) |
| gen2 new11,524 (tracked round11 census) | 1646 | 823 | 24 gen2 classes (14 NEW-ONLY + 10 round9-profile match) |
| **round11 outside new236 (this run)** | **136** | **68** | six of the existing24; **+0 new** |
| **total** | **1946** | **973** | gen2 trivial class count unchanged at24 |

The three mask sets are disjoint by construction (outside masks are outside known ∪ round9
∪ gen2). 134 of the136 additions are brand-new covers beyond all prior explicit sets; the
other2 rediscover round10 base162 pair55. Other base162 and extra12 masks outside these236
were not Aut-classified in this task and are not included in the total beyond the new236
intersection (14 masks: 12 base162 incl. pair55 trivial, 2 extra12 order2).

## 8. Limits / honest scope

* This is an exact census of exactly the 236 tracked masks and their 118 complement pairs;
  it is not an orbit or graph-isomorphism classification.
* "Profile class" means exact skew-CN histogram class from tracked round11 profiling;
  matching histograms is an invariant test, not an isomorphism proof. Homogeneity of exact
  Aut order is empirical on all attached masks: 36/36 classes homogeneous here, and 32/32
  gen2-matched classes agree with the prior gen2 class order.
* Exact Aut orders are graph automorphism group orders on the line graph and on the
  coloured bipartite incidence graph. Each is an upper bound for the geometric setwise
  stabiliser in `Aut(W(3,7))`; trivial on both proves geometric triviality. For the
  nontrivial orders 2,4,24 we make no claim that every graph automorphism is induced by a
  collineation.
* No splitting, Y0-container, trade or new-profile search was performed; Y0 overlaps are
  reported from tracked data. Order24 is a new exact order in this asymmetric census
  series only; no claim about untracked catalogs.
* Scratch-only under `scratch/asym-new236-round12/` (~0.7 MB); no commits, no tracked edits.

## 9. Reproduce / files

```
python scratch/asym-new236-round12/prep_new236.py
gcc -O3 -march=native -fopenmp -o scratch/asym-new236-round12/ir_aut.exe scratch/asym-new236-round12/ir_aut.c
scratch/asym-new236-round12/ir_aut.exe scratch/asym-new236-round12/geometry.txt scratch/asym-new236-round12/tasks_new236.bin scratch/asym-new236-round12/results/c_new236.jsonl 12 64
scratch/asym-new236-round12/ir_aut.exe scratch/asym-new236-round12/geometry.txt scratch/asym-new236-round12/tasks_validation.bin scratch/asym-new236-round12/results/c_validation.jsonl 8 64
python scratch/asym-new236-round12/verify_python_sample.py --procs 12 --cap 64
python scratch/asym-new236-round12/summarize.py
```

| artifact | content |
|---|---|
| `census_summary.json` | authoritative totals, by-status, 36 per-class records, trivial pair ids, order24 detail, validation, updated asym tally, limits |
| `results/census_new236.tsv` | 236 rows: idx,pair,member,hex,SHA-256,class,status,prior gen2 class/order,overlap,line/bip count+complete+nodes,trivial,flags,skew hist |
| `trivial_new236_hex.txt`, `trivial_new236_aut.jsonl.gz` | 136 trivial hexes; full compact records with lines and both Aut records |
| `witnesses/index.json`, `witnesses/class*.json` | six new round11 representatives mapped to already-trivial prior gen2 classes |
| `results/c_new236.jsonl`, `results/run_new236.log` | raw C census and log |
| `results/python_sample.jsonl`, `results/python_sample.log` | tracked Python 36-mask cross-engine results |
| `results/validation_vs_tracked_gen2.tsv`, `results/c_validation.jsonl`, `results/run_validation.log` | 25-mask C validation vs tracked reference |
| `prep_new236.py`, `verify_python_sample.py`, `summarize.py`, `ir_aut.c`, `common.py` | all code; C and common are verbatim tracked copies |
| `geometry.txt`, `tasks_new236.bin`, `tasks_validation.bin`, `meta_*.tsv`, `pairs_new236.json` | prepared inputs, metadata and canonical/complement pairing |
