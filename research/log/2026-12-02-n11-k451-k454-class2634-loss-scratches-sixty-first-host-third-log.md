# n11 k451..k454 class-2634 scratches (probe_order 137..140, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k451..k454-end pins - SIXTY-FIRST HOST THIRD LOG (2026-12-02)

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
| k451 | 137 | 4035225266258190336:0 (s5 44195) | 79 | 2634 | **LOSS(2)** | 3,621,788 | 4,140,744 / 4,140,744 | 86962dfc |
| k452 | 138 | 4035225266258198528:0 (s5 48403) | 87 | 2634 | **LOSS(2)** | 1,647,614 | 1,845,616 / 1,845,616 | 089d6155 |
| k453 | 139 | 4035225266258214912:0 (s5 52487) | 81 | 2634 | **LOSS(2)** | 9,123,818 | 10,530,874 / 10,530,874 | cff1d018 |
| k454 | 140 | 4035225266258247680:0 (s5 54877) | 86 | 2634 | **LOSS(2)** | 2,237,400 | 2,535,639 / 2,535,639 | c38f3d5b |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k451
56894cb1 x3 + 1b756287; k452 8e970bfe x4; k453 88fa9191 x2 + c7b4ec5a
x2; k454 e2fa3325 x4. Third-pair output diffs are wall-field-only;
third tt clean (ttOverwrites 357,216 / 431 / 6,336,570 / 9,834
respectively).

The class-2634 lane measured scratch tally is now **10 LOSS vs 1 WIN**
(k443..k454, adoption-pending; k444 WIN is the only WIN row, 30M
authoritative). Class 8811 stands at 51 LOSS vs 1 WIN (k441), class
23964 at 49 LOSS vs 1 WIN (k369), class 16930 at 21 LOSS + 4 WIN
measured rows, all adoption-pending. All classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the second-log k450-end 507e42c3... (7,358 rows):

- k451-end e66c62db344deb5635e706eb6b088cd8be484d104a74492b1dee821b8088dae6 (7,359 rows)
- k452-end 999f8ee21acefd13aa3b75a20fcaf1a05a9128dec984359052c41056c438e4e5 (7,360)
- k453-end a86db496537de592b24a9800a0aa2f4a910371974b2cb473824cd6c09bff8a7c (7,361)
- **k454-end 43007d476f7f5ab1310d865e8605ce586a3440fbe403b6ebce5d38d5fc141833 (7,362 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,4035225266258190336,0,5,2,3621788    (k451)
s5verdict,4035225266258198528,0,5,2,1647614    (k452)
s5verdict,4035225266258214912,0,5,2,9123818    (k453)
s5verdict,4035225266258247680,0,5,2,2237400    (k454)
```

## Next worklist entries (probe_order 141.., class 2634)

141 = s5 57818 `4035225266262376448:0` legal 84, 142 = s5 61535
`4035225266266570752:0` legal 84, 143 = s5 68710
`4035225266291736576:0` legal 88, 144 = s5 74525
`4035225274848116736:0` legal 95 (all class 2634, from the
regenerated worklist 202992f5..., probe-worklist.csv).