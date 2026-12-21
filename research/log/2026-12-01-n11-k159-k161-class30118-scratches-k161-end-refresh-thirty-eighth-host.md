# n11 k159/k160/k161 class-30118 frontier scratches + k161-end refresh - THIRTY-EIGHTH HOST (2026-12-01)

Thirty-eighth host. Non-commit pre-adoption scratch measurements of the
three worklist rows pinned by the k158-end refresh worklist
(k159/k160 = the two k158-end worklist heads published in the
thirty-seventh-host fifth log, independently re-derived by this
host's k157-end refresh; k161 = the next head of the same
class-30118 ladder, order-4 of this host's k157-end worklist), then the hypothetical refresh at
the k161-end chain point. NOTHING here adopts a row, consumes a
verdict, or claims a board outcome. All 11x11 outcomes stay UNKNOWN.

## Environment reconstruction (all from published bytes, sha-verified)

- Gate sources trio at commit
  154f3b7a67b97e13acbaee8b04dc74ddca728d19: root 9193f5b6...,
  micro 5976935d..., quarantine 2e36d694...; zig 0.13.0 tarball
  d45312e6...; third_impl.js 08ea958f...
- Thirty-eighth-host gate binary built `zig c++ -std=c++20 -O2`;
  k18 calibration replayed: input csv 40a6aa78... regenerated
  byte-identically, GATE-PASS 88,268435456,2,2794769, wall_s 5.
- Chain rebuilt from the published k20 adoption kit merged head
  a6dfdd15 (6,928 rows) plus the k21..k154 published rows, all
  46 published chain-end pins reproduced byte-exact through
  k154-end 35893765 (7,062 rows).

## Cross-host corroboration of k155..k158 (independent, this host)

This host independently re-measured k155/k156/k157/k158 before reading
the parallel thirty-seventh-host fourth/fifth logs. All four gate
results are node-exact identical: k155 4,803,912; k156 3,946,390;
k157 6,160,576; k158 6,203,259, all LOSS(2) 4/4 inside 15M, and the
k156-end 79dc613c (7,064 rows) and k158-end 0eedeb98 (7,066 rows)
chain-end pins were reproduced byte-exact from the independent chain
rebuild. Independent two-implementation agreement (third_impl.js)
on all four as well. No conflict anywhere.

## New measurements k159/k160/k161

- k159 = s5 840491 `1152922604118474769:65536` legal 85 -
  **LOSS(2), gate nodes 1,740,435 = 11.6%**, 4/4 node-exact and
  byte-identical raws 2b93ce41 x4 (input csv 4267081f...). third
  pair: LOSS(2), nodes 1,980,938, expansions 1,154,615, ttOverwrites
  1,382, legal 85 == 85 clean, wall 12.52 s.
- k160 = s5 855551 `1152922604118474817:65536` legal 98 -
  **LOSS(2), gate nodes 3,402,567 = 22.7%**, 4/4 node-exact, raws
  982c3a07 x3 plus 536e6c9b (wall_s 6 vs 7 bookkeeping variety,
  k140/k145/k149 precedent; input csv ad29524d...). third pair:
  LOSS(2), nodes 3,925,933, expansions 2,168,363, ttOverwrites
  269,828, legal 98 == 98 clean, wall 23.02 s.
- k161 = s5 878660 `1170937002627956737:65536` legal 98 -
  **LOSS(2), gate nodes 5,071,799 = 33.8%**, 4/4 node-exact, raws
  aace2868 x3 plus 8fe3c220 (wall_s 10 vs 11 bookkeeping variety;
  input csv fe0310e2...). third pair: LOSS(2), nodes 5,886,669,
  expansions 3,150,389, ttOverwrites 1,720,105, legal 98 == 98
  clean, wall 35.80 s.

All three resolved well inside the 15M budget, zero cutoffs, both
implementations agree on every row. Three LOSS rows flip no owner
class (as measured, not asserted).

## Hypothetical chain-end pins (owner-pending, this host)

k159-end
a734590167d07f13092f5d7a408c9363cfcbdb492bef8c8945e1714c70a881bd
(7,067 rows), k160-end
ddfb17cbb0dd0a6fdf4b55055a7f9fef2b859baf7cfa7f99fb19441c6db21b4a
(7,068 rows), k161-end
c524ec7386018745ebd62851abece897fa55158a5a53ab81937655c014361dfa
(7,069 rows, chain kept). The k157-end pin b6884443 (7,065 rows) was
re-verified byte-exact during the same rebuild pass and matches the
independent chain merge.

## k161-end hypothetical refresh (read-only planning)

(The intermediate k157-end refresh on this host: same five pins
verified, ran twice byte-identical, outputs closure-classes
df4ba1e0..., per-root-coverage 91af904c..., probe-worklist
6833923b... (64,059 rows), refresh-summary c4c13295..., stdout
fe9d7dfd...; census unchanged, worklist 64,062 -> 64,059, class
30118 unknown 33 -> 30. It pins the same k158/k159 head sequence as
the published fifth log, independently.)

CACHE = k161-end hypothetical chain cache c524ec73 (k154-end chain
35893765 plus the seven class-30118 LOSS rows k155..k161).
Three-region clone of the published k22 refresh script f306885e
(this host ran it twice: k157-end clone sha256 759939e4..., k161-end
clone sha256 b9adad67...; each clone differs from f306885e in
EXACTLY the three lines docstring / CACHE path / expected cache sha,
line-diff verified); all five planning inputs
sha-pinned and verified (graph 54f9c364 / update8 b658290a / board
954d3a10 / policy 78655e94 / quarantine 81d23160). The refresh ran
TWICE, all four outputs byte-identical per run pair: closure-classes
a7a69752..., per-root-coverage cf6cda4a..., probe-worklist
d95df8d2... (64,055 data rows), refresh-summary f42b5280...
(stdout b0f3df11...).

**k161-end hypothetical refresh census**: unknown 34,179 (unchanged;
LOSS rows flip nothing), free_now 39, excluded_now 341, excluded
390, closure ladder 793 unchanged. Frozen update8 remaining_now
31,179 / groups_free_now 131 unchanged. Joint greedy 41,029 ->
41,025 (unique groups 2,115), group_best_options_nonfree 2,060.
Worklist 64,059 -> 64,055 (four rows k158..k161 consumed).
closure_classes_first remains EMPTY. Class 30118 consumption: 30 ->
26 after k159/k160/k161 (three direct children consumed, all as
measured; the seven-row k155..k161 block took class_unknown_now 33
-> 26).

Next candidates pinned by the k161-end worklist (all serving class
30118, class_unknown_now 26): k162 = s5 879328
`1152922604118474753:69632` legal 87, k163 = s5 887249
`1152922672837951489:65536` legal 92, k164 = s5 887601
`1152922604118475265:65536` legal 96, then s5 887902
`1152922604120571905:65536` legal 100, s5 889244
`1152922604118475009:65536` legal 95.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 5343 and all others):
UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. All
rows k155..k161, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the WIN rows
(k105/k108/k122/k125/k133/k136/k139) and the whole k42..k89 block
stay with the chain owner. This session ran without access to the
user's computer (scheduled-task mode); only the GitHub repository
and the sandbox were used. Single continuous session, no sandbox
reset mid-run.
