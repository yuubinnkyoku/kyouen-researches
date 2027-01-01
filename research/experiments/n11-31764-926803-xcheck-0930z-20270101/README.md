# n11-31764 926803 third-party xcheck (0930z, 2027-01-01) - third-escalation archetype

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 926803 (verdict row in costchild-verdict-31764.csv,
done 06:34:36Z): the battery's THIRD-ESCALATION archetype (gate
pp1-pp4 @15M deciding tier result=2; third A/B @15M INDET -> A30/B30
@30M escalation), the third xcheck of this archetype (after 418735,
0605z lane and 774395, 0900z lane). Companion to the published
328952 / 926834 / 926824 / 925556 (0720z lane), 418735 (0605z lane),
495348 (0830z lane, gate-escalation) and 774395 (0900z lane) xchecks.

## Key

- 926803 (key 1152921504606848128:134250496, legal 112, quads
  95,670), third-escalation archetype: gate pp1-pp4 @15M 4/4
  node-exact 13,648,238 result=2 (the gate decides at the 15M cap,
  res15=2, so the deciding tier is @15M); third A/B @15M INDET
  (result=0, expansion 7,215,111, ttOverwrites 10,805,688,
  runlimit:cap); third A30/B30 @30M pair-identical result=2
  expansion 16,395,746 / ttHits 7,923,238 / ttOverwrites 12,201,442
  clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), sha-verified identical to the published
  n11-31764 battery MANIFEST pins.
- Gate csv: the battery's own 11-field measure_one format
  (926803,res,5,1152921504606848128,134250496,112,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate g1-g4 @15M (full deciding tier); third X/Y @15M
  (INDET confirmation pair); third X30/Y30 @30M (full deciding
  tier). 9 measurement processes. g*/X/Y/X30/Y30 tags distinguish
  this lane's rows from the battery's pp*/A,B/A30,B30.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1456 / third 618 / legal
  116 / done 50 bytes).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_926803.py, G1..G6, exit 0)

- G1 legal: derived 112 == published (row field-exact, wall_s
  excluded: host speed).
- G2 third X/Y @15M: pair-identical INDET result=0 budget=15,000,001
  expansion=7,215,111 ttOverwrites=10,805,688 runlimit:cap ==
  published A/B.
- G3 gate g1-g4 @15M: 4/4 node-exact 13,648,238 result=2 ==
  published pp1-pp4.
- G4 third X30/Y30 @30M: pair-identical result=2 expansion=16,395,746
  ttHits=7,923,238 ttOverwrites=12,201,442 clean == published A30/B30.
- G5 published cross-comparison: all 4 gate rows, both third @15M
  rows and both third @30M rows field-exact vs published (tag,
  wall_s excluded); published pp1-pp4 4/4 node-exact; published A/B
  and A30/B30 pair-identical; published done row capres=15000000
  res15=2 consistent with the gate deciding tier.
- G6 two-impl LOSS agreement: gate 4/4 result=2 AND third X30/Y30
  result=2; third @15M confirmation rows INDET(0); no WIN(1) row
  anywhere in the xcheck output.

9/9 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 15M 175-178s (published 176-180s), third 15M
98s (published 104-126s), third 30M 111-113s (published 140-143s);
wall_s excluded from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X30 result
2->1, legal 112->111, published pp1 nodes +1); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script passed ALL GATES on its first run this time
  (the 774395 kit's done-row prefix-match form was adopted from
  the start); no measurement-affecting corrections were needed.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 926803 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @30M
escalation) reproduces node-for-node in a third party's fresh-cold
processes. It is NOT a verdict. WIN/LOSS adjudication is the chain
owner's exclusive right.
