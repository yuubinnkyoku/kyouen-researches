# n11 k153/k154 class-30118 frontier scratches + k154-end refresh - THIRTY-SEVENTH HOST, third log (2026-12-01)

Same-session continuation of the thirty-seventh-host second log
(97416db9): non-commit pre-adoption scratch measurements of the
two worklist rows pinned by the k152-end refresh worklist
(2e78c679...), then the hypothetical refresh at the k154-end
chain point. NOTHING here adopts a row, consumes a verdict, or
claims a board outcome. Environment unchanged from the first
log (trio 154f3b7a pins, zig 0.13.0 d45312e6, third_impl.js
08ea958f; k18 calibration byte-exact 40a6aa78 / 04975a19).

## New measurements k153/k154

- k153 = s5 753170 `1157426203745845249:65536` legal 87 -
  **LOSS(2), gate nodes 3,560,392 = 23.7%**, 4/4 node-exact,
  raws 63a1d024 x4 (input csv e864b90f...). third pair:
  LOSS(2), nodes 4,080,463, expansions 2,299,627, ttOverwrites
  335,741, legal 87 == 87 clean, pair node-identical
  (wall 12.38/12.57 s).
- k154 = s5 754462 `1152922604118474753:66560` legal 100 -
  **LOSS(2), gate nodes 3,411,665 = 22.7%**, 4/4 node-exact,
  raws c725ddd0 x4 (input csv 6e0c415e...). third pair:
  LOSS(2), nodes 3,921,529, expansions 2,204,030, ttOverwrites
  266,277, legal 100 == 100 clean, pair node-identical
  (wall 11.86/11.99 s).

Both resolved well inside the 15M budget, zero cutoffs, both
implementations agree. Two LOSS rows flip no owner class (as
measured, not asserted).

Hypothetical chain-end pins (owner-pending, this host):
k153-end
ef70ca5b1748c327751d9492a150b0f91c8b17c2d584d888706fcd79547f2ad1
(7,061 rows), k154-end
358937652ef2710ff73f1b2f30652c489340fe238e22de9a02e65ddd17a2bc96
(7,062 rows, chain/k154_end.cache kept). The k151/k152 chain-end
pins 5bc75d16 (7,059 rows) and 1f4226fb (7,060 rows) were
re-verified byte-exact during the same rebuild pass.

## k154-end hypothetical refresh (read-only planning)

CACHE = k154-end hypothetical chain cache 35893765 (k148-end
chain 5869aec9 + the six LOSS rows k149..k154). Three-region
clone of the published k22 refresh script f306885e
(rroot/a/b/c/EXP/scripts/refresh.py); all five planning inputs
sha-pinned and verified (graph 54f9c364 / update8 b658290a /
board 954d3a10 / policy 78655e94 / quarantine 81d23160). The
refresh ran TWICE, all four outputs byte-identical per run pair:
closure-classes 041edef0..., per-root-coverage 647d40c1...,
probe-worklist 4f2b496d... (64,062 data rows), refresh-summary
e9482135...

**k154-end hypothetical refresh census**: unknown 34,179
(unchanged; LOSS rows flip nothing), free_now 39, excluded_now
341, excluded 390, closure ladder 793 unchanged. Frozen update8
resolved 383 / remaining_now 31,179 / groups_free_now 131
unchanged. Joint greedy 41,034 -> 41,032 (unique groups 2,115),
group_best_options_nonfree 2,060. Worklist 64,064 -> 64,062.
closure_classes_first remains EMPTY. Class 30118 consumption:
35 -> 33 after k153/k154 (two direct children consumed, all as
measured).

Next candidates pinned by the k154-end worklist (all serving
class 30118, class_unknown_now 33): k155 = s5 773515
`1152922604118507521:65536` legal 100, k156 = s5 795949
`1152922604118605825:65536` legal 92, k157 = s5 826438
`1161929803373215745:65536` legal 90, then s5 827401
`1152922604118474753:67584` legal 99, s5 840491
`1152922604118474769:65536` legal 85.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 5343 and all others):
UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. All
rows k153/k154, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the WIN rows
(k105/k108/k122/k125/k133/k136/k139) and the whole k42..k89 block
stay with the chain owner. This session ran without access to
the user's computer (scheduled-task mode); only the GitHub
repository and the sandbox were used. Single continuous session,
no sandbox reset mid-run.
