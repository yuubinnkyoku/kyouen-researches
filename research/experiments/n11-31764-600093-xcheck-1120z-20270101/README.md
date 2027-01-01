# n11-31764 600093 third-party xcheck (1120z, 2027-01-01) - third-escalation archetype, first r10-produced escalation xcheck

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 600093 (verdict row in costchild-verdict-31764.csv,
done 10:52:07Z, published at ck34 c8c199b6 by the battery's CURRENT
runner r10): the battery's THIRD-ESCALATION archetype (gate pp1-pp4
@15M deciding tier result=2; third A/B @15M pair-identical INDET
runlimit:cap -> escalation A30/B30 @30M pair-identical result=2
clean). First xcheck of an r10-produced ESCALATION-archetype key:
the prior escalation xchecks (418735, 774395, 926803, 916578) were
r4/r8-lineage, so this extends per-archetype xcheck coverage to the
post-reset takeover runner's escalation path end-to-end (both the
mechanical INDET cap-hit tier and the 30M deciding tier). Companion
to the published 328952 / 926834 / 926824 / 925556 (0720z lane),
418735 (0605z), 918433 (0610z), 495348 (0830z), 774395 (0900z),
926803 (0930z), 887283 (1000z), 916578 (1030z), 547568 / 5880 /
901584 / 872738 / 229273 (1045z) xchecks. Measurement order this
lane: 818474 -> 743088 -> 872738 -> 600093.

## Key

- 600093 (key 1152921642045801472:134250496, legal 111, quads
  95,670), third-escalation archetype: gate pp1-pp4 @15M 4/4
  node-exact 13,941,334 result=2 (deciding tier @15M, res15=2);
  third A/B @15M pair-identical INDET expansion 15,000,001 /
  ttHits 7,543,116 / ttOverwrites 10,805,685 runlimit:cap
  (mechanical cap-hit, NOT a verdict); escalation A30/B30 @30M
  pair-identical result=2 expansion 16,603,007 / ttHits 8,376,149 /
  ttOverwrites 12,408,703 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), fetched from the battery kit scripts on main and
  sha-verified identical to the battery MANIFEST pins
  (845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998).
- Gate csv: the battery's own 11-field measure_one format
  (600093,res,5,1152921642045801472,134250496,111,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1, no --legal: derived); gate g1-g4 @15M (full deciding
  tier); third X/Y @15M (upstream tier, mechanical INDET cap-hit
  expected); third X30/Y30 @30M (ESCALATED deciding tier, pair).
  9 measurement processes. g*/X,Y,X30,Y30 tags distinguish this
  lane's rows from the battery's pp*/A,B,A30,B30.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (published/gate 1456 / third 618 / legal
  116 / done 50 bytes; local copies blob-sha-verified identical to
  the fetched files, 16/16 across this session's 4 kits). Both
  third tiers are compared: the upstream INDET rows AND the
  escalated deciding rows (the 408067 precedent: INDET tiers are
  re-measured, not skipped, when they are part of the published
  per-key raw).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_600093.py, G1..G5, exit 0)

- G1 legal: derived 111 == published (row field-exact, wall_s
  excluded: host speed).
- G2 gate g1-g4 @15M: 4/4 node-exact 13,941,334 result=2 ==
  published pp1-pp4.
- G3a third X/Y @15M upstream tier: pair-identical result=0 INDET
  expansion=15,000,001 ttHits=7,543,116 ttOverwrites=10,805,685
  quads=95,670 status=runlimit:cap == published A/B (mechanical
  cap-hit, node-for-node).
- G3b third X30/Y30 @30M deciding tier: pair-identical result=2
  expansion=16,603,007 ttHits=8,376,149 ttOverwrites=12,408,703
  quads=95,670 clean == published A30/B30.
- G4 published cross-comparison: all 4 gate rows and all 4 third
  rows (both tiers) field-exact vs published (tag, wall_s
  excluded); published pp1-pp4 4/4 node-exact; published A/B and
  A30/B30 pair-identical; published done row capres=15000000
  res15=2 consistent with the gate deciding tier.
- G5 LOSS consistency: the deciding tiers (gate @15M and third
  @30M) report result=2; the upstream third tier reports result=0
  (INDET cap-hit, not a verdict); no WIN(1) row anywhere in the
  xcheck output.

9/9 measurement processes node-exact IDENTICAL vs the published
rows, including the INDET upstream tier. Wall times: gate 177-182s
per pass, third@15M 102.8-103.3s, third@30M 115.1-116.6s (published
181-201s / 103.7-107.0s / 123.3-125.1s; host speed differs); wall_s
excluded from all node-exact comparisons.

Tamper tests 6/6 fail-closed (gate g1 nodes +1, third X INDET
result 0->1, third X30 result 2->1, legal 111->110, published pp1
nodes +1, published A30 expansion +1 -- the last two covering the
G4 published rows of both tiers); outputs restored byte-identical
and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner, does NOT consume verdicts, and does
  NOT adjudicate anything. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- The verify script is a FULL REWRITE for the escalation archetype
  (G3a/G3b split, both-tier G4 comparison, G5 INDET-vs-deciding
  distinction), not a sed port; constants reviewed against the
  published raws; the script passed ALL GATES on its first run
  against the fresh measurements.
- Coverage after this session's 4 kits: 19 xcheck kits / 18
  distinct keys (872738 double-covered by the 1045z and 1120z
  lanes) of 55 keys done in the battery as of ck35 (11:04:51Z).
  Escalation-archetype xchecked keys: 418735, 774395, 926803,
  916578, 600093.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 600093 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement (gate @15M + escalated
third @30M) reproduces node-for-node in a third party's fresh-cold
processes, and the upstream INDET tier is a mechanical cap-hit.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.
