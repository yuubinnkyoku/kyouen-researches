# n11 k155/k156 class-30118 frontier scratches + k156-end refresh - THIRTY-SEVENTH HOST, fourth log (2026-12-01)

Same-session continuation of the thirty-seventh-host third log
(6ffa1770): non-commit pre-adoption scratch measurements of the
two worklist rows pinned by the k154-end refresh worklist
(4f2b496d...), then the hypothetical refresh at the k156-end
chain point. NOTHING here adopts a row, consumes a verdict, or
claims a board outcome. Environment unchanged from the first
log (trio 154f3b7a pins, zig 0.13.0 d45312e6, third_impl.js
08ea958f; k18 calibration byte-exact 40a6aa78 / 04975a19).

## New measurements k155/k156

- k155 = s5 773515 `1152922604118507521:65536` legal 100 -
  **LOSS(2), gate nodes 4,803,912 = 32.0%**, 4/4 node-exact,
  raws a0c434ad x4 (input csv 3e751781...). third pair:
  LOSS(2), nodes 5,610,416, expansions 2,996,369, ttOverwrites
  1,462,481, legal 100 == 100 clean, pair node-identical
  (wall 17.94/17.24 s).
- k156 = s5 795949 `1152922604118605825:65536` legal 92 -
  **LOSS(2), gate nodes 3,946,390 = 26.3%**, 4/4 node-exact,
  raws 6bd7d1c8 x3, 6cf4e115 (wall_s 7 vs 8, bookkeeping
  variety, k140/k145/k149 precedent; input csv c89e0122...).
  third pair: LOSS(2), nodes 4,557,887, expansions 2,487,411,
  ttOverwrites 611,815, legal 92 == 92 clean, pair
  node-identical (wall 13.81/13.91 s).

Both resolved well inside the 15M budget, zero cutoffs, both
implementations agree. Two LOSS rows flip no owner class (as
measured, not asserted).

Hypothetical chain-end pins (owner-pending, this host):
k155-end
c75fbe0b19ac6cb822e26022c53245700bc6c547af1ea855a581187a8afb91c6
(7,063 rows), k156-end
79dc613c628416f050b515842e7c1eced25d907ddbb136ad100f76303c1a3f6c
(7,064 rows, chain/k156_end.cache kept). The k153/k154 chain-end
pins ef70ca5b (7,061 rows) and 35893765 (7,062 rows) were
re-verified byte-exact during the same rebuild pass.

## k156-end hypothetical refresh (read-only planning)

CACHE = k156-end hypothetical chain cache 79dc613c (k148-end
chain 5869aec9 + the eight LOSS rows k149..k156). Three-region
clone of the published k22 refresh script f306885e
(rroot/a/b/c/EXP/scripts/refresh.py); all five planning inputs
sha-pinned and verified (graph 54f9c364 / update8 b658290a /
board 954d3a10 / policy 78655e94 / quarantine 81d23160). The
refresh ran TWICE, all four outputs byte-identical per run pair:
closure-classes 3132bc1b..., per-root-coverage 67be5f58...,
probe-worklist dbbb46d4... (64,060 data rows), refresh-summary
15d13313...

**k156-end hypothetical refresh census**: unknown 34,179
(unchanged; LOSS rows flip nothing), free_now 39, excluded_now
341, excluded 390, closure ladder 793 unchanged. Frozen update8
resolved 383 / remaining_now 31,179 / groups_free_now 131
unchanged. Joint greedy 41,032 -> 41,030 (unique groups 2,115),
group_best_options_nonfree 2,060. Worklist 64,062 -> 64,060.
closure_classes_first remains EMPTY. Class 30118 consumption:
33 -> 31 after k155/k156 (two direct children consumed, all as
measured).

Next candidates pinned by the k156-end worklist (all serving
class 30118, class_unknown_now 31): k157 = s5 826438
`1161929803373215745:65536` legal 90, k158 = s5 827401
`1152922604118474753:67584` legal 99, then s5 840491
`1152922604118474769:65536` legal 85, s5 855551
`1152922604118474817:65536` legal 98, s5 878660
`1170937002627956737:65536` legal 98.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 5343 and all others):
UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. All
rows k155/k156, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the WIN rows
(k105/k108/k122/k125/k133/k136/k139) and the whole k42..k89 block
stay with the chain owner. This session ran without access to
the user's computer (scheduled-task mode); only the GitHub
repository and the sandbox were used. Single continuous session,
no sandbox reset mid-run.
