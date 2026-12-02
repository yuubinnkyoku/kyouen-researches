# n11 k455..k458 class-2634 scratches (probe_order 141..144, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k455..k458-end pins - SIXTY-FIRST HOST FOURTH LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634 included) remain UNKNOWN.
Nothing in this log adopts a verdict, flips a class status, or claims
a board outcome. All new rows are adoption-pending pre-adoption
scratch; node counts are df-pn bookkeeping only and never encode a
distance.

Same host, same calibrated gate environment, same battery protocol as
the earlier 61st-host logs: gate 4 fresh-cold passes at budget
15,000,000 + third_impl pair (r0/r1, cap 15M), input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third
re-derives legal and fail-closes on mismatch. All 4 rows: gate 4/4
node-exact, third pair node-identical, legal derived == advisory,
third tt clean, quads=95670 in every third run, no truncation within
budget.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|-----------------------------|---------|
| k455 | 141 | 4035225266262376448:0 (s5 57818) | 84 | 2634 | **LOSS(2)** | 2,701,276 | 3,086,563 / 3,086,563 | 4b57ea06 |
| k456 | 142 | 4035225266266570752:0 (s5 61535) | 84 | 2634 | **LOSS(2)** | 3,429,900 | 3,899,016 / 3,899,016 | 3c6b410a |
| k457 | 143 | 4035225266291736576:0 (s5 68710) | 88 | 2634 | **LOSS(2)** | 2,168,988 | 2,459,028 / 2,459,028 | 0ec6b814 |
| k458 | 144 | 4035225274848116736:0 (s5 74525) | 95 | 2634 | **LOSS(2)** | 4,418,891 | 5,105,337 / 5,105,337 | 3b337793 |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k455
dbb50491 x4; k456 9e714d4a x3 + 7e13b3d4; k457 5273bfa4 x4; k458
0a6b9490 + 16d9a4d0 x3. Third-pair output diffs are wall-field-only;
third tt clean (ttOverwrites 48,411 / 239,787 / 5,626 / 1,014,066
respectively).

The class-2634 lane measured scratch tally is now **14 LOSS vs 1 WIN**
(k443..k458, adoption-pending; k444 WIN is the only WIN row, 30M
authoritative). Class 8811 stands at 51 LOSS vs 1 WIN (k441), class
23964 at 49 LOSS vs 1 WIN (k369), class 16930 at 21 LOSS + 4 WIN
measured rows, all adoption-pending. All classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the third-log k454-end 43007d47... (7,362 rows):

- k455-end 290f8d1620c61207ba38a61f4b0e16776a8d8d008d3f71cc2f9fa5d1488c2360 (7,363 rows)
- k456-end d585f2e35ffddf725513102e711754e33c1e506412b2c17262261e6f51018f23 (7,364)
- k457-end 508e8020ae4c96e6b56081a87c91e7edbc340f5d75695d929b5cdf39709458c4 (7,365)
- **k458-end 0de09eaf488269dc831f0941522f81191f5ddd7273884dba69d8ae9cfc726bc4 (7,366 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,4035225266262376448,0,5,2,2701276    (k455)
s5verdict,4035225266266570752,0,5,2,3429900    (k456)
s5verdict,4035225266291736576,0,5,2,2168988    (k457)
s5verdict,4035225274848116736,0,5,2,4418891    (k458)
```

## Next worklist entries (probe_order 145.., class 2634)

145 = s5 77496 `4035225283438051328:0` legal 94, 146 = s5 80293
`4035225300617920512:0` legal 86, 147 = s5 88503
`4035242858444226560:0` legal 95, 148 = s5 90823
`4035260450630270976:0` legal 89 (all class 2634, from the
regenerated worklist 202992f5..., probe-worklist.csv).