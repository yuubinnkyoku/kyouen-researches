# n11-31764 926834 third-party xcheck (0720z, 2027-01-01) - mixed-provenance resume-integrity validation

Third-party (cross-lane) REMEASURE-type xcheck of one published key
from the IN-FLIGHT n11-31764 battery: 926834 (ck22 49ba6e10,
+926834 LOSS(2) legal 104, standard @15M archetype). Companion to
this lane's 328952 xcheck (same session); precedent: the 0430z
lane's 418735/918433 xchecks and the 0515z lane's 33003/23769
xchecks.

Motivation: 926834 is the battery's MIXED-PROVENANCE key - its
published gate file carries pp1/pp2 rows written by the dead 0030z
owner's runner r4 (killed mid-flight ~05:13Z) and pp3/pp4 rows
written by the 0620z takeover lane's rebuilt kit after env-death
(skip-grep resume). A fresh-cold 4-pass remeasure from a single
independent engine state verifies the resumed mixed file end-to-end:
both provenance halves must be node-exact against the same external
measurement. This validates the skip-grep resume path that this
battery and every future takeover depend on.

## Key

- 926834 (key 1152921504606848512:134250496, legal 104, quads
  95,670), standard archetype: gate decides at 15M (result=2), third
  A/B pair decides at 15M (result=2, clean).

## Protocol

Identical to the 328952 xcheck kit this session: pinned engines
(sha-verified == battery MANIFEST pins), battery 11-field gate csv,
one fresh-cold node process per pass (legal probe cap=1; gate
x1-x4 @15M; third X/Y @15M), node-exact comparison vs published
rows (tag, wall_s excluded), staged parallel rounds.

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_926834.py, G1..G5, exit 0)

- G1 legal: derived 104 == published (full row byte-identical).
- G2 gate x1-x4 @15M: 4/4 node-exact 9,410,011 result=2 ==
  published pp1-pp4 (BOTH provenance halves).
- G3 third X/Y @15M: pair-identical result=2 expansion=11,454,580
  ttHits=5,606,724 ttOverwrites=7,260,276 clean == published A/B.
- G4 published cross-comparison: all 4 gate rows and both third
  rows field-exact vs the published battery rows; published A/B
  pair-identical.
- G5 no WIN rows.

6/6 measurement processes node-exact IDENTICAL vs the published
rows. Wall times 75-115s (published 90-149s); wall_s excluded from
all node-exact comparisons.

## Scope disclosure

This xcheck does NOT touch the battery kit directory, does NOT
launch any battery runner (the in-flight battery belongs to the
alive 0620z lane), does NOT consume verdicts, and does NOT
adjudicate. Only rows published on main were compared. All rows
remain adoption-pending scratch.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-
verification statement about the published 31764 measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain
owner's exclusive right.
