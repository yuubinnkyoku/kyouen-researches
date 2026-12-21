# n11 k435..k438 class-8811 scratches (probe_order 121..124, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k435..k438-end pins - SIXTIETH HOST SIXTH LOG (2026-12-02)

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
| k435 | 121 | 6052978911552208896:0 (s5 300344) | 97 | 8811 | **LOSS(2)** | 1,568,514 | 1,767,996 / 1,767,996 | 813722b1 |
| k436 | 122 | 6052838174063853568:32 (s5 300392) | 96 | 8811 | **LOSS(2)** | 3,828,708 | 4,367,375 / 4,367,375 | d1ab0cd7 |
| k437 | 123 | 1459166554145947648:262144 (s5 303383) | 101 | 8811 | **LOSS(2)** | 3,729,264 | 4,314,808 / 4,314,808 | e29a82df |
| k438 | 124 | 1450159354891206656:262144 (s5 305296) | 101 | 8811 | **LOSS(2)** | 4,536,001 | 5,247,682 / 5,247,682 | bd85988e |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k435
eedce03e x4; k436 102c7d0c x4; k437 f1cd7e50 x4; k438 544b6544 x2 +
866a06f3 x2. Third-pair output diffs are wall-field-only; third tt
clean (ttOverwrites 304, 482418, 454716, 1137331 respectively).

The class-8811 lane measured scratch tally is now **47 LOSS vs 0 WIN**
(k392..k438, adoption-pending). Class 23964 stands at 49 LOSS vs 1 WIN
(k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the fifth-log k434-end 68a5e3ba... (7,342 rows):

- k435-end 063f3da3ed3a5dbf43a07b740181c351df80d4eb8efb5f237ffd95bab6b1d642 (7,343 rows)
- k436-end 38127ce234711601afd56327dfd5e296676c26493af4a4a1927e3b957b28b025 (7,344)
- k437-end a87c6749f85155d78f4561f126335777fd818e6504ef21016548116d5c95733e (7,345)
- **k438-end 70bdabde4a9abbb55b940b482638a5123ece10259d9dc0ba8e81a07973fcdf5e (7,346 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,6052978911552208896,0,5,2,1568514       (k435)
s5verdict,6052838174063853568,32,5,2,3828708      (k436)
s5verdict,1459166554145947648,262144,5,2,3729264 (k437)
s5verdict,1450159354891206656,262144,5,2,4536001 (k438)
```

## Next worklist entries (probe_order 125.., class 8811)

125 = s5 307036 `1445655755263836160:262144` legal 89, 126 = s5 308659
`6052838174063853568:131072` legal 100, 127 = s5 309949
`6053119649040564224:0` legal 85, 128 = s5 310130
`6052838174063853568:64` legal 89 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv).