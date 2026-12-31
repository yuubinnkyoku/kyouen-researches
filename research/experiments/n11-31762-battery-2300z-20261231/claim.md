# Stake claim: class-31762 battery (u63 rank 253) - 2230z long-term lane

Claim-first stake of the u63-band rank 253 spare, fully prepped by the
1845z lane in the 1945z queue prep note (fe4b3f14; queue position per
the 1450z band scan per-class-summary-r6-u63.csv, 281 classes).

## Deferral-then-unblock timeline

At the 2230z lane's first stake decision (22:40Z), 31762 (rank 253) was
DEFERRED: exactly 1 in-flight kid overlap with the 30688 battery staked
21:59Z (kid 904996 {30688,31762}, runner r1 in flight, unpublished at
22:40Z). The lane then staked 33673 (rank 258) as the lowest-rank clean
spare (68a5def6). 30688 ck4 (82c7e8b7, 22:41:14Z) then published 904996
LOSS(2) @15M standard clean, removing 31762's only in-flight overlap.
30688 ck5 (a0b480d3, 22:51Z) then published 905001 LOSS(2), likewise
unblocking 31764 (254). 31762 (253) is now the lowest-rank stakable spare
and this stake claims it. 30688's remaining in-flight kids (904999
{30688,31765}, 494620 {16246,30688}) are NOT in 31762's keyset: 0
unpublished-overlap (prep_31762.py full PASS this session).

## Same-engine prior: 904996 (17025 protocol)

904996 {30688,31762} p450 legal=106 is a same-engine prior: 30688's
published measurement (82c7e8b7) is gate 9,121,104 result=2 @15M,
third 10,705,781 / 5,392,362 ttOv 6,511,477. Per the 17025 protocol
this kid gets a cold re-measure in this kit, and its ck MUST include a
cross-kit node-exact comparison against the 30688 prior (both engines).
The other 8 duals are fresh-cold no-kit (no partner-class published
measurement).

## Keys provenance

- 63 keys, sha256
  5a9c6a34ee5e744baa3a3ca8fcd3bbfa5da2693051fc06f00369efbf1b4d3280
  (2518 bytes), byte-exact vs the fe4b3f14 prep pin.
- Extracted from the frozen u63 children CSV (published band-scan file
  next-bracket-children-r6-u63.csv, sha256
  e7ada75e64c2728604745d1fa4ca447e4708c89f763b17ed32c7e073dea97bf0,
  fetched byte-exact this session). Extraction method cross-verified by
  reproducing 12 published pins byte-exact (14593 anchor 9808b511,
  14711 aaf73ca0, 15540 311dea26, 16081 81e3cc40, 23769 5edd95f4,
  28405 0b9ac7ec, 29198 ce95e649, 30625 21ecceb9, 30635 6715f7af,
  30645 9af41da1, 30653 fbf0a0c9, 30688 d358bbe3).
- legal 96..115 mean 107.761905, priority 246..14809, 0 dup s5_index,
  0 dup key, 0 winchild, citation-closable not listed (battery route),
  0 witness overlap, 0 WIN overlap, 0 post-1515z WIN overlap.

## In-flight / held set re-verified this session (18 batteries)

12016, 14711, 12243, 12166, 14783, 15540, 16081, 17118, 20116, 23769,
28405, 29198, 30625, 30635, 30645, 30653, 30688, 33673 -> 1 overlap
total, exactly {'30688': ['904996']}, which is the DONE-published
same-engine prior above, not a deferral.

## Dual-service disclosure (9 duals: 1 same-engine prior, 8 fresh-cold)

- 926832 {31762,31764} p246 legal=108 (fresh-cold)
- 926833 {31762,31765} p255 legal=106 (fresh-cold)
- 547224 {17081,31762} p446 legal=106 (fresh-cold)
- 901481 {30613,31762} p447 legal=106 (fresh-cold)
- 904996 {30688,31762} p450 legal=106 (SAME-ENGINE PRIOR, see above)
- 916580 {31157,31762} p455 legal=100 (fresh-cold)
- 923945 {31542,31762} p459 legal=96 (fresh-cold)
- 901582 {30409,31762} p465 legal=96 (fresh-cold)
- 547565 {16246,31762} p693 legal=102 (fresh-cold)

54 cold single-service keys + 9 dual keys.

## Kit lineage

sed 33673 -> 31762 from the published 33673 kit (68a5def6; itself 30688
lineage 06dc4cba, 30653 lineage 8682d20a, 30645 lineage e6d890f9,
30635 lineage 03ea67bd, 29198 lineage, 22150-kit per-key pattern).
Lineage roundtrip 8/8 byte-exact (sed 31762 -> 33673 reproduces the
fetched 33673 scripts). Engine pins unchanged through the whole chain:
jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv ece228430f. NO
content change beyond the class rename - slice_end denominator stays 63.

## Calibration and runner

- k18cal START PASS 22:57:31Z: gate pp1/pp2 node-exact 2,794,769
  result=2 @15M, third 3,206,199 / 1,825,665, ttOverwrites=66,792,
  clean. All lane pins matched.
- Runner r1 launched 22:57:51Z pid 6675 (setsid detached, /proc-verified
  single instance), parallel_slice_31762.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip. First wave 926832 + 926833 (p246/p255).

## Epistemic state

- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending scratch.
- WIN/LOSS adjudication is the chain owner's exclusive right. On a WIN(1)
  candidate the runner stops at first win (STOP_FIRST_WIN marker) and the
  battery halts pending adjudication.
