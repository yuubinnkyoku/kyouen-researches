# n11 k147/k148 class-30118 frontier scratches + k148-end refresh - THIRTY-SIXTH HOST, second log (2026-12-01)

Same-session continuation of the thirty-sixth-host log (d0993e4f):
non-commit pre-adoption scratch measurements of the two worklist
rows pinned by the k146-end refresh worklist (0ff8c560...), then
the hypothetical refresh at the k148-end chain point. NOTHING
here adopts a row, consumes a verdict, or claims a board outcome.
Environment unchanged from the first log (trio 154f3b7a pins,
gate built with zig 0.13.0 d45312e6, third_impl.js 08ea958f).

## New measurements k147/k148

- k147 = s5 565239 `1152922741557428225:65536` legal 90 -
  **LOSS(2), gate nodes 2,876,544 = 19.2%**, 4/4 node-exact,
  raws f6e474b1 x4 (input csv 262875d2...). third pair:
  LOSS(2), nodes 3,248,595, expansions 1,941,455, ttOverwrites
  74,518, legal 90 == 90 clean, pair node-identical
  (wall 10.61/10.19 s).
- k148 = s5 598584 `1152923153874288641:65536` legal 82 -
  **LOSS(2), gate nodes 3,902,613 = 26.0%**, 4/4 node-exact,
  raws b357964d x4 (input csv 2574285a...). third pair:
  LOSS(2), nodes 4,418,904, expansions 2,628,653, ttOverwrites
  520,441, legal 82 == 82 clean, pair node-identical
  (wall 13.85/13.84 s).

Both resolved well inside the 15M budget, zero cutoffs, both
implementations agree. Two LOSS rows flip no owner class (as
measured, not asserted).

Hypothetical chain-end pins (owner-pending, this host):
k147-end
e1ded43ac737498aec736f8cb80a79a3f2077b385dcd8e139a2f7e1bcc85c0bb
(7,055 rows), k148-end
5869aec9317d79b8d3eff2b9a5c4bfc37e36dcd31dbc92714ec935f55c64f06e
(7,056 rows).

## k148-end hypothetical refresh (read-only planning)

CACHE = k148-end hypothetical chain cache 5869aec9 (k146-end
chain 122f0b02 + the two LOSS rows). Three-region clone of the
published k22 refresh script f306885e; all five planning inputs
sha-pinned and verified (graph 54f9c364 / update8 b658290a /
board 954d3a10 / policy 78655e94 / quarantine 81d23160). The
refresh ran TWICE, all four outputs byte-identical per run pair:
closure-classes 2dc65188..., per-root-coverage ca6eb74a...,
probe-worklist e0dc28b6... (64,068 data rows), refresh-summary
d2f4dd71...

**k148-end hypothetical refresh census**: unknown 34,179
(unchanged; LOSS rows flip nothing), free_now 39, excluded_now
341, excluded 390, closure ladder 793 unchanged. Frozen update8
resolved 383 / remaining_now 31,179 / groups_free_now 131
unchanged. Joint greedy 41,040 -> 41,038 (unique groups 2,115),
group_best_options_nonfree 2,060. Worklist 64,070 -> 64,068.
closure_classes_first remains EMPTY. Class 30118 consumption:
41 -> 39 after k147/k148 (two direct children consumed, all as
measured).

Next candidates pinned by the k148-end worklist (all serving
class 30118, class_unknown_now 39): k149 = s5 654829
`1155174403932160001:65536` legal 90, k150 = s5 657136
`1152922604118474753:66048` legal 90, then s5 683483
`1152922604185583617:65536` legal 97, s5 711038
`1152922604386910209:65536` legal 84, s5 753170
`1157426203745845249:65536` legal 87.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 5343 and all others):
UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. All
rows k147/k148, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the WIN rows
(k105/k108/k122/k125/k133/k136/k139) and the whole k42..k89 block
stay with the chain owner. This session ran without access to the
user's computer (scheduled-task mode); only the GitHub repository
and the sandbox were used.
