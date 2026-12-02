# n11 k407..k410 class-8811 scratches (probe_order 93..96, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k407..k410-end pins - FIFTY-NINTH HOST FOURTH LOG (2026-12-02)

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
| k407 | 93 | 6052838174063853568:4 (s5 248537) | 100 | 8811 | **LOSS(2)** | 2,199,140 | 2,489,189 / 2,489,189 | ec3ad903 |
| k408 | 94 | 1441152155638562816:262144 (s5 255874) | 101 | 8811 | **LOSS(2)** | 3,503,717 | 4,043,950 / 4,043,950 | 8fda8807 |
| k409 | 95 | 6052838174063857664:0 (s5 259943) | 96 | 8811 | **LOSS(2)** | 2,421,091 | 2,751,436 / 2,751,436 | 2aac98ee |
| k410 | 96 | 1441152155637514240:262144 (s5 259969) | 98 | 8811 | **LOSS(2)** | 3,273,512 | 3,761,357 / 3,761,357 | e0764d7a |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k407
d4170155 x4; k408 055cf8b1 x2 + 2a2e80bc x2 (wall_s 7/6); k409
7642b541 x4; k410 77b5f925 x4. Third-pair output diffs are
wall-field-only; third tt clean (ttOverwrites 7693, 304303, 18450,
195144 respectively).

The class-8811 lane measured scratch tally is now **19 LOSS vs 0 WIN**
(k392..k410, adoption-pending). Class 23964 stands at 49 LOSS vs 1 WIN
(k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the third-log k406-end 24f8f43e... (7,314 rows):

- k407-end 0ce3b4d396ade6c1882b383f2da7523df29c542483ef886b29e2e9c1f6aa1e03 (7,315 rows)
- k408-end 0bb6ad1efb1434b9d9ae6c233c9d53fef0fb1d5b791bcbe4695ccfdccd4a980c (7,316)
- k409-end e351d255b850d16e1b38ef9f7d388c94c11655f15a328a16e95a06c8fbddf0d8 (7,317)
- **k410-end b8658390506d87ff72f353947d3f60df8807028d6c17d5501e3d84b78933cdd5 (7,318 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,6052838174063853568,4,5,2,2199140       (k407)
s5verdict,1441152155638562816,262144,5,2,3503717  (k408)
s5verdict,6052838174063857664,0,5,2,2421091      (k409)
s5verdict,1441152155637514240,262144,5,2,3273512 (k410)
```

## Next worklist entries (probe_order 97.., class 8811)

97 = s5 264093 `6052838174072242176:0` legal 96, 98 = s5 264112
`6052838174063861760:0` legal 99, 99 = s5 264139
`1441152155636989952:262144` legal 98, 100 = s5 268010
`6052838174063869952:0` legal 88 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv).