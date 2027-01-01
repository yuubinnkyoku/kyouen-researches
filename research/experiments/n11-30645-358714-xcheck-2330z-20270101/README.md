# n11-30645 358714 third-party xcheck (2330z lane, 2027-01-01)

Ninth third-party (cross-lane) REMEASURE-type xcheck of the
n11-30645 battery (u63 rank 249, 63-key STOP_AT_WIN battery,
experiment dir
research/experiments/n11-30645-battery-1950z-20261231/): 358714
(ck12 era, done 2027-01-01T19:35:59Z, standard @15M archetype:
gate 4/4 resolve at 15M, third at 15M, no escalation, LOSS(2)).
sixth published key of the battery by gate nodes (3766802).
key_lo 1152921506754920448; key_hi 65536; legal 106; quads 95,670.
Precedent: this battery's 556439 / 901494 / 897082 / 655634 /
195893 / 299481 xchecks by the 2130z lane and 901876 by the
2330z lane, the 1930z lane's n11-31764 per-key xcheck series
(all 63 keys).

## Result: 7/7 measurement processes node-exact vs published rows

- legal 106== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 3766802 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion=4353892
  ttHits=2377538 ttOverwrites=466098 clean == published A/B

Verify G1..G5 ALL PASS first run (scripts/
xcheck_verify_30645_358714.py, stdlib, fail-closed; G5 is a
direct published-vs-xcheck field-exact comparison, tag and
wall_s excluded). Tamper 4/4 fail-closed (T1 gate nodes, T2
third result, T3 legal derived, T4 published pp1 nodes);
restore 4/4 byte-identical; clean rerun ALL PASS exit 0.
Published rows fetched from main and git-blob-SHA verified
byte-exact (gate 4bbe9d9a64ef95a72c903ebc958ddbdaaa8332ef,
third d745904ac762b20c363b79197ee35906931314aa, legal 3c432cfa653f6096e35ec259ef3958a40c38a934, done
3b0a2d535cc02103fea9644f36b23c32d18a7bff). Note: the published done file has 2 appended lines
(duplicate-append artifact, same kind as the 31764 battery's 917625);
the kit keeps all lines byte-exact, the done reference above is the
first line.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Scope disclosure

The battery kit was NOT touched, no runner launched, no verdicts
consumed, no adjudication. The active owner is honored and
untouched (n11-30645: 2046z takeover3 lane). Only main-published
rows were compared. All rows remain adoption-pending scratch.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-
verification statement about the published 30645 measurement
evidence, not a verdict. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_30645_358714.py` - G1..G5 fail-closed verifier
- `input/gate-358714.csv` - exact-replay input (11-field format)
- `published/` - battery kit rows (done/gate/legal/third), blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
