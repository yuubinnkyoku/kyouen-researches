# n11-30645 655634 third-party xcheck (2130z lane, 2027-01-01)

Fourth third-party (cross-lane) REMEASURE-type xcheck of the
n11-30645 battery (u63 rank 249, 63-key STOP_AT_WIN battery,
experiment dir
research/experiments/n11-30645-battery-1950z-20261231/): 655634
(ck7 era, 1950z hourly lane r2, done 2026-12-31T21:16:43Z,
standard @15M archetype: gate 4/4 resolve at 15M, third at 15M,
no escalation, LOSS(2)). Lightest published key of the battery
(gate nodes 2,804,613). key_lo 1152921506754854912; key_hi
65568; legal 104; quads 95,670. Precedent: this lane's 556439 /
901494 / 897082 xchecks (commits 173f9f5a / 14a29532 / 295a975b),
the 1930z lane's n11-31764 per-key xcheck series (all 63 keys).

## Result: 7/7 measurement processes node-exact vs published rows

- legal 104== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 2,804,613 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion=3,204,055
  ttHits=1,814,374 ttOverwrites=68,184 clean == published A/B

Verify G1..G5 ALL PASS (scripts/
xcheck_verify_30645_655634.py, stdlib, fail-closed; G5 is a
direct published-vs-xcheck field-exact comparison, tag and
wall_s excluded). Tamper 4/4 fail-closed (T1 gate nodes, T2
third result, T3 legal derived, T4 published pp1 nodes);
restore 4/4 byte-identical; clean rerun ALL PASS exit 0.
Published rows fetched from main and git-blob-SHA verified
byte-exact (gate a0f5ba70e29affb4f781c44eab6fa4e70141e27d,
third 660fc552e7f6614ff9f5adb9b2ce5a0cda068ae7, legal
e2a867dc709b13c236ab9e43185cb3af76ec9bc1, done
4bb8dacb8f37d9b04b49ed81622e3f390f30adce).

## Incident disclosure (zero row damage to published evidence)

The first tamper pass had a sed bug (T1 replacement dropped a
comma), corrupting the first xcheck gate output file; the chain
skipped T2/T4 silently. The gate output was regenerated with a
fresh 4-pass re-measure (identical node counts, deterministic
engine), and the full tamper sequence T1-T4 was redone with
corrected seds: 4/4 fail-closed, 4/4 restore byte-identical,
final clean rerun ALL PASS exit 0. Details in
output/run-655634-2130z.log. No published row was touched.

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
- `scripts/xcheck_verify_30645_655634.py` - G1..G5 fail-closed verifier
- `input/gate-655634.csv` - exact-replay input (11-field format)
- `published/` - battery kit rows (done/gate/legal/third), blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
