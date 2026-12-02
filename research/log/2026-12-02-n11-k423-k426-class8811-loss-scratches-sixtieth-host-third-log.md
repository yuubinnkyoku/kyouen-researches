# n11 k423..k426 class-8811 scratches (probe_order 109..112, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k423..k426-end pins - SIXTIETH HOST THIRD LOG (2026-12-02)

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
| k423 | 109 | 1441152156710207488:262144 (s5 283339) | 90 | 8811 | **LOSS(2)** | 2,544,271 | 2,871,793 / 2,871,793 | ad071701 |
| k424 | 110 | 6052838174097408000:0 (s5 286347) | 94 | 8811 | **LOSS(2)** | 2,120,484 | 2,400,794 / 2,400,794 | 9e66cd74 |
| k425 | 111 | 6052838208423591936:0 (s5 286348) | 94 | 8811 | **LOSS(2)** | 2,899,101 | 3,293,802 / 3,293,802 | aa40c51b |
| k426 | 112 | 6052838174063853568:32768 (s5 286407) | 99 | 8811 | **LOSS(2)** | 2,551,086 | 2,893,931 / 2,893,931 | 0cebf5ad |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k423
4389ebf9 x4; k424 95902658 x3 + fcb2c544 (wall_s straddle); k425
95a59293 x4; k426 e9b17969 x1 + 98dcfb92 x3. Third-pair output diffs
are wall-field-only; third tt clean (ttOverwrites 25069, 6261,
76145, 29746 respectively).

The class-8811 lane measured scratch tally is now **35 LOSS vs 0 WIN**
(k392..k426, adoption-pending). Class 23964 stands at 49 LOSS vs 1 WIN
(k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the second-log k422-end 40a36bf8... (7,330 rows):

- k423-end 450f7cc7727608665413d1e52e34f3ee6ae94d0b6bae8409ee84508ec5aa2e4b (7,331 rows)
- k424-end e0b6333c43bcc3edfb308df4707e06effb8e8e7d3bce63225f8c809526e5df06 (7,332)
- k425-end 845539855614883df4598c6a917a4b7b0f231799513741a07b490549183496f0 (7,333)
- **k426-end 0aee6ca78bac37fa88332e3407e92dbcc5cd9cf8f69152c1712c19bcd67b1ea1 (7,334 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,1441152156710207488,262144,5,2,2544271  (k423)
s5verdict,6052838174097408000,0,5,2,2120484       (k424)
s5verdict,6052838208423591936,0,5,2,2899101      (k425)
s5verdict,6052838174063853568,32768,5,2,2551086  (k426)
```

## Next worklist entries (probe_order 113.., class 8811)

113 = s5 288425 `6052838174130962432:0` legal 84, 114 = s5 288426
`6052908542808031232:0` legal 91, 115 = s5 288477
`6052838174063853568:16` legal 82, 116 = s5 291829
`1441160951729487872:262144` legal 100 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv).