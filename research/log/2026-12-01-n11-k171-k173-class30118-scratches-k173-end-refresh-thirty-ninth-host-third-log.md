# n11 k171..k173 class-30118 frontier scratches + k173-end refresh - THIRTY-NINTH HOST THIRD LOG (2026-12-01)

Thirty-ninth host, third log, same session, same environment as the
thirty-ninth-host first and second logs (commits 42177536 /
668d4634). Non-commit pre-adoption scratch measurements of the
three worklist rows pinned by the k170-end refresh (k171/k172/k173
= the three k170-end worklist heads, all serving class 30118),
then the hypothetical refresh at the k173-end chain point. NOTHING
here adopts a row, consumes a verdict, or claims a board outcome.
All 11x11 outcomes stay UNKNOWN.

## New measurements k171/k172/k173 (all pre-adoption scratch)

- k171 = s5 894448 `1152921573326324736:17825792` legal 101 -
  **LOSS(2), gate nodes 3,949,108 = 26.3%**, 4/4 node-exact and
  byte-identical raws 0ed6689b x4 (input csv c4b89a1a...). third
  pair: LOSS(2), nodes 4,598,566, expansions 2,462,295, ttOverwrites
  633,422, legal 101 == 101 clean, wall 15.92/15.52 s.
- k172 = s5 894552 `1152922604118474755:65536` legal 96 -
  **LOSS(2), gate nodes 3,208,899 = 21.4%**, 4/4 node-exact and
  byte-identical raws f5cf49de x4 (input csv d45b9744...). third
  pair: LOSS(2), nodes 3,699,497, expansions 2,051,196,
  ttOverwrites 178,906, legal 96 == 96 clean, wall 12.94/12.52 s.
- k173 = s5 895602 `1152921573326324736:34360786944` legal 101 -
  **LOSS(2), gate nodes 3,281,889 = 21.9%**, 4/4 node-exact, raws
  e77567ff x1 plus 4a109d96 x3 (wall_s 6 vs 7 bookkeeping variety,
  k140/k145/k149/k160/k161/k163/k169 precedent; input csv
  b72a5e81...). third pair: LOSS(2), nodes 3,793,099, expansions
  2,092,290, ttOverwrites 211,318, legal 101 == 101 clean, wall
  13.28/13.54 s.

All three resolved well inside the 15M budget, zero cutoffs, both
implementations agree on every row. Three LOSS rows flip no owner
class (as measured, not asserted).

## Hypothetical chain-end pins (owner-pending, this host)

k171-end e5e1229d... (7,079 rows), k172-end f19d5c11... (7,080),
k173-end b5b62379ce76f914d39dc29a577e92a00ab4012177bf604cefcdff8720496b42
(7,081 rows, chain kept). All extend the byte-exact k170-end
f5037713 chain merge of the second thirty-ninth-host log.

## k173-end hypothetical refresh (read-only planning)

CACHE = k173-end hypothetical chain cache b5b62379 (7,081 rows).
Three-region clone of the published k22 refresh script f306885e
(clone sha256 afb68b86..., line-diff 3 hunks: docstring / CACHE
path / expected cache sha, every computation byte identical); all
five planning inputs sha-pinned and verified (graph 54f9c364 /
update8 b658290a / board 954d3a10 / policy 78655e94 / quarantine
81d23160). Ran TWICE, all four outputs plus stdout byte-identical
per run pair: closure-classes
9b624c741410c9727f1e17d31dbae29d20694c5fcc88999e3a83713c1d38461b,
per-root-coverage
b91b09a5efee928b6964bc0e983f13f83ae9573255cc5fea41cf0d01168f4262,
probe-worklist
b0b171174fe5f03a34fe2d6cc260bf936c9c423e18b3bb49ecf18badff4f953f
(64,043 data rows), refresh-summary
2606dff3e95ce7e4422b4e41431ce8e261eff47ae23e0dae24108f7e09f566e2,
stdout 6461339a... x2 identical.

**k173-end census**: unknown 34,179 (unchanged; LOSS rows flip
nothing), free_now 39, excluded_now 341, excluded 390, closure
ladder 793 unchanged, frozen update8 remaining_now 31,179 /
groups_free_now 131 unchanged, joint greedy 41,016 -> 41,013
(unique groups 2,115), group_best_options_nonfree 2,060, worklist
64,046 -> 64,043 (three rows k171..k173 consumed),
closure_classes_first remains EMPTY. Class 30118 consumption:
17 -> 14.

Next candidates pinned by the k173-end worklist (all serving class
30118, class_unknown_now 14): k174 = s5 895731
`1152922604118999041:65536` legal 100, k175 = s5 895794
`1152922604118736897:65536` legal 97, k176 = s5 895825
`1152922604118491137:65536` legal 90, then s5 895876
`1152922604118482945:65536` legal 99, s5 895992
`1152922606265958401:65536` legal 100, s5 896044
`1152922604655345665:65536` legal 94.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 5343 and all others):
UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. All
rows k171..k173, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the WIN rows
(k105/k108/k122/k125/k133/k136/k139) and the whole k42..k89 block
stay with the chain owner. This session ran without access to the
user's computer (scheduled-task mode); only the GitHub repository
and the sandbox were used. Single continuous session, no sandbox
reset mid-run. Latest main re-checked before publishing this log;
no conflicting n11-lane publication observed.