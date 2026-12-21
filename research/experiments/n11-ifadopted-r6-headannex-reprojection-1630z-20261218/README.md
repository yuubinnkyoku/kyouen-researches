# n11 ifadopted r6 head-annex re-projection (1630z, 2026-12-18): the November canonical chain head (k20) as a fifth verdict source closes 7 more classes for free (free 39 -> 46), excludes 125 more (excluded_now 1,403 -> 1,528), cuts the worklist by 1,334 keys, and moves the viable head to 5343@46 -- the 1600z bracket projection reproduced 32/32 through the independent full fail-closed reprojection; the 1500z 8816 WIN child additionally excludes 8820 and 9030 (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The k20 chain head rows, the ledger rows,
  the residual-children rows and the 8816 WIN-child row are used here only
  as CONDITIONAL sources. WIN/LOSS adjudication is chain-owner only; the
  head-adoption decision (annex) is the chain owner's, not this kit's.
- Every `free_now` / `excluded_now` statement below is a **PROJECTION
  conditional on the chain owner adopting the listed sources**.
- `verdict` values are per-row df-pn engine results at a cap, NOT board
  verdicts; nodes are bookkeeping.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The 1600z chain-head coverage audit identified the November canonical chain
head of record (`n11-k20-415108-15m-adoption-20261129`, 6,928 rows, sha256
`a6dfdd15...`) as the missing verdict source behind the r5 worklist's
"near-free well is dry" conclusion and named the "full frontier
re-projection with the head as a fifth source" as the natural next kit.
This kit is that re-projection, computed fail-closed across the WHOLE
19-root frontier (not bracket-scoped), with the 1500z class-8816 WIN cost
child as a further conditional layer:

- **baseline** = merged exact-S5 cache (2026-11-21) + update8 receipts.
  Reproduces the published 11-22 refresh headline (X1).
- **ifadopted / ifadopted2** = baseline + the 1015z ledger (all decisive /
  two_impl only). Reproduce the published 1230z headline (X1b).
- **ifadopted_r5 / ifadopted2_r5** = the above + the 1300z residual-5 LOSS
  keys. Reproduce the published 1300z r5 headline exactly (X8, new).
- **ifhead** = baseline + the chain head ONLY (no ledger): isolates what
  head adoption alone buys.
- **ifadopted_r6 / ifadopted2_r6** = the r5 variants + the chain head
  (the annex projection).
- **ifadopted_r6w** = ifadopted_r6 + the 1500z 8816 WIN cost child.

The graph was rebuilt from the published `build_dependency_graph.py`
(unmodified import, root-checkpointed, 53 s single slice) exactly as in the
1300z r5 kit; the rebuilt counts match (34,949 S4 classes / 962,525-key S5
cost universe / 20 roots) and the known 3-byte zlib framing difference in
the rebuilt gz is disclosed as before (the graph pin in the summary records
the rebuilt blob's sha).

## Headline results (all PROJECTIONS, adoption-pending)

ifadopted_r5 -> ifadopted_r6 (head annex):

- board-verified free classes **39 -> 46**. The 7 newly free classes are
  **8730, 8784, 10324, 10661, 10687, 12457, 23963** -- exactly the three
  1600z bracket free-candidates (23963/10324/12457) plus four classes
  outside the u56 bracket (8730/8784/10661/10687).
- **excluded_now 1,403 -> 1,528** (+125 classes with a WIN cost child in
  the head; includes the 6 bracket exclusions 20421/16757/16371/30345/
  12264/23101).
- unknown classes 33,117 -> 32,985; **worklist 60,125 -> 58,791** (-1,334).
- free thirds per root: root16 +6, root38 +5, root5 +4, root24 +4,
  root14 +2, root2 +2, root26 +1 (**+24 thirds total**).
- viable ranking 634 -> 619 rows; **new viable head 5343@46**, then
  13342@50, 5473@51, 16957@51, 15601@54, 8816@55, then the 56-band.
- joint greedy union 32,733 -> 35,816 (+3,083, **disclosed as-is**):
  the free-set change drops 24 joint groups (2,116 -> 2,092) whose keys
  previously entered the union for other groups "for free"; the remaining
  groups must re-add them. Same greedy-reselection phenomenon the r5 kit
  disclosed at +1, now larger because 132 classes changed status at once.
  The greedy union is a planning heuristic, not a proof metric; the
  fail-closed class statuses are unaffected.

ifhead (head alone, no ledger): free 32 -> 39 (+7: **exactly the same 7
classes**), excluded_now 23 -> 186, worklist 65,290 -> 64,226, joint greedy
43,163. Two structural readings:

- **The head and the ledger are complementary and independent free
  sources**: the 7 head-driven free classes are disjoint from the 7
  ledger/residual5-driven free classes (1016/10237/10968/11779/19299/
  20417/23482 are r5-only). Union = 46.
- Head adoption alone is NOT a substitute for ledger adoption (joint
  greedy 43,163 vs 32,733; excluded_now 186 vs 1,403): the annex value
  comes from stacking the head ON the ledger.

ifadopted_r6w (8816 WIN child on top of r6): 8816 goes excluded_now as the
1500z session declared -- **and the same WIN cost child also excludes 8820
and 9030** (3 classes, one key). This is a broader class consequence than
the 1500z declaration (8816 alone) and is new information for the
chain-owner: adopting the 1500z row excludes three viable classes, not one.
Free stays 46; worklist 58,791 -> 58,790.

## Integrity checks (30/30 PASS, `output/audit-log.txt`, deterministic)

- A0: 18 pinned inputs sha-verified (the r5 kit's 14 + head cache + 8816
  winchild CSV + published 1300z r5 summary + published 1600z per-class
  summary).
- A10-A14 (head ingestion, fail-closed): shape 6,928 = 234 WIN + 6,694
  LOSS; 0 quarantined, 0 noncanonical, 0 duplicates; **node-exact superset
  of the 2026-11-21 base** (0 missing / 0 verdict conflicts / 0 node
  mismatches; increment 1,071 rows, 76 WIN); **0 overlap with the 1015z
  ledger decisive keys**; **GLOBAL head-vs-update8-receipts check: 0
  shared indices at all** (1,084 head keys in universe, 5,844 outside;
  the receipts' 23 resolved indices touch none of them) -- the 1600z
  kit's disclosed non-bracket theoretical hole is closed unconditionally;
  the 1300z residual-5 rows are 5/5 node-exact in the head.
- A15 (8816 WIN child): s5_index 313364 in-universe at its recorded
  index, canonical-safe, unknown in every prior source, Board-regenerated
  child of class 8816, verdict WIN(1) gate 6,846,580 / third 7,891,406
  pair-identical at cap 15M (values as published by the 1500z kit).
- Reproductions: **X1** (11-22 refresh headline), **X1b** (1230z
  ifadopted/ifadopted2), **X8** (1300z ifadopted_r5/ifadopted2_r5, new),
  **X7** (1230z viable ranking 638/638 field-exact).
- **X10 (new)**: the 1600z bracket-scoped head-adoption projection is
  reproduced **32/32 classes** by this kit's independent full fail-closed
  re-projection (status and residual-unknown counts field-exact).
- **X11 (new)**: 8816 is unknown@55 under r6 and excluded_now under r6w,
  matching the 1500z declaration.
- X3: free-set monotonicity across all 9 variants
  (32 <= 35/34 <= 39/38 <= 46/45 <= 46; ifhead 39 with
  base <= ifhead <= ifadopted_r6).
- X6: the r5 4-class free delta reproduced exactly.
- X4/X5: ledger class-health 785/789 consistent (same 4 disclosed
  mismatches as 1230z/r5); all 3,224 ledger rows geometrically attributed.
- Determinism: two complete runs from independent checkpoints (different
  slicing) produced **8/8 output files byte-identical**.

## Strategic consequence for the lane program

- Under head adoption the "dry well" refills: **7 classes close for free**
  and the cheapest REAL closure among still-unknown classes is 5343 at 46
  measurements (then 13342@50, 5473/16957@51), confirming the 1600z reading
  fail-closed across the whole universe.
- The in-flight bracket batteries (1615z class-16757, 1630z class-23963
  claims) target classes whose r6 status is already determined under head
  adoption (16757 excluded, 23963 free). Their measurements remain
  valuable as independent engine cross-checks of head rows (the 1600z
  battery already reproduced 3 head rows node-exactly), but they are not
  on the r6 critical path.
- The decision structure for the chain owner is now quantified: (a) adopt
  the ledger (r5 state: free 39), (b) additionally annex the November
  chain head (r6: free 46, worklist -1,334), (c) additionally adopt the
  1500z 8816 WIN child (r6w: 3 viable classes excluded for one row).
  Each layer is independently audited and conflict-free everywhere it can
  be checked.

## Files

- `scripts/ifadopted_frontier_refresh_r6.py` -- the re-projection (the
  published r5 script with additive patches: head/winchild ingestion
  A10-A15, the 9-variant spec table, X8/X9/X10/X11 audits, r6 outputs;
  the r5 code path up to the variant machinery is unchanged).
- `scripts/resumable_build_graph.py` -- unchanged from the 1300z r5 kit
  (root-checkpointed rebuild of the dependency graph).
- `output/ifadopted-summary.json` -- all 9 variants, deltas, 18 pins,
  head/winchild ingestion stats.
- `output/per-root-coverage-ifadopted.csv` -- per-root free/uncovered/
  greedy across variants.
- `output/closure-classes-ifadopted-r6.csv` -- ranked closure classes
  under ifadopted_r6 (730 rows).
- `output/closure-candidates-viable-ifadopted-r6.csv` -- still-unknown
  viable ranking under ifadopted_r6 (619 rows, head 5343@46).
- `output/class-delta-ifadopted-r6.csv` -- all classes whose status
  changed r5 -> r6 / r6 -> r6w (135 rows).
- `output/unknown-delta-ifadopted-r6.csv` -- the 2,056 still-unknown
  classes whose unknown count shrank under r6 (the head's partial
  coverage, per class).
- `output/ledger-class-xcheck.csv` -- X4 byproduct (789 rows).
- `output/audit-log.txt` -- 30/30 PASS.

### Referenced inputs (all sha-pinned in-script, A0; all are published repo artifacts)

| pin | repo path | sha256 |
|---|---|---|
| dependency_graph | research/experiments/n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz | rebuilt locally (3-byte zlib framing difference disclosed; counts asserted A2) |
| merged_cache | research/experiments/n11-s4bd-fresh-corpus-regen-20261121/output/merged-exact-s5-after-js-probe-13-plus-freshregen-20261121.cache | 4fee9d5ec78a825b487cc4706bc303b6828ea3be162268c307acb448f6c91e12 |
| update8_plan | research/experiments/n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json | b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719 |
| board_source | research/experiments/n11-independent-exact-audit-20261010/scripts/independent.py | 954d3a104c1723ebb15b8c9bae63a4494f07f9eb73446a6d067c4fd6a4ba189f |
| evidence_policy | research/experiments/n11-frontier-selection-20261005/scripts/s5_evidence_policy.py | 78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2 |
| quarantine | results/n11-s5-evidence-quarantine.json | 81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9 |
| ledger_csv | research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/ledger-measured-rows.csv | 47ae3ad9039f1105ef46ce4bca6f8393ea16f9d197bda5da5916c735a5b0f7ee |
| class_health | research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/class-health-refresh.csv | b006b19672f3533fd4604a2ec88a890c5499e3cb88418b4a9c8ebf121e81345a |
| published_summary | research/experiments/n11-central-reply-19root-frontier-refresh-20261122/output/refresh-summary.json | recorded in summary pins |
| published_closure | research/experiments/n11-central-reply-19root-frontier-refresh-20261122/output/closure-classes.csv | recorded in summary pins |
| residual5_csv | research/experiments/n11-residual-children-5key-measurement-1300z-20261218/output/residual-children-verdicts-1300z.csv | 9c6aa11c1880079336ddce2c1ec15d9430ab644d4e9170d7282a086bcd5da6b3 |
| nearfree_csv | research/experiments/n11-19root-ifadopted-frontier-refresh-1230z-20261218/output/residual-children-nearfree.csv | 30982a31298a735c48322b7491e658301094170cb66401bb89d74e78edbada10 |
| published_1230z_summary | research/experiments/n11-19root-ifadopted-frontier-refresh-1230z-20261218/output/ifadopted-summary.json | d3e81b260ab9e1b230f133fcc1e96c937689c7445cb95224518ee7705cd0fb26 |
| published_1230z_viable | research/experiments/n11-19root-ifadopted-frontier-refresh-1230z-20261218/output/closure-candidates-viable-ifadopted.csv | 183db20fb22e1c8ef57144bb00808940902b1251ea6350c61393ad36f2141d24 |
| head_cache | research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache | a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5 |
| winchild_csv | research/experiments/n11-8816-winchild-measurement-1500z-20261218/output/winchild-verdict-8816.csv | c64e212ba9817390893470144c06905aa2212d80e4091fc66941d44685f4befb |
| published_1300z_summary | research/experiments/n11-ifadopted-r5-reprojection-1300z-20261218/output/ifadopted-summary.json | efbf8f8c7f5b1dea1d7de616e37e71b65e727b325e2fd05031f368322c46478e |
| published_1600z_perclass | research/experiments/n11-next-bracket-chain-head-coverage-1600z-20261218/output/per-class-summary.csv | f70acb4931399b47ceaf956dde6f17fadf881cd6fbec03858a43ed50ba93750f |

## Reproduce

```sh
# stage the 18 pinned inputs at their repo paths (all on main), then:
python3 scripts/resumable_build_graph.py <graph_out.gz> <summary_out.json> <ckpt.pkl> 240
# (single 53 s slice on the 1230z-class host; any number of slices is fine)
python3 scripts/ifadopted_frontier_refresh_r6.py [budget_seconds] [variant_ckpt.pkl]
# monolithic without args; with a budget it checkpoints after each variant
# and is resumed by re-running (slicing changes wall-clock only, never
# results; verified by two runs with different slicing, 8/8 byte-identical)
```

## Sources (public main only)

The 1600z chain-head coverage audit (head identification, bracket
projection, X10 target), the 1500z 8816 win-child kit (A15/X11 target), the
1300z r5 re-projection kit (r5 baseline, X8 target, resumable build), the
1300z 5-key measurement kit, the 1230z refresh kit, the 1015z ledger
refresh, the k20 adoption kit (chain head of record), the 20261121 corpus
regen, the 11-22 refresh, the update8 plan kit. Verdicts NOT consumed;
11x11 UNKNOWN.
