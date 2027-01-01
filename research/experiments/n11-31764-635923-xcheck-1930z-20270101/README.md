# n11-31764 635923 third-party xcheck (1930z lane, 2027-01-01)

Third-party fresh-cold remeasure xcheck of the published n11-31764
battery key 635923 (done 03:33:40Z; standard @15M archetype, done row
capres=15000000 res15=2, no escalation). Single-service {31764} (not
one of the battery's four dual-service keys 905001/926832/923940/
926836, per the 1120z count-basis correction log 3094b11a).
Census-driven un-xchecked-key selection, middle-band pick (seventh
of the 1930z session, after 909255 59f31b28, 566746 b4109ace,
908010 e1598789, 817177 1b2e8b51, 920226 544d9770 and 926812
be58d899). The 1630z heaviest-first lane had announced
"heaviest-first from 635923 down" but fell silent at 17:18Z (3+
hours before this run's measurement), so this lane took the key.
key_lo 1152921504606848000; key_hi 134250528.

## Result: 7/7 measurement processes node-exact vs published rows

- legal 111== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 6,775,674 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion 7,995,928
  ttHits 4,242,138 ttOverwrites 3,801,907 quads 95,670 clean ==
  published A/B

Verify G1..G5 ALL PASS first run (verifier ported from the 926812
1930z template + post-port diff, residual stale-constant grep
CLEAN). Tamper 4/4 fail-closed (T1 gate nodes, T2 third result,
T3 legal derived, T4 published pp1 nodes); restore byte-identical;
clean rerun ALL PASS exit 0. Published rows fetched from the
battery output/raw and git-blob-SHA verified byte-exact (gate
3e11b5b93e258c215508134f443ed5e54e2832b1, third
5137d34c4ab691893ca3619e2c3130592267676e, legal
97127b9a1548e2c8ccd10d4f1f6c48af838b1b56, done
89b32c8e613b63b8838ac20ab32d80b292c98999).

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Coverage

62 xcheck kits / 61 distinct keys of 63 done in the 31764 battery
(872738 remains the only double-covered key, by the 1045z and 1120z
lanes). Remaining un-xchecked: 917625 and 856104, both reserved
for a lightest-end lane resume.

No battery kit contact, no runner. Verdicts NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. 11x11 empty board UNKNOWN.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_635923.py` - G1..G5 fail-closed verifier
- `input/gate-635923.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third)
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
