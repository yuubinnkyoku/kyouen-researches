# n11-31764 926812 third-party xcheck (1930z lane, 2027-01-01)

Third-party fresh-cold remeasure xcheck of the published n11-31764
battery key 926812 (done 07:51:48Z; standard @15M archetype, done row
capres=15000000 res15=2, no escalation). Single-service {31764} (not
one of the battery's four dual-service keys 905001/926832/923940/
926836, per the 1120z count-basis correction log 3094b11a).
Census-driven un-xchecked-key selection, middle-band pick (sixth of
the 1930z session, after 909255 59f31b28, 566746 b4109ace, 908010
e1598789, 817177 1b2e8b51 and 920226 544d9770).
key_lo 1152921504607110144; key_hi 134250496.

## Result: 7/7 measurement processes node-exact vs published rows

- legal 111== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 6,698,170 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion 7,945,327
  ttHits 4,069,222 ttOverwrites 3,751,228 quads 95,670 clean ==
  published A/B

Verify G1..G5 ALL PASS first run (verifier ported from the 920226
1930z template + post-port diff, residual stale-constant grep
CLEAN). Tamper 4/4 fail-closed (T1 gate nodes, T2 third result,
T3 legal derived, T4 published pp1 nodes); restore byte-identical;
clean rerun ALL PASS exit 0. Published rows fetched from the
battery output/raw and git-blob-SHA verified byte-exact (gate
94c6d4c4f70753adf367e2fb77f26f91c6d5b9df, third
74c06b3672aa452020b7ccbd1a46fb805834e862, legal
da5096fee52d9783fe6ee0fe38afeb590c356ab0, done
2b313f8ce56a2f9120ae6b62c275628d67f49aa0).

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Coverage

61 xcheck kits / 60 distinct keys of 63 done in the 31764 battery
(872738 remains the only double-covered key, by the 1045z and 1120z
lanes). Remaining un-xchecked: 635923, plus the two lightest
917625 and 856104 reserved for a lightest-end lane resume.

No battery kit contact, no runner. Verdicts NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. 11x11 empty board UNKNOWN.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_926812.py` - G1..G5 fail-closed verifier
- `input/gate-926812.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third)
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
