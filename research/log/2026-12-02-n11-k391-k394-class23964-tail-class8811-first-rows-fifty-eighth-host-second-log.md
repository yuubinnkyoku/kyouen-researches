# n11 k391..k394 scratches (probe_order 77..80: k391 class-23964 tail + FIRST THREE class-8811 rows; all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k391..k394-end pins - FIFTY-EIGHTH HOST SECOND LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811 included) remain UNKNOWN. Nothing
in this log adopts a verdict, flips a class status, or claims a board
outcome. All new rows are adoption-pending pre-adoption scratch; node
counts are df-pn bookkeeping only and never encode a distance.

Same host, same calibrated gate environment, same battery protocol as
the first 58th-host log (commit 2b64b3da): gate 4 fresh-cold passes at
budget 15,000,000 + third_impl pair (r0/r1, cap 15M), input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third
re-derives legal and fail-closes on mismatch. All 4 rows: gate 4/4
node-exact, third pair node-identical, legal derived == advisory,
third tt clean, no truncation within budget.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair nodes (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|--------------------------|---------|
| k391 | 77 | 1157425104234221569:268435456 (s5 763391) | 94 | 23964 | **LOSS(2)** | 5,830,083 | 6,901,850 / 6,901,850 | 87486203 |
| k392 | 78 | 6052838174198071296:0 (s5 86164) | 88 | 8811 | **LOSS(2)** | 6,030,765 | 6,940,328 / 6,940,328 | 86ec06be |
| k393 | 79 | 5908722985987997696:262144 (s5 102302) | 88 | 8811 | **LOSS(2)** | 5,790,347 | 6,668,131 / 6,668,131 | 02f3896e |
| k394 | 80 | 6052838174063853569:0 (s5 228589) | 97 | 8811 | **LOSS(2)** | 3,046,927 | 3,489,368 / 3,489,368 | a3ca76df |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k391
ed6b75c8 + 600375ad x3; k392 ef92e69f x3 + 34a45dec; k393 7e3a1fd5
x3 + d3ddd9e5; k394 f43d4b6e x3 + d9338f29. Third-pair output diffs
are wall-field-only; quads=95670 in all runs; third tt clean in every
run; legal derived == legal input in every third run.

k392..k394 are the **first measured rows of the class-8811 lane**
(closure_first 38, closure_third 58, class_unknown_now 51 at the
k314-end refresh snapshot); the lane's measured scratch tally is 3
LOSS vs 0 WIN so far. Class 23964 stands at 49 LOSS vs 1 WIN (k369)
measured, adoption-pending. Both classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the first-log k390-end ceacf248... (7,298 rows):

- k391-end f81b4fd385329e2dfbd9e525ebabbf67a1999e39b915155d6c7765ce394fa7d6 (7,299 rows)
- k392-end 16676fae0eed1d1e47df0a99a4b96dfb00306b2ba6577da117bb3899d22fb2d4 (7,300)
- k393-end 6e5ab32fc9b3d1950cfb6cc7a04168eaea61a537e344618c445b1f097ef94d02 (7,301)
- **k394-end 2ffe89830d4e8767480d1ef21f624a6b0af5b4bba11ccd4ac78e4862342d0cf7 (7,302 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,1157425104234221569,268435456,5,2,5830083 (k391)
s5verdict,6052838174198071296,0,5,2,6030765        (k392)
s5verdict,5908722985987997696,262144,5,2,5790347   (k393)
s5verdict,6052838174063853569,0,5,2,3046927       (k394)
```

## Next worklist entries (probe_order 81.., class 8811)

81 = s5 228610 `1441152155636466688:262144` legal 100, 82 = s5 234047
`6052838174063853570:0` legal 100, 83 = s5 234056
`6052838174063855616:0` legal 100, 84 = s5 234121
`1441152155636466176:262144` legal 101 (all class 8811, from the
regenerated worklist 202992f5..., probe-worklist.csv).