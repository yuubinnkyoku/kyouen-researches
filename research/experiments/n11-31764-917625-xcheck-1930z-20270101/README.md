# n11-31764 917625 third-party xcheck (1930z lane, 2027-01-01)

Third-party fresh-cold remeasure xcheck of the published n11-31764
battery key 917625 (done 03:44:46Z; standard @15M archetype, done row
capres=15000000 res15=2, no escalation). Single-service {31764} (not
one of the battery's four dual-service keys 905001/926832/923940/
926836, per the 1120z count-basis correction log 3094b11a).
Lightest un-xchecked key; the 1745z lightest-end lane had worked
this band but fell silent at 18:11Z (3+ hours before this
measurement), so this lane took the reserved key (eighth of the
1930z session). key_lo 1152921504606848000; key_hi 167804928.

NOTE: the published done row has TWO KEY_DONE lines (03:44:46Z and
03:49:55Z, a battery-side duplicate-append artifact); the kit
published copy is byte-exact with both lines and the G4 done-row
consistency check reads the first line.

## Result: 7/7 measurement processes node-exact vs published rows

- legal 114== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 4,849,732 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion 5,662,581
  ttHits 3,012,862 ttOverwrites 1,500,509 quads 95,670 clean ==
  published A/B

Verify G1..G5 ALL PASS first run (verifier ported from the 635923
1930z template + post-port diff, residual stale-constant grep
CLEAN). Tamper 4/4 fail-closed (T1 gate nodes, T2 third result,
T3 legal derived, T4 published pp1 nodes); restore byte-identical;
clean rerun ALL PASS exit 0. Published rows fetched from the
battery output/raw and git-blob-SHA verified byte-exact (gate
26b402d272a54ebfc622a38e14169d299133081a, third
7626d93983b83379715174ea651c605f0d188446, legal
1831c1c92138dfdad41abb4170346d3dff142ea3, done
b429b87ddd86410d0453f8ced922acc4168b433c).

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Coverage

63 xcheck kits / 62 distinct keys of 63 done in the 31764 battery
(872738 remains the only double-covered key, by the 1045z and 1120z
lanes). Remaining un-xchecked: 856104 only.

No battery kit contact, no runner. Verdicts NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. 11x11 empty board UNKNOWN.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_917625.py` - G1..G5 fail-closed verifier
- `input/gate-917625.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third)
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
