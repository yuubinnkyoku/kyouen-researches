# n11 k403..k406 class-8811 scratches (probe_order 89..92, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k403..k406-end pins - FIFTY-NINTH HOST THIRD LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811 included) remain UNKNOWN. Nothing
in this log adopts a verdict, flips a class status, or claims a board
outcome. All new rows are adoption-pending pre-adoption scratch; node
counts are df-pn bookkeeping only and never encode a distance.

Same host, same calibrated gate environment, same battery protocol as
the first 59th-host log (commit 84dea772): gate 4 fresh-cold passes at
budget 15,000,000 + third_impl pair (r0/r1, cap 15M), input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third
re-derives legal and fail-closes on mismatch. All 4 rows: gate 4/4
node-exact, third pair node-identical, legal derived == advisory,
third tt clean, quads=95670 in every third run, no truncation within
budget.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair nodes (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|--------------------------|---------|
| k403 | 89 | 6052838182653788160:0 (s5 244298) | 98 | 8811 | **LOSS(2)** | 3,025,233 | 3,447,113 / 3,447,113 | 3f748811 |
| k404 | 90 | 6052838174063853568:8192 (s5 244340) | 100 | 8811 | **LOSS(2)** | 2,891,904 | 3,332,199 / 3,332,199 | ec5bc135 |
| k405 | 91 | 6052855766249897984:0 (s5 248473) | 101 | 8811 | **LOSS(2)** | 2,851,831 | 3,230,703 / 3,230,703 | 0171746f |
| k406 | 92 | 6052838174063853584:0 (s5 248475) | 100 | 8811 | **LOSS(2)** | 2,983,178 | 3,392,376 / 3,392,376 | 48f346a5 |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k403
a724abf6 x2 + e6121d4c x2 (wall_s 5/6); k404 3897e24c x4; k405
f395f0c5 x3 + 0d621927 (wall_s 5/6); k406 9f9439ff x4. Third-pair
output diffs are wall-field-only; third tt clean (ttOverwrites 111349,
87348, 71169, 101184 respectively).

The class-8811 lane measured scratch tally is now **15 LOSS vs 0 WIN**
(k392..k406, adoption-pending). Class 23964 stands at 49 LOSS vs 1 WIN
(k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the second-log k402-end 6530e71c... (7,310 rows):

- k403-end c1201d8573125a70c302f0a0b51252fad043ddbd99503f216837b731311b19d3 (7,311 rows)
- k404-end 851785e2664db519fb1ecedbd33f340f284bcec5a174d197ee03b5a287303fb5 (7,312)
- k405-end 67b1749a8e23f698a521a7af7e1244d7f3d08b43d2893e0b63b101d6dcd0bea5 (7,313)
- **k406-end 24f8f43e94023918dc30bb7d04e36b9ef2da6e28fdb90d8edf92e6a1eec3fbba (7,314 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,6052838182653788160,0,5,2,3025233     (k403)
s5verdict,6052838174063853568,8192,5,2,2891904 (k404)
s5verdict,6052855766249897984,0,5,2,2851831   (k405)
s5verdict,6052838174063853584,0,5,2,2983178    (k406)
```

## Next worklist entries (probe_order 93.., class 8811)

93 = s5 248537 `6052838174063853568:4` legal 100, 94 = s5 255874
`1441152155638562816:262144` legal 101, 95 = s5 259943
`6052838174063857664:0` legal 96, 96 = s5 259969
`1441152155637514240:262144` legal 98 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv).