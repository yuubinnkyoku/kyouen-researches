# n11 k354..k356 class-23964 LOSS scratches (probe_order 40..42, gate 4/4 + third pairs, two-impl agree, post-reset environment rebuilt) - FIFTY-SIXTH HOST third log (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964 included) remain UNKNOWN. Nothing in
this log adopts a verdict, flips a class status, or claims a board
outcome. All rows are adoption-pending pre-adoption scratch.

Continuation of the fifty-sixth-host first (cc381a49) and second
(c619d5d8) logs. The second log recorded that the original k354..k356
batch was lost to a sandbox reset with no result claimed; this log
re-measures those worklist entries on a freshly rebuilt environment.

## Environment rebuilt after reset and re-verified

zig 0.13.0 (d45312e6), pinned trio at 154f3b7a (root 9193f5b6 / micro
5976935d / quarantine 2e36d694), third_impl 08ea958f, all shas
verified; k18 calibration BYTE-EXACT again (input 40a6aa78, gate raw
04975a19 x2, nodes 2,794,769, result 2, wall_s 5). Chain state
re-derived from published bytes only; k353-end
90cd8469e8978e5af3cc9d3efaff5ea8958d78bf4995129c76b9a0aee5952033
reproduced byte-exact vs the second log's published pin.

## Measurements k354..k356 (adoption-pending scratch, 15M)

Worklist probe_order 40..42, serving class 23964 (unknown_now 51).
Protocol as published: FOUR fresh-cold gate passes at
`--exact-replay-budget=15000000` + third_impl.js pair (cap 400M,
wallcap 260, memo-power 22). Zero 15M truncations; legal derived ==
legal input in every third run (clean).

| row | order | key lo:hi | legal | verdict | gate nodes (4/4 node-exact) | third pair nodes (r0/r1) | third exp | csv sha |
|-----|-------|-----------|-------|---------|------------------------------|--------------------------|-----------|---------|
| k354 | 40 | 1157425108529184769:268435456 (s5 690584) | 95 | **LOSS(2)** | 2,182,682 | 2,482,390 / 2,482,390 | 1,442,661 | 029728b9 |
| k355 | 41 | 1157433900327239681:268435456 (s5 693956) | 102 | **LOSS(2)** | 3,562,868 | 4,123,212 / 4,123,212 | 2,266,020 | bd016c26 |
| k356 | 42 | 1175439502743699457:268435456 (s5 697147) | 99 | **LOSS(2)** | 3,031,945 | 3,488,825 / 3,488,825 | 1,953,706 | 904ccdd9 |

Gate raw sha notes (16-hex prefixes, wall_s-only diffs where they
differ): k354 3740dcea x4; k355 dd30595b x4; k356 f3d64c15 x3 +
d0fdb03d (wall straddle). Third-pair output shas differ only in wall
fields (pair node-identical) in every row; third tt state clean
(ttOverwrites k354 6,743 / k355 353,317 / k356 119,591).

Two independent implementations (pinned gate + third_impl.js) agree
on all three rows: LOSS(2).

## Hypothetical chain extension pins (owner-pending)

Appending this session's three rows to the canonical k314-end chain
under the published serialization rule (hypothetical until the chain
owner adopts; k33 precedent; k314-end remains head of record):

- k354-end b9f8eb8f74fd4fb158ec8411ef19781ff8a71b614585c0c7a9dd5cd7d1dcc01c
  (7,262 rows)
- k355-end db1c8d553c85acae0b4973ab634c4fbb12feefc2d651838b6c2671d95e265bd1
  (7,263)
- **k356-end 728d3855cf46e8b5b02a85949f87cefdd2332a2a0853b15cb0697f91b121dad7
  (7,264 rows)**

Chain rows appended (all adoption-pending, gate-node counts):

```
s5verdict,1157425108529184769,268435456,5,2,2182682   (k354)
s5verdict,1157433900327239681,268435456,5,2,3562868   (k355)
s5verdict,1175439502743699457,268435456,5,2,3031945   (k356)
```

## Next worklist entries (probe_order 43.., class 23964, unmeasured)

See the regenerated k314-end worklist (sha 202992f5) for the
continuing class-23964 frontier; next rows after k356 are
probe_order 43 onward.

## Status guards

11x11 empty board: **UNKNOWN**. All measurements are
adoption-pending scratch rows only. No verdict adopted, no class
flipped, no board outcome claimed by this log.