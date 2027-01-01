# n11-31764 918433 third-party xcheck (0610z, 2027-01-01) - in-flight battery early de-risk, part 2

Third-party (cross-lane) REMEASURE-type xcheck of a second published
key from the IN-FLIGHT n11-31764 battery: 918433 (ck17 314fb7ac,
+918433 LOSS(2) legal 110, 30M-battery archetype: gate INDET at
15M, deciding tier at 30M, third at 30M). Companion to the 0605z
418735 xcheck (third-escalation archetype) from the same session;
together they cover both non-standard archetypes published by the
battery so far. Precedent: the 0430z lane's n11-12016-xcheck
-remeasure (all four archetypes), the 0515z lane's 760030 xcheck,
and the 9399/12124/14672/6526/34848 lineage.

## Key

- 918433 (key 1152921504606848000:134266880, legal 110, quads
  95,670), the battery's 30M-battery archetype (res15=0: all four
  15M gate passes cap-hit; the deciding tier is b1-b4 @30M and the
  third tier also runs at 30M).

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), sha-verified identical to the published
  n11-31764 battery MANIFEST pins.
- Gate csv: the battery's own 11-field measure_one format.
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate p1 @15M (single-pass INDET confirm, disclosed -
  consistent with the 205413/408915 INDET precedents); gate g1-g4
  @30M; third X/Y @30M. 7 measurement processes + 1 legal probe.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows
  (n11-31764-battery-0030z-20270101/output/raw/{gate,third,legal,
  done}-918433.txt) fetched from main this session.
- Staged execution (one round per bash call, pairs in parallel).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_918433.py, G1..G5, exit 0)

- G1 legal: derived 110 == published.
- G2 gate g1-g4 @30M: 4/4 node-exact 24,307,699 result=2 ==
  published b1-b4.
- G3 gate p1 @15M: INDET confirm result=0 nodes=15,000,000 ==
  published pp1-pp4 cap-hit rows.
- G4 third X/Y @30M: pair-identical result=2 expansion=29,605,966
  ttHits=14,451,870, ttOverwrites 25,411,662, clean == published
  A/B.
- G5 no WIN rows.

7/7 measurement processes node-exact IDENTICAL vs the published
rows. Wall times 138-244s (published 174-339s; shared-infra load);
wall_s is excluded from all node-exact comparisons.

## Scope disclosure

Same scope as the 0605z companion: the battery kit was NOT
touched, no runner launched, no verdicts consumed, no adjudication.
Only main-published rows were compared. All rows remain
adoption-pending scratch.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-
verification statement about the published 31764 measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain
owner's exclusive right.
