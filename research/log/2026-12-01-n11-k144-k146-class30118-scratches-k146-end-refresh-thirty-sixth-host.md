# n11 k144..k146 class-30118 frontier scratches + k146-end refresh - THIRTY-SIXTH HOST (2026-12-01)

Non-commit pre-adoption scratch measurements of the three worklist
rows pinned by the published thirty-fifth-host k143-end refresh
worklist (a550566e...): k144 = s5 391514
`1152922604118474753:65537` legal 96, k145 = s5 417028
`1152922604118474785:65536` legal 91, k146 = s5 473783
`1152922604118474753:65538` legal 94 (all serving class 30118),
then the hypothetical refresh at the k146-end chain point.
NOTHING here adopts a row, consumes a verdict, or claims a board
outcome.

## Sandbox-reset disclosure (experiment fact)

Mid-session the execution sandbox was reset (a 300 s codeload
timeout aborted the environment) and the first measurement pass's
local raw files were lost before publication. Everything was then
rebuilt from published bytes only and ALL of k144..k146 was
re-measured fresh on the rebuilt environment; every pin below is
from the rebuilt run. The pre-reset run's independently recorded
values (chain-end pins and node counts) all reproduced exactly on
re-measurement, so no evidence rests on unrecoverable local state.

## Environment reconstruction (all from published bytes, sha-verified)

- gate sources trio (commit 154f3b7a pins): kyouen_dfpn_root.cpp
  9193f5b6065e0fbcad2ef7c65f386187701cafa1f5b718cc35a5cbb0d138f92e,
  kyouen_residual_micro.hpp
  5976935dcfccb9b5a26fa68f8de20868ce45363dd8c372dcd67d9b841167e7f5,
  n11_s5_quarantine.hpp
  2e36d69481fafcde7aede8ae4fedf3d5477f91ee9846bcd4ae2975f32a4ba1a5.
  zig 0.13.0 tarball
  d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea
  verified; gate built with `zig c++ -std=c++20 -O2`.
- gate_runner.sh (k08 kit)
  9e483210a5ef68f3058c3c1cc22f0dd145ce7e1514952b81851634ce8e00bc02;
  third_impl.js (k06 thirdimpl kit)
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
- chain reconstruction re-done from scratch on the rebuilt
  environment: base k20-end cache a6dfdd15 (6,928 data rows) +
  rows k21..k143 re-extracted from the published logs, (lo,hi)
  numeric sort. Intermediate pins verified byte-exact:
  k138-end 97373e2a (7,046 rows) and k143-end
  ca59ec18f1a81eff84a40819072f7851f467b98ca748710fa0470ea2d904f832
  (7,051 rows). Serialization conventions honored (k103/k104/
  k105/k107/k108/k110/k111 serialized hi=0; k61/k62 lo
  1171516445255794688 hi 32/64; k75 nodes 5800791; k128 gate
  nodes 8371260).
- refresh script: three-region clone (docstring / CACHE path /
  expected cache sha) of the published k22 refresh script
  f306885e; all five planning inputs sha-pinned and verified
  (graph 54f9c364 / update8 b658290a / board 954d3a10 / policy
  78655e94 / quarantine 81d23160).

## New measurements k144..k146

Same protocol (fresh-cold 15M gate passes, node-exact on
(legal,budget,result,nodes), plus a two-implementation
third_impl.js pair, no cutoffs):

- k144 = s5 391514 `1152922604118474753:65537` legal 96 -
  **LOSS(2), gate nodes 2,480,327 = 16.5%**, 4/4 node-exact,
  raws 77fc33be x4 (input csv
  0ad920d4647f6018a498de201998d88a347fd949ceb7ae3ff762c26f397d7fb6).
  third pair: LOSS(2), nodes 2,841,911, expansions 1,608,741,
  ttOverwrites 26,702, legal 96 == 96 clean, pair node-identical
  (wall 8.63/8.62 s).
- k145 = s5 417028 `1152922604118474785:65536` legal 91 -
  **LOSS(2), gate nodes 2,018,866 = 13.5%**, 4/4 node-exact,
  raws 3b885e6e x3 / a1071d4a x1 (wall_s bookkeeping variety,
  nodes identical on all four; k140 precedent; input csv
  27bc5f7bdb4cbe521f45f53d5da5b4759fbdef36d05e1e1189cb226e5b8997f3).
  third pair: LOSS(2), nodes 2,308,333, expansions 1,306,902,
  ttOverwrites 4,966, legal 91 == 91 clean (wall 6.98/7.10 s).
- k146 = s5 473783 `1152922604118474753:65538` legal 94 -
  **LOSS(2), gate nodes 3,478,444 = 23.2%**, 4/4 node-exact,
  raws b2d78b48 x4 (input csv
  35f92c852d9a5a11ac62704911e88a490ed90e70861d178e1c9ec94080e132bf).
  third pair: LOSS(2), nodes 4,001,930, expansions 2,216,420,
  ttOverwrites 300,958, legal 94 == 94 clean (wall 11.97/11.77 s).

All three resolved well inside the 15M budget, zero cutoffs, both
implementations agree. Three LOSS rows flip no owner class (as
measured, not asserted).

Hypothetical chain-end pins (owner-pending, this host): k144-end
cc7565725f161394d4da94b61b26f06f500eac65eb1cf635c1374340759a715f
(7,052 rows), k145-end
733259711522453ea1d859219e83870fcf1c81d062909b98de9aea12c8bb7c03
(7,053 rows), k146-end
122f0b028347bd78cd84d5b248cca92b48657e2450df5fe415afca2515fb9c3f
(7,054 rows).

## k146-end hypothetical refresh (read-only planning)

CACHE = k146-end hypothetical chain cache 122f0b02. The refresh
ran TWICE, all four outputs byte-identical per run pair:
closure-classes 2baace03..., per-root-coverage 4e85c5d1...,
probe-worklist 0ff8c560... (64,070 data rows), refresh-summary
0c9a8239...

**k146-end hypothetical refresh census**: unknown 34,179
(unchanged from k143-end; three LOSS rows flip nothing), free_now
39, excluded_now 341, excluded 390, closure ladder 793 all
unchanged. Frozen update8 resolved 383 / remaining_now 31,179 /
groups_free_now 131 unchanged. Joint greedy 41,043 -> 41,040
(unique groups 2,115), group_best_options_nonfree 2,060.
Worklist 64,073 -> 64,070. closure_classes_first remains EMPTY.
Class 30118 consumption: 44 -> 41 after k144/k145/k146 (three
direct children consumed, all as measured).

Next candidates pinned by the k146-end worklist (all serving
class 30118, class_unknown_now 41): k147 = s5 565239
`1152922741557428225:65536` legal 90, k148 = s5 598584
`1152923153874288641:65536` legal 82, then s5 654829
`1155174403932160001:65536` legal 90, s5 657136
`1152922604118474753:66048` legal 90, s5 683483
`1152922604185583617:65536` legal 97.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 5343 and all others):
UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts. All
rows k144..k146, the hypothetical chain-end caches, and the
refresh numbers above are what-if measurements of the
pre-adoption mechanism, not coverage claims; the WIN rows
(k105/k108/k122/k125/k133/k136/k139) and the whole k42..k89 block
stay with the chain owner. This session ran without access to the
user's computer (scheduled-task mode); only the GitHub repository
and the sandbox were used.
