# n11 k168..k170 class-30118 frontier scratches + k170-end refresh - THIRTY-NINTH HOST SECOND LOG (2026-12-01)

Thirty-ninth host, second log, same session, same environment as the
thirty-ninth-host log (commit 42177536). Non-commit pre-adoption
scratch measurements of the three worklist rows pinned by the
k167-end refresh (k168/k169/k170 = the three k167-end worklist
heads, all serving class 30118), then the hypothetical refresh at
the k170-end chain point. NOTHING here adopts a row, consumes a
verdict, or claims a board outcome. All 11x11 outcomes stay
UNKNOWN.

## New measurements k168/k169/k170 (all pre-adoption scratch)

- k168 = s5 891480 `1152931400211496961:65536` legal 96 -
  **LOSS(2), gate nodes 3,333,277 = 22.2%**, 4/4 node-exact and
  byte-identical raws 4da63f37 x4 (input csv d9402343...). third
  pair: LOSS(2), nodes 3,834,634, expansions 2,137,082, ttOverwrites
  237,589, legal 96 == 96 clean, wall 12.69/12.88 s.
- k169 = s5 892933 `1152921573326324736:1056768` legal 89 -
  **LOSS(2), gate nodes 4,218,853 = 28.1%**, 4/4 node-exact, raws
  f645827f x3 plus cef53b4c (wall_s 9 vs 8 bookkeeping variety,
  k140/k145/k149/k160/k161/k163 precedent; input csv 3dc2484d...).
  third pair: LOSS(2), nodes 4,897,111, expansions 2,653,517,
  ttOverwrites 853,084, legal 89 == 89 clean, wall 16.44/15.75 s.
- k170 = s5 893349 `1152922604118474757:65536` legal 99 -
  **LOSS(2), gate nodes 3,182,201 = 21.2%**, 4/4 node-exact and
  byte-identical raws 0da57e43 x4 (input csv e2158c40...). third
  pair: LOSS(2), nodes 3,664,376, expansions 2,041,930,
  ttOverwrites 170,161, legal 99 == 99 clean, wall 12.55/12.40 s.

All three resolved well inside the 15M budget, zero cutoffs, both
implementations agree on every row. Three LOSS rows flip no owner
class (as measured, not asserted).

## Hypothetical chain-end pins (owner-pending, this host)

k168-end 1f949478... (7,076 rows), k169-end 23732910... (7,077),
k170-end f5037713ccdf0d06bb313c196d0fca989bcc811e3a91a98e5fe47a56d286f090
(7,078 rows, chain kept). All extend the byte-exact k167-end
387d195d chain merge of the first thirty-ninth-host log.

## k170-end hypothetical refresh (read-only planning)

CACHE = k170-end hypothetical chain cache f5037713 (7,078 rows).
Three-region clone of the published k22 refresh script f306885e
(clone sha256 0d93f7a4..., line-diff 3 hunks: docstring / CACHE
path / expected cache sha, every computation byte identical); all
five planning inputs sha-pinned and verified (graph 54f9c364 /
update8 b658290a / board 954d3a10 / policy 78655e94 / quarantine
81d23160). Ran TWICE, all four outputs plus stdout byte-identical
per run pair: closure-classes
0d69df62a92c361e0bdc76cd3ab62377366c27626e11018c7136ba66faabb12d,
per-root-coverage
b1f8a570e41d81ea99108d32d2816629d1db3f8c16d1efa6ac1bea2b28197ab1,
probe-worklist
68667cb83f9d1b51cd564270ca59dbf93ff1d8abe80f3e483e936553834a8e74
(64,046 data rows), refresh-summary
c708a37adfd02bd76804e8313c97982515734969a0f710f802ad1ed3b282ef82,
stdout f5bae857... x2 identical.

**k170-end census**: unknown 34,179 (unchanged; LOSS rows flip
nothing), free_now 39, excluded_now 341, excluded 390, closure
ladder 793 unchanged, frozen update8 remaining_now 31,179 /
groups_free_now 131 unchanged, joint greedy 41,019 -> 41,016
(unique groups 2,115), group_best_options_nonfree 2,060, worklist
64,049 -> 64,046 (three rows k168..k170 consumed),
closure_classes_first remains EMPTY. Class 30118 consumption:
20 -> 17.

Next candidates pinned by the k170-end worklist (all serving class
30118, class_unknown_now 17): k171 = s5 894448
`1152921573326324736:17825792` legal 101, k172 = s5 894552
`1152922604118474755:65536` legal 96, k173 = s5 895602
`1152921573326324736:34360786944` legal 101, then s5 895731
`1152922604118999041:65536` legal 100, s5 895794
`1152922604118736897:65536` legal 97, s5 895825
`1152922604118491137:65536` legal 90.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 5343 and all others):
UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. All
rows k168..k170, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the WIN rows
(k105/k108/k122/k125/k133/k136/k139) and the whole k42..k89 block
stay with the chain owner. This session ran without access to the
user's computer (scheduled-task mode); only the GitHub repository
and the sandbox were used. Single continuous session, no sandbox
reset mid-run. Latest main re-checked before publishing this log;
no conflicting n11-lane publication observed.