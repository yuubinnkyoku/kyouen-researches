# n11 k479..k482 class-2634 scratches (probe_order 165..168, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k479..k482-end pins - SIXTY-THIRD HOST THIRD LOG (2026-12-02)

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
| k479 | 165 | 1297601841659379712:128 (s5 103332) | 78 | 2634 | **LOSS(2)** | 2,065,627 | 2,332,412 / 2,332,412 | 540364d6 |
| k480 | 166 | 1297604040682635264:128 (s5 103364) | 95 | 2634 | **LOSS(2)** | 1,647,614 | 1,845,616 / 1,845,616 | 5b97b899 |
| k481 | 167 | 1297608438729146368:128 (s5 103400) | 95 | 2634 | **LOSS(2)** | 5,408,123 | 6,299,092 / 6,299,092 | bff11dcc |
| k482 | 168 | 1299851442449809408:128 (s5 103430) | 86 | 2634 | **LOSS(2)** | 4,756,410 | 5,499,636 / 5,499,636 | e5b8b4af |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k479
8fb1d10d x4; k480 868657f6 x4; k481 a526e9fc x3 + 0d2309d5 (wall_s
12/11); k482 f0800be2 x3 + 5d43e539 (wall_s 10/11). Third-pair
output diffs are wall-field-only; third tt clean (ttOverwrites 3,919 /
431 / 2,115,037 / 1,355,269 respectively; ttHits 1,400,384 /
1,162,603 / 3,440,725 / 3,161,520).

The class-2634 lane measured scratch tally is now **34 LOSS vs 1
WIN** (k443..k482, adoption-pending; k444 WIN is the only WIN row,
30M authoritative, 61st host). Class 8811 stands at 51 LOSS vs 1 WIN
(k441), class 23964 at 49 LOSS vs 1 WIN (k369), class 16930 at 21
LOSS + 4 WIN measured rows, all adoption-pending. All classes remain
UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on this host's second-log k478-end 43e3eb21... (7,386 rows):

- k479-end 7cc16eb2002897a05e033377a14d44a526dca085898d67d4ccdd1a7552e26718 (7,387 rows)
- k480-end f0e789d99d6302db4889bb17d2155e258316400408bef015e9d9a628ecc00622 (7,388)
- k481-end fa5ce93e79e85297817773d0cbe0fa93ce1d175d13b50d516b8122182bad840a (7,389)
- **k482-end 804754868d845dc7d16453f46aa7789a4bd3ed647ffaa420439c75d8c3e9bc90 (7,390 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,1297601841659379712,128,5,2,2065627  (k479)
s5verdict,1297604040682635264,128,5,2,1647614  (k480)
s5verdict,1297608438729146368,128,5,2,5408123  (k481)
s5verdict,1299851442449809408,128,5,2,4756410  (k482)
```

## Next worklist entries (probe_order 169.., class 2634)

169 = s5 103466 `1302103242263494656:128` legal 91, 170 = s5 103497
`1306606841890865152:128` legal 87, 171 = s5 103531
`1315614041145606144:128` legal 91, 172 = s5 103557
`4035225266274959360:0` legal 89 (all class 2634, from the
regenerated worklist 202992f5..., probe-worklist.csv).

Disclosure: this host has no access to the owner's computer; the
repo-side tools/knowledge checks (check.py / build.py / unittests)
were not re-run here (sandbox holds an extracted subset of the repo,
not a working clone), consistent with the standing convention in
this lane. All verdicts remain unconsumed; WIN-row adjudication and
chain adoption remain the chain owner's decision. Post-measurement
note: the sandbox environment was reset after this battery completed
and its pins were computed; the raw outputs above are quoted from
the completed battery log captured before the reset (all 24 gate
passes and 8 third runs finished and were checked before it).