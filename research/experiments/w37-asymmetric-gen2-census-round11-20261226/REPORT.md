# asym-gen2-round11 — exact automorphism census of all 11,524 second-generation m4 covers

**Bottom line.** All **11,524 gen2 masks** (5,762 complement pairs, tracked `w37-switch-closure-round10-20261226/output/gen2_profiles_all.jsonl.gz`) were classified **completely and exhaustively on both graphs** (200-vertex line-collinearity graph and 600-vertex coloured line–point incidence graph). No cap, timeout or incomplete row occurred (cap64; every blue–green search tree exhausted).

| Aut order (line graph) | masks | pairs | bip graph count |
|---:|---:|---:|---:|
| 1 (trivial stabiliser) | **1,646** | 823 | 1,646 |
| 2 | 8,382 | 4,191 | 8,382 |
| 4 | 1,296 | 648 | 1,296 |
| 6 | 54 | 27 | 54 |
| 8 | 146 | 73 | 146 |
| **total** | **11,524** | **5,762** | **11,524** |

Line-graph and coloured-bipartite orders agree on **11,524/11,524** masks. Every complement pair has the same order for both members (5762/5762 pairs); all rows have `complete=true` on both graphs.

## 1. NEW-ONLY priority set (65 classes, 1,510 masks)

All 1,510 NEW-ONLY masks were classified first, in parallel, by the **tracked Python custom IR enumerator** (copied verbatim `common.py`, adapted driver `ir_scan_gen2.py`, 16 workers, **663.5 s wall**, cap64), both graphs:

* orders: `{1: 598, 2: 594, 4: 172, 8: 146}` — every mask complete on both graphs;
* **598 trivial-stabiliser masks = 299 complement pairs**, occupying **14 NEW-ONLY profile classes**:
  `22, 23, 50, 51, 56, 57, 83, 85, 119, 120, 122, 123, 125, 126`;
* the 14 trivial classes span 598/598 of their members (sizes 105,105,65,65,63,63,40,40,9,9,9,9,8,8; canonical/complement splits in `witnesses/index.json`);
* trivial NEW-ONLY masks have overlap_Y0 in **[34, 66]**; all are proper non-symmetric covers, none contains or is disjoint from Y0;
* four further NEW-ONLY classes have order **8**: `60,61,111,112` (59,59,14,14 masks = 146). 35 classes order2 (594 masks), 12 classes order4 (172 masks).
* first positive masks: class23 canonical `0xe1f41b6b…` (pair0, overlap52) and class22 canonical `0xe1f89e6b…` (pair1, overlap56), identity only on both graphs (201 nodes each), reported to lead immediately at 17:05.

## 2. Complete census of all 11,524 masks

Because the tracked Python run for all masks would exceed the timebox, the exact enumerator was ported to C (`ir_aut.c`, same joint colour refinement, same smallest-non-singleton-cell/individualisation branching, same discrete adjacency check and cap semantics). It was **validated against the tracked round10 results on all 1,670 masks: 1670/1670 exact agreement of count, complete flag and search-tree node count on both graphs**, and against the tracked Python NEW-ONLY run: **1510/1510 exact agreement of count, complete, nodes and exact orders on both graphs** (`census_summary.json → engine_python_newonly`). The C run over all 11,524 masks took **256.2 s wall on 12 threads**, 0 failures, cap64, all complete. Thus all totals above are exhaustive exact counts, not samples.

### By tracked profile status

| status | classes | masks | order1 | order2 | order4 | order6 | order8 | trivial classes |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| NEW_ONLY_vs_known383_and_round9_76 | 65 | 1,510 | 598 | 594 | 172 | 0 | 146 | 14 |
| round9_profile_match | 76 | 9,960 | 1,048 | 7,788 | 1,124 | 0 | 0 | 10 |
| known_profile_match | 6 | 54 | 0 | 0 | 0 | **54** | 0 | 0 |
| **all** | **147** | **11,524** | **1,646** | **8,382** | **1,296** | **54** | **146** | **24** |

* **Trivial stabiliser overall: 1,646 masks = 823 complement pairs = 24 profile classes.** 1,048 of them are gen2 masks in the 10 round9-profile classes `16,17,18,19,34,35,38,39,40,41` (these are new gen2 masks sharing round9 histogram types, not the round9 masks themselves); 598 are the 14 NEW_ONLY classes above. No trivial masks in the 6 known-profile classes.
* **New orders beyond round9's {1,2,4}:** all **6 known-profile-match classes** have exact order **6** (class99 20, class100 20, class137 4, class138 4, class141 3, class142 3 masks); four **NEW_ONLY classes have order 8**. These 200 masks are the first exact gen2 covers with Aut orders 6 and 8 found in this census series.
* All orders are modest (≤8); no mask reached the cap.

## 3. Profile-class homogeneity and complement pairing

* **147/147 gen2 profile classes are homogeneous in Aut order on both graphs**: every class has a single exact order shared by all its canonical and complement members. Class-order distribution: order1 **24 classes**, order2 **89**, order4 **24**, order6 **6**, order8 **4**.
  - NEW-ONLY65: 14×order1, 35×order2, 12×order4, 4×order8.
  - round9match76: 10×order1, 54×order2, 12×order4.
  - knownmatch6: 6×order6.
* **5762/5762 complement pairs** have identical order on both members for both graphs (`pair_order_counts_line`: 823 `1+1`, 4191 `2+2`, 648 `4+4`, 27 `6+6`, 73 `8+8`). No mismatched or incomplete pairs.
* Trivial masks' overlap_Y0 overall spans 28..72 (NEW-ONLY 34..66; round9-profile matches 28..72).

## 4. Certificates / witnesses

* `witnesses/class<id>.json` — **24 files, one representative per trivial-stabiliser profile class** (prefer canonical member): mask hex, SHA-256, pair/member, overlap_Y0, profile class/status, skew/adjacent histograms, explicit 200 lines, exact Aut order/count/nodes/complete for both graphs, and tracked Python IR records.
* **All 24 witnesses were additionally run directly through the tracked Python enumerator** (`verify_witnesses_python.py`): 24/24 identity only, `complete=true`, count1 on both graphs, with search-tree node counts identical to C; see `results/witness_python_verify.jsonl` and `witnesses/index.json → tracked_python_ir_confirmed=24`. Root's independent NetworkX check of gen2 mask0 (class23) is a further external confirmation (identity only so far per lead).
* `trivial_gen2_hex.txt`: all 1,646 trivial mask hexes, one per line (idx order).
* `trivial_gen2_aut.jsonl.gz`: all 1,646 trivial masks with hex, SHA-256, class, status, overlap, explicit 200 lines and both graph Aut records.
* For NEW-ONLY masks the tracked Python records (including nonidentity moved/fixed summaries) are in `results/ir_gen2_newonly.jsonl`; full per-mask classification is in `census_gen2_all.tsv`.

## 5. Reproduce / files

```
python scratch/asym-gen2-round11/prep_inputs.py round9     # tracked geometry + round9 masks -> bin
python scratch/asym-gen2-round11/prep_inputs.py gen2       # tracked geometry + gen2 masks -> bin
gcc -O3 -march=native -fopenmp -o scratch/asym-gen2-round11/ir_aut.exe scratch/asym-gen2-round11/ir_aut.c
scratch/asym-gen2-round11/ir_aut.exe scratch/asym-gen2-round11/geometry.txt scratch/asym-gen2-round11/tasks_round9.bin scratch/asym-gen2-round11/results/c_round9.jsonl 8 64
scratch/asym-gen2-round11/ir_aut.exe scratch/asym-gen2-round11/geometry.txt scratch/asym-gen2-round11/tasks_gen2_all.bin scratch/asym-gen2-round11/results/c_gen2_all.jsonl 12 64
python scratch/asym-gen2-round11/ir_scan_gen2.py --mode newonly --procs 16 --cap 64   # tracked Python, 1510 masks
python scratch/asym-gen2-round11/summarize.py
python scratch/asym-gen2-round11/verify_witnesses_python.py
```

| file | content |
|---|---|
| `census_summary.json` | authoritative totals, by-status tables, 147 per-class records, homogeneity check, pair order counts, Python cross-engine comparison, witness confirmation |
| `census_gen2_all.tsv` | one row per gen2 mask: idx, pair, member, hex, sha256, class, status, overlap, line/bip count, complete, nodes, exact orders, trivial flag |
| `witnesses/class*.json`, `witnesses/index.json` | 24 trivial-class representatives + index, tracked-Python and C confirmations |
| `trivial_gen2_hex.txt`, `trivial_gen2_aut.jsonl.gz` | all 1,646 trivial masks (hex list / full records with 200 lines and both Aut orders) |
| `results/c_gen2_all.jsonl`, `results/c_round9.jsonl` | raw C exact results for 11,524 gen2 masks and validation 1,670 round9 masks |
| `results/ir_gen2_newonly.jsonl`, `run_newonly.log` | tracked Python full results/log for all 1,510 NEW-ONLY masks (663.5 s) |
| `results/witness_python_verify.jsonl`, `verify_witnesses.log` | tracked Python direct confirmation of all 24 witnesses |
| `ir_aut.c`, `prep_inputs.py`, `ir_scan_gen2.py`, `common.py`, `summarize.py`, `verify_witnesses_python.py` | code (common.py copied verbatim from tracked round10; other scripts new) |

## 6. Limits / honest scope

* Census covers exactly the 11,524 gen2 masks outside known27,480 ∪ round9 1,670, both complement members; it is not an orbit classification and makes no claim about the known or round9 catalogs beyond the 1,670 validation rows and the gen2 profile-status labels tracked from round10.
* Trivial automorphism group on both graphs *proves* trivial geometric setwise stabiliser in Aut(W(3,7)); conversely order>1 is the exact graph-automorphism order (line and incidence graph orders coincide for all gen2 masks), which is an upper bound for geometric stabiliser and matches round10 experience. We claim exact graph Aut orders; geometric stabiliser may be smaller only if some graph automorphisms are not induced by collineations, not investigated here.
* No splitting, Y0-containment or new-2-cover claim: this run classified only automorphisms. Overlap ranges reported are from tracked gen2 profiles; none of the 1,646 trivial masks has overlap_Y0 0 or 100.
* All work is scratch-only under `scratch/asym-gen2-round11/` (~17 MB, <200 MB). No commits, no tracked edits (`git status --short` empty apart from ignored scratch).
