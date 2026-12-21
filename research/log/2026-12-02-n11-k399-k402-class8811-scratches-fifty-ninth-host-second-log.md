# n11 k399..k402 class-8811 scratches (probe_order 85..88, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k399..k402-end pins - FIFTY-NINTH HOST SECOND LOG (2026-12-02)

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
| k399 | 85 | 6052838174068047872:0 (s5 239180) | 95 | 8811 | **LOSS(2)** | 2,819,079 | 3,210,921 / 3,210,921 | 1160d30b |
| k400 | 86 | 6052838174063853572:0 (s5 239183) | 85 | 8811 | **LOSS(2)** | 2,809,557 | 3,192,136 / 3,192,136 | 296f0ccf |
| k401 | 87 | 1441152155636465920:262144 (s5 239248) | 88 | 8811 | **LOSS(2)** | 2,815,704 | 3,212,759 / 3,212,759 | 495f543b |
| k402 | 88 | 6052838174063853576:0 (s5 244297) | 96 | 8811 | **LOSS(2)** | 3,857,608 | 4,403,814 / 4,403,814 | e77d6d9b |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k399
0a8fadd7 x3 + 3704be64 (wall_s 5/6); k400 7d54c343 x4; k401 222aeb83
+ f42e9fd6 x3 (wall_s 6/5); k402 6c88f115 x4. Third-pair output diffs
are wall-field-only; third tt clean (ttOverwrites 63288, 61147, 66218,
508718 respectively).

The class-8811 lane measured scratch tally is now **11 LOSS vs 0 WIN**
(k392..k402, adoption-pending). Class 23964 stands at 49 LOSS vs 1 WIN
(k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the first-log verified k398-end 7cf9b4fb... (7,306 rows):

- k399-end fd61662413f94ece693d1a7a7169fd9dfd5dff813f400b4473cc401906829e40 (7,307 rows)
- k400-end 9426ccaecaaeda7b1d7b05f130b09e89a82f20b262d9cd69eab73db0b75f741d (7,308)
- k401-end 52cbcad139db72cdffb04147b679ea9364d8793e77924056a0c1d4f981fd2b61 (7,309)
- **k402-end 6530e71cff65ff769f09868144225670d53449b0a21c9b73ab9d66c05fddb93e (7,310 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,6052838174068047872,0,5,2,2819079   (k399)
s5verdict,6052838174063853572,0,5,2,2809557   (k400)
s5verdict,1441152155636465920,262144,5,2,2815704 (k401)
s5verdict,6052838174063853576,0,5,2,3857608   (k402)
```

## Next worklist entries (probe_order 89.., class 8811)

89 = s5 244298 `6052838182653788160:0` legal 98, 90 = s5 244340
`6052838174063853568:8192` legal 100, 91 = s5 248473
`6052855766249897984:0` legal 101, 92 = s5 248475
`6052838174063853584:0` legal 100 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv).