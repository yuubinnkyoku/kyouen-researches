# n11 k419..k422 class-8811 scratches (probe_order 105..108, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k419..k422-end pins - SIXTIETH HOST SECOND LOG (2026-12-02)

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
| k419 | 105 | 6052838174063853568:8 (s5 271222) | 100 | 8811 | **LOSS(2)** | 3,294,188 | 3,751,513 / 3,751,513 | 9d8397d3 |
| k420 | 106 | 1441152159931432960:262144 (s5 277116) | 93 | 8811 | **LOSS(2)** | 3,464,849 | 3,994,396 / 3,994,396 | 3c0b3ff7 |
| k421 | 107 | 1441152157783949312:262144 (s5 280433) | 98 | 8811 | **LOSS(2)** | 3,131,702 | 3,561,935 / 3,561,935 | aab2df49 |
| k422 | 108 | 6052838174080630784:0 (s5 283315) | 89 | 8811 | **LOSS(2)** | 2,014,768 | 2,272,746 / 2,272,746 | c6aadf5a |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k419
4b5fcd94 x4; k420 2263a6ea x4; k421 6a6cc9f3 x2 + 9f4cea21 x2; k422
df59c26f x4. Third-pair output diffs are wall-field-only; third tt
clean (ttOverwrites 200744, 287342, 142897, 2948 respectively).

The class-8811 lane measured scratch tally is now **31 LOSS vs 0 WIN**
(k392..k422, adoption-pending). Class 23964 stands at 49 LOSS vs 1 WIN
(k369), class 16930 at 21 LOSS + 4 WIN measured rows, all
adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the first-log k418-end 81861f84... (7,326 rows):

- k419-end 02a1d86877f8972400f84297ed9514154dc65f8df57fa254f6a93ef690f87ddc (7,327 rows)
- k420-end 44703a24c99d0f6227cb1434eea5000659211ebfb986be6337e6ba652277826e (7,328)
- k421-end 2197488df87fe0d663dfc8597b54af21450f7ff77a3273a517357f0a628bf8c4 (7,329)
- **k422-end 40a36bf835a12db6ab7079094fd950f70713b15ca01b81934e55eeea79d1ec94 (7,330 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,6052838174063853568,8,5,2,3294188       (k419)
s5verdict,1441152159931432960,262144,5,2,3464849  (k420)
s5verdict,1441152157783949312,262144,5,2,3131702  (k421)
s5verdict,6052838174080630784,0,5,2,2014768       (k422)
```

## Next worklist entries (probe_order 109.., class 8811)

109 = s5 283339 `1441152156710207488:262144` legal 90, 110 = s5 286347
`6052838174097408000:0` legal 94, 111 = s5 286348
`6052838208423591936:0` legal 94, 112 = s5 286407
`6052838174063853568:32768` legal 99 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv). These four
rows were also measured on this host within the same session; see the
third log.