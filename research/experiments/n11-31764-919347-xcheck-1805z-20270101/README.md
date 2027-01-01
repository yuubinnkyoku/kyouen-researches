# n11-31764 919347 third-party xcheck (1805z lane, 2027-01-01)

Third-party fresh-cold remeasure xcheck of the published n11-31764
battery key 919347 (done 09:49:32Z; standard @15M archetype, done row
capres=15000000 res15=2, no escalation). Single-service {31764} (not
one of the battery's four dual-service keys 905001/926832/923940/
926836, per the 1120z count-basis correction log 3094b11a).
Census-driven un-xchecked-key selection, lightest-end complement:
nodes 4,350,186, second-lightest of the 12 remaining un-xchecked
published keys after the complete 12-key weight census (the parallel
1630z lane works heaviest-first from 635923 down). Atypical key_lo
1152921521786717184; key_hi 134250496 (common).

Census erratum: the 1750z 740710 ("lightest") and 1755z 914234
("second-lightest") selection claims were computed before the
925085/924573/920226/926812 gate rows were fetched; with the
complete census 925085 (3,924,166) is the lightest, so 740710 was
second-lightest and 914234 fourth-lightest at their measurement
times. No measurement or verification row is affected; the
selection-order description only.

## Result: 7/7 measurement processes node-exact vs published rows

- legal 111== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 4,350,186 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion 5,090,982
  ttHits 2,746,318 ttOverwrites 996,118 quads 95,670 clean ==
  published A/B

Verify G1..G5 ALL PASS first run (verifier ported from the 911869
1820z template + post-port diff, residual stale-constant grep
CLEAN). Tamper 4/4 fail-closed (T1 gate nodes, T2 third result,
T3 legal derived, T4 published pp1 nodes); restore byte-identical;
clean rerun ALL PASS exit 0.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Coverage

53 xcheck kits / 52 distinct keys of 63 done in the 31764 battery
(872738 remains the only double-covered key, by the 1045z and 1120z
lanes).

No battery kit contact, no runner. Verdicts NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. 11x11 empty board UNKNOWN.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_919347.py` - G1..G5 fail-closed verifier
- `input/gate-919347.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third)
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
