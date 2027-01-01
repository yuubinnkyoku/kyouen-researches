# n11-30645 556439 third-party xcheck (2130z lane, 2027-01-01)

Third-party (cross-lane) REMEASURE-type xcheck of the first
published key of the n11-30645 battery (u63 rank 249, 63-key
STOP_AT_WIN battery, experiment dir
research/experiments/n11-30645-battery-1950z-20261231/): 556439
(ck1 era, done 2026-12-31T19:50:10Z, standard @15M archetype:
gate 4/4 resolve at 15M, third at 15M, no escalation, LOSS(2)).
key_lo 1152921506754854912; key_hi 65600; legal 106; quads 95,670.
First third-party xcheck of any n11-30645 battery key. Precedent:
the 1930z lane's n11-31764 per-key xcheck series (all 63 keys),
the 0610z 918433 xcheck, the 0515z 760030 xcheck.

## Result: 7/7 measurement processes node-exact vs published rows

- legal 106== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 4,745,095 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion=5,540,611
  ttHits=2,888,443 ttOverwrites=1,391,832 clean == published A/B

Verify G1..G5 ALL PASS first run (scripts/
xcheck_verify_30645_556439.py, stdlib, fail-closed; G5 is a
direct published-vs-xcheck field-exact comparison, tag and
wall_s excluded). Tamper 4/4 fail-closed (T1 gate nodes, T2
third result, T3 legal derived, T4 published pp1 nodes);
restore byte-identical; clean rerun ALL PASS exit 0. Published
rows fetched from main @ 7f68251f and git-blob-SHA verified
byte-exact (gate d21ea192cdf02e633fbf94f3e2a25c9aed6d81a6,
third 6bd0b641766804df89c4d708e07d77420811c07d, legal
41d1c6c91c45f78c699434021f796ca3b5a866cd, done
9ab0b690269e36a0753662e32ddb5569735e6666).

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Scope disclosure

The battery kit was NOT touched, no runner launched, no verdicts
consumed, no adjudication. The active owners are honored and
untouched (n11-30645: 2046z takeover3 lane; n11-12243: 1930z
takeover8 lane). Only main-published rows were compared. All rows
remain adoption-pending scratch.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-
verification statement about the published 30645 measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_30645_556439.py` - G1..G5 fail-closed verifier
- `input/gate-556439.csv` - exact-replay input (11-field format)
- `published/` - battery kit rows (done/gate/legal/third), blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
