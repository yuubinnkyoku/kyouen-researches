# n11-31764 916578 third-party xcheck (1030z, 2027-01-01) - third-escalation archetype, fourth instance

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 916578 (verdict row in costchild-verdict-31764.csv,
done 01:00:09Z): the battery's THIRD-ESCALATION archetype (gate
pp1-pp4 @15M deciding tier result=2; third A/B @15M INDET -> A30/B30
@30M escalation), the fourth xcheck of this archetype (after 418735
0605z, 774395 0900z and 926803 0930z). Companion to the published
328952 / 926834 / 926824 / 925556 (0720z lane), 495348 (0830z,
gate-escalation) and 887283 (1000z, gate-escalation) xchecks. After
this kit every unxchecked published key of the 31764 battery has
been xchecked EXCEPT 918433 (gate-escalation), whose 24,307,699-node
gate deciding tier exceeds this host class's hard 300s per-process
bash cap and is deferred to a faster host.

## Key

- 916578 (key 1152921504606848000:68853727232 - note the atypical
  key_hi, legal 100, quads 95,670), third-escalation archetype:
  gate pp1-pp4 @15M 4/4 node-exact 13,848,101 result=2 (deciding
  tier @15M, res15=2); third A/B @15M INDET (result=0, expansion
  7,386,517, ttOverwrites 10,805,687, runlimit:cap); third A30/B30
  @30M pair-identical result=2 expansion 16,465,117 / ttHits
  8,143,598 / ttOverwrites 12,270,813 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the published 495348 xcheck kit on
  main and sha-verified identical to the battery MANIFEST pins.
- Gate csv: the battery's own 11-field measure_one format
  (916578,res,5,1152921504606848000,68853727232,100,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate g1-g4 @15M (full deciding tier); third X/Y @15M
  (INDET confirmation pair); third X30/Y30 @30M (full deciding
  tier). 9 measurement processes. g*/X/Y/X30/Y30 tags distinguish
  this lane's rows from the battery's pp*/A,B/A30,B30.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1464 / third 626 / legal
  118 / done 50 bytes).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_916578.py, G1..G6, exit 0)

- G1 legal: derived 100 == published (row field-exact, wall_s
  excluded: host speed).
- G2 third X/Y @15M: pair-identical INDET result=0 budget=15,000,001
  expansion=7,386,517 ttOverwrites=10,805,687 runlimit:cap ==
  published A/B.
- G3 gate g1-g4 @15M: 4/4 node-exact 13,848,101 result=2 ==
  published pp1-pp4.
- G4 third X30/Y30 @30M: pair-identical result=2 expansion=16,465,117
  ttHits=8,143,598 ttOverwrites=12,270,813 clean == published A30/B30.
- G5 published cross-comparison: all 4 gate rows, both third @15M
  rows and both third @30M rows field-exact vs published (tag,
  wall_s excluded); published pp1-pp4 4/4 node-exact; published A/B
  and A30/B30 pair-identical; published done row capres=15000000
  res15=2 consistent with the gate deciding tier.
- G6 two-impl LOSS agreement: gate 4/4 result=2 AND third X30/Y30
  result=2; third @15M confirmation rows INDET(0); no WIN(1) row
  anywhere in the xcheck output.

9/9 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 15M 169-175s, third 15M 100s, third 30M
115s (published walls comparable); wall_s excluded from all
node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X30 result
2->1, legal 100->99, published pp1 nodes +1); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script passed ALL GATES on its first run (the
  774395-kit prefix-match done-row form adopted from the start);
  no measurement-affecting corrections were needed.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 916578 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + third @30M
escalation) reproduces node-for-node in a third party's fresh-cold
processes. It is NOT a verdict. WIN/LOSS adjudication is the chain
owner's exclusive right.
