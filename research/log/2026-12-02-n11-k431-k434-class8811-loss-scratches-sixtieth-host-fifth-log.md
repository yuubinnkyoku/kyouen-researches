# n11 k431..k434 class-8811 scratches (probe_order 117..120, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k431..k434-end pins - SIXTIETH HOST FIFTH LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811 included) remain UNKNOWN. Nothing
in this log adopts a verdict, flips a class status, or claims a board
outcome. All new rows are adoption-pending pre-adoption scratch; node
counts are df-pn bookkeeping only and never encode a distance.

Same host, same calibrated gate environment, same battery protocol as
the first 60th-host log: gate 4 fresh-cold passes at budget
15,000,000 + third_impl pair (r0/r1, cap 15M), input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third
re-derives legal and fail-closes on mismatch. All 4 rows: gate 4/4
node-exact, third pair node-identical, legal derived == advisory,
third tt clean, quads=95670 in every third run, no truncation within
budget.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|-----------------------------|---------|
| k431 | 117 | 1441156553682976768:262144 (s5 294258) | 93 | 8811 | **LOSS(2)** | 4,545,062 | 5,202,249 / 5,202,249 | f9096dab |
| k432 | 118 | 1441154354659721216:262144 (s5 296640) | 94 | 8811 | **LOSS(2)** | 3,611,754 | 4,128,934 / 4,128,934 | 43c9fc36 |
| k433 | 119 | 6052838174063853568:65536 (s5 298899) | 92 | 8811 | **LOSS(2)** | 3,519,691 | 4,035,686 / 4,035,686 | ad3b2737 |
| k434 | 120 | 6052838311502807040:0 (s5 300339) | 95 | 8811 | **LOSS(2)** | 7,562,999 | 8,727,391 / 8,727,391 | 0b293a84 |

Gate raw sha notes (8-hex prefixes): k431 ebef7252 x4; k432 79ed6fd7
x4; k433 6f461548 x4; k434 fcd656f7 x4 (no wall_s straddles this
batch). Third-pair output diffs are wall-field-only; third tt clean
(ttOverwrites 1095886, 354931, 310004, 4533118 respectively).

The class-8811 lane measured scratch tally is now **43 LOSS vs 0 WIN**
(k392..k434, adoption-pending). Class 23964 stands at 49 LOSS vs 1 WIN
(k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the fourth-log k430-end 96ede268... (7,338 rows):

- k431-end 75351592bb9acf6156c9967ba895e2f4847d3ebe22e26f384d886a153590e3cc (7,339 rows)
- k432-end 42fc826f5be478db74bb1ea737c5c1998ff302303d323e3e385098df3e1870e7 (7,340)
- k433-end b25a5d2caa832db03544ca9690c91fb72ef4fc82d4f93c215152077bdc8e7feb (7,341)
- **k434-end 68a5e3ba1ef165d93bd2b591a8db6916caef0da8c99f9d9509a7dd01f93b0712 (7,342 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,1441156553682976768,262144,5,2,4545062  (k431)
s5verdict,1441154354659721216,262144,5,2,3611754  (k432)
s5verdict,6052838174063853568,65536,5,2,3519691  (k433)
s5verdict,6052838311502807040,0,5,2,7562999      (k434)
```

## Next worklist entries (probe_order 121.., class 8811)

121 = s5 300344 `6052978911552208896:0` legal 97, 122 = s5 300392
`6052838174063853568:32` legal 96, 123 = s5 303383
`1459166554145947648:262144` legal 101, 124 = s5 305296
`1450159354891206656:262144` legal 101 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv).