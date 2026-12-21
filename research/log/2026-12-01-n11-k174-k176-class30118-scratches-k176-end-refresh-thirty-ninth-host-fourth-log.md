# n11 k174..k176 class-30118 frontier scratches + k176-end refresh (closure head 30118 now listed) - THIRTY-NINTH HOST FOURTH LOG (2026-12-01)

Thirty-ninth host, fourth log, same session, same environment as
the thirty-ninth-host first/second/third logs (commits 42177536 /
668d4634 / 4762c144). Non-commit pre-adoption scratch measurements
of the three worklist rows pinned by the k173-end refresh
(k174/k175/k176 = the three k173-end worklist heads, all serving
class 30118), then the hypothetical refresh at the k176-end chain
point. NOTHING here adopts a row, consumes a verdict, or claims a
board outcome. All 11x11 outcomes stay UNKNOWN.

## New measurements k174/k175/k176 (all pre-adoption scratch)

- k174 = s5 895731 `1152922604118999041:65536` legal 100 -
  **LOSS(2), gate nodes 3,804,932 = 25.4%**, 4/4 node-exact and
  byte-identical raws ff370940 x4 (input csv f674be56...). third
  pair: LOSS(2), nodes 4,448,335, expansions 2,324,357, ttOverwrites
  528,451, legal 100 == 100 clean, wall 14.78/14.78 s.
- k175 = s5 895794 `1152922604118736897:65536` legal 97 -
  **LOSS(2), gate nodes 3,246,342 = 21.6%**, 4/4 node-exact and
  byte-identical raws 30829a04 x4 (input csv 64ba1736...). third
  pair: LOSS(2), nodes 3,717,242, expansions 2,080,794,
  ttOverwrites 192,431, legal 97 == 97 clean, wall 12.26/12.06 s.
- k176 = s5 895825 `1152922604118491137:65536` legal 90 -
  **LOSS(2), gate nodes 5,766,651 = 38.4%**, 4/4 node-exact, raws
  6d5a7185 x2 plus 859277bb x2 (wall_s bookkeeping variety,
  k140/k145/k149/k160/k161/k163/k169 precedent; input csv
  7f4d16cf...). third pair: LOSS(2), nodes 6,646,062, expansions
  3,699,713, ttOverwrites 2,457,667, legal 90 == 90 clean, wall
  21.85/21.76 s.

All three resolved well inside the 15M budget, zero cutoffs, both
implementations agree on every row. Three LOSS rows flip no owner
class (as measured, not asserted).

## Hypothetical chain-end pins (owner-pending, this host)

k174-end 64283365... (7,082 rows), k175-end 62487d37... (7,083),
k176-end 188787248f5a716e67426be4275cb7e1fa8a80e30bdebbe8d49d8b4bdfec2600
(7,084 rows, chain kept). All extend the byte-exact k173-end
b5b62379 chain merge of the third thirty-ninth-host log.

## k176-end hypothetical refresh (read-only planning)

CACHE = k176-end hypothetical chain cache 18878724 (7,084 rows).
Three-region clone of the published k22 refresh script f306885e
(clone sha256 f3a8ec4e..., line-diff 3 hunks: docstring / CACHE
path / expected cache sha, every computation byte identical); all
five planning inputs sha-pinned and verified (graph 54f9c364 /
update8 b658290a / board 954d3a10 / policy 78655e94 / quarantine
81d23160). Ran TWICE, all four outputs plus stdout byte-identical
per run pair: closure-classes
1260f5be7f54ea5b1981dbd7c6f0efed7980e71d96cb8f90f228acaa94952941,
per-root-coverage
ccaa6ac54b58b7c01ac5441aacf8d5c9b2a5e85b1828cd8251f2eaa319aa68b9,
probe-worklist
786f8223418d9fd55157f2549e63d8cab27e1237aba31c41167ae68175f7e964
(64,040 data rows), refresh-summary
aba47d0f3a212c5b9f2ea1397345cd5cd77b47cd6ca31f6bafc3171eb083a6eb,
stdout a18cd417... x2 identical.

**k176-end census**: unknown 34,179 (unchanged; LOSS rows flip
nothing), free_now 39, excluded_now 341, excluded 390, closure
ladder 793 unchanged, frozen update8 remaining_now 31,179 /
groups_free_now 131 unchanged, joint greedy 41,013 -> 41,010
(unique groups 2,115), group_best_options_nonfree 2,060, worklist
64,043 -> 64,040 (three rows k174..k176 consumed). Class 30118
consumption: 14 -> 11.

**Structural change (first time on this host)**:
closure_classes_first, empty in every refresh from k161-end through
k173-end, is now NON-EMPTY and lists exactly one entry: class
30118 (class_mask [1152922604118474753, 65536], groups served
{0,40}/{0,80}/{36,10}/{36,110}, unknown_now 11). As measured, with
11 unknown children remaining this is the first closure-ladder
class reaching the closure head position in the hypothetical
scratch chain; closing it would take 11 more LOSS (or other)
verdicts owned by the chain owner, NOT this host. No closure is
claimed here.

Next candidates pinned by the k176-end worklist (all serving class
30118, class_unknown_now 11): k177 = s5 895876
`1152922604118482945:65536` legal 99, k178 = s5 895992
`1152922606265958401:65536` legal 100, k179 = s5 896044
`1152922604655345665:65536` legal 94, then s5 896091
`1152922604152029185:65536` legal 90, s5 896208
`1152927002164985857:65536` legal 95, s5 896248
`1152924803141730305:65536` legal 95.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 5343 and all others):
UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. All
rows k174..k176, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the closure_classes_first listing
of class 30118 is a planning-position fact, not a closure claim;
the WIN rows (k105/k108/k122/k125/k133/k136/k139) and the whole
k42..k89 block stay with the chain owner. This session ran without
access to the user's computer (scheduled-task mode); only the
GitHub repository and the sandbox were used. Single continuous
session, no sandbox reset mid-run. Latest main re-checked before
publishing this log; no conflicting n11-lane publication observed.