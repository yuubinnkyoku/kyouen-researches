# n11 k447..k450 class-2634 scratches (probe_order 133..136, all LOSS(2), gate 4/4 + third pairs, two-impl agree, no cutoffs) + hypothetical k447..k450-end pins - SIXTY-FIRST HOST SECOND LOG (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634 included) remain UNKNOWN.
Nothing in this log adopts a verdict, flips a class status, or claims
a board outcome. All new rows are adoption-pending pre-adoption
scratch; node counts are df-pn bookkeeping only and never encode a
distance.

Same host, same calibrated gate environment, same battery protocol as
the first 61st-host log: gate 4 fresh-cold passes at budget
15,000,000 + third_impl pair (r0/r1, cap 15M), input csv
machine-generated as `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0`, third
re-derives legal and fail-closes on mismatch. All 4 rows: gate 4/4
node-exact, third pair node-identical, legal derived == advisory,
third tt clean, quads=95670 in every third run, no truncation within
budget.

| row | order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|-------|-----------|-------|-------|---------|------------------------------|-----------------------------|---------|
| k447 | 133 | 4035225266258182160:0 (s5 28026) | 86 | 2634 | **LOSS(2)** | 8,490,397 | 9,805,443 / 9,805,443 | 478a6615 |
| k448 | 134 | 4035225266258182176:0 (s5 30697) | 80 | 2634 | **LOSS(2)** | 1,633,710 | 1,854,047 / 1,854,047 | 7acfba68 |
| k449 | 135 | 4035225266258184192:0 (s5 35113) | 92 | 2634 | **LOSS(2)** | 3,197,185 | 3,686,146 / 3,686,146 | 57161578 |
| k450 | 136 | 4035225266258186240:0 (s5 39323) | 86 | 2634 | **LOSS(2)** | 3,888,983 | 4,459,862 / 4,459,862 | 19fa98b7 |

Gate raw sha notes (8-hex prefixes, wall_s-only straddles): k447
2a0f6b68 x3 + 989723fe; k448 ccc7842a x4; k449 0a70e633 x3 +
c7846ccd; k450 592dda1f x3 + db6f34da. Third-pair output diffs are
wall-field-only; third tt clean (ttOverwrites 5,611,139 / 563 /
171,334 / 534,377 respectively).

The class-2634 lane measured scratch tally is now **6 LOSS vs 1 WIN**
(k443..k450, adoption-pending; k444 WIN is the only WIN row, 30M
authoritative). Class 8811 stands at 51 LOSS vs 1 WIN (k441), class
23964 at 49 LOSS vs 1 WIN (k369), class 16930 at 21 LOSS + 4 WIN
measured rows, all adoption-pending. All classes remain UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the first-log k446-end e5eb1d35... (7,354 rows):

- k447-end 8a5ecdddaf26d041b68236566f35cf515003e3c9d659a311bc410b4ad410ddfa (7,355 rows)
- k448-end 0238d2c1feee7b32169f4a8ec2f047d0d4166265367e7a225f933de28239ada1 (7,356)
- k449-end a4bf48decab71d183ba99e8638dbebd6ac27c34a8ca9de20ce524ca9595e1565 (7,357)
- **k450-end 507e42c3d905b258dd1cd4d09ff76e12bf79e25e97c09ad260f8f602c07ff3ad (7,358 rows)**

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,4035225266258182160,0,5,2,8490397    (k447)
s5verdict,4035225266258182176,0,5,2,1633710    (k448)
s5verdict,4035225266258184192,0,5,2,3197185    (k449)
s5verdict,4035225266258186240,0,5,2,3888983    (k450)
```

## Next worklist entries (probe_order 137.., class 2634)

137 = s5 44195 `4035225266258190336:0` legal 79, 138 = s5 48403
`4035225266258198528:0` legal 87, 139 = s5 52487
`4035225266258214912:0` legal 81, 140 = s5 54877
`4035225266258247680:0` legal 86 (all class 2634, from the
regenerated worklist 202992f5..., probe-worklist.csv).