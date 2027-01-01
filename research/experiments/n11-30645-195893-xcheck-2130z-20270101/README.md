# n11-30645 195893 third-party xcheck (2130z lane, 2027-01-01)

Fifth third-party (cross-lane) REMEASURE-type xcheck of the
n11-30645 battery (u63 rank 249, 63-key STOP_AT_WIN battery,
experiment dir
research/experiments/n11-30645-battery-1950z-20261231/): 195893
(ck13 batch1 era, 2046z takeover3 lane r14, done
2027-01-01T21:01:11Z, standard @15M archetype: gate 4/4 resolve
at 15M, third at 15M, no escalation, LOSS(2)). Second-lightest
published key of the battery (gate nodes 3,597,150). key_lo
1729382259058278400; key_hi 65536; legal 99; quads 95,670.
Precedent: this lane's 556439 / 901494 / 897082 / 655634 xchecks
(commits 173f9f5a / 14a29532 / 295a975b / c4c9392a), the 1930z
lane's n11-31764 per-key xcheck series (all 63 keys).

## Result: 7/7 measurement processes node-exact vs published rows

- legal 99== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 3,597,150 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion=4,184,846
  ttHits=2,349,499 ttOverwrites=374,348 clean == published A/B

Verify G1..G5 ALL PASS (scripts/
xcheck_verify_30645_195893.py, stdlib, fail-closed; G5 is a
direct published-vs-xcheck field-exact comparison, tag and
wall_s excluded). Tamper 4/4 fail-closed (T1 gate nodes, T2
third result, T3 legal derived, T4 published pp1 nodes);
restore 4/4 byte-identical; clean rerun ALL PASS exit 0.
Published rows fetched from main and git-blob-SHA verified
byte-exact (gate 2b54a2fbfae87ad79487e5da98dc7809e08d20f9,
third 971fa115e535d6ec1313731ef0932f025830ab2c, legal
79c0413b7f4d93b34b5470205b591840d741087b, done
a1547ab42e411a296dde04cb2de2a2c933885958).

## Verifier-port note

The verifier was sed-derived from the 556439 template; the
first derivation missed the key_lo substitution (556439 and
655634 share key_lo, 195893 does not) and the verifier
correctly FAILed G2 on the stale expected key, which is the
fail-closed behavior working as designed. After the key_lo
fix (1152921506754854912 -> 1729382259058278400) all gates
pass. No measurement was re-run for this; it is a constant
substitution in the expected-key check only.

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
- `scripts/xcheck_verify_30645_195893.py` - G1..G5 fail-closed verifier
- `input/gate-195893.csv` - exact-replay input (11-field format)
- `published/` - battery kit rows (done/gate/legal/third), blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
