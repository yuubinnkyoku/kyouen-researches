# n11-31764 926824 third-party xcheck (0720z, 2027-01-01) - owner-produced row bridge/audit validation

Third-party (cross-lane) REMEASURE-type xcheck of one published key
from the IN-FLIGHT n11-31764 battery: 926824 (ck22 49ba6e10,
+926824 LOSS(2) legal 112, standard @15M archetype). Companion to
this lane's 328952 (post-reset chain) and 926834 (mixed-provenance
resume) xchecks of the same session; precedent: the 0430z lane's
418735/918433 xchecks and the 0515z lane's 33003/23769 xchecks.

Motivation: 926824 is the battery's OWNER-PRODUCED key - gate
pp1-pp4 and third A/B were all written by the dead 0030z owner's
runner r4 (KEY_DONE 05:09:05Z, unpublished at the owner's death
~05:13Z) and first published by the 0620z takeover lane after its
bridge (b942d3df: 127 main files vs live kit, 125 blob-exact + 2
content-verified) and audit. A fresh-cold remeasure independently
validates the bridge/audit chain for owner-produced rows: if r4's
pre-death state or the bridge had corrupted any row, this
measurement would diverge.

## Key

- 926824 (key 1152921504606848256:134250496, legal 112, quads
  95,670), standard archetype: gate decides at 15M (result=2), third
  A/B pair decides at 15M (result=2, clean).

## Protocol

Identical to the 328952/926834 xcheck kits this session: pinned
engines (sha-verified == battery MANIFEST pins), battery 11-field
gate csv, one fresh-cold node process per pass (legal probe cap=1;
gate x1-x4 @15M; third X/Y @15M), node-exact comparison vs
published rows (tag, wall_s excluded), staged parallel rounds.

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_926824.py, G1..G5, exit 0)

- G1 legal: derived 112 == published.
- G2 gate x1-x4 @15M: 4/4 node-exact 7,841,201 result=2 ==
  published pp1-pp4.
- G3 third X/Y @15M: pair-identical result=2 expansion=9,458,647
  ttHits=4,592,493 ttOverwrites=5,264,347 clean == published A/B.
- G4 published cross-comparison: all 4 gate rows and both third
  rows field-exact vs the published battery rows; published A/B
  pair-identical.
- G5 no WIN rows.

6/6 measurement processes node-exact IDENTICAL vs the published
rows. Wall times 63-99s (published 63-104s); wall_s excluded from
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
