# n11 k467..k470 class-2634 LOSS scratches (probe_order 153..156, gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k467..k470-end pins - SIXTY-SECOND HOST SECOND LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634 included) remain UNKNOWN.
Nothing in this log adopts a verdict, flips a class status, or claims
a board outcome. All new rows are adoption-pending pre-adoption
scratch; node counts are df-pn bookkeeping only and never encode a
distance.

Same host, same calibrated gate environment (k18 calibration
byte-exact, gate raw 04975a19 x2, third corroboration 3,206,199), same
battery protocol as the first 62nd-host log: gate 4 fresh-cold passes
at budget 15,000,000 + third_impl pair (r0/r1, cap 15M), input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third
re-derives legal and fail-closes on mismatch. All 4 rows: gate 4/4
node-exact, third pair node-identical, legal derived == advisory,
third tt clean, quads=95670 in every third run, no truncation within
budget.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|-----------------------------|---------|
| k467 | 153 | 1297599642636124672:128 (s5 102834) | 94 | 2634 | **LOSS(2)** | 11,192,861 | 13,169,795 / 13,169,795 | 8b37ddca |
| k468 | 154 | 1297599642636125184:128 (s5 102879) | 94 | 2634 | **LOSS(2)** | 4,284,312 | 4,938,236 / 4,938,236 | 6dfaa874 |
| k469 | 155 | 4035225266258182144:8 (s5 102927) | 86 | 2634 | **LOSS(2)** | 4,198,898 | 4,815,730 / 4,815,730 | c61412b7 |
| k470 | 156 | 1297599642636386304:128 (s5 102966) | 94 | 2634 | **LOSS(2)** | 5,798,953 | 6,756,873 / 6,756,873 | 6d4b6aac |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k467
dd32987e x2 + a36caeeb x2 (wall_s 23/22 straddle); k468 b6d47ee2 x4;
k469 f38b3f91 x4; k470 a4ed259c x4. Third-pair output diffs are
wall-field-only; third tt clean (ttOverwrites 8,975,491 / 884,865 /
786,049 / 2,566,547 respectively).

The class-2634 lane measured scratch tally is now **26 LOSS vs 1 WIN**
(k443..k470, adoption-pending; k444 WIN is the only WIN row, 30M
authoritative). Class 8811 stands at 51 LOSS vs 1 WIN (k441), class
23964 at 49 LOSS vs 1 WIN (k369), class 16930 at 21 LOSS + 4 WIN
measured rows, all adoption-pending. All classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the first-log k466-end 7e2aae14... (7,374 rows):

- k467-end ae2240cd9801a4ae8c8da5991c30981586b0032a92c10aef622379e54b11f99d (7,375 rows)
- k468-end 6bf0fd8e2bd18a2a633b928c1cbbe05c7912399fda45f5929a9522c3c0c4e82b (7,376)
- k469-end 803dd2cf88e11335997bdc0f8f60701f32de786f1e30bc78324de7e971a487a0 (7,377)
- **k470-end a8382f71c66028844d4958663a31d0603b7775f6e24effbd77aab1dba1e2d3bb (7,378 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,1297599642636124672,128,5,2,11192861  (k467)
s5verdict,1297599642636125184,128,5,2,4284312  (k468)
s5verdict,4035225266258182144,8,5,2,4198898    (k469)
s5verdict,1297599642636386304,128,5,2,5798953  (k470)
```

## Next worklist entries (probe_order 157.., class 2634)

157 = s5 103007 `1297599642638221312:128` legal 87, 158 = s5 103140
`1297599643709865984:128` legal 80, 159 = s5 103189
`1297599644783607808:128` legal 89, 160 = s5 103225
`1297599646931091456:128` legal 95 (all class 2634, from the
regenerated worklist 202992f5..., probe-worklist.csv).