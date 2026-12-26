# m2-hybrids-cross-round13 (task-57, scratch only)

Scratch-only research on cross hybrids of the repaired 186 m2 covers with
tracked Y0, the reconstructed known1428, and the other explicit tracked
valid-2cover witnesses. No tracked file edited, no commit.

**Result in one line:** every one of the C(1621,2)=1,313,010 unordered pairs
among the 1621 explicit tracked valid W(3,7) 2-covers has a **single connected
balanced difference**, so no pair admits a proper non-endpoint hybrid; 0 novel
candidates, 0 asymmetric candidates, no Y0-disjoint cover.

## Inputs (all verified in scratch)

* `pseudo1428_masks.json`: 1428 unique verified covers reconstructed from tracked
  `pseudo_full_240.log` via a copied `reconstruct_known1428.py`; profiles
  H_A 586 / H_B 428 / Y0_type 414; overlap Y0 9..45.
* tracked `w37-repair-e16-localsearch-round12-20261226/validated_covers.json`:
  186 covers, 0 intersection with known1428.
* tracked Y0 `dual_q7_m2.json`: not in known1428, not among 186.
* tracked root extras (6 explicit valid 2-covers outside known1428 and 186):
  `m2_trade_closure.json` 2 new (Y0_type, overlapY0 21 and 24),
  `repair_more.jsonl` 3 Hnew (gen2_675, gen2_1347, r9_128),
  `repair_idx404.json` 1 Hnew. All verified 100 lines/loads2.

Thus the explicit population is 1428 + 2 + 4 + 186 = 1620 covers, plus Y0 = 1621.

## Component scans (all pairs exhaustive, no sampling)

| category | unordered pairs | k=1 | k>=2 |
|---|---:|---:|---:|
| repaired186 vs Y0 | 186 | 186 | 0 |
| repaired186 vs repaired186 | 17,205 | 17,205 | 0 |
| repaired186 vs known1428 | 265,608 | 265,608 | 0 |
| Y0 vs known1428 | 1,428 | 1,428 | 0 |
| known1428 vs known1428 | 1,018,878 | 1,018,878 | 0 |
| root extra6 vs all other 1615 | 9,705 | 9,705 | 0 |
| **total** | **1,313,010** | **1,313,010** | **0** |

For two valid 2-covers A,B, P=A\B and N=B\A satisfy equal point loads; DSU on
lines sharing a point splits P->N into minimal balanced components. k is the
number of components. k=1 means the only balanced subsets are empty and full:
switching yields A or B only. Hence there is no proper hybrid for any pair.

Consequence for Y0: every D has D∩Y0=13..40; a D-Y0 hybrid would retain those
common lines, so overlap cannot reach0 even if a proper hybrid existed; here
none exists. No H with |H∩Y0|=0 was produced.

## Files

* `lib_hybrids.py`: geometry, masks, load verification, full DSU decomposition
  (`trade_components`) and fast component counter (`components_fast`).
* `reconstruct_known1428.py`/`.log`, `pseudo1428_masks.json`.
* `explore_stats.py`/`.log`: D-Y0 all k1; Y0 membership; D-K overlap histogram;
  `stats_D_Y0.json`, `DK_overlap_matrix.json`.
* `scan_DK.py`/`.log`, `components_DK.json`: exhaustive 186x1428 scan
  (k_hist {1:265608}, 31.8 s, 10 workers).
* `scan_KK.py`/`.log`, `components_KK.json`, `components_Y0K.json`: exhaustive
  1428C2 scan (k_hist {1:1018878}, 176.1 s) and Y0x1428 (k_hist {1:1428}).
* `scan_highov.log`: high-overlap D-K ov>=35 checked with full balanced
  `trade_components`: 14,059/14,059 k1, all balance assertions passed.
* `components_extras.json`: root extra6 vs all other explicit covers, 9,720
  oriented checks = 9,705 unordered pairs, all k1, 6.3 s.
* `results_summary.json`: machine-readable summary.
* See `REPORT.md` for methods, independent checks, and limits.

## What was not done

The task-3 trade-application experiment (apply new component trades extracted
from these differences to other covers containing the removed side) was
timeboxed out. Structurally there are no proper component trades: each pair
contributes one large connected trade of side size 100-overlap (D-K range
44..95). Tracked root `m2_trade_closure` already reports applying the old 2955
trades to known1428: two new explicit Y0_type covers in wave1, zero in wave2;
those two are included in our 1621 population. No Aut test was run because no
non-endpoint candidate was generated.
