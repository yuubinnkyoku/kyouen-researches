# n11 k130..k134 cross-host independent verification + k135/k136/k137 new scratches + k137-end refresh - THIRTY-FOURTH HOST (2026-12-01)

Non-commit pre-adoption scratch continuation of the class-13342
frontier lane. This host started from the thirty-second host
publication (c4bc9950, k128/k129 + chain + k129-end refresh), rebuilt
the full chain from published bytes, and measured the five pinned
next candidates k130..k134. A PARALLEL hourly host published the
same rows k130..k134 while this host was measuring them (commit
43f219e0, log 2026-12-01-n11-k130-k134-loss-win-scratches-thirty-third-host.md).
Per the no-overwrite rule this host did NOT re-publish those rows;
instead this log records the full independent cross-host agreement,
then extends the frontier with the next three UNPUBLISHED rows
k135..k137 and the k137-end refresh. NOTHING here adopts a row,
consumes a verdict, or claims a board outcome; every WIN/LOSS
treatment stays owner-pending (k33 precedent, WIN-stop rule).

STANDING RECORD (unchanged): 11x11 empty board, 19 roots, two-stone
root {60,27}, third moves {100,108}; every closure class at every
point in this log is UNKNOWN; no verdict is consumed; nodes/wall
figures are bookkeeping; a 15M result 0 is a budget cutoff and not
a verdict of any kind.

## Situation at HEAD

Session started from c4bc9950. Before this push, latest main
re-fetched: HEAD 8a858bad (fast-lane K1491/K1492 commits
68cb7445/383c7c63/8a858bad), with the parallel thirty-third-host
log at 43f219e0 (k130..k134 published 03:04Z). No file conflict
with this push; this log is new.

## Environment reconstruction (all from published bytes, sha-verified)

zig 0.13.0 tarball d45312e6... verified; gate sources trio at
commit 154f3b7a (root 9193f5b6 / micro 5976935d / quarantine
2e36d694) raw-fetched and sha-verified; built `zig c++ -std=c++20
-O2` (host binary 566fe21f... bookkeeping). gate_runner.sh 9e483210
(k08 cppgate kit) and third_impl.js 08ea958f (k06 thirdimpl kit)
sha-verified, kit layout honored. k18 calibration replayed
byte-exactly on the first attempt (input csv 40a6aa78 / stdout
04975a19, result 2 / nodes 2,794,769, wall_s 5).

## Chain reconstruction (93/93 published pins byte-exact)

k16 head a0aeb868... (6,924 rows + comment, byte-identical raw
fetch) + k17..k20 adoption-kit increment rows + k21..k41 premeasure
log rows + k42..k45 reescalation rows + k46..k129 lane-log rows
(`s5verdict,<lo>,<hi>,5,<verdict>,<gate-nodes>`), each append
followed by a whole-set (lo,hi) numeric re-sort. ALL 93 published
chain-end pins reproduced byte-exact in one pass on this host:
k17 5d4106a5 through k40 4abc60ee (24 pins), k41 SCEN c49c0eb1
(6,949 rows), k50 4b8af76b through k80 0095b862 (31 pins), k84-end
c46c3d3e, k87-end f7e67f3d, k88..k99 ends, k100..k129 ends
including k104-end 38d6f59e, k109-end 016e47cb, k114-end
e0259287, k119-end 9d738f71, k124-end cba8481a and k129-end
b77f554470acaee907429543d4b033749b9c1ddeef440befb6fa1d183d81c6dd
(7,037 rows). Serialization conventions re-derived and honored:
non-zero-hi replay keys of the 29th-host era (k103/k104/k105/k107/
k108/k110/k111) serialized with hi=0, actual hi kept for
k122/k123/k124 and k125..k129 (both verified against their pins).

## k130..k134 independent verification (vs parallel 43f219e0)

This host measured k130..k134 with the same protocol (4 fresh-cold
gate passes at 15M, node-exact on (legal,budget,result,nodes), plus
a two-implementation third_impl.js pair) BEFORE reading the
parallel log. Every field agrees with the parallel thirty-third
host publication node-exactly, cross-host, cross-environment:

- k130 `1152921505680588832:16386` legal 100 LOSS(2), gate nodes
  6,660,868, 4/4 node-exact (raws 78b3337b x2 / 88632fab x2, wall_s
  12-13; input csv c51e7312). GATE-PASS 100,15000000,2,6660868.
  third pair LOSS(2) 7,844,555 / expansions 4,158,712 /
  ttOverwrites 3,650,630, legal 100 == 100 clean, pair
  node-identical (wall 23.56/23.79 s).
- k131 `:8194` legal 100 LOSS(2), gate 10,543,382, 4/4 (raws
  46e3fcc3 x3 / 172e1581 x1, wall_s 20-21; csv 422d97fe). GATE-PASS
  100,15000000,2,10543382. third pair 12,405,007 / 6,516,158 /
  tt 8,210,703 clean (36.48/37.74 s).
- k132 `:18` legal 88 LOSS(2), gate 9,008,106, 4/4 (raws 82b759a4
  x2 / bb33f44f x1 / 7d00e86d x1, wall_s 18-20; csv 03184a94).
  GATE-PASS 88,15000000,2,9008106. third pair 10,449,748 /
  5,738,765 / tt 6,255,445 clean (31.27/30.73 s).
- k133 `:67108866` legal 92 WIN(1), gate 6,337,187, 4/4 (raws
  2bf8413b x4, wall_s 12 all four; csv 09b1b5f6). GATE-PASS
  92,15000000,1,6337187. third pair WIN(1) 7,454,927 / 4,162,499 /
  tt 3,261,483 clean (21.71/22.03 s).
- k134 `:33554434` legal 89 LOSS(2), gate 8,570,057, 4/4 (raws
  a0642a91 x4, wall_s 16 all four; csv d514cd15). GATE-PASS
  89,15000000,2,8570057. third pair 9,974,256 / 5,388,047 /
  tt 5,779,952 clean (29.41/29.02 s).

All five rows also reproduce the parallel host's chain-end pins
byte-exactly on this host: k130-end edc1c23b (7,038 rows), k131-end
42e71d66 (7,039), k132-end 029513f2 (7,040), k133-end fc9bac4b
(7,041), k134-end
faaf2a81de61e16c98a610913ba01267cf5804e455a50f91b3588b6f36dd9569
(7,042 rows). The k134-end refresh run on this host (three-region
clone ce36e0bf of the published k22 script f306885e, all five
planning inputs sha-verified 54f9c364 / b658290a / 954d3a10 /
78655e94 / 81d23160, two runs byte-identical) reproduces the
parallel host's three data outputs byte-exactly: closure-classes
ee5b7f50, per-root-coverage 90bccbe6, probe-worklist e2759c71
(64,083 data rows); only the refresh-summary json differs
(this-host clone metadata; both hosts' own double runs were
byte-identical). Cross-host 2-host, 2-environment reproduction of
five rows, two implementations each, plus chain and refresh
outputs: ZERO deviation.

## New measurements k135/k136/k137 (unpublished at push time)

Same protocol (4 fresh-cold gate passes + runner pair pinned from
the host's own p1 pass + third_impl.js pair, 15M budget, no
cutoffs, no escalations):

- k135 = s5 460212 `1152921505680588832:16777218` legal 100 -
  **LOSS(2), gate nodes 4,940,364 = 32.9%**, 4/4 node-exact
  (wall_s 9-10; input csv 762a0eaf). GATE-PASS
  100,15000000,2,4940364. third pair: LOSS(2), nodes 5,890,097,
  expansions 3,113,993, ttOverwrites 1,721,867, legal 100 == 100
  clean, pair node-identical (wall 18.26/18.47 s).
- k136 = s5 460213 `1152921505680588832:68719476738` legal 94 -
  **WIN(1), gate nodes 3,647,854 = 24.3%**, 4/4 node-exact
  (wall_s 7 all four; input csv 348479b9). GATE-PASS
  94,15000000,1,3647854. third pair: WIN(1), nodes 4,222,030,
  expansions 2,313,661, ttOverwrites 405,082, legal 94 == 94 clean,
  pair node-identical (wall 12.75/13.16 s). Third WIN of the
  k125..k137 block (k125/k133/k136), owner-pending.
- k137 = s5 460214 `1152921505680588832:34359738370` legal 100 -
  **LOSS(2), gate nodes 7,620,836 = 50.8%**, 4/4 node-exact
  (wall_s 15 all four; input csv 9dff7922). GATE-PASS
  100,15000000,2,7620836. third pair: LOSS(2), nodes 8,992,551,
  expansions 4,649,625, ttOverwrites 4,798,259, legal 100 == 100
  clean, pair node-identical (wall 26.79/26.35 s).

Hypothetical chain-end pins (owner-pending, this host): k135-end
520c6c68... (7,043 rows), k136-end 143d9002... (7,044), k137-end
3863e8bcce15394ac99fd6771e8b629e2aa061b721aebf45b16666ad7a614ecd
(7,045 rows).

## k137-end refresh (read-only planning)

Three-region clone c4a6419b of the published k22 refresh script
f306885e (docstring / CACHE path / expected cache sha only), all
five planning inputs sha-pinned and verified (graph 54f9c364 /
update8 b658290a / board 954d3a10 / policy 78655e94 / quarantine
81d23160), CACHE = the k137-end hypothetical chain cache 3863e8bc.
TWO runs, all four outputs byte-identical: closure-classes
e489846d, per-root-coverage 8766452c, probe-worklist a5462d56
(64,079 data rows), refresh-summary b6732d05.

**k137-end hypothetical refresh census**: unknown 34,182 -> 34,181
and excluded_now 338 -> 339 (the k136 WIN flips one further owner
S4 class; the LOSS rows flip nothing - as measured, not asserted);
free_now 39, excluded 390, board_verified_free 39. Frozen update8
resolved 383 / remaining_now 31,179 / groups_free_now 131 all
unchanged (the k136 WIN does not move the frozen baseline - as
measured). Joint greedy 41,049 (unique groups 2,115),
group_best_options_nonfree 2,060. Worklist 64,083 -> 64,079.

**Class 13342 has EXITED the closure ladder**: the k129-end rank-1
ladder class 13342 (unknown_now 8 -> 3 at k134-end) reaches
unknown_now 0 after the k135/k136/k137 consumption; closure ladder
794 -> 793, and the new ladder head is class 30118 (unknown_now
50), then 5473 (51) and 16957 (51). This is a hypothetical,
owner-pending frontier fact of the pre-adoption mechanism only:
NO closure-class status is claimed or consumed.

Next candidates pinned by the k137-end worklist (all serving class
30118, class_unknown_now 50): k138 = s5 81988
`10376294640973250561:65536` legal 93, k139 = s5 118409
`1153485554071896065:65536` legal 87, k140 = s5 194821
`3458765613332168705:65536` legal 92 (then s5 227043 legal 91,
s5 298378 legal 92 - the class-30118 block).

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every
closure class (13342, 30118, 5343 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts. All rows
k130..k137, the hypothetical chain-end caches, and the refresh
numbers above are what-if measurements of the pre-adoption
mechanism, not coverage claims; the WIN rows (k105/k108/k122/
k125/k133/k136) and the whole k42..k89 block stay with the chain
owner. This session ran without access to the user's computer
(scheduled-task mode); only the GitHub repository via the
connector and the sandbox were used.

## Reproducibility

Working tree /tmp/lane90 (sandbox scratch) may be lost to env
reset; every pin needed to rebuild this session is in this log and
the cited commits: zig 0.13.0 d45312e6 + trio 154f3b7a (cpp/
solvers) rebuild the gate binary; k18 calibration 40a6aa78 /
04975a19; k16 head a0aeb868 + the published k17..k129 rows with
the serialization conventions above rebuild the chain to k129-end
b77f5544; the eight input csv shas and gate/third invocations
above reproduce k130..k137; the three-region clone recipe
(f306885e + chain cache as CACHE with its sha as
CACHE_SHA_EXPECTED, script five levels below ROOT, EXP/output
pre-made) reproduces both refreshes.
