# n11-31764 495348 third-party xcheck (0830z, 2027-01-01) - gate-escalation archetype validation

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 495348 (verdict row in costchild-verdict-31764.csv,
done 02:07:37Z): the battery's GATE-ESCALATION archetype
(res15=0 -> gate b1-b4 @30M deciding tier, third A/B @30M), the first
xcheck of this archetype in the battery. Companion to the published
328952 / 926834 / 926824 / 925556 (0720z lane) and 418735 (0605z lane)
xchecks; precedent: the 0430z lane's 205413 gate-escalation xcheck
(12016 battery) and the 408915 deciding-tier-only precedent.

Motivation: the 31764 battery's published-key xcheck coverage now
spans standard (328952/926834/926824), owner-produced (926824),
mixed-provenance resume (926834), WIN deep-trap deciding tier (925556)
and third-escalation (418735). The gate-escalation archetype
(495348/887283/918433: gate INDET at 15M, decides only at the 30M
gate tier) had zero third-party coverage; 495348 is its smallest key.

## Key

- 495348 (key 1154047404513690624:134250496, legal 106, quads
  95,670), gate-escalation archetype: gate pp1-pp4 @15M all INDET
  result=0 nodes=15,000,000 (mechanical cap-hit); gate b1-b4 @30M
  4/4 node-exact 16,409,680 result=2; third A/B @30M pair-identical
  result=2 expansion 19,249,501 / ttHits 9,683,579 / ttOverwrites
  15,055,197 clean.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), sha-verified identical to the published
  n11-31764 battery MANIFEST pins.
- Gate csv: the battery's own 11-field measure_one format
  (495348,res,5,1154047404513690624,134250496,106,0,0,0,0,0).
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate p1 @15M (single INDET confirmation pass of the
  upstream cap-hit tier; the published pp1-pp4 are mechanical
  cap-hit rows and were NOT all remeasured, 408915/205413 precedent);
  gate g1-g4 @30M (full deciding tier); third X/Y @30M. 8 measurement
  processes. p1/g*/X/Y tags distinguish this lane's rows from the
  battery's pp*/b*/A,B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session (byte-exact fetch, sizes match the
  battery listing: gate 2896 / third 300 / legal 116 / done 50).

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_495348.py, G1..G6, exit 0)

- G1 legal: derived 106 == published (full row byte-identical).
- G2 gate p1 @15M: INDET result=0 nodes=15,000,000 == published
  pp1-pp4 cap-hit rows.
- G3 gate g1-g4 @30M: 4/4 node-exact 16,409,680 result=2 ==
  published b1-b4.
- G4 third X/Y @30M: pair-identical result=2 expansion=19,249,501
  ttHits=9,683,579 ttOverwrites=15,055,197 clean == published A/B.
- G5 published cross-comparison: all 4 gate rows and both third
  rows field-exact vs the published deciding-tier rows (tag, wall_s
  excluded); published b1-b4 4/4 node-exact; published A/B
  pair-identical.
- G6 two-impl LOSS agreement: gate 4/4 result=2 AND third pair
  result=2; no WIN(1) row in the deciding tier.

8/8 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 15M 84s (published 200-214s), gate 30M
203-209s (published 217-224s), third 131s (published 141-145s);
wall_s excluded from all node-exact comparisons.

Tamper tests 4/4 fail-closed (gate nodes +1, third result 2->1,
legal 106->107, third ttOverwrites +1); outputs restored
byte-identical and the clean verify re-run ALL PASS after restore.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner (the in-flight battery belongs to the
  0820z lane's runner r8), does NOT consume verdicts, and does NOT
  adjudicate anything. Only rows published on main were compared.
  All rows remain adoption-pending scratch.
- Process disclosure: the verify script's first run had an
  off-by-one in the G5 wall_s exclusion (strip index 11 after the
  tag strip shifted wall_s to 10), producing false MISMATCH FAILs
  while G3/G4/G5-published checks already confirmed node-exactness;
  fixed to the 925556-kit strip(strip(r,2),10) form and re-run
  ALL PASS. Measurement rows were never touched by the bug.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 495348 deciding-tier measurement
evidence: the LOSS(2) two-impl agreement at the 30M gate-escalation
tier reproduces node-for-node in a third party's fresh-cold processes.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.
