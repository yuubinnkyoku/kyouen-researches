# m2-hybrids186-round13 — task-56 (scratch only, untracked, no commits)

**Headline (NEGATIVE):** all **17,205** pairs among the 186 round12 repaired 2-covers
have a single connected balanced `P-N` difference (`k=1`). The operation
`H = D1 △ ⋃ chosen components` therefore yields only endpoints `D1,D2`:
**0 internal hybrids, 0 novel masks, 0 asymmetric/new candidates**. Extending to all
**1,621** independently verified 2-covers (186 local repaired + 1428 fixed known1428 +
7 extras incl. Y0, tracked CP-SAT/root repairs and round12 trade-closure covers) gives
**1,313,010 = C(1621,2) pairs, all `k=1`, 0 multi-component pairs**. An independent
NetworkX incidence audit of 13,545 pairs agrees 13,545/13,545.

Read `REPORT.md` for tables, validation and limits; `results_summary.json` is the
machine-readable summary. Everything is in this directory (~1.75 MB, well under 200 MB).

## Files

* `hyb_common.py` — wplane geometry loader, mask validation, skew profile, cover loader.
* `reconstruct_known1428.py` (+ `.log`) — scratch copy of tracked reconstructor;
  outputs `pseudo1428_masks.json` (1428 distinct, all verified).
* `load_pools.py` (+ `.log`) → `pools.json.gz`: validates the 186 covers, 1428 fixed
  known, and 7 extras (Y0, root `repair_idx404.json`, 3 `repair_more.jsonl` solutions,
  2 `m2_trade_closure.json` covers); asserts all 1621 masks distinct.
* `analyze_pairs.py` (+ `.log`) → `pairs_summary.jsonl.gz`, `pairs_summary_stats.json`:
  bitset BFS decomposition of all 17,205 A-A pairs; k=1 every pair.
* `scan_pairs.py` (+ stats JSONs, `scan_A-B.log`, `scan_supp.log`, `multi_*.jsonl.gz`):
  cross-pool exhaustive scans A-B 265,608, A-E 1,302, B-E 9,996, E-E 21, B-B 1,018,878;
  all k=1, all balanced; `multi_*` files empty.
* `audit_connectivity.py` (+ `.json`, `.log`): independent NetworkX point-incidence
  component computation on 13,545 pairs (incl. all 1,826 B-B with `|P|<=33` and all
  A-E/B-E/E-E), 0 mismatches with bitset BFS, all single balanced.
* `summarize_results.py` → `results_summary.json`: re-reads raw stats, asserts total
  pairs = C(1621,2) = 1,313,010 = all k=1, multi files empty, audit 0 mismatches.

## One-line verdict

No nontrivial hybrid exists in this pool; no Aut run (no candidate), no asymmetric
2-cover, no new profile, no new-orbit candidate from this operation. This is a finite
negative over the explicit 1621-cover universe, not a general theorem; fixed-Y0 remains
open. No tracked file edited by this task; no commits.
