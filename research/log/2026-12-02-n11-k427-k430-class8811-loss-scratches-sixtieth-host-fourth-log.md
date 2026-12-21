# n11 k427..k430 class-8811 scratches (probe_order 113..116, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k427..k430-end pins - SIXTIETH HOST FOURTH LOG (2026-12-02)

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
| k427 | 113 | 6052838174130962432:0 (s5 288425) | 84 | 8811 | **LOSS(2)** | 1,899,600 | 2,137,271 / 2,137,271 | d433a7f5 |
| k428 | 114 | 6052908542808031232:0 (s5 288426) | 91 | 8811 | **LOSS(2)** | 2,746,518 | 3,092,980 / 3,092,980 | 18dabd7f |
| k429 | 115 | 6052838174063853568:16 (s5 288477) | 82 | 8811 | **LOSS(2)** | 2,070,888 | 2,326,144 / 2,326,144 | a5b0bd3d |
| k430 | 116 | 1441160951729487872:262144 (s5 291829) | 100 | 8811 | **LOSS(2)** | 3,100,360 | 3,534,911 / 3,534,911 | 801c9fd0 |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k427
ea5a049e x4; k428 c3b4787f x4; k429 bca2e576 x4; k430 218e166b x3 +
a6a4e24d (wall_s straddle). Third-pair output diffs are wall-field
only; third tt clean (ttOverwrites 1799, 47009, 4562, 129517
respectively).

The class-8811 lane measured scratch tally is now **39 LOSS vs 0 WIN**
(k392..k430, adoption-pending). Class 23964 stands at 49 LOSS vs 1 WIN
(k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the third-log k426-end 0aee6ca7... (7,334 rows):

- k427-end f4fda8b0ffe61572b2cfb4f10b2d6ddab96453d7ff49af662f8f82c32212f266 (7,335 rows)
- k428-end d7a0ce3704d5d3abd3b794122ec5a652a9dad50260f4aa3aad0954b6397a8e0e (7,336)
- k429-end ca7548bb91a26a4748c52f1cddcd8c0dee985c6df8803f2dcf491b7201da9ff4 (7,337)
- **k430-end 96ede2684850c3422684ff7d34f3b19f6570eff0421a12584f00108abc9d5214 (7,338 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,6052838174130962432,0,5,2,1899600       (k427)
s5verdict,6052908542808031232,0,5,2,2746518      (k428)
s5verdict,6052838174063853568,16,5,2,2070888     (k429)
s5verdict,1441160951729487872,262144,5,2,3100360 (k430)
```

## Next worklist entries (probe_order 117.., class 8811)

117 = s5 294258 `1441156553682976768:262144` legal 93, 118 = s5 296640
`1441154354659721216:262144` legal 94, 119 = s5 298899
`6052838174063853568:65536` legal 92, 120 = s5 300339
`6052838311502807040:0` legal 95 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv).