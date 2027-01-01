# n11-31764 920226 third-party xcheck (1930z lane, 2027-01-01)

Third-party fresh-cold remeasure xcheck of the published n11-31764
battery key 920226 (done 08:08:02Z; standard @15M archetype, done row
capres=15000000 res15=2, no escalation). Single-service {31764} (not
one of the battery's four dual-service keys 905001/926832/923940/
926836, per the 1120z count-basis correction log 3094b11a).
Census-driven un-xchecked-key selection, middle-band pick (fifth of
the 1930z session, after 909255 59f31b28, 566746 b4109ace, 908010
e1598789 and 817177 1b2e8b51). key_lo 1152921504615236608;
key_hi 134250496.

## Result: 7/7 measurement processes node-exact vs published rows

- legal 111== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 5,530,439 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion 6,581,350
  ttHits 3,379,016 ttOverwrites 2,392,262 quads 95,670 clean ==
  published A/B

Verify G1..G5 ALL PASS first run (verifier ported from the 817177
1930z template + post-port diff, residual stale-constant grep
CLEAN; one stale PASS-message constant derived=110->111 in the G1
print string, caught and fixed pre-tamper - print-only, the check
logic was already correct and unchanged). Tamper 4/4 fail-closed
(T1 gate nodes, T2 third result, T3 legal derived, T4 published
pp1 nodes); restore byte-identical; clean rerun ALL PASS exit 0.
Published rows fetched from the battery output/raw and
git-blob-SHA verified byte-exact (gate
14f057d44172dcc8635ee9191a7164a98a4fb1dc, third
9afc370c21f96ad2d43e9492f02f4b7d270e4388, legal
9a152265b4feb2b07ec7dbaa8e568233d87d7b69, done
8696383651ea7747ff58ffb9dce51fc67268f864).

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Coverage

60 xcheck kits / 59 distinct keys of 63 done in the 31764 battery
(872738 remains the only double-covered key, by the 1045z and 1120z
lanes). Remaining un-xchecked: 926812, 635923, plus the two
lightest 917625 and 856104 reserved for a lightest-end lane resume.

No battery kit contact, no runner. Verdicts NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. 11x11 empty board UNKNOWN.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_920226.py` - G1..G5 fail-closed verifier
- `input/gate-920226.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third)
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
