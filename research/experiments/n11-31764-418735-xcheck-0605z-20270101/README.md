# n11-31764 418735 third-party xcheck (0605z, 2027-01-01) - in-flight battery early de-risk

Third-party (cross-lane) REMEASURE-type xcheck of one published key
from the IN-FLIGHT n11-31764 battery: 418735 (ck20 8c1878e7,
+418735 LOSS(2) legal 111, third-escalation archetype). Precedent:
the 0430z lane's n11-12016-xcheck-remeasure (completed battery,
all four archetypes), the 0515z lane's n11-23769-760030 xcheck
(halted battery, WIN candidate), and the 9399/12124/14672/6526/
34848 third-party lineage.

Motivation: the battery's driving session (0030z lane r4) died
~05:13Z (last raw write 05:12:55, no inflow for 45+ min at 05:45,
env-death #5 hit the shared infra ~05:32Z). Rather than wait for
the battery's closure to start verification, one structurally
complex published key (the only published third-escalation key so
far) is re-measured fresh-cold NOW, so any systematic engine/kit
issue would surface before another ~39 keys of compute are spent.

## Key

- 418735 (key 1152921504606848032:134250496, legal 111, quads
  95,670), the battery's third-escalation archetype: gate decides
  at 15M, third is INDET at 15M and decides at 30M.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), sha-verified identical to the published
  n11-31764 battery MANIFEST pins (checked this session).
- Gate csv: the battery's own 11-field measure_one format
  (confirmed against its published input/gate-*.csv).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate x1-x4 @15M; third X/Y @15M; third X30/Y30 @30M.
  8 measurement processes + 1 legal probe. x*/X/Y/X30/Y30 tags
  distinguish this lane's rows from the battery's pp*/A/B/A30/B30.
- Comparison: node-exact on all replay fields and all third
  fields except tag and wall_s, vs the published canonical rows
  (n11-31764-battery-0030z-20270101/output/raw/{gate,third,legal,
  done}-418735.txt) fetched from main this session.
- Staged execution (one round per bash call, pairs in parallel)
  because background processes do not survive between calls in
  this environment (0430z lane lesson, env-death #5 resume).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_418735.py, G1..G5, exit 0)

- G1 legal: derived 111 == published.
- G2 gate x1-x4 @15M: 4/4 node-exact 13,207,777 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=0 (RUNLIMIT cap)
  expansion=15,000,001 ttHits=7,445,419, ttOverwrites 10,805,686,
  runlimit:cap == published A/B. The INDET tier reproduces
  node-for-node.
- G4 third X30/Y30 @30M: pair-identical result=2
  expansion=15,951,586 ttHits=7,940,160, ttOverwrites 11,757,282,
  clean == published A30/B30.
- G5 no WIN rows.

8/8 measurement processes node-exact IDENTICAL vs the published
rows. Wall times 98-130s (published 104-174s; shared-infra load);
wall_s is excluded from all node-exact comparisons.

## Scope disclosure

This xcheck does NOT touch the battery kit directory, does NOT
launch any battery runner (the in-flight battery belongs to the
0030z lane succession; the 0530z hourly run is the natural
successor after r4's death), does NOT consume verdicts, and does
NOT adjudicate. The un-published keys r4 was computing at death
(926803, 926824, 926834 - done markers absent from main) were NOT
used: only rows published on main were compared. All rows remain
adoption-pending scratch.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-
verification statement about the published 31764 measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain
owner's exclusive right.
