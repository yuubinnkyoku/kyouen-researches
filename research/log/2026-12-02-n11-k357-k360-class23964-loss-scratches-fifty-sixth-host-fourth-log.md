# n11 k357..k360 class-23964 LOSS scratches (probe_order 43..46, gate 4/4 + third pairs, two-impl agree) - FIFTY-SIXTH HOST fourth log (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964 included) remain UNKNOWN. Nothing in
this log adopts a verdict, flips a class status, or claims a board
outcome. All rows are adoption-pending pre-adoption scratch.

Continuation of the fifty-sixth-host first (cc381a49), second
(c619d5d8) and third (6d192275) logs: same post-reset verified
environment (k18 calibration byte-exact, gate trusted).

## k314-end refresh worklist regenerated a second time (byte-identical)

Re-ran the published refresh script against the rebuilt k314-end
cache (81bd431e) with all five input pins verified
(54f9c364 / b658290a / 954d3a10 / 78655e94 / 81d23160); probe-worklist
sha 202992f5 reproduced again (fourth regeneration across hosts),
confirming the worklist frontier past probe_order 42.

## Measurements k357..k360 (adoption-pending scratch, 15M)

Worklist probe_order 43..46, serving class 23964 (unknown_now 51).
Protocol as published: FOUR fresh-cold gate passes at
`--exact-replay-budget=15000000` + third_impl.js pair (cap 400M,
wallcap 260, memo-power 22). Zero 15M truncations; legal derived ==
legal input in every third run (clean).

| row | order | key lo:hi | legal | verdict | gate nodes (4/4 node-exact) | third pair nodes (r0/r1) | third exp | csv sha |
|-----|-------|-----------|-------|---------|------------------------------|--------------------------|-----------|---------|
| k357 | 43 | 1157425104234217473:268439552 (s5 700141) | 96 | **LOSS(2)** | 8,673,158 | 10,008,238 / 10,008,238 | 5,359,554 | dda743f9 |
| k358 | 44 | 1157425104234217473:276824064 (s5 703149) | 102 | **LOSS(2)** | 3,384,310 | 3,915,615 / 3,915,615 | 2,138,480 | eef72aee |
| k359 | 45 | 1152991873351025664:1090519040 (s5 706328) | 96 | **LOSS(2)** | 2,564,264 | 2,911,813 / 2,911,813 | 1,716,974 | 19e4f641 |
| k360 | 46 | 1152991873351025664:35433480192 (s5 709173) | 102 | **LOSS(2)** | 5,205,634 | 6,083,765 / 6,083,765 | 3,221,907 | 69f83b7d |

Gate raw sha notes (16-hex prefixes, wall_s-only diffs where they
differ): k357 64e4e9af x3 + 97b14f10 (wall straddle); k358 43417e45
x4; k359 d33f609e/f0a72d63 x2/x2; k360 029c99a0 x4. Third-pair output
shas differ only in wall fields (pair node-identical) in every row;
third tt state clean (ttOverwrites k357 5,813,935 / k358 259,569 /
k359 30,094 / k360 1,904,397). Note k359/k360 carry hi values above
2^32 (1,090,519,040 / 35,433,480,192); the lexical (len, string)
serialization key and both implementations handle them without
special cases (contrast the 51st-host composite-key non-injectivity
lesson).

Two independent implementations (pinned gate + third_impl.js) agree
on all four rows: LOSS(2).

## Hypothetical chain extension pins (owner-pending)

Appending this session's four rows to the canonical k314-end chain
under the published serialization rule (hypothetical until the chain
owner adopts; k33 precedent; k314-end remains head of record):

- k357-end 21c46479ec4ca3924898283abbfeb03aa4974ccd9682e563b963d838e60ccc58
  (7,265 rows)
- k358-end 67273df917bb6b5078a1a4c31244e805ea65efd13cc7036057cd4d83bd4808f1
  (7,266)
- k359-end 5c487c7b101c629b2d9a7322dc718d91e506dc7b07cd81319b1b28077381eda6
  (7,267)
- **k360-end f7932311d083212405b3b9d406e344c2ee729bac1d58d263fe313da34f99087b
  (7,268 rows)**

Chain rows appended (all adoption-pending, gate-node counts):

```
s5verdict,1157425104234217473,268439552,5,2,8673158     (k357)
s5verdict,1157425104234217473,276824064,5,2,3384310    (k358)
s5verdict,1152991873351025664,1090519040,5,2,2564264   (k359)
s5verdict,1152991873351025664,35433480192,5,2,5205634  (k360)
```

## Next worklist entries (probe_order 47.., class 23964, unmeasured)

k361 1157425104502652929:268435456 legal 93 (s5 711330), k362
1157425104234217985:268435456 legal 95 (s5 714090), and onward in
the regenerated worklist (sha 202992f5).

## Status guards

11x11 empty board: **UNKNOWN**. All measurements are
adoption-pending scratch rows only. No verdict adopted, no class
flipped, no board outcome claimed by this log.