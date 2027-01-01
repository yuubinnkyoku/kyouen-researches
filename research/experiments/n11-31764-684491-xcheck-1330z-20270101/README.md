# n11-31764 684491 third-party xcheck (1330z lane cont6, 2027-01-01)

Third-party fresh-cold remeasure xcheck of the published n11-31764
battery key 684491 (done 09:45:08Z; standard @15M archetype, done row
capres=15000000 res15=2, no escalation). Single-service {31764},
serves_count=1, no dual. Selected as the heaviest-nodes
un-xchecked key among the 29 un-xchecked published battery keys,
identified this session by joining the ck37 CSV (58 done rows)
against the 29 distinct xchecked keys (1120z count-basis correction
log 3094b11a + this lane's 120886/642262/527608).

## Result: 7/7 measurement processes node-exact vs published rows

- legal 110== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 12,005,300 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion 14,314,803
  ttHits 7,176,672 ttOverwrites 10,120,499 quads 95,670 clean ==
  published A/B

Verify G1..G5 ALL PASS (fail-closed, stdlib only; two verify-script
helper fixes disclosed in the run log: tag exclusion at index 2 and
quads/ttOv field positions in G3/G4 - no measurement row touched).
Tamper 4/4 fail-closed (T1 gate nodes, T2 third result, T3 legal
derived, T4 published pp1 nodes); restore byte-identical
(sha256 -c 4/4 OK); clean rerun ALL PASS exit 0.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101e88ea0546800cc4a1998

Recovered this session from the published 527608 xcheck kit scripts/
(after a sandbox environment reset wiped the local copies), sha256
match exact.

## Coverage

31 xcheck kits / 30 distinct keys of 58 done in the 31764 battery
(872738 remains the only double-covered key, by the 1045z and 1120z
lanes). This is the FIRST un-xchecked-key census selection (heaviest
nodes) driven by the coverage analysis published this session
(n11-u63-coverage-1330z-20270101).

No battery kit contact, no runner. Verdicts NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. 11x11 empty board UNKNOWN.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_684491.py` - G1..G5 fail-closed verifier
- `input/gate-684491.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third)
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
