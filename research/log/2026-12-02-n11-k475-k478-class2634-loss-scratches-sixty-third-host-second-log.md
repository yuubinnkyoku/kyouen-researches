# n11 k475..k478 class-2634 scratches (probe_order 161..164, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k475..k478-end pins - SIXTY-THIRD HOST SECOND LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634 included) remain UNKNOWN.
Nothing in this log adopts a verdict, flips a class status, or claims
a board outcome. All new rows are adoption-pending pre-adoption
scratch; node counts are df-pn bookkeeping only and never encode a
distance.

Same host, same calibrated gate environment, same battery protocol
as the 63rd-host first log: gate 4 fresh-cold passes at budget
15,000,000 + third_impl pair (r0/r1, cap 15M), input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third
re-derives legal and fail-closes on mismatch. All 4 rows: gate 4/4
node-exact, third pair node-identical, legal derived == advisory,
third tt clean, quads=95670 in every third run, no truncation within
budget.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|-----------------------------|---------|
| k475 | 161 | 1297599644783607808:128 (s5 103189) | 89 | 2634 | **LOSS(2)** | 2,242,711 | 2,545,967 / 2,545,967 | ae80da48 |
| k476 | 162 | 1297599646931091456:128 (s5 103225) | 95 | 2634 | **LOSS(2)** | 2,963,287 | 3,407,785 / 3,407,785 | 5ff26cb1 |
| k477 | 163 | 4035225266258182144:32 (s5 103284) | 77 | 2634 | **LOSS(2)** | 1,988,271 | 2,255,329 / 2,255,329 | 691df2c8 |
| k478 | 164 | 1297600742147751936:128 (s5 103300) | 84 | 2634 | **LOSS(2)** | 4,217,933 | 4,834,582 / 4,834,582 | 5e47087f |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k475
e32957d7 x3 + cd1960f2 (wall_s 4/5); k476 db58dfa8 x4; k477 520b94d5
x4; k478 26c0c60e x4. Third-pair output diffs are wall-field-only;
third tt clean (ttOverwrites 8,394 / 97,818 / 3,447 / 796,278
respectively; ttHits 1,489,337 / 1,897,090 / 1,339,561 / 2,725,179).

The class-2634 lane measured scratch tally is now **30 LOSS vs 1
WIN** (k443..k478, adoption-pending; k444 WIN is the only WIN row,
30M authoritative, 61st host). Class 8811 stands at 51 LOSS vs 1 WIN
(k441), class 23964 at 49 LOSS vs 1 WIN (k369), class 16930 at 21
LOSS + 4 WIN measured rows, all adoption-pending. All classes remain
UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on this host's first-log k474-end 697517b8... (7,382 rows):

- k475-end 5ef39a74434de750b97e4590cb8301cac314eb4690f67a2106ad60d0ec27d50f (7,383 rows)
- k476-end 71fd75ecbced6697c9b842c0cdcd39f99bfb76bc873a249828b27d19d47daa5b (7,384)
- k477-end d9c857c386dbd4aa4e6022707303bfb883bc0125835d6df1954f81f25ca0dec2 (7,385)
- **k478-end 43e3eb2185c91c3bd91a5592122dae3f4faad5c0f9f9a34cac06b3eee096d27c (7,386 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,1297599644783607808,128,5,2,2242711  (k475)
s5verdict,1297599646931091456,128,5,2,2963287  (k476)
s5verdict,4035225266258182144,32,5,2,1988271   (k477)
s5verdict,1297600742147751936,128,5,2,4217933  (k478)
```

## Next worklist entries (probe_order 165.., class 2634)

165 = s5 103332 `1297601841659379712:128` legal 78, 166 = s5 103364
`1297604040682635264:128` legal 95, 167 = s5 103400
`1297608438729146368:128` legal 95, 168 = s5 103430
`1299851442449809408:128` legal 86 (all class 2634, from the
regenerated worklist 202992f5..., probe-worklist.csv).

Disclosure: this host has no access to the owner's computer; the
repo-side tools/knowledge checks (check.py / build.py / unittests)
were not re-run here (sandbox holds an extracted subset of the repo,
not a working clone), consistent with the standing convention in
this lane. All verdicts remain unconsumed; WIN-row adjudication and
chain adoption remain the chain owner's decision.