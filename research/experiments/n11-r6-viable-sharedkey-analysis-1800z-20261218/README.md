# n11 r6 viable shared-key analysis (1800z, 2026-12-18): the r6 measurement-queue head is key-disjoint (top-6 union == sum == 307; ranks 1-7 share zero keys), so the published per-class queue costs are honest -- while 3,362 keys sit on 2-3 viable-class boundaries each (the 8816/8820/9030 mechanism mapped in full) and 44/46 of class-5343's boundary keys serve 2+ unknown classes

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All quantities are PROJECTIONS conditional
  on the chain owner adopting the r6 source stack (merged 20261121 cache
  + update8 receipts + 1015z ledger decisive + 1300z residual-5 +
  November canonical chain head k20). WIN/LOSS adjudication is
  chain-owner only.
- This kit measures the KEY-LEVEL structure of the published r6 viable
  ranking (`n11-ifadopted-r6-headannex-reprojection-1630z-20261218`).
  It produces no new verdicts and no new class statuses; it recomputes
  the r6 state fail-closed from the pinned sources and analyzes which
  single measurements are shared between classes.

## What this is

The r6 kit's measurement queue is costed PER CLASS (5343@46, 13342@50,
5473/16957@51, ...). If two classes' unknown boundaries shared keys, a
battery for one would partially measure the other, and the per-class
costs would double-count. The r6w layer showed one instance of the
reverse phenomenon -- one WIN key (s5_index 313364) excluding three
classes at once (8816/8820/9030) -- which raises the general question:
how much key sharing is there across the queue, in both directions
(cost saving and cross-impact)? This kit answers it exhaustively:

1. **Queue honesty (cost direction).** For each of the 619 viable
   classes in published rank order: how many of its unknown keys were
   already on a higher-ranked class's boundary (`shared_with_higher`),
   i.e. the true marginal cost of the queue.
2. **Cross-impact map (both directions).** Every key that serves 2-3
   viable classes: a LOSS on it shrinks every served class's unknown
   count; a WIN on it excludes every served class at once.
3. **Full-universe blast radius.** Over all 32,985 unknown classes
   under r6 (not just the viable ranking): per key, how many unknown
   classes it serves.

## Method

`scripts/viable_sharedkey_analysis.py` (fail-closed, deterministic,
~4 s single slice, no checkpointing needed):

- 12 pinned inputs sha-verified (A0), including the four published r6
  kit outputs (viable CSV / summary / class-delta / closure CSV) at
  their published sha256 values.
- The r6 source stack is ingested with the same fail-closed discipline
  as the 1700z/1630z kits: canonical-safe and quarantine checks on
  every cache/head row, conflict checks at every source join (A2-A6).
  The stack composition is asserted exactly: cache in-universe 13 +
  receipts 23 = 36 (published baseline known_universe_indices); head
  in-universe 1,084 (the 1600z kit's A13); known stack 1,084 + 23 +
  3,015 = 4,122 (published ifadopted_r6 known_universe_indices).
- **A7**: the r6 headline (free 46 / excluded_now 1,528 / unknown
  32,985 / excluded 390) is reproduced from the pinned sources before
  any analysis output is written -- a third independent reproduction of
  the 1630z kit's headline (after its own run and the 1700z session's
  field-exact cross-check).
- **A8**: all 619 per-class unknown counts match the published r6
  viable CSV field-exactly.
- **A9**: the 8816/8820/9030 mechanism is verified at key level: the
  published r6->r6w newly-excluded set is exactly the triple, and
  s5_index 313364's unknown-side blast radius is exactly the triple.
- Analysis outputs are written only after all audits pass. Two
  complete runs produce byte-identical outputs (verified in-session).

## Results (all PROJECTIONS under the r6 stack)

**1. The queue head is key-disjoint -- per-class costs are honest.**

- Ranks 1-7 (5343@46, 13342@50, 5473@51, 16957@51, 15601@54, 8816@55,
  3392@56) share ZERO keys with any higher-ranked class. The top-6
  union is 307 == the top-6 sum: closing all six costs exactly 307
  distinct measurements, no savings possible by reordering.
- The first shared key appears at rank 8 (class 6547 shares s5_index
  116023 with rank-7 class 3392). Top-50: sum 2,799, union 2,787
  (0.4%). Over the whole 619-class ranking: sum 51,022 incidences over
  47,565 distinct keys.
- Conclusion: the published r6 queue is already key-level optimal at
  the head; sequential per-class batteries in rank order do not
  double-measure.

**2. Cross-impact is real but points down-rank.**

- 3,362 keys serve 2-3 viable classes (3,267 @ 2, 95 @ 3). A WIN on
  any of them excludes every viable class it serves at once (the
  8816/8820/9030 pattern); a LOSS shrinks all of them.
- Rank-1 class 5343: 5 of its 46 keys serve 6 other viable classes
  (ranks 170-608; one key, s5_index 124331, serves 5343 + 3535 + 3536).
  An all-LOSS 5343 battery gives collateral progress on those classes;
  a WIN on any of the 5 shared keys excludes 5343 AND one more viable
  class.
- Rank-4 class 16957: 6 keys serve 7 other viable classes (ranks
  191-564). Rank-2/3: 2 keys each. Rank-5 class 15601: none.
- The full map is `output/multi-service-keys.csv` (3,362 rows, with
  full-universe blast radius per key).

**3. Full-universe blast radius (32,985 unknown classes).**

- 957,643 distinct unknown keys; radius distribution 1: 5,059 / 2:
  44,420 / 3: 77,695 / 4: 830,469. Max radius 4: no single measurement
  can exclude more than 4 unknown classes at once under r6.
- The 8816 triple (radius 3) is therefore on the high side but not
  exceptional; the mechanism generalizes but is capped at 4.
- 44/46 of class-5343's boundary keys serve 2+ unknown classes: a
  5343 battery moves a large swath of the unknown universe regardless
  of outcome.
- Closure-scope fact: the 730 r6 closure classes have 54,368 distinct
  unknown boundary keys (measured; the published worklist_total 58,791
  is a planning quantity of the r6 greedy machinery and no identity is
  claimed).

## Strategic consequence for the lane program

- No restructuring of the queue head can save measurements: the r6
  queue order 5343 -> 13342 -> 5473/16957 -> 15601 -> 8816 -> ... is
  key-level cost-honest. Battery time should go to rank 1 (5343@46)
  as the r6 kit already recommends, with the added fact that its
  outcome moves 6 additional viable classes and ~44 co-served unknown
  classes.
- Multi-service keys are a measured, bounded risk: at most 4 unknown
  classes per key, and none of the top-7 classes' batteries can
  exclude another top-7 class (zero sharing).
- The r6w layer's "one row excludes three classes" finding is the
  radius-3 instance of a capped, fully-mapped phenomenon -- the
  chain-owner can read the exact blast radius of any pending row from
  `output/multi-service-keys.csv` before adopting it.

## Integrity checks (13/13 PASS, `output/audit-log.txt`)

A0 pins (12/12 sha) / A1 graph counts / A2 cache fail-closed (5,857
rows, 13 in-universe, 0 conflicts, 0 quarantined, canonical-safe) /
A3 receipts (23 in-universe; 13+23=36 == published baseline
known_universe_indices) / A4 ledger (3,224 rows, 3,015 unique
in-universe == published decisive_keys, 0 conflicts) / A5 residual-5
(5 keys, 0 conflicts) / A6 head (6,928 = 234 WIN + 6,694 LOSS, 1,084
in-universe == the 1600z A13, 0 conflicts, canonical-safe) / A7 r6
headline reproduction / A8 619/619 per-class unknown counts field-exact
/ A9 8816-triple mechanism at key level / A10 incidence arithmetic
(sum 51,022 == sum, 47,565 distinct) / X1 queue-head disjointness
(ranks 1-7 zero shared, top-6 union == sum == 307) / X2 cumulative
closure (cumulative marginal over 619 ranks == 47,565 distinct keys).

Determinism: two complete runs, 4/4 output files byte-identical.

## Files

- `scripts/viable_sharedkey_analysis.py` -- the analysis (single-file,
  fail-closed, no checkpoint needed).
- `output/sharedkey-summary.json` -- headline numbers, distributions,
  12 pins, epistemic state.
- `output/queue-marginal-cost.csv` -- 619 rows: per viable class in
  rank order, own/shared/marginal cost, cumulative distinct keys,
  multi-service key count, co-served viable classes, external
  coverage.
- `output/multi-service-keys.csv` -- 3,362 rows: every key serving 2+
  viable classes, with served classes/ranks and full-universe blast
  radius.
- `output/audit-log.txt` -- 13/13 PASS.

## Referenced inputs (all sha-pinned in-script, A0; all published on main)

| pin | repo path | sha256 |
|---|---|---|
| dependency_graph | research/experiments/n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz | 2c24c3ba9db28b02a20bfa04beb0d599bfba139e035cb495b006511a2ea130f2 |
| merged_cache | research/experiments/n11-s4bd-fresh-corpus-regen-20261121/output/merged-exact-s5-after-js-probe-13-plus-freshregen-20261121.cache | 4fee9d5ec78a825b487cc4706bc303b6828ea3be162268c307acb448f6c91e12 |
| update8_plan | research/experiments/n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json | b658290aa941c105035aa3b9b13741cd95b5032b9b7fb7d61b2aed0d0cea6719 |
| ledger_csv | research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/ledger-measured-rows.csv | 47ae3ad9039f1105ef46ce4bca6f8393ea16f9d197bda5da5916c735a5b0f7ee |
| residual5_csv | research/experiments/n11-residual-children-5key-measurement-1300z-20261218/output/residual-children-verdicts-1300z.csv | 9c6aa11c1880079336ddce2c1ec15d9430ab644d4e9170d7282a086bcd5da6b3 |
| head_cache | research/experiments/n11-k20-415108-15m-adoption-20261129/output/merged/merged-exact-s5-chain-plus-k20-415108-15m-20261129.cache | a6dfdd15854850dbfa28efdbe08b72472ed09f6ad8aa342adbd204a32469a5b5 |
| quarantine | results/n11-s5-evidence-quarantine.json | 81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9 |
| evidence_policy | research/experiments/n11-frontier-selection-20261005/scripts/s5_evidence_policy.py | 78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2 |
| published_r6_viable | research/experiments/n11-ifadopted-r6-headannex-reprojection-1630z-20261218/output/closure-candidates-viable-ifadopted-r6.csv | 762ee9e127cb97c6d217e4fb12afc941fe3bc29e475154625b4a10d4cd624e2d |
| published_r6_summary | research/experiments/n11-ifadopted-r6-headannex-reprojection-1630z-20261218/output/ifadopted-summary.json | 3611a54c8fabcdd07a199fd8b6cecca38b41a9590dcdd2d8848d2a816232a270 |
| published_r6_delta | research/experiments/n11-ifadopted-r6-headannex-reprojection-1630z-20261218/output/class-delta-ifadopted-r6.csv | 550702924f3ba1e53e7f42a60cfc4e2f6c0e177ce6e71a7f32c1bea739182ae5 |
| published_r6_closure | research/experiments/n11-ifadopted-r6-headannex-reprojection-1630z-20261218/output/closure-classes-ifadopted-r6.csv | a9a95bf2abfc60c1484792436cb0fc11dadfaa73392de24fba14495593719580 |

## Reproduce

```sh
# stage the 12 pinned inputs at their repo paths (all on main), then:
python3 scripts/viable_sharedkey_analysis.py
# ~4 s, single slice, no arguments; fails closed on any pin/audit drift.
```

## Sources (public main only)

The 1630z r6 head-annex reprojection kit (r6/r6w variants, viable
ranking, class delta), the 1600z chain-head coverage audit (head
identification, A13), the 1500z 8816 win-child kit (the radius-3
instance), the 1300z r5 re-projection and residual-5 measurement, the
1230z refresh, the 1015z ledger refresh, the k20 adoption kit (chain
head of record), the 20261121 corpus regen, the update8 plan kit, the
joint s5 proof planning kit (dependency graph). Verdicts NOT consumed;
11x11 UNKNOWN.
