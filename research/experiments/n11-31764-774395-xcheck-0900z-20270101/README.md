# n11-31764 774395 third-party xcheck (0900z, 2027-01-01) - third-escalation archetype, r8-produced key

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 774395 (verdict row in costchild-verdict-31764.csv,
done 07:55:13Z, r8-produced): the battery's THIRD-ESCALATION archetype
(gate pp1-pp4 @15M deciding tier result=2; third A/B @15M INDET ->
A30/B30 @30M escalation), the second xcheck of this archetype (after
418735, 0605z lane) and the first of an r8-produced key. Companion to
the published 328952 / 926834 / 926824 / 925556 (0720z lane), 418735
(0605z lane) and 495348 (0830z lane, gate-escalation) xchecks.

## Key

- 774395 (key 1152921504606979072:134250496, legal 115, quads
  95,670), third-escalation archetype: gate pp1-pp4 @15M 4/4
  node-exact 13,504,473 result=2 (the gate decides at the 15M cap,
  res15=2, so the deciding tier is @15M - unlike the gate-escalation
  495348); third A/B @15M INDET (result=0, expansion 7,140,470,
  ttOverwrites 10,805,685, runlimit:cap); third A30/B30 @30M
  pair-identical result=2 expansion 16,130,835 / ttHits 7,701,554 /
  ttOverwrites 11,936,531 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), sha-verified identical to the published
  n11-31764 battery MANIFEST pins.
- Gate csv: the battery's own 11-field measure_one format
  (774395,res,5,1152921504606979072,134250496,115,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate g1-g4 @15M (full deciding tier); third X/Y @15M
  (INDET confirmation pair); third X30/Y30 @30M (full deciding
  tier). 9 measurement processes. g*/X/Y/X30/Y30 tags distinguish
  this lane's rows from the battery's pp*/A,B/A30,B30.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1456 / third 617 / legal
  116 / done 50 bytes).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_774395.py, G1..G6, exit 0)

- G1 legal: derived 115 == published (row field-exact, wall_s
  excluded: 0.01 vs 0.07, host speed).
- G2 third X/Y @15M: pair-identical INDET result=0 budget=15,000,001
  expansion=7,140,470 ttOverwrites=10,805,685 runlimit:cap ==
  published A/B.
- G3 gate g1-g4 @15M: 4/4 node-exact 13,504,473 result=2 ==
  published pp1-pp4.
- G4 third X30/Y30 @30M: pair-identical result=2 expansion=16,130,835
  ttHits=7,701,554 ttOverwrites=11,936,531 clean == published A30/B30.
- G5 published cross-comparison: all 4 gate rows, both third @15M
  rows and both third @30M rows field-exact vs published (tag,
  wall_s excluded); published pp1-pp4 4/4 node-exact; published A/B
  and A30/B30 pair-identical; published done row capres=15000000
  res15=2 consistent with the gate deciding tier.
- G6 two-impl LOSS agreement: gate 4/4 result=2 AND third X30/Y30
  result=2; third @15M confirmation rows INDET(0); no WIN(1) row
  anywhere in the xcheck output.

9/9 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 15M 173-175s (published 180-238s), third 15M
97s (published 90-104s), third 30M 107s (published 109-111s);
wall_s excluded from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X30 result
2->1, legal 115->114, published pp1 nodes +1); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- Process disclosure: (1) verify script v1's done-row check
  compared the full line without the trailing timestamp, producing
  a false FAIL on the first run while all measurement gates
  already passed; fixed to a prefix match and re-run ALL PASS.
  Measurement rows untouched. (2) The first measurement bash call
  bundled the legal probe with gate g1-g4 and hit the 280s cap
  after g1/g2 completed; the g3/g4 processes were killed mid-run
  and wrote NO rows (output file verified clean, ending on the
  complete g2 replay_done line); g3/g4 were then re-run as
  fresh-cold processes in a separate call. No partial or torn rows
  exist in the published outputs.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 774395 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @30M
escalation) reproduces node-for-node in a third party's fresh-cold
processes. It is NOT a verdict. WIN/LOSS adjudication is the chain
owner's exclusive right.
