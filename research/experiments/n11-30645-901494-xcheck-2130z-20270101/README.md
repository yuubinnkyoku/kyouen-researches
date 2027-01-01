# n11-30645 901494 third-party xcheck (2130z lane, 2027-01-01)

Third-party (cross-lane) REMEASURE-type xcheck of the second
published key of the n11-30645 battery (u63 rank 249, 63-key
STOP_AT_WIN battery, experiment dir
research/experiments/n11-30645-battery-1950z-20261231/): 901494
(ck1 era, done 2026-12-31T19:53:12Z, standard @15M archetype,
LOSS(2)). key_lo 1152921506754854912; key_hi 67174400; legal
108; quads 95,670. Companion to the 2130z 556439 and 897082
xchecks from the same session (first three n11-30645 keys
third-party xchecked).

## Result: 7/7 measurement processes node-exact vs published rows

- legal 108== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 7,221,423 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion=8,610,960
  ttHits=4,403,849 ttOverwrites=4,416,689 clean == published A/B

Verify G1..G5 ALL PASS first run (scripts/
xcheck_verify_30645_901494.py, stdlib, fail-closed; G5 is a
direct published-vs-xcheck field-exact comparison, tag and
wall_s excluded). Tamper 4/4 fail-closed; restore
byte-identical; clean rerun ALL PASS exit 0. Published rows
fetched from main @ 7f68251f and git-blob-SHA verified
byte-exact (gate c5ea95d3129367762c433e34c85419699d49eb06,
third 457c55ec86f214a504a1aa6650563a980fa5aa0a, legal
f8da9cbc3a8d9f336a4b74a2e254bf3f2e5ffb41, done
788bfd238343d513f60e16ddac9419eabe40944c).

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
- `scripts/xcheck_verify_30645_901494.py` - G1..G5 fail-closed verifier
- `input/gate-901494.csv` - exact-replay input (11-field format)
- `published/` - battery kit rows (done/gate/legal/third), blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
