# n11-31764 909255 third-party xcheck (1930z lane, 2027-01-01)

Third-party fresh-cold remeasure xcheck of the published n11-31764
battery key 909255 (done 03:33:31Z; standard @15M archetype, done row
capres=15000000 res15=2, no escalation). Single-service {31764} (not
one of the battery's four dual-service keys 905001/926832/923940/
926836, per the 1120z count-basis correction log 3094b11a).
Census-driven un-xchecked-key selection, middle-band pick of the 9
remaining un-xchecked published keys (the 1745z lightest-end lane
silent since 18:11:24Z ~86 min, the 1630z heaviest-first lane silent
since 17:18Z; the two lightest 917625/856104 left for a lightest-end
resume). key_lo 1152921504606848000; key_hi 134258688 (not the
common 134250496 - 909255 is a key_hi=134258688 key).

## Result: 7/7 measurement processes node-exact vs published rows

- legal 115== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 5,210,147 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion 6,164,887
  ttHits 3,201,417 ttOverwrites 1,984,152 quads 95,670 clean ==
  published A/B

Verify G1..G5 ALL PASS first run (verifier ported from the 924573
1815z template + post-port diff, residual stale-constant grep
CLEAN: zero hits for 924573/4831506/5681781/3046192/1519806/"102"/
1815z). Tamper 4/4 fail-closed (T1 gate nodes, T2 third result,
T3 legal derived, T4 published pp1 nodes); restore byte-identical;
clean rerun ALL PASS exit 0.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Coverage

56 xcheck kits / 55 distinct keys of 63 done in the 31764 battery
(872738 remains the only double-covered key, by the 1045z and 1120z
lanes).

No battery kit contact, no runner. Verdicts NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. 11x11 empty board UNKNOWN.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_909255.py` - G1..G5 fail-closed verifier
- `input/gate-909255.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third)
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
