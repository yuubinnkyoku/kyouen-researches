# n11-31764 926830 third-party xcheck (1330z lane cont6, 2027-01-01)

Third-party fresh-cold remeasure xcheck of the published n11-31764
battery key 926830 (done 08:04:51Z; standard @15M archetype, done row
capres=15000000 res15=2, no escalation). Single-service {31764}
(not one of the battery's four dual-service keys 905001/926832/
923940/926836, per the 1120z count-basis correction log 3094b11a).
SECOND census-driven un-xchecked-key selection: second-heaviest
nodes 11,227,972 among the remaining un-xchecked published keys,
after 684491 earlier this session.

## Result: 7/7 measurement processes node-exact vs published rows

- legal 107== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 11,227,972 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion 13,470,175
  ttHits 6,635,884 ttOverwrites 9,275,871 quads 95,670 clean ==
  published A/B

Verify G1..G5 ALL PASS first run (verifier generated from the
684491 template by parameter substitution; shared fixed helper
layout). Tamper 4/4 fail-closed (T1 gate nodes, T2 third result,
T3 legal derived, T4 published pp1 nodes); restore byte-identical
(sha256 -c 4/4 OK); clean rerun ALL PASS exit 0.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101e88ea0546800cc4a1998

## Coverage

32 xcheck kits / 31 distinct keys of 58 done in the 31764 battery
(872738 remains the only double-covered key, by the 1045z and 1120z
lanes).

No battery kit contact, no runner. Verdicts NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. 11x11 empty board UNKNOWN.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_926830.py` - G1..G5 fail-closed verifier
- `input/gate-926830.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third)
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
