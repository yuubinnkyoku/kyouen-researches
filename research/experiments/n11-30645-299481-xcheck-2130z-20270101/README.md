# n11-30645 299481 third-party xcheck (2130z lane, 2027-01-01)

Sixth third-party (cross-lane) REMEASURE-type xcheck of the
n11-30645 battery (u63 rank 249, 63-key STOP_AT_WIN battery,
experiment dir
research/experiments/n11-30645-battery-1950z-20261231/): 299481
(ck13 batch1 era, 2046z takeover3 lane r14, done
2027-01-01T21:06:17Z, standard @15M archetype: gate 4/4 resolve
at 15M, third at 15M, no escalation, LOSS(2)). Third-lightest
published key of the battery (gate nodes 3,626,678). key_lo
1441151882906566656; key_hi 65536; legal 113; quads 95,670.
Precedent: this lane's 556439 / 901494 / 897082 / 655634 /
195893 xchecks (commits 173f9f5a / 14a29532 / 295a975b /
c4c9392a / 46ca36a6), the 1930z lane's n11-31764 per-key xcheck
series (all 63 keys).

## Result: 7/7 measurement processes node-exact vs published rows

- legal 113== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 3,626,678 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion=4,167,236
  ttHits=2,338,189 ttOverwrites=366,752 clean == published A/B

Verify G1..G5 ALL PASS first run (scripts/
xcheck_verify_30645_299481.py, stdlib, fail-closed; G5 is a
direct published-vs-xcheck field-exact comparison, tag and
wall_s excluded). Tamper 4/4 fail-closed (T1 gate nodes, T2
third result, T3 legal derived, T4 published pp1 nodes);
restore 4/4 byte-identical; clean rerun ALL PASS exit 0.
Published rows fetched from main and git-blob-SHA verified
byte-exact (gate 900ecf4cd80dde456257954c458da013c14d109f,
third c496400d682b7e535fa529ba709d4a6714fc7868, legal
b414e048ec1598bffd34ada54e882386fd6fa26d, done
4b6a48117fbdeae7fa83424434d621a79b712d85).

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
- `scripts/xcheck_verify_30645_299481.py` - G1..G5 fail-closed verifier
- `input/gate-299481.csv` - exact-replay input (11-field format)
- `published/` - battery kit rows (done/gate/legal/third), blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
