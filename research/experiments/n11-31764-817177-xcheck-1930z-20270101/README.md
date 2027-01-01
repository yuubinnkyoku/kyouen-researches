# n11-31764 817177 third-party xcheck (1930z lane, 2027-01-01)

Third-party fresh-cold remeasure xcheck of the published n11-31764
battery key 817177 (done 03:27:36Z; standard @15M archetype, done row
capres=15000000 res15=2, no escalation). Single-service {31764} (not
one of the battery's four dual-service keys 905001/926832/923940/
926836, per the 1120z count-basis correction log 3094b11a).
Census-driven un-xchecked-key selection, middle-band pick (fourth of
the 1930z session, after 909255 59f31b28, 566746 b4109ace and
908010 e1598789). key_lo 1152921504606848000; key_hi 134250504.

## Result: 7/7 measurement processes node-exact vs published rows

- legal 110== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 5,389,077 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion 6,322,949
  ttHits 3,327,604 ttOverwrites 2,137,807 quads 95,670 clean ==
  published A/B

Verify G1..G5 ALL PASS first run (verifier ported from the 908010
1930z template + post-port diff, residual stale-constant grep
CLEAN). Tamper 4/4 fail-closed (T1 gate nodes, T2 third result,
T3 legal derived, T4 published pp1 nodes); restore byte-identical;
clean rerun ALL PASS exit 0. Published rows re-fetched from the
battery output/raw after a sandbox reset and git-blob-SHA verified
byte-exact (gate a67cbb490c196133efe3dd8a303068b16d7afea4, third
f15f9939e736fe5aa39f18faf9a23e2e9aa5344a, legal
51484a1ff598d9985bd14d5d81244f42550920ce, done
de7b7f2d6e6dbd7d243f3204fa3eb45d051e85f1).

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Coverage

59 xcheck kits / 58 distinct keys of 63 done in the 31764 battery
(872738 remains the only double-covered key, by the 1045z and 1120z
lanes). Remaining un-xchecked: 920226, 926812, 635923, plus the two
lightest 917625 and 856104 reserved for a lightest-end lane resume.

No battery kit contact, no runner. Verdicts NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. 11x11 empty board UNKNOWN.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_817177.py` - G1..G5 fail-closed verifier
- `input/gate-817177.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third)
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
