# n11-30645 897082 third-party xcheck (2130z lane, 2027-01-01)

Third-party (cross-lane) REMEASURE-type xcheck of the third
published key of the n11-30645 battery (u63 rank 249, 63-key
STOP_AT_WIN battery, experiment dir
research/experiments/n11-30645-battery-1950z-20261231/): 897082
(ck1 era, done 2026-12-31T19:57:32Z, standard @15M archetype,
LOSS(2)). key_lo 1152921506754854912; key_hi 68719542272; legal
108; quads 95,670. Companion to the 2130z 556439 and 901494
xchecks from the same session (first three n11-30645 keys
third-party xchecked).

## Result: 7/7 measurement processes node-exact vs published rows

- legal 108== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 6,455,103 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion=7,612,175
  ttHits=3,919,566 ttOverwrites=3,418,356 clean == published A/B

Verify G1..G5 ALL PASS first run (scripts/
xcheck_verify_30645_897082.py, stdlib, fail-closed; G5 is a
direct published-vs-xcheck field-exact comparison, tag and
wall_s excluded). Tamper 4/4 fail-closed; restore
byte-identical; clean rerun ALL PASS exit 0. Published rows
fetched from main @ 7f68251f and git-blob-SHA verified
byte-exact (gate 03af7ca7798af510f734c09fd7b906699736159c,
third 6d563c5c5fdac105180a5f68b2b89aa9d75d2110, legal
a5e5040d52b9edcee44fe4cf0707dea625bf534f, done
ab702136514ee77f3d3ec896e9655116f6f84a39).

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
- `scripts/xcheck_verify_30645_897082.py` - G1..G5 fail-closed verifier
- `input/gate-897082.csv` - exact-replay input (11-field format)
- `published/` - battery kit rows (done/gate/legal/third), blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
