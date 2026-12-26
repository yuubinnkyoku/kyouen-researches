# Round10 task-42: intersection and trade analysis of new1670 m4 covers

Working directory (gitignored scratch; **no commits, no tracked edits**):
`scratch/newtrades-round10`.

Inputs are tracked/read-only:

- `research/experiments/w37-automorphic-switch-round9-20261226/output/new_covers_all1670_masks.txt.gz`
- tracked compressed catalogs under `w37-invariant-m4-census-20261226`, `w37-nonsinger-m4-20261226`, `w37-symmetric-m4-covers-20261226`, `w37-zero-fixed-involution-20261226`
- `research/experiments/w37-m4-local-round6-20261226/geometry.json` (independently checked equal to `wplane.build(7)` line indexing)
- tracked a24 witnesses under `w37-trades25-20261226/output`
- Y0: `research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json`

## Headline results

1. **Catalog reconstructed exactly:** maximal known m4 covers = **27,480** masks
   (verified loads `{4:400}`); new1670 = **1,670** masks, all verified loads
   `{4:400}`, disjoint from known. Augmented catalog = **29,150**.
2. **All 47,285,215 pairwise intersections computed** among new1670 vs known27480
   (45,891,600) and new1670 vs new1670 (1,393,615 unordered distinct pairs):
   `max = 176` in both classes; **no pair has s>176**, hence no direct trade side
   `a = 200-s < 24`.
   - new-known s=176: **1,670** pairs; new-new s=176: **16** pairs.
   - intersection histograms are symmetric around 100 (see `hist_scan.json`).
3. **Difference decomposition, all pairs with s>=140** (40,756 pairs: 6,264 with
   s>=150 plus 34,492 with 140<=s<=149): **every difference is one connected
   component**. No disconnected trade, **no component below 24**, and no
   component-subset intermediate cover outside the catalog.
   - Distinct connected component trades from s>=150: **2,955**, sizes **24..50**.
   - 729 distinct size24 trades (1,686 occurrences); none equals either tracked
     base a24 witness at identity (these are random-walk images; no claim of a
     new orbit type beyond the tracked representatives).
4. **POSITIVE: switching the discovered trades across the catalog produces new
   exact m4 covers.**
   - Applying all 2,955 trades to every one of the 29,150 covers gives **12,930
     applicable events**.
   - **310 events target covers outside 29,150**, yielding **162 distinct new
     m4 masks = 81 complement pairs** (`outside174_masks.txt.gz` includes these).
   - Independently verified: 162/162 have 200 lines and point loads `{4:400}`;
     162/162 are outside known27480 U new1670. First witnesses: 46 events from
     known sources, 116 from new1670 sources.
   - Trade sizes responsible for the 162: a24 ->126 masks, a28 ->10, a31 ->2,
     a37 ->4, a40 ->6, a42 ->2, a50 ->12.
   - Graph profiles of the 162: 2,400 edges, 24-regular, **1,600 triangles**
     (fixed; earlier draft `triangles` field was wrong), 53 distinct skew-CN
     profiles. Against tracked known383 U round9 new-only76: 100 covers give
     **29 profile classes unseen in both**; 40 match 12 round9 new-only classes;
     22 match 12 known-catalog classes.
   - OverlapY0 range **35..65**, none equal100. Root independently reports all
     162 direct CaDiCaL split tests **UNSAT (0 splits)**.
5. **Second-generation closure gives 12 more verified covers.**
   Applying the same trades to the 162-frontier yields 12 new covers in wave 1
   (6 complement pairs, all via existing a24 trades), wave 2 saturated with no
   further cover. All 12 independently verified loads `{4:400}` and outside
   known27480 U new1670 U base162. **Total 174 covers outside the original
   29,150 catalog**, complement-closed: `outside174_masks.txt.gz`. The extra 12
   are not yet profiled or split-tested in this task.
6. **Constant-point-load scan is negative for original new1670 and Y0.**
   Zero hits among all 1,885,232 tested candidate intersections at s in
   {50,100,150} (new-new 61,196; new-known 1,822,228; new-vs-Y0 s50: 100;
   known-vs-Y0 s50: 1,708). Consequently no derived 2-cover from intersection,
   XOR or complement-XOR, and no m4 cover derived from `C xor Y0`. At s=0, the
   835 new-new pairs are exactly complement pairs; there are no s=0 new-known
   pairs. This is a finite negative for these pairs only.

## Reproduce

From repo root (Windows PowerShell; python 3.12 with numpy/scipy available;
scripts otherwise use only stdlib):

```powershell
python scratch/newtrades-round10/build_catalog.py            # ~12 s -> known27480/new1670 masks + summary
python scratch/newtrades-round10/scan_intersections.py      # ~22 s -> hist_scan.json + high pair witnesses
python scratch/newtrades-round10/decompose_high.py          # ~31 s -> trade keys, decomposition summary
python scratch/newtrades-round10/trade_switching.py         # ~53 s -> 162 covers + summary
python scratch/newtrades-round10/verify_trade_switch_outside.py  # ~2 s independent re-verification
python scratch/newtrades-round10/profile_new162.py          # ~3 s profiles/Y0 for 162
python scratch/newtrades-round10/closure_switching.py       # <1 s -> 12 additional covers
python scratch/newtrades-round10/verify_closure_extra.py    # <1 s independent re-verification
python scratch/newtrades-round10/constant_loads.py          # ~84 s -> zero constant-load hits
python scratch/newtrades-round10/lower_decomp.py            # ~150 s -> s=140..149 sensitivity decomposition
python scratch/newtrades-round10/final_summary.py           # consolidate final_summary.json
```

`build_catalog.py` creates two `.npy` intermediate arrays which were deleted
after verification to keep scratch compact; rerunning recreates them.

## Main files

- `final_summary.json` — consolidated machine-readable result.
- `REPORT.md` — detailed tables, evidence and limits.
- `known27480_masks.txt.gz`, `new1670_masks.txt.gz` — reconstructed compact masks.
- `hist_scan.json` — full intersection histograms; `high_pairs_nn.jsonl.gz`,
  `high_pairs_nk.jsonl.gz` — all s>=150 pair witnesses with XOR masks;
  `gt176_pairs.json` — empty lists.
- `distinct_trades.jsonl.gz` — all 2,955 distinct connected trades
  (`trade_id`, size, occurrence count, first witness, canonical side masks).
- `trade_switch_outside.json`, `trade_switch_outside_verified.json` — 162
  outside-catalog covers with source/trade witnesses and independent checks.
- `trade_switch_outside_masks.txt.gz` — the 162 masks.
- `new162_profiles.json` — corrected profiles (triangles=1600), skew histograms,
  Y0 overlaps, class comparison for the 162.
- `closure_extra_covers.json`, `closure_extra_verified.json`,
  `closure_extra_masks.txt.gz` — second-wave 12 covers and witness/verification.
- `outside174_masks.txt.gz` — combined 174 outside-original-catalog masks.
- `constant_load_results.json` — zero-hit constant-load scan details.
- `catalog_build_summary.json`, `decompose_summary.json`,
  `lower_decomp_summary.json`, `trade_switch_summary.json`,
  `closure_summary.json`, `pair_decomposition_details.json.gz` — stage summaries.

## Limits

- new1670 is a sampled discovery lower bound, not all m4 covers.
- Intersection scan is exhaustive for new1670 vs known27480 and new1670 vs
  new1670. Decomposition is exhaustive only for tail s>=140. Pairs with
  s<140 were not decomposed, and s=140..149 was an extra sensitivity check.
- Profile classes are equality of exact skew common-neighbour histograms; they
  are graph invariants, not full isomorphism proofs.
- Constant-load negative covers only the stated m4-m4 and m4-Y0 pair sets and
  intersections; it does not check new162/extra12 or arbitrary other covers.
- The 162 root CaDiCaL UNSAT split results are external independent verification
  reported by lead; split verdicts for closure-extra 12 are not yet run.
