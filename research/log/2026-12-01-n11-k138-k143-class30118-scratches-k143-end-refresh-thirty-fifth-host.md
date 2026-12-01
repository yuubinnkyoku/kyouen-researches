# n11 k138..k143 class-30118 frontier scratches + k140-end and k143-end refreshes - THIRTY-FIFTH HOST (2026-12-01)

Non-commit pre-adoption scratch continuation of the class-30118
frontier lane (post-13342-exit). This host started from the
thirty-fourth host publication (1681e75d, k130..k134 cross-host
verification + k135/k136/k137 + k137-end refresh), rebuilt the full
chain from published bytes, and measured the six pinned next
candidates k138..k143 (all serving class 30118), then ran the
hypothetical refreshes at the k140-end and k143-end chain points.
NOTHING here adopts a row, consumes a verdict, or claims a board
outcome; every WIN/LOSS treatment stays owner-pending (k33
precedent, WIN-stop rule). A WIN scratch does not by itself exclude
any owner class and does NOT trigger the WIN-stop rule.

STANDING RECORD (unchanged): 11x11 empty board, 19 roots, two-stone
root {60,27}, third moves {100,108}; every closure class at every
point in this log is UNKNOWN; no verdict is consumed; nodes/wall
figures are bookkeeping; a 15M result 0 is a budget cutoff and not
a verdict of any kind.

## Situation at HEAD

Session started from 1681e75d. Before this push, latest main
re-fetched: HEAD c8283e60 (fast-lane K1493/K1494/K1495 commits
2bfbbed2/5302c1aa/c8283e60). No long-lane publication beyond
1681e75d; no file conflict with this push; this log is new.

## Environment reconstruction (all from published bytes, sha-verified)

zig 0.13.0 tarball d45312e6... verified; gate sources trio at
commit 154f3b7a (root kyouen_dfpn_root.cpp 9193f5b6 / micro
kyouen_residual_micro.hpp 5976935d / quarantine n11_s5_quarantine.hpp
2e36d694) raw-fetched and sha-verified; built `zig c++ -std=c++20
-O2`. gate_runner.sh 9e483210 (k08 cppgate kit) and third_impl.js
08ea958f (k06 thirdimpl kit) sha-verified, kit layout honored. k18
calibration replayed byte-exactly on the first attempt (input csv
40a6aa78 / stdout 04975a19, result 2 / nodes 2,794,769, wall_s 5).

## Chain reconstruction (93 published pins + k137-end byte-exact)

Published k16 head a0aeb868... fetched from the k16 adoption kit
merged cache (290,249 B, sha-verified). Rows k17..k20 taken via the
published k20-end merged head a6dfdd15 (6,928 data rows + comment,
byte-identical raw fetch); rows k21..k41 taken verbatim from the
published adoption-premeasure scratch logs (chain-format
s5verdict rows), k42..k45 from the reescalation pre-declaration
scratches (chain-format rows), k46..k137 from the lane host logs
(GATE-PASS values / published scratch rows), each append followed
by a whole-set (lo,hi) numeric re-sort (29th-host method). All
published chain-end pins reproduced byte-exact in one pass on this
host: k41 SCEN c49c0eb1 (6,949 rows), k50 4b8af76b, k73 5f326b68,
k75 fa366389, k78 97a75fbc, k80 0095b862, k84-end c46c3d3e,
k87-end f7e67f3d, k88-end 6ffc9440, k99-end 92c5232e (7,007 rows),
k104-end 38d6f59e, k109-end 016e47cb, k114-end e0259287,
k119-end 9d738f71, k124-end cba8481a, k129-end b77f554470acaee9
07429543d4b033749b9c1ddeef440befb6fa1d183d81c6dd (7,037 rows),
k134-end faaf2a81de61e16c98a610913ba01267cf5804e455a50f91b3588b6f3
6dd9569 (7,042 rows) and k137-end
3863e8bcce15394ac99fd6771e8b629e2aa061b721aebf45b16666ad7a614ecd
(7,045 rows). Serialization conventions honored: 29th-host-era
non-zero-hi replay keys (k103/k104/k105/k107/k108/k110/k111)
serialized with hi=0, actual hi kept everywhere else (k27..k41
415-era, k61/k62/k66/k67/k74, k122/k123/k124, k125..k137). One
transcription correction was needed and is disclosed: the k75 chain
row carries nodes 5800791 (the published chain-pin value; the
GATE-PASS/ledger value is 5,807,791 - the 25th host's own
correction note re-derived here via the fa366389 pin); with that
single value ALL 18 checked pins reproduce byte-exact.

## New measurements k138..k143 (unpublished at push time)

Same protocol (4 fresh-cold gate passes at 15M, node-exact on
(legal,budget,result,nodes), plus a two-implementation
third_impl.js pair, no cutoffs, no escalations):

- k138 = s5 81988 `10376294640973250561:65536` legal 93 -
  **LOSS(2), gate nodes 2,842,496 = 19.0%**, 4/4 node-exact,
  raws 5c238bf3 x4 (wall_s 5 all four; input csv 6fb601f9).
  third pair: LOSS(2), nodes 3,244,137, expansions 1,870,127,
  ttOverwrites 77,329, legal 93 == 93 clean, pair node-identical
  (wall 9.96/10.16 s).
- k139 = s5 118409 `1153485554071896065:65536` legal 87 -
  **WIN(1), gate nodes 14,557,681 = 97.1%**, 4/4 node-exact,
  raws b2d2a31a x4 (wall_s 27 all four; input csv dee24af9).
  third pair: WIN(1), nodes 17,306,147, expansions 9,429,721,
  ttOverwrites 13,111,843, legal 87 == 87 clean, pair
  node-identical (wall 49.15/48.82 s). Resolved inside the 15M
  budget but close to it (97.1%); Fourth WIN of the k125..k143
  block (k125/k133/k136/k139), owner-pending.
- k140 = s5 194821 `3458765613332168705:65536` legal 92 -
  **LOSS(2), gate nodes 4,585,240 = 30.6%**, 4/4 node-exact
  (raws 78db51bf x3 / 878d5953 x1, the variety being a wall_s
  8/9 bookkeeping difference, nodes identical on all four; input
  csv 85c80702). third pair: LOSS(2), nodes 5,289,488,
  expansions 2,953,000, ttOverwrites 1,173,060, legal 92 == 92
  clean, pair node-identical (wall 15.87/16.63 s).
- k141 = s5 227043 `1152922878996381697:65536` legal 91 -
  **LOSS(2), gate nodes 2,884,442 = 19.2%**, 4/4 node-exact,
  raws 11c64f25 x4 (wall_s 5 all four; input csv 88e07cb9).
  third pair: LOSS(2), nodes 3,287,471, expansions 1,881,341,
  ttOverwrites 79,676, legal 91 == 91 clean (wall 9.72/9.91 s).
- k142 = s5 298378 `5764608622545862657:65536` legal 92 -
  **LOSS(2), gate nodes 1,746,353 = 11.6%**, 4/4 node-exact,
  raws f350e6d6 x4 (wall_s 3 all four; input csv 3050db43).
  third pair: LOSS(2), nodes 1,976,252, expansions 1,183,452,
  ttOverwrites 1,180, legal 92 == 92 clean (wall 6.12/6.11 s).
- k143 = s5 326923 `1152922604118540289:65536` legal 93 -
  **LOSS(2), gate nodes 1,956,792 = 13.0%**, 4/4 node-exact,
  raws d36c4970 x4 (wall_s 3 all four; input csv 991d474c).
  third pair: LOSS(2), nodes 2,233,154, expansions 1,273,797,
  ttOverwrites 3,693, legal 93 == 93 clean (wall 6.94/7.00 s).

Hypothetical chain-end pins (owner-pending, this host): k138-end
97373e2a24bbd7cc0f4796377b4667c17ac6de53736f007a266c4083dc62f0fe
(7,046 rows), k139-end
420e1a4d43357e0a6b59585beed8e7f4ab9b14878443a28bc19b93fdf2eeae4d
(7,047 rows), k140-end
a499c201f8a18990e2094f21b74481a1bbdd1b51bf270c89917aba9645264051
(7,048 rows), k141-end
c194c379abb9c5f3af26e7eb5322fb06ca10fc81ad8f0985e521fdf5c7d5f2c2
(7,049 rows), k142-end
721d3dcc74a3ce0213f3e0e60c1e642b226e85a50328aacdb455df8a7fb1cfa0
(7,050 rows), k143-end
ca59ec18f1a81eff84a40819072f7851f467b98ca748710fa0470ea2d904f832
(7,051 rows).

## k140-end and k143-end hypothetical refreshes (read-only planning)

Three-region clones of the published k22 refresh script f306885e
(docstring / CACHE path / expected cache sha), all five planning
inputs sha-pinned and verified (graph 54f9c364 / update8 b658290a /
board 954d3a10 / policy 78655e94 / quarantine 81d23160). Each
refresh run TWICE, all four outputs byte-identical per run pair:

- k140-end (CACHE = k140-end hypothetical chain cache a499c201):
  closure-classes c903b3ce..., per-root-coverage c378581f...,
  probe-worklist 63efc70f... (64,076 data rows), refresh-summary
  ea15ba77...
- k143-end (CACHE = k143-end hypothetical chain cache ca59ec18):
  closure-classes 9ae833c7..., per-root-coverage 39ddd49f...,
  probe-worklist a550566e... (64,073 data rows), refresh-summary
  03e95a96...

**k143-end hypothetical refresh census**: unknown 34,181 -> 34,179
and excluded_now 338 -> 341 (the k139 WIN flips two further owner
S4 classes; the five LOSS rows flip nothing - as measured, not
asserted). free_now 39, excluded 390, closure ladder 793 all
unchanged. Frozen update8 resolved 383 / remaining_now 31,179 /
groups_free_now 131 unchanged (the k139 WIN does not move the
frozen baseline - as measured). Joint greedy 41,049 -> 41,043
(unique groups 2,115), group_best_options_nonfree 2,060. Worklist
64,079 -> 64,073. **closure_classes_first is now EMPTY**: no
closure class has unknown_now <= 12 anymore (the 13342 pocket
exited at k137-end); the smallest remaining unknown_now on the
ladder is class 30118 at 44, then 16957 (51), 16930 (51), 8785
(51). Class 30118 consumption: 50 -> 47 after k138/k139/k140, 47
-> 44 after k141/k142/k143 (six direct children consumed, all as
measured).

Next candidates pinned by the k143-end worklist (all serving class
30118, class_unknown_now 44): k144 = s5 391514
`1152922604118474753:65537` legal 96, k145 = s5 417028
`1152922604118474785:65536` legal 91, k146 = s5 473783
`1152922604118474753:65538` legal 94, then s5 565239
`1152922741557428225:65536` legal 90, s5 598584
`1152923153874288641:65536` legal 82.

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (30118, 16957, 16930, 8785, 13342, 5343 and all
others): UNKNOWN. Nodes and wall_s are bookkeeping, never
verdicts. All rows k138..k143, the hypothetical chain-end caches,
and the refresh numbers above are what-if measurements of the
pre-adoption mechanism, not coverage claims; the WIN rows
(k105/k108/k122/k125/k133/k136/k139) and the whole k42..k89 block
stay with the chain owner. This session ran without access to the
user's computer (scheduled-task mode); only the GitHub repository
via the connector and the sandbox were used.

## Reproducibility

Working tree /home/user/lane91 (sandbox scratch) may be lost to
env reset; every pin needed to rebuild this session is in this log
and the cited commits: zig 0.13.0 d45312e6 + trio 154f3b7a rebuild
the gate binary; k18 calibration 40a6aa78 / 04975a19; the k16 head
a0aeb868 + k20-end a6dfdd15 + the published k21..k137 rows with
the serialization conventions above (including the k75 pin-value
5800791) rebuild the chain to k137-end 3863e8bc; the six input
csv shas and gate/third invocations above reproduce k138..k143;
the three-region clone recipe (f306885e + the chain cache as CACHE
with its sha as CACHE_SHA_EXPECTED, script five levels below ROOT,
EXP output pre-made) reproduces both refreshes.
