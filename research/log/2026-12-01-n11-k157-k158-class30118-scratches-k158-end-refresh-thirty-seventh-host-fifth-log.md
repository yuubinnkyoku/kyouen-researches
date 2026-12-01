# n11 k157/k158 class-30118 frontier scratches + k158-end refresh - THIRTY-SEVENTH HOST, fifth log (2026-12-01)

Same-session continuation of the thirty-seventh-host fourth log
(9686738c): non-commit pre-adoption scratch measurements of the
two worklist rows pinned by the k156-end refresh worklist
(dbbb46d4...), then the hypothetical refresh at the k158-end
chain point. NOTHING here adopts a row, consumes a verdict, or
claims a board outcome. Environment unchanged from the first
log (trio 154f3b7a pins, zig 0.13.0 d45312e6, third_impl.js
08ea958f; k18 calibration byte-exact 40a6aa78 / 04975a19).

## New measurements k157/k158

- k157 = s5 826438 `1161929803373215745:65536` legal 90 -
  **LOSS(2), gate nodes 6,160,576 = 41.1%**, 4/4 node-exact,
  raws 18673ab0 x4 (input csv ee76bf28...). third pair:
  LOSS(2), nodes 7,156,764, expansions 3,866,463, ttOverwrites
  2,964,390, legal 90 == 90 clean, pair node-identical
  (wall 21.20/21.35 s).
- k158 = s5 827401 `1152922604118474753:67584` legal 99 -
  **LOSS(2), gate nodes 6,203,259 = 41.4%**, 4/4 node-exact,
  raws c1f4d1c1 x4 (input csv 8336f021...). third pair:
  LOSS(2), nodes 7,180,330, expansions 3,887,368, ttOverwrites
  2,987,730, legal 99 == 99 clean, pair node-identical
  (wall 22.14/21.61 s).

Both resolved well inside the 15M budget, zero cutoffs, both
implementations agree. Two LOSS rows flip no owner class (as
measured, not asserted).

Hypothetical chain-end pins (owner-pending, this host):
k157-end
b688444369745c279fd124efecd7747331d07e093b7665595cb9c245bb1f9629
(7,065 rows), k158-end
0eedeb98abe2ca530b60a336f2b548a61e2cd2029224081d4ec8f8c93c225e77
(7,066 rows, chain/k158_end.cache kept). The k155/k156 chain-end
pins c75fbe0b (7,063 rows) and 79dc613c (7,064 rows) were
re-verified byte-exact during the same rebuild pass.

## k158-end hypothetical refresh (read-only planning)

CACHE = k158-end hypothetical chain cache 0eedeb98 (k148-end
chain 5869aec9 + the ten LOSS rows k149..k158). Three-region
clone of the published k22 refresh script f306885e
(rroot/a/b/c/EXP/scripts/refresh.py); all five planning inputs
sha-pinned and verified (graph 54f9c364 / update8 b658290a /
board 954d3a10 / policy 78655e94 / quarantine 81d23160). The
refresh ran TWICE, all four outputs byte-identical per run pair:
closure-classes 0c582a31..., per-root-coverage 10885c6a...,
probe-worklist 7a9c13a0... (64,058 data rows), refresh-summary
61e04eec...

**k158-end hypothetical refresh census**: unknown 34,179
(unchanged; LOSS rows flip nothing), free_now 39, excluded_now
341, excluded 390, closure ladder 793 unchanged. Frozen update8
resolved 383 / remaining_now 31,179 / groups_free_now 131
unchanged. Joint greedy 41,030 -> 41,028 (unique groups 2,115),
group_best_options_nonfree 2,060. Worklist 64,060 -> 64,058.
closure_classes_first remains EMPTY. Class 30118 consumption:
31 -> 29 after k157/k158 (two direct children consumed, all as
measured).

Next candidates pinned by the k158-end worklist (all serving
class 30118, class_unknown_now 29): k159 = s5 840491
`1152922604118474769:65536` legal 85, k160 = s5 855551
`1152922604118474817:65536` legal 98, then s5 878660
`1170937002627956737:65536` legal 98, s5 879328
`1152922604118474753:69632` legal 87, s5 887249
`1152922672837951489:65536` legal 92.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 5343 and all others):
UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. All
rows k157/k158, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the WIN rows
(k105/k108/k122/k125/k133/k136/k139) and the whole k42..k89 block
stay with the chain owner. This session ran without access to
the user's computer (scheduled-task mode); only the GitHub
repository and the sandbox were used. Single continuous session,
no sandbox reset mid-run.
