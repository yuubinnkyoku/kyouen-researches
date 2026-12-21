# n11 k120..k124 class-13342 frontier LOSS/WIN pre-adoption scratches - THIRTIETH HOST, SECOND LOG (2026-12-01)

Non-commit pre-adoption scratch measurements of the five worklist rows
pinned by this host's k119-end hypothetical refresh worklist
(f2ea2133...): k120..k124, all serving class 13342
(class_unknown_now 18). Same non-commit format as k43..k119.
NOTHING here adopts a row, consumes a verdict, or claims a board
outcome; every WIN/LOSS treatment stays owner-pending (k33
precedent, WIN-stop rule). A WIN scratch does not by itself exclude
any owner class and does NOT trigger the WIN-stop rule (that ruling
stays with the chain owner).

STANDING RECORD (unchanged): 11x11 empty board, 19 roots, two-stone
root {60,27}, third moves {100,108}; every closure class at every
point in this log is UNKNOWN; no verdict is consumed; nodes/wall
figures are bookkeeping; a 15M result 0 is a budget cutoff and not
a verdict of any kind.

## Situation at HEAD

Second log of the thirtieth host, continuing directly from the
first (k115..k119, commit 4c602cb7). Latest main re-fetched
immediately before this push; no newer n11 lane commits; none of
k120..k124 was published by any host at push time.

## Headline results

- All five rows resolved inside the 15M budget (no cutoffs, no
  escalations). Four rows are **LOSS(2)** and one row is **WIN(1)**:
  k122 (s5 460199 `1188950301642588192:2` legal 78), the first WIN
  scratch since k108 and the first WIN ever measured on a non-zero
  hi replay key of the k-chain era. Under the hypothetical chain the
  k122 WIN flips 2 owner S4 classes from unknown to excluded_now
  (k119-end 34,188/332 -> k124-end 34,186/334, see the refresh
  below). A LOSS label does NOT flip any owner class.
- Every row is two-implementation (C++ scrutiny gate + third_impl.js)
  and node-exact across all four fresh-cold gate passes and both
  third runs. The non-zero-hi replay csvs (`:2`, `:66`, `:34`)
  behaved identically to the `:0` keys end to end (gate, third
  channel, chain serialization).

## Measurements

Gate runs: `--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=15000000`; input csv
format `target,<hi>,5,<lo>,<hi>,<legal>,0,0,0,0,0`. FOUR fresh-cold
passes per row, 4/4 node-exact on (legal,budget,result,nodes); raw
stdout shas differ only where wall_s differs between passes.
third_impl.js pair per row: `--cap=400000000 --wallcap=260
--memo-power=22`, TWO cold passes, both runs node-identical in every
case.

- k120 = s5 460145 `1189231776619298848:0` legal 82 - **LOSS(2),
  nodes 4,036,129 = 26.9%**, 4/4 node-exact (raws aff01d1d... x3 /
  0ddde7d7... x1, wall_s 7/8). **GATE-PASS
  `82,15000000,2,4036129`**. third pair: LOSS(2), nodes 4,626,512,
  expansions 2,643,026, ttOverwrites 647,959, legal 82 == 82 clean
  (wall 13.78/13.91 s).
- k121 = s5 460195 `1190076201549430816:0` legal 91 - **LOSS(2),
  nodes 11,423,809 = 76.2%**, 4/4 node-exact (raws 338c5c52... x2 /
  dcb40361... x2, wall_s 22/23). **GATE-PASS
  `91,15000000,2,11423809`**. third pair: LOSS(2), nodes 13,354,193,
  expansions 7,129,177, ttOverwrites 9,159,889, legal 91 == 91 clean
  (wall 40.01/39.83 s).
- k122 = s5 460199 `1188950301642588192:2` legal 78 - **WIN(1),
  nodes 4,575,289 = 30.5%**, 4/4 node-exact (raws bca3fd5f... x3 /
  4713d4d9... x1, wall_s 8/9). **GATE-PASS
  `78,15000000,1,4575289`**. third pair: WIN(1), nodes 5,229,564,
  expansions 3,033,160, ttOverwrites 1,122,455, legal 78 == 78 clean
  (wall 15.39/15.20 s).
- k123 = s5 460200 `1152921505680588832:66` legal 92 - **LOSS(2),
  nodes 3,217,782 = 21.5%**, 4/4 node-exact (raws 22e051f0... x4,
  wall_s 6). **GATE-PASS `92,15000000,2,3217782`**. third pair:
  LOSS(2), nodes 3,686,849, expansions 2,115,018, ttOverwrites
  182,388, legal 92 == 92 clean (wall 11.93/11.54 s).
- k124 = s5 460201 `1152921505680588832:34` legal 92 - **LOSS(2),
  nodes 6,908,236 = 46.1%**, 4/4 node-exact (raws 5b150f22... x2 /
  eb7ef350... x2, wall_s 13/14). **GATE-PASS
  `92,15000000,2,6908236`**. third pair: LOSS(2), nodes 8,064,762,
  expansions 4,362,773, ttOverwrites 3,870,683, legal 92 == 92 clean
  (wall 24.71/24.99 s).

## Hypothetical chain-end caches (owner-pending, this host)

Each new row appended to the previous END cache and the whole set
re-sorted by (lo,hi) numeric order; the k122 row is serialized with
verdict 1. k120-end ffc10dcd... (7,028 rows), k121-end 7110cedb...
(7,029), k122-end 85b715ae... (7,030), k123-end 3973b645... (7,031),
k124-end cba8481af3881387... (7,032 rows). Environment pins
identical to the first log (zig 0.13.0 d45312e6, trio 154f3b7a,
runner 9e483210, third 08ea958f, k18 calibration 40a6aa78 /
04975a19, k114-end base e0259287, k119-end 9d738f71).

## Offline measurer deltas (calibrated twenty-eighth host; against
the corrected chain files)

- k120: 13340 98->97 / 13342 18->17 / 14103 54->53 (13342 direct,
  3->2).
- k121: 13341 102->101 / 13342 17->16 / 13364 107->106 / 14124
  105->104 (13342 direct, 2->1).
- k122: 13342 16->15 / 13355 103->102 / 13369 103->102 (13342
  direct, 1->0; the WIN row also removes its key from the
  hypothetical unknown set; owner-class flips are measured by the
  refresh, not by the measurer).
- k123: 13342 15->14 / 13378 103->102 / 14161 59->58.
- k124: 13342 14->13 / 13376 106->105 / 13377 109->108 / 14160
  102->101.
- The class-13342 ladder 18 -> 13 across k120..k124 matches the
  k124-end refresh census below exactly (independent channel).

## Refresh run (read-only planning; clone of the published k22
script f306885e..., three-region clone; all five planning inputs
sha-pinned and verified: graph 54f9c364 / update8 b658290a / board
954d3a10 / policy 78655e94 / quarantine 81d23160)

**k124-end hypothetical refresh** (cache cba8481a..., 7,032 rows),
two runs, all four outputs byte-identical: closure-classes
6d66a8cf..., per-root-coverage 4e0afab1..., probe-worklist
74aa236e... (64,097 data rows), summary 5075e616... . Census:
**unknown 34,188 -> 34,186 and excluded_now 332 -> 334** - the k122
WIN flips 2 owner S4 classes to excluded_now under the hypothetical
chain; excluded 390 / free_now 39 unchanged; closure ladder 794;
closure_classes_first EMPTY (13342 stays rank-1 with unknown_now
18 -> 13); joint greedy 41,066 -> 41,058; frozen update8 resolved
382 / remaining_now 31,274 unchanged; worklist 64,104 -> 64,097.
Next candidates pinned: k125 = s5 460202
`1152921505680588832:70368744177666` legal 76, k126 = s5 460203
`1152921505680588832:6` legal 99, k127 = s5 460204
`1152921505680588832:10` legal 96, k128 = s5 460205
`1152921505680588832:65538` legal 92, k129 = s5 460206
`1152921505680588832:32770` legal 100 (all serving class 13342,
class_unknown_now 13; all five are non-zero-hi keys).

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root
{60,27}: UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure
class (13342, 5343 and all others): UNKNOWN. Nodes and wall_s are
bookkeeping, never verdicts. The four LOSS rows and the k122 WIN
row must NOT be folded into any adoption or certificate before the
chain owner's ruling; the hypothetical deltas, chain-end caches,
and refresh numbers above are what-if measurements of that
mechanism, not coverage claims. The WIN-stop rulings (k42..k89
block, k105/k108/k122 scratches) stay with the chain owner.

## Reproducibility

Gate invocation `--exact-replay=<csv>` with
`--exact-replay-budget=15000000` and `--n=11 --memo=22 --only=5
--exact-order=count`. Working tree may be lost to env reset; every
pin needed to rebuild this session is in the published logs and this
one (zig 0.13.0 d45312e6, trio 154f3b7a, runner 9e483210, third
08ea958f, k18 calibration 40a6aa78 / 04975a19, k16 head a0aeb868,
k17..k119 rows in the published adoption/premeasure/lane logs, the
five refresh planning inputs as pinned above, refresh script
f306885e, and this log's k120..k124 rows plus chain-end and refresh
pins).
