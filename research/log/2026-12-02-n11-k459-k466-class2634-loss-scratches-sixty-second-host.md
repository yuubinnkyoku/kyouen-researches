# n11 k459..k466 class-2634 scratches (probe_order 145..152, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k459..k466-end pins - SIXTY-SECOND HOST (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634 included) remain UNKNOWN.
Nothing in this log adopts a verdict, flips a class status, or claims
a board outcome. All new rows are adoption-pending pre-adoption
scratch; node counts are df-pn bookkeeping only and never encode a
distance.

## Environment (62nd host, rebuilt from published bytes only)

- zig 0.13.0 (tarball sha256 prefix d45312e6), pinned gate trio from
  repo commit 154f3b7a (root 9193f5b6, micro 5976935d, quarantine
  2e36d694, all sha-verified on raw download), gate_runner 9e483210,
  third_impl 08ea958f (repo kit sha-verified). Fresh
  `zig c++ -std=c++20 -O2` host build.
- k18 calibration BYTE-EXACT: input csv sha256
  40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629
  (machine-generated `target,0,5,1152921504606848033,268435456,88,0,0,0,0,0`),
  gate 2-pass raw sha **04975a19 x2** (nodes 2,794,769, result 2,
  wall_s 5), plus third_impl corroboration LOSS(2) nodes 3,206,199
  (exact published value), ttOverwrites 66,792. Gate trusted.
- k314-end chain cache rebuilt from the k20 head a6dfdd15... (6,928
  rows, published k20 adoption kit) plus the 294 published k21..k314
  rows (55th-host kit increment-rows.json): sha256 81bd431e...
  (7,222 rows) byte-exact, **8th independent logs-only rebuild**.
- Full k315..k458 ladder reproduced logs-only on this host by
  pin-anchored DFS (every published k-end pin in 315..458 enforced as
  a constraint; candidate rows extracted from the published logs'
  measurement tables and s5verdict chain-row blocks), reaching the
  61st-host head of record **k458-end 0de09eaf4882... (7,366 rows)
  byte-exact**.
- k314-end refresh worklist regenerated on this host (5 planning
  inputs pinned: 54f9c364 / b658290a / 954d3a10 / 78655e94 /
  81d23160, all sha-verified locally): all four outputs byte-exact
  (probe-worklist 202992f5..., 63,758 rows; closure 96140035...;
  coverage b7ba6fc1...; summary 377f7600...). 7th host reproduction.

## New measurements: class-2634 lane probe_order 145..152 (k459..k466)

Same battery protocol as the 61st-host logs: gate 4 fresh-cold passes
at budget 15,000,000 + third_impl pair (r0/r1, cap 15M), input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third
re-derives legal and fail-closes on mismatch. All 8 rows: gate 4/4
node-exact, third pair node-identical, legal derived == advisory,
third tt clean, quads=95670 in every third run, no truncation within
budget.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|-----------------------------|---------|
| k459 | 145 | 4035225283438051328:0 (s5 77496) | 94 | 2634 | **LOSS(2)** | 7,429,689 | 8,659,845 / 8,659,845 | 9906c727 |
| k460 | 146 | 4035225300617920512:0 (s5 80293) | 86 | 2634 | **LOSS(2)** | 1,556,298 | 1,756,741 / 1,756,741 | 35014c62 |
| k461 | 147 | 4035242858444226560:0 (s5 88503) | 95 | 2634 | **LOSS(2)** | 6,430,118 | 7,559,276 / 7,559,276 | 475c576a |
| k462 | 148 | 4035260450630270976:0 (s5 90823) | 89 | 2634 | **LOSS(2)** | 2,789,857 | 3,192,611 / 3,192,611 | bbeeb143 |
| k463 | 149 | 4035295635002359808:0 (s5 93116) | 90 | 2634 | **LOSS(2)** | 4,884,040 | 5,645,947 / 5,645,947 | 3f612889 |
| k464 | 150 | 4035225266258182144:4 (s5 102681) | 95 | 2634 | **LOSS(2)** | 7,554,868 | 8,819,137 / 8,819,137 | 92e44c48 |
| k465 | 151 | 1297599642636124288:128 (s5 102752) | 86 | 2634 | **LOSS(2)** | 5,600,430 | 6,488,738 / 6,488,738 | 4c07d107 |
| k466 | 152 | 1297599642636124416:128 (s5 102798) | 94 | 2634 | **LOSS(2)** | 8,126,095 | 10,078,033 / 10,078,033 | d4993d27 |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k459
c0e9fb23 x3 + b57115c6 (wall_s 15 straddle); k460 2615c1e1 x4; k461
93c50896 x3 + d6daf36e (wall_s 14 straddle); k462 7ffd1e85 x4; k463
91813b44 x4; k464 0dae2715 x3 + 1ce38fa3 (wall_s 14 straddle); k465
adc1fa62 x4; k466 6c3ed48b x4. Third-pair output diffs are
wall-field-only; third tt clean (ttOverwrites 4,465,580 / 224 /
3,365,595 / 64,421 / 1,489,852 / 4,624,850 / 2,302,060 / 5,883,730
respectively).

The class-2634 lane measured scratch tally is now **22 LOSS vs 1 WIN**
(k443..k466, adoption-pending; k444 WIN is the only WIN row, 30M
authoritative). Class 8811 stands at 51 LOSS vs 1 WIN (k441), class
23964 at 49 LOSS vs 1 WIN (k369), class 16930 at 21 LOSS + 4 WIN
measured rows, all adoption-pending. All classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the reproduced k458-end 0de09eaf... (7,366 rows):

- k459-end 45a8186b2390099f8670d7f47582b14b370f244a3f6c4b4bc81ca8aa1d0cc70b (7,367 rows)
- k460-end a49ea3476a53c85f51ebdcb0787c07ec348a75990739360fef2ae288cde14abc (7,368)
- k461-end 92fec37039e0d6ca8e33a05f1c5883603d4ae2e3a0144c79bbf2e9fc95a067c8 (7,369)
- k462-end 33814ecf56aee24353418d9f0f8d3da5ad8fe41bc39de6a40a0013025d5edf94 (7,370)
- k463-end 09c5eb0e25b5bc812ecdc8f83db770e82c4542ba8e0665aa57d326ec504b4e0c (7,371)
- k464-end e9c4659b51658943ca3afca7b186cb0398a7d143b3d3ef4e5795e05f5f965372 (7,372)
- k465-end 7912dd77c47a724c285a75253bf6061034d623a19a26a27c95c2ea11f9b48c0e (7,373)
- **k466-end 7e2aae14ad697c226d817bf2c06cf711d8882539417308ad00f6969f667e0b2f (7,374 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,4035225283438051328,0,5,2,7429689    (k459)
s5verdict,4035225300617920512,0,5,2,1556298    (k460)
s5verdict,4035242858444226560,0,5,2,6430118    (k461)
s5verdict,4035260450630270976,0,5,2,2789857    (k462)
s5verdict,4035295635002359808,0,5,2,4884040    (k463)
s5verdict,4035225266258182144,4,5,2,7554868    (k464)
s5verdict,1297599642636124288,128,5,2,5600430  (k465)
s5verdict,1297599642636124416,128,5,2,8126095  (k466)
```

## Next worklist entries (probe_order 153.., class 2634)

153 = s5 102834 `1297599642636124672:128` legal 94, 154 = s5 102879
`1297599642636125184:128` legal 94, 155 = s5 102927
`4035225266258182144:8` legal 86, 156 = s5 102966
`1297599642636386304:128` legal 94 (all class 2634, from the
regenerated worklist 202992f5..., probe-worklist.csv).