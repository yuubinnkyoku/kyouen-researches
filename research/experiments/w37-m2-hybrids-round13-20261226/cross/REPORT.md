# REPORT — m2 cross hybrids (task-57, scratch only)

## Bottom line

All pairwise hybrids among the 1621 explicit tracked valid m2 covers are
trivial: for every unordered pair {A,B}, the balanced signed difference
(P=A\B, N=B\A) is one connected trade. Therefore the only balanced switches
are the empty switch (A) and the full switch (B), both already explicit
covers. Exhaustively: **1,313,010 / 1,313,010 pairs k=1, 0 multi-component
pairs, 0 proper hybrids, 0 novel covers, 0 asymmetric candidates, 0
Y0-disjoint covers.** No tracked edits, no commits.

## Population: 1621 explicit verified covers

1. `known1428` reconstructed into scratch from tracked
   `w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log`
   with a copied tracked expansion script. Output `pseudo1428_masks.json`:
   1428 solutions, 1428 unique, all verified by wplane geometry, profiles
   H_B 428 / Y0_type 414 / H_A 586, overlapY0 histogram 9..45. This matches the
   round12 reconstruction. The 2-cover list is in `lib_hybrids.load_population`.
2. Tracked round12 repaired 186: 186 unique verified covers, profiles H_A 136 /
   H_B 30 / Y0_type 20, overlapY0 13..40. Direct intersection with known1428
   is 0/186 (bitmask exact check here).
3. Tracked Y0: 100 lines, loads {2:400}, not equal to any known1428 or 186.
4. Six further explicit tracked valid 2-covers outside known1428∪186:
   * `w37-repair-e16-cpsat-round12-20261226/root/m2_trade_closure.json`: 2 new
     covers from old2955-trade closure of known1428 (Y0_type, overlapY0 21,24);
   * same root `repair_more.jsonl`: 3 Hnew (gen2_675, gen2_1347, r9_128),
     verified loads2, overlapY0 23,30,26;
   * same root `repair_idx404.json`: 1 Hnew (overlapY0 31), verified loads2.
   These six were checked to be outside known1428 and repaired186. Root's orbit
   walks classified them as existing Sp orbits; they are explicit covers that
   must nevertheless be excluded from "novel" claims.

Population used for pair scans: 1428 + 2 + 4 + 186 = 1620 non-Y0 covers plus
Y0 = 1621. All 1621 masks are distinct and all pass
`verify_2cover` (100 lines, all 400 point loads exactly2).

## Method: balanced trade components

Given valid 2-covers A,B, let P=A\B and N=B\A. At every point p,
load_P(p)=2-load_{A∩B}(p)=load_N(p), so (P,N) is balanced. Build a graph on
lines P∪N: for each point, all incident trade lines form a clique (any two
share that point). Every connected component is itself balanced: at a point
with a trade line the positive P and N loads lie in the same component.
Conversely a balanced subset of lines is a union of components. A switch by a
subset S of components replaces P_C by N_C for C∈S, giving
H_S = A △ ⋃_{C∈S}(P_C∪N_C). Because each component has equal P/N incidence
total, |H_S|=100; balancedness at every point makes H_S a valid 2-cover.
For k components there are 2^k switches: S=∅ gives A, S=all gives B; proper
hybrids exist iff k≥2.

Implementation:
* `trade_components` (lib_hybrids.py): full DSU plus explicit point-load
  recomputation and assertion load_P==load_N; also returns component masks.
* `components_fast`: same DSU using per-point 8-line bit masks, returns k only;
  used for exhaustive bulk scans. Mathematical balancedness holds for any
  pair of valid covers; full `trade_components` was run with balance assertion
  on all 186 D-Y0, all 17,205 D-D pairs and 14,059 D-K pairs with overlap>=35.
* Every scanned pair in the bulk runs is represented only by its integer k.

## Exhaustive scan evidence

| category | pairs | k=1 | k>=2 | tool/log |
|---|---:|---:|---:|---|
| D(186) vs Y0 | 186 | 186 | 0 | explore_stats.py / stats_D_Y0.json |
| D(186) vs D(186) | 17,205 | 17,205 | 0 | full trade_components, scan_highov.log |
| D(186) vs K(1428) | 265,608 | 265,608 | 0 | scan_DK.log, components_DK.json (31.8 s,10 workers) |
| Y0 vs K(1428) | 1,428 | 1,428 | 0 | scan_YK.log, components_Y0K.json |
| K(1428) vs K(1428) | 1,018,878 | 1,018,878 | 0 | scan_KK.log, components_KK.json (176.1 s,10 workers) |
| tracked extra6 vs other 1615 | 9,705 unique | 9,705 | 0 | components_extras.json (6.3 s) |
| **total** | **1,313,010** | **1,313,010** | **0** | = C(1621,2) |

Extra6 scan: 9,720 oriented checks excluding self = 9,705 unique unordered
pairs (extra-extra15 + extra-K8568 + extra-D1116 + extra-Y06).

The k histograms are exactly `{1: pair_count}`: maximum possible
multiplicity zero. No enumeration cap was needed because no pair had k≥2.

## Task answers

### 1) Y0 hybrids

For every one of the 186 D, D△Y0 is one connected balanced trade (k=1), so the
only hybrids are D and Y0 themselves. No proper hybrid exists, hence no
overlap histogram of novel hybrids and no Y0-disjoint cover. Independently,
even a hypothetical hybrid H of D and Y0 must contain D∩Y0 (common lines are
never in the difference); |D∩Y0| is 13..40 for all186, so |H∩Y0|>=13 always.
Overlap100 would force H=Y0, not produced as a proper hybrid. No Y0-disjoint
witness; fixed-Y0 problem not solved by this route.

### 2) Cross with fixed known1428

All 186×1428=265,608 pairs have k=1. There are no internal non-endpoint
hybrids to test for novelty, Sp membership or trivial automorphism group.
No asymmetric candidate generated; Aut was not run. Also all 1428C2 internal
K-K pairs and Y0-K pairs are k=1, as are all pairs involving the six tracked
root extras. Thus the no-proper-hybrid result is complete for every pair of
the 1621 explicit covers.

### 3) New trades / application

Structural extraction summary: because every pair is k=1, each unordered pair
contributes exactly one connected trade mask pair (P,N)=(A\B,B\A); there are
no smaller balanced component trades to collect. Side sizes equal
100-overlap. For D-K, overlap ranges 5..56, so P=N side size ranges 44..95
(symmetric difference 88..190), with overlap histogram saved in
`results_summary.json`. This is much larger than the old tracked2955 catalog
trades (sizes24..50 from m4-catalog work); old2955 captures only small-support
m4 differences and root already tested it on known1428.

We did **not** finish the proposed experiment of applying our newly extracted
large connected trades to other population members containing the removed
side. Timebox ended; this is explicitly left untested, not claimed negative.
Tracked root `root/m2_trade_closure.json` did apply old2955 trades to
known1428: wave1 found 2 new Y0_type covers, wave2 from those found 0 new;
those 2 are part of our 1621 explicit population. Any future application test
must exclude at least these 1621 masks (1428 known + 186 repaired + 6 root
extras + Y0) and should also coordinate with scratch teammates' novel walk
covers if counting global novelty.

## Limits

* Theorem is finite and exhaustive only over pairwise hybrids (switches of
  balanced subsets of A△B) for the 1621 explicit tracked masks listed above.
  It is not a statement about all 2-covers, about repeated/iterated operations
  with covers outside this set, or about search operations that do not only
  switch a union of connected components of a pairwise difference.
* Scans used exact integer bit operations and wplane geometry. Verification of
  every input was exact; the six root extras were verified here from their
  tracked JSON hex/list.
* No new candidate, no new profile, no asymmetric witness, no Y0-disjoint
  witness. Scratch size is a few MB (<250MB). No tracked file modified by this
  task; no commit.

## Reproduction

```
cd scratch/m2-hybrids-cross-round13
python reconstruct_known1428.py
python explore_stats.py
python scan_DK.py 10
python scan_KK.py YK 4
python scan_KK.py KK 10
```
The extra6 scan was a one-process loop over `load_extended()` using
`components_fast`; its result is recorded in `components_extras.json`.
