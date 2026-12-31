# Stake claim: class-33673 battery (u63 rank 258) - 2230z long-term lane

Claim-first stake of the u63-band rank 258 clean spare, fully prepped by
the 1845z lane in the 1945z queue prep note (fe4b3f14; queue position per
the 1450z band scan per-class-summary-r6-u63.csv, 281 classes).

## Why 33673 and not 31762 (253) / 31764 (254)

Ranks 253 (31762) and 254 (31764) are DEFERRED at this stake: the current
in-flight re-verification (prep_33673.py, this session) shows exactly 1
in-flight kid overlap each with the 30688 battery staked at 21:59Z
(904996 {30688,31762} resp. 905001 {30688,31764}, runner r1 in flight,
unpublished at 22:40Z). Per the queue discipline (in-flight overlap ->
defer, cf. 30650/33003/33005 in fe4b3f14), the lowest-rank CLEAN spare is
33673 (258): 0 kid overlap x 17 in-flight/held batteries.

Timing note: 51 seconds after this stake's runner launch (22:40:23Z),
the 30688 lane published ck4 (82c7e8b7, 22:41:14Z) with 904996 LOSS(2)
@15M standard clean. That removes 31762's only in-flight overlap: 31762
(rank 253) is now stakable with 904996 as a same-engine prior (17025
cold re-measure + cross-kit protocol) - recommended as the NEXT spare
for the next lane, ahead of 31764 (still blocked: 905001 in flight) and
33673's successor 33806 (259). This 33673 claim stands: it was the
lowest-rank clean spare at decision time, its runner is already
measuring, and both batteries are required work regardless of order.

## Keys provenance

- 63 keys, sha256
  e8abc4d33216dab7a9c1a734ae8486f29913277edf3984892780e69de95538c9
  (2315 bytes), byte-exact vs the fe4b3f14 prep pin.
- Extracted from the frozen u63 children CSV (published band-scan file
  next-bracket-children-r6-u63.csv, sha256
  e7ada75e64c2728604745d1fa4ca447e4708c89f763b17ed32c7e073dea97bf0,
  fetched byte-exact this session). Extraction method cross-verified by
  reproducing 12 published pins byte-exact: 14593 anchor (9808b511),
  14711 (aaf73ca0), 15540 (311dea26), 16081 (81e3cc40), 23769 (5edd95f4),
  28405 (0b9ac7ec), 29198 (ce95e649), 30625 (21ecceb9), 30635 (6715f7af),
  30645 (9af41da1), 30653 (fbf0a0c9), 30688 (d358bbe3).
- legal 92..115 mean 108.412698, priority 94..15939, 0 dup s5_index,
  0 dup key, 0 winchild, citation-closable not listed (battery route),
  0 witness overlap, 0 WIN overlap, 0 post-1515z WIN overlap.

## In-flight / held set re-verified this session (17 batteries)

12016, 14711, 12243, 12166, 14783, 15540, 16081, 17118, 20116, 23769,
28405, 29198, 30625, 30635, 30645, 30653, 30688 -> 0 kid overlap.

## Dual-service disclosure (8 duals, all fresh-cold no-kit)

- 560224 {16865,33673} p94 legal=108
- 903423 {30599,33673} p95 legal=92
- 950494 {33511,33673} p96 legal=100
- 952985 {33673,33894} p155 legal=106
- 952988 {33673,33896} p156 legal=106
- 952990 {33673,33897} p157 legal=108
- 952941 {33673,33806} p216 legal=108
- 892180 {29951,33673} p344 legal=106

No same-engine prior measurement exists for any 33673 dual (no partner
class has a published measurement; 17025 same-engine protocol not
applicable). 55 cold single-service keys + 8 dual keys.

## Kit lineage

sed 30688 -> 33673 from the published 30688 kit (06dc4cba; itself 30653
lineage 8682d20a, 30645 lineage e6d890f9, 30635 lineage 03ea67bd, 29198
lineage, 22150-kit per-key pattern). Lineage roundtrip 9/9 byte-exact
(sed 33673 -> 30688 reproduces the fetched 30688 scripts). Engine pins
unchanged through the whole chain: jsreplay 845856175d / third_impl
08ea958ff5 / k18.csv ece228430f. NO content change beyond the class
rename - slice_end denominator stays 63.

## Calibration and runner

- k18cal START PASS 22:40:15Z: gate pp1/pp2 node-exact 2,794,769
  result=2 @15M (walls 14/14s), third 3,206,199 / 1,825,665,
  ttOverwrites=66,792, clean. All lane pins matched.
- Runner r1 launched 22:40:23Z pid 1283 (setsid detached, /proc-verified
  single instance), parallel_slice_33673.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip. First wave 560224 + 903423 (p94/p95).

## Epistemic state

- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending scratch.
- WIN/LOSS adjudication is the chain owner's exclusive right. On a WIN(1)
  candidate the runner stops at first win (STOP_FIRST_WIN marker) and the
  battery halts pending adjudication.
