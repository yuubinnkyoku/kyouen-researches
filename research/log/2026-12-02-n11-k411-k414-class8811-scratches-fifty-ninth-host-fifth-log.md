# n11 k411..k414 class-8811 scratches (probe_order 97..100, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k411..k414-end pins - FIFTY-NINTH HOST FIFTH LOG (2026-12-02)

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
| k411 | 97 | 6052838174072242176:0 (s5 264093) | 96 | 8811 | **LOSS(2)** | 4,849,471 | 5,562,603 / 5,562,603 | c4d875cc |
| k412 | 98 | 6052838174063861760:0 (s5 264112) | 99 | 8811 | **LOSS(2)** | 3,320,435 | 3,825,894 / 3,825,894 | 9070a397 |
| k413 | 99 | 1441152155636989952:262144 (s5 264139) | 98 | 8811 | **LOSS(2)** | 3,032,846 | 3,466,105 / 3,466,105 | 30e77fb1 |
| k414 | 100 | 6052838174063869952:0 (s5 268010) | 88 | 8811 | **LOSS(2)** | 1,914,340 | 2,161,304 / 2,161,304 | a2f07538 |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k411
cc2758ec x3 + a123542a (wall_s 9/10); k412 f4a3d147 x4; k413
719c1469 x4; k414 c2cd0d63 x3 + 98ea38ba (wall_s 3/4). Third-pair
output diffs are wall-field-only; third tt clean (ttOverwrites
1413149, 216743, 108718, 2326 respectively).

The class-8811 lane measured scratch tally is now **23 LOSS vs 0 WIN**
(k392..k414, adoption-pending). Class 23964 stands at 49 LOSS vs 1 WIN
(k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the fourth-log k410-end b8658390... (7,318 rows):

- k411-end ae049fa2bf356a49ce91dae66be1b119b26e65636556e0d731be8e418b2a40ee (7,319 rows)
- k412-end 8266476a355dcd0c492c7d79c0c12e3bd6402d89868dfd87a1dbf1bba2b92acd (7,320)
- k413-end 21e44d362a3271570f278e1a5adb6619e60ef3e30b4a763e47bc15bad9f9b81c (7,321)
- **k414-end 286caafcd3f53c56ed8e6705f70ba032bc3922556817158cce3511bacee7a72f (7,322 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,6052838174072242176,0,5,2,4849471      (k411)
s5verdict,6052838174063861760,0,5,2,3320435     (k412)
s5verdict,1441152155636989952,262144,5,2,3032846 (k413)
s5verdict,6052838174063869952,0,5,2,1914340    (k414)
```

## Next worklist entries (probe_order 101.., class 8811)

101 = s5 268011 `6052838191243722752:0` legal 96, 102 = s5 268049
`6052838174063853568:16384` legal 90, 103 = s5 271163
`6052838174063886336:0` legal 100, 104 = s5 271164
`6052873358435942400:0` legal 101 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv).