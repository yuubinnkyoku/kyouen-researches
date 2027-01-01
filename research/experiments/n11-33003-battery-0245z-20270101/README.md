# n11-33003 battery - 63-key STOP_AT_WIN battery

Class 33003 battery, 0245z hourly long-term-lane sandbox session.
Claim-first stake of the u63-band rank 255 spare prepped by the 1845z
lane in the 1945z queue prep note (fe4b3f14; queue position per the
1450z band scan per-class-summary-r6-u63.csv, 281 classes) and
classified deferral-resolved at blocker level by the 0145z re-check
(5a1a9925); the full current-landscape prep re-verification required
before stake is done THIS session (scripts/prep_33003.py,
output/prep-33003-0245z.log, fail-closed, all checks PASS).

Deferral-then-unblock timeline: at the 1845z prep 33003 (255) was
DEFERRED for exactly 1 in-flight kid overlap with the then-held 30625
battery (kid 901476 {30625,33003}); 30625 ck3 published 901476
LOSS(2) @15M (gate 4/4 node-exact 12,997,264, third A/B INDET
runlimit:cap -> A30/B30 @30M escalation result=2 nodes 7,818,377
pair-identical), turning the deferral reason into a DONE-published
same-engine prior (the 17025 protocol: cold re-measure first,
node-exact confirmation expected, escalation structure included per
the 916578 precedent). 33005 (256) is recommended-deferred by the
0145z re-check (its only blocker-resolution prior is WIN-candidate
897056, adjudication-pending) and is NOT staked; 33006 (257) is
citation-closable (adjudication route); so 33003 (255) is the
lowest-rank stakable spare and this stake claims it.

On staking while stop-first-win holds are active: same interpretation
disclosure as the 31764 stake (13b9600c claim.md) - the discipline
forbids restarting the HELD batteries' own runners while their
stop-first-win.txt exists, not staking unrelated spares (30688 staked
during the 30653 hold; 31762 staked during the 33673 hold + 7 further
holds; 31764 staked during the 31762 hold). Active holds at this
stake include 31762/33673/23769/30653/30625/30635/15540/16081/20116/
28405; none of their runners or stop-first-win markers is touched by
this session. If the chain owner disagrees, this battery can be
halted with zero published-evidence loss (done-marker resume, no
verdict consumed).

Kit lineage: sed 31764 -> 33003 from the published 31764 kit (main
state after ck9 38bab482; 31762 lineage 071ec94e, 33673 lineage
68a5def6, 30688 lineage 06dc4cba, 30653 lineage 8682d20a, 30645
lineage e6d890f9, 30635 lineage 03ea67bd, 22150-kit per-key pattern);
6 class scripts verified inverse-roundtrip byte-exact; engine pins
unchanged through the whole chain (jsreplay 845856175d / third_impl
08ea958ff5 / k18.csv ece228430f); NO content change beyond the class
rename in the 6 lineage scripts - slice_end denominator stays 63.
prep_33003.py is a disclosed adaptation (see claim.md).

## Status
- Rank 255 in the u63 band. 63 unknown children, 0 winchild keys, 54
  cold single-service keys + 9 dual keys (8 fresh-cold no-kit + 1
  same-engine prior: in-band 901476 {30625,33003} published by 30625
  ck3, gate 4/4 @15M result=2 nodes=12,997,264, third A/B @15M INDET
  runlimit:cap 7,614,836 -> A30/B30 @30M result=2 nodes 7,818,377
  ttOv 11,212,709 pair-identical; 17025 cold re-measure + cross-kit
  protocol applies, the ck covering it MUST compare against the
  xkit-30625-prior raws including the escalation structure).
- Keys: 63 (sha256
  d9e71dd0ba8ec25d988e47e0d4d18c4b1d94f37fe3fe5f8c04b01d62c4880194,
  2524 bytes), byte-exact vs the fe4b3f14 prep pin; legal 86..115
  mean 107.206349, priority 249..14821, 0 dup kid, 0 dup key, 0
  winchild, citation-closable not listed, 0 witness overlap, 0 WIN
  overlap, 0 unpublished-overlap x 20 in-flight/held batteries
  (re-verified this session incl. the 31764 battery staked 0030z: the
  1 overlap is the DONE-published same-engine prior, not a deferral).
- k18cal START PASS 02:38:51Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_33003.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached (r1 02:38:59Z,
  runner log P33003_SLICE_START pid 1157). First wave 944702 + 547219
  (legal probes derived 108 resp. 106 == expected).

## Layout
- claim.md - stake claim (deferral-then-unblock timeline, keys
  provenance, same-engine prior disclosure, dual-service disclosure,
  kit lineage, k18cal START PASS, in-flight set re-verification).
- input/keys-33003.txt - 63 keys, "s5_index key legal" format,
  published priority order.
- scripts/ - battery scripts (sed 31764 -> 33003; jsreplay.js /
  third_impl.js engine pins unchanged) + prep_33003.py (full
  20-battery overlap re-verification, disclosed adaptation).
- output/raw/ - per-key gate/third/legal/done raws, slice logs,
  runner logs, k18cal bracket rows, xkit prior raws, audit logs.

## Epistemic state
- 11x11 empty board: UNKNOWN. Nothing in this kit changes that.
- Verdicts are NOT consumed. All rows are adoption-pending
  scratch. WIN/LOSS adjudication is the chain owner's exclusive
  right.
