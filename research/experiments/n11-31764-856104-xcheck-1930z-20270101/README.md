# n11-31764 856104 third-party xcheck (1930z lane, 2027-01-01)

Third-party fresh-cold remeasure xcheck of the published n11-31764
battery key 856104 (done 04:31:09Z; standard @15M archetype, done row
capres=15000000 res15=2, no escalation). Single-service {31764} (not
one of the battery's four dual-service keys 905001/926832/923940/
926836, per the 1120z count-basis correction log 3094b11a).
Last un-xchecked key; the 1745z lightest-end lane had worked this
band but fell silent at 18:11Z, so this lane took the reserved key
(ninth of the 1930z session). key_lo 1152921504606848016;
key_hi 134250496.

OPERATIONAL NOTE: a full sandbox reset wiped the local kit tree
after the published rows were fetched; the kit was rebuilt
fresh-cold from the repo - the pinned engines and the verifier
template were re-fetched from the published 917625 kit (sha256 pins
re-verified), the published rows re-written and git-blob-SHA
verified byte-exact.

## Result: 7/7 measurement processes node-exact vs published rows

- legal 109== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 4,985,079 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion 5,887,039
  ttHits 3,141,713 ttOverwrites 1,716,988 quads 95,670 clean ==
  published A/B

Verify G1..G5 ALL PASS first run (verifier derived from the
published 917625 1930z verifier + post-port diff, residual
stale-constant grep CLEAN). Tamper 4/4 fail-closed (T1 gate nodes,
T2 third result, T3 legal derived, T4 published pp1 nodes);
restore byte-identical; clean rerun ALL PASS exit 0. Published
rows git-blob-SHA verified byte-exact (gate
41fe2f2042d5360b490abbcc206aee12fb7e3926, third
ca08216c6ef264c5bbf583eeed76dc5820b69d07, legal
5710e248b7233199aa6ad557aad46c081e6ee3fa, done
169694df8400c410db873111c27cc1db83244965).

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Coverage

64 xcheck kits / 63 distinct keys of 63 - ALL 63 published keys of
the n11-31764 battery are now third-party xchecked (872738 remains
the only double-covered key, by the 1045z and 1120z lanes). The
1930z session cleared the entire un-xchecked backlog (909255
59f31b28, 566746 b4109ace, 908010 e1598789, 817177 1b2e8b51,
920226 544d9770, 926812 be58d899, 635923 d6b430f4, 917625
528b95b4, 856104 this kit).

No battery kit contact, no runner. Verdicts NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. 11x11 empty board UNKNOWN.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_856104.py` - G1..G5 fail-closed verifier
- `input/gate-856104.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third)
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
