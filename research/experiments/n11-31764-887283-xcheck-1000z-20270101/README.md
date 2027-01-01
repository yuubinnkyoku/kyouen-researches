# n11-31764 887283 third-party xcheck (1000z, 2027-01-01) - gate-escalation archetype, second instance

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 887283 (verdict row in costchild-verdict-31764.csv,
done 02:01:23Z): the battery's GATE-ESCALATION archetype (res15=0 ->
gate b1-b4 @30M deciding tier, third A/B @30M), the second xcheck of
this archetype (after 495348, 0830z lane). Companion to the published
328952 / 926834 / 926824 / 925556 (0720z lane), 418735 (0605z lane),
495348 (0830z lane), 774395 (0900z lane) and 926803 (0930z lane)
xchecks. This completes 2/3 of the gate-escalation archetype
(495348, 887283 done; 918433 remains, whose 24,307,699-node gate
deciding tier exceeds this host class's 300s per-process bash cap
and is deferred to a faster host).

## Key

- 887283 (key 1152922604118475776:134250496, legal 106, quads
  95,670), gate-escalation archetype: gate pp1-pp4 @15M all INDET
  result=0 nodes=15,000,000 (mechanical cap-hit); gate b1-b4 @30M
  4/4 node-exact 20,798,171 result=2; third A/B @30M pair-identical
  result=2 expansion 25,036,951 / ttHits 12,365,888 / ttOverwrites
  20,842,647 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the published 495348 xcheck kit on
  main and sha-verified identical to the battery MANIFEST pins
  (the local scratch had been wiped by an environment reset;
  everything was rebuilt from main - no local-only state).
- Gate csv: the battery's own 11-field measure_one format
  (887283,res,5,1152922604118475776,134250496,106,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate p1 @15M (single INDET confirmation pass of the
  upstream cap-hit tier; the published pp1-pp4 are mechanical
  cap-hit rows and were NOT all remeasured, 408915/205413
  precedent); gate g1-g4 @30M (full deciding tier); third X/Y @30M.
  8 measurement processes. p1/g*/X/Y tags distinguish this lane's
  rows from the battery's pp*/b*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 2896 / third 302 / legal
  116 / done 50 bytes).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_887283.py, G1..G6, exit 0)

- G1 legal: derived 106 == published (row field-exact, wall_s
  excluded).
- G2 gate p1 @15M: INDET result=0 nodes=15,000,000 == published
  pp1-pp4 cap-hit rows.
- G3 gate g1-g4 @30M: 4/4 node-exact 20,798,171 result=2 ==
  published b1-b4.
- G4 third X/Y @30M: pair-identical result=2 expansion=25,036,951
  ttHits=12,365,888 ttOverwrites=20,842,647 clean == published A/B.
- G5 published cross-comparison: all 4 gate rows and both third
  rows field-exact vs the published deciding-tier rows (tag,
  wall_s excluded); published b1-b4 4/4 node-exact; published A/B
  pair-identical; published done row capres=30000000 res15=0
  consistent with the gate escalation.
- G6 two-impl LOSS agreement: gate 4/4 result=2 AND third pair
  result=2; the 15M confirmation row INDET(0); no WIN(1) row
  anywhere in the xcheck output.

8/8 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 15M 81s (published 197-207s), gate 30M
262-277s 2-parallel (published 284-297s), third 30M 167s (published
180-188s); wall_s excluded from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate g1 nodes +1, third X result
2->1, legal 106->105, published b1 nodes +1); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script passed ALL GATES on its first run (the
  774395-kit prefix-match done-row form adopted from the start);
  no measurement-affecting corrections were needed.
- The local kit was rebuilt mid-xcheck from main after an
  environment reset wiped the scratch directory; engines and
  published rows were re-fetched and sha-verified before any
  measurement, and no measurement predates the rebuild.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 887283 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement at the 30M gate-escalation
tier reproduces node-for-node in a third party's fresh-cold processes.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.
