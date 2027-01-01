# n11-31764 906536 third-party xcheck (1740z lane, 2027-01-01)

Third-party fresh-cold remeasure xcheck of the published n11-31764
battery key 906536 (done 03:52:28Z; standard @15M archetype, done row
capres=15000000 res15=2, no escalation). Single-service {31764} (not
one of the battery's four dual-service keys 905001/926832/923940/
926836, per the 1120z count-basis correction log 3094b11a).
Census-driven un-xchecked-key selection: eighth-heaviest nodes
6,672,307 among the remaining un-xchecked published keys (after
913098, 914502, 841071, 796807, 926776, 921750 and 871699 this
session). Atypical key_hi 34493988864; key_lo 1152921504606848000.

## Result: 7/7 measurement processes node-exact vs published rows

- legal 111== (row field-exact vs published, wall_s excluded)
- gate g1-g4 @15M 4/4 node-exact 6,672,307 result=2 LOSS ==
  published pp1-pp4
- third X/Y @15M pair-identical result=2 expansion 7,997,740
  ttHits 4,137,563 ttOverwrites 3,803,624 quads 95,670 clean ==
  published A/B

Verify G1..G5 ALL PASS first run (verifier full-rewrite from the
926795 1330z template + post-port diff, residual stale-constant
grep CLEAN incl. the bare-109 pattern, legal being 111 here).
Tamper 4/4 fail-closed (T1 gate nodes, T2 third result, T3 legal
derived, T4 published pp1 nodes); restore byte-identical; clean
rerun ALL PASS exit 0.

Sandbox reset note: the sandbox was reset mid-session after the
871699 kit push (fa112eb0); this kit was rebuilt entirely from
repo-fresh fetches (engines sha256-pinned, published raws
re-fetched from the battery output/raw, verify template re-fetched
from the 926795 1330z kit). No local-only state is load-bearing.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Coverage

46 xcheck kits / 45 distinct keys of 63 done in the 31764 battery
(872738 remains the only double-covered key, by the 1045z and 1120z
lanes).

No battery kit contact, no runner. Verdicts NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. 11x11 empty board UNKNOWN.

## Files

- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_31764_906536.py` - G1..G5 fail-closed verifier
- `input/gate-906536.csv` - exact-replay input
- `published/` - battery kit rows (done/gate/legal/third)
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third) + run log
- `MANIFEST-sha256`
