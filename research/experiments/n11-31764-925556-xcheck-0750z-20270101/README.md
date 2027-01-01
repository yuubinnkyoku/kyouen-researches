# n11-31764 925556 third-party xcheck (0750z, 2027-01-01) - WIN(1) deciding-tier validation (deep-trap 60M)

Third-party (cross-lane) REMEASURE-type xcheck of the published
n11-31764 battery key 925556 (ck25 833ccdc2): the battery's FIRST
NON-LOSS key, resolved WIN(1) at the 60M deciding tier. Companion to
this lane's 328952 / 926834 / 926824 xchecks of the same session;
precedent: the 0430z lane's 408915 xcheck (12016 battery deep-trap
60M deciding tier) and the 0515z lane's 760030 WIN-candidate xcheck.

Motivation: a WIN candidate halts the battery under STOP_AT_WIN
pending chain-owner adjudication and is the single highest-value
verification target in the battery. The 925556 verdict row rests on
two-impl agreement at the 60M tier: gate c1-c4 @60M node-exact
37,618,525 result=1 clean (4 identical fresh-cold passes) and third
A60/B60 @60M pair-identical result=1 nodes 45,416,064 clean. This
xcheck re-measures the DECIDING TIER ONLY, fresh-cold, from an
independent lane.

## Key

- 925556 (key 1152921504606848004:134250496, legal 105, quads
  95,670), deep-trap archetype: 15M/30M gate and third tiers all
  INDET runlimit:cap; decides at 60M with gate=third WIN(1)
  agreement.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), sha-verified identical to the published
  n11-31764 battery MANIFEST pins.
- Gate csv: the battery's own 11-field measure_one format.
- Per stage, one independent fresh-cold node process: legal probe
  (cap=1); gate c1-c4 @60M; third A60x/B60x @60M. 7 measurement
  processes. c*/A60x/B60x tags distinguish this lane's rows from
  the battery's c*/A60/B60.
- The upstream 15M/30M INDET tiers (gate pp1-4/b1-4, third
  A/B/A30/B30) are mechanical cap-hit rows and were NOT
  re-measured (408915 precedent). They are included in the kit's
  published/ comparison basis untouched.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows fetched
  from main this session.

## Result - ALL GATES PASS (scripts/xcheck_verify_31764_925556.py, G1..G5, exit 0)

- G1 legal: derived 105 == published (full row byte-identical).
- G2 gate c1-c4 @60M: 4/4 node-exact 37,618,525 result=1 ==
  published c1-c4.
- G3 third A60x/B60x @60M: pair-identical result=1
  expansion=45,416,064 ttHits=22,381,499 ttOverwrites=41,221,760
  clean == published A60/B60.
- G4 published cross-comparison: all 4 gate rows and both third
  rows field-exact vs the published deciding-tier rows; published
  A60/B60 pair-identical.
- G5 two-impl WIN agreement: gate 4/4 result=1 AND third pair
  result=1; no LOSS(2) row in the deciding tier.

7/7 measurement processes node-exact IDENTICAL vs the published
rows. Wall times: gate 210-214s (published 512-525s), third 131-135s
(published 132-134s); wall_s excluded from all node-exact
comparisons.

## Scope disclosure

- This xcheck does NOT touch the battery kit directory, does NOT
  launch any battery runner (the in-flight battery belongs to the
  alive 0620z lane), does NOT consume verdicts, and does NOT
  adjudicate the WIN candidate. Only rows published on main were
  compared. All rows remain adoption-pending scratch.
- Process disclosure: the first A60x/B60x attempt ran the pair
  2-parallel and hit the 295s bash cap (both processes killed
  mid-run; the output file verified 0 bytes, no torn row); the
  passes were re-run single and completed cleanly. Gate c-passes
  were run single throughout.
- The stale done-925556.txt marker (KEY_DONE capres=30000000
  res15=0 05:00:03Z, predating the 60M treatment) is the battery's
  own in-treatment hold artifact, observed but not touched.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-
verification statement about the published 925556 deciding-tier
measurement evidence: the WIN(1) two-impl agreement at 60M
reproduces node-for-node in a third party's fresh-cold processes.
It is NOT a verdict. WIN/LOSS adjudication is the chain owner's
exclusive right.
