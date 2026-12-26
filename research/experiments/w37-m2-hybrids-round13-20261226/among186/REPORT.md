# task-56 / round13 — m2 component hybrids among 186 repaired 2-covers

**Scratch-only, untracked, no commits or tracked edits.** Everything written by this
task is under `scratch/m2-hybrids186-round13/` (~1.75 MB). Read `README.md` for the
short version; `results_summary.json` is the machine-readable summary.

## Bottom line (NEGATIVE)

Among the **186** round12 repaired valid 2-covers, **all 17,205 unordered pairs**
have `P = D1\D2`, `N = D2\D1` whose bipartite line-intersection graph is a
**single connected, balanced component** (`k = 1`). Therefore the only component-wise
P/N choices give the endpoints `D1` and `D2`; the number of internal hybrids is
`sum_pairs (2^k - 2) = 0`. No novel mask, no new profile, no asymmetric 2-cover.

The negative was extended to the complete union of three independently verified pools
(A = 186 local repaired, B = 1428 fixed B_pseudo-invariant covers reconstructed from
the tracked `pseudo_full_240.log`, E = 7 extra witnesses: Y0 + 4 tracked CP-SAT/root
repairs + 2 tracked round12 trade-closure covers). **All 1,313,010 unordered pairs
= C(1621,2)** among these 1621 distinct 2-covers have `k = 1`, balanced. Total pairs
with `k >= 2`: **0**. Total internal hybrids: **0**. Total novel masks: **0**.

This is a finite exhaustive result for pairwise component hybrids over the explicit
1621-cover pool. It is **not** a general nonexistence theorem for arbitrary pairs of
2-covers, for other operations, or for the fixed-Y0 extension (which remains open).

## 1. Inputs and independent validation (`hyb_common.py`, `load_pools.py`, logs)

Geometry is `wplane.build(7)["iso_lines"]` from tracked
`w37-3ovoid-plane-20261205/wplane.py`, 400 isotropic lines × 8 points, exactly the
line order used by `mask_hex`. 186 covers were re-validated from this geometry:

- `validated_covers.json` has 186 records; masks distinct; `mask_hex` equals bits of
  both `H` and `S`; every cover has 100 distinct line ids and point loads `{2: 400}`;
  recorded `overlap_Y0` and skew common-neighbour profile label reproduce exactly.
- Profile labels of A: `H_A` 136, `H_B` 30, `Y0_type` 20.

Fixed known1428 (`reconstruct_known1428.py`, copied unchanged from the tracked
localsearch experiment and run in scratch): expands `pseudo_full_240.log` through the
quotient `B_pseudo` model → 1428 distinct solutions, 1428/1428 valid with loads
`{2: 400}`, ordering identical to wplane. Labels: `H_A` 586, `H_B` 428,
`Y0_type` 414. Output `pseudo1428_masks.json`. `A ∩ B = 0` direct.

Pool E (all verified from geometry, none in A or B; 7 distinct):

| source | profile | overlap_Y0 |
|---|---|---:|
| `dual_q7_m2.json` (Y0 itself) | Y0_type | 100 |
| `cpsat/root/repair_idx404.json` (`t=48`) | Y0_type | 31 |
| `cpsat/root/repair_more.jsonl` gen2 idx675 (`t=39`) | H_A | 23 |
| `cpsat/root/repair_more.jsonl` gen2 idx1347 (`t=67`) | H_A | 30 |
| `cpsat/root/repair_more.jsonl` r9 idx128 (`t=75`) | H_A | 26 |
| `cpsat/root/m2_trade_closure.json` new0 | Y0_type | 21 |
| `cpsat/root/m2_trade_closure.json` new1 | Y0_type | 24 |

Per the tracked round12 reports these six non-Y0 extras are Sp transports of the known
orbit (walk hits known1428); orbit membership was not re-walked here, only geometry and
disjointness were independently rechecked. Pool E profile totals: `H_A` 3, `Y0_type` 4.

All 1621 covers across A∪B∪E are pairwise distinct and each passes the independent
geometry check (100 distinct lines, each of the 400 points on exactly 2 lines).

## 2. Step 1: pair decomposition (`analyze_pairs.py`, `scan_pairs.py`)

For each unordered pair: `P=D1\D2`, `N=D2\D1` (assert `|P|=|N|`); graph on `P∪N`
with an edge iff the two isotropic lines share a point. A 400-bit line-intersection
bitset BFS finds connected components. Every component is checked balanced
(`#P_c == #N_c`); sums over components equal `|P|` and `|N|`.

| group | pairs | k histogram | \|P\| range | multi pairs |
|---|---:|---|---:|---:|
| A-A (186 repaired among themselves) | 17,205 | `{1: 17205}` | 46–93 | 0 |
| A-B | 265,608 | `{1: 265608}` | 44–95 | 0 |
| A-E | 1,302 | `{1: 1302}` | 56–91 | 0 |
| B-E | 9,996 | `{1: 9996}` | 24–92 | 0 |
| E-E | 21 | `{1: 21}` | 48–87 | 0 |
| B-B | 1,018,878 | `{1: 1018878}` | 24–97 | 0 |
| **total** | **1,313,010 = C(1621,2)** | **all k=1** | | **0** |

All components balanced: True in every group. No pair in any group has `k >= 2`.
Smallest differences are still connected single components: B-B has 440 pairs with
`|P|=24` (size-24 trade differences) and 1,100 with `|P|=28`; B-E has 4 pairs with
`|P|=24`. Thus even the a24 trade differences in this universe do not split.

`multi_*.jsonl.gz` files are intentionally empty (gzip of empty text), one per group;
`pairs_summary.jsonl.gz` contains all 17,205 A-A pair decompositions; the scan stats
JSONs contain full `|P|` histograms and k histograms for every group.

## 3. Steps 2–3: hybrids, novel masks, Aut

Because `k=1` for every pair, the component subsets are `∅` (endpoint `D1`) and
`{c}` (endpoint `D2`); no internal subset exists. Hence:

- pairs with `k >= 2`: **0**; internal hybrids enumerated: **0**; novel masks: **0**;
  novel validated covers: **0**; new profile classes: **0**; novel overlapY0 values:
  none.
- All endpoints were excluded anyway (all 186 A, fixed known1428, extras including Y0).
- No Aut run was performed because there is no novel candidate. (Per lead stop
  instruction after the negative was confirmed; the tracked C IR source was inspected
  but no adapted binary was compiled or run, and no Aut/asymmetry claim is made here.)
- No asymmetric 2-cover found; no new-orbit candidate found.

## 4. Independent audit (`audit_connectivity.py`, `audit_connectivity.json`)

Second method independent of the 400-bit adjacency: build the P-N bipartite graph
directly from wplane point-line incidences (for every point, all P-lines through it ×
all N-lines through it), run NetworkX `connected_components`, check balance, and
compare component count and sorted `(p,n)` sizes to the bitset BFS.

- Audited **13,545 pairs**, mismatches **0**, all single balanced component.
- Coverage: 200 random A-A; 200 random B-B; **all 1,826** B-B pairs with `|P| <= 33`
  (including every a24 trade pair); all 9,996 B-E; all 1,302 A-E; all 21 E-E.
- P-N graph edge counts ranged 192–1,410 (every graph nonempty and connected).
- Runtime 79.4 s. (All 17,205 A-A pairs were already checked by bitset BFS; the audit
  samples 200 of them with the second method.)

## 5. Limits / interpretation

- Exhaustive within the explicit 1621-cover union, and exhaustive for the requested
  186-cover pool. A finite computation; not a proof about all valid 2-covers.
- A connected difference `k=1` is expected generically for two roughly half-overlapping
  random 100-line covers (dense bipartite intersection graph); this orbit's differences
  are large (mostly `|P|` 60–90) and remain connected even for its rare size-24/28 trades.
- To obtain nontrivial component hybrids one would need a pair with `k >= 2` outside
  this pool (e.g. constructed covers with two separated trade supports, or other
  orbits), which this task did not find. Absence here says nothing against the existence
  of asymmetric 2-covers or a Y0-disjoint cover.

## 6. Reproduction

```powershell
python scratch/m2-hybrids186-round13/reconstruct_known1428.py
python scratch/m2-hybrids186-round13/load_pools.py
python scratch/m2-hybrids186-round13/analyze_pairs.py          # A-A, 17,205 pairs
python scratch/m2-hybrids186-round13/scan_pairs.py A-B         # 265,608 pairs
python scratch/m2-hybrids186-round13/scan_pairs.py A-E,B-E,E-E,B-B
python scratch/m2-hybrids186-round13/audit_connectivity.py     # NetworkX audit, 13,545 pairs
python scratch/m2-hybrids186-round13/summarize_results.py      # aggregates/asserts totals
```

Observed wall times: reconstruct ~7 s, analyze 3.1 s, A-B 28.1 s, A-E 0.3 s,
B-E 1.9 s, E-E <0.1 s, B-B 150.5 s, audit 79.4 s. Dependencies: Python 3.12 with
numpy/networkx (already in the environment), `wplane`/quotient/common read-only from
tracked experiments. No gcc binary was built or run in the final workflow.
