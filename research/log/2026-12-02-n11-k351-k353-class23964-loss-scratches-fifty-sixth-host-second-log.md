# n11 k351..k353 class-23964 LOSS scratches (probe_order 37..39, gate 4/4 + third pairs, two-impl agree) - FIFTY-SIXTH HOST second log (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964 included) remain UNKNOWN. Nothing in
this log adopts a verdict, flips a class status, or claims a board
outcome. All rows are adoption-pending pre-adoption scratch.

Continuation of the fifty-sixth-host first log (cc381a49): same
verified environment (k18 calibration byte-exact, gate trusted).

## Measurements k351..k353 (adoption-pending scratch, 15M)

Worklist probe_order 37..39, serving class 23964 (unknown_now 51).
Protocol as published: FOUR fresh-cold gate passes at
`--exact-replay-budget=15000000` + third_impl.js pair (cap 400M,
wallcap 260, memo-power 22). Zero 15M truncations; legal derived ==
legal input in every third run (clean); input csvs machine-generated.

| row | order | key lo:hi | legal | verdict | gate nodes (4/4 node-exact) | third pair nodes (r0/r1) | third exp | csv sha |
|-----|-------|-----------|-------|---------|------------------------------|--------------------------|-----------|---------|
| k351 | 37 | 1157425653990031361:268435456 (s5 599029) | 92 | **LOSS(2)** | 3,075,493 | 3,514,616 / 3,514,616 | 2,005,000 | d851a082 |
| k352 | 38 | 1157425104234217473:268435968 (s5 640914) | 92 | **LOSS(2)** | 2,772,057 | 3,166,665 / 3,166,665 | 1,817,816 | 07ececf5 |
| k353 | 39 | 1157425104236314625:268435456 (s5 687214) | 102 | **LOSS(2)** | 3,989,562 | 4,627,217 / 4,627,217 | 2,529,597 | f293627d |

Gate raw sha notes (16-hex prefixes, wall_s-only diffs where they
differ): k351 34a71771/d4d08bde x2/x2 (wall straddle);
k352 f780636f x4; k353 25848562 x4. Third-pair output shas differ
only in wall fields (pair node-identical) in every row; third tt
state clean (ttOverwrites k351 124,386 / k352 54,128 /
k353 654,759).

Two independent implementations (pinned gate + third_impl.js) agree
on all three rows: LOSS(2).

## Environment-reset incident (recorded as experimental fact)

After these three rows completed, the sandbox environment was reset
while a follow-up batch for probe_order 40..42 (k354 = 1157425108529184769:268435456
legal 95 / k355 = 1157433900327239681:268435456 legal 102 /
k356 = 1175439502743699457:268435456 legal 99) was running; all local
artifacts (including any partial k354..k356 outputs) were lost with
the reset. **No k354..k356 result is claimed or counted**; those
worklist entries remain unmeasured and are next-host candidates.
The k351..k353 rows above were completed and captured before the
reset. Chain state was rebuilt from published bytes only after the
reset and re-verified: k348-end 921a899d / k349-end 5de70d40 /
k350-end 8f473f50 byte-exact vs the first log's published pins
(k315..k350 ladder re-derived, all 36 pins match).

## Hypothetical chain extension pins (owner-pending)

Appending this session's three rows to the canonical k314-end chain
under the published serialization rule (hypothetical until the chain
owner adopts; k33 precedent; k314-end remains head of record):

- k351-end efbcab395065a6762929e8d42232421f6c7c3fb13a2adbb87f7c74b71a895808
  (7,259 rows)
- k352-end fc48d632cbc37449d057b09ee9ffa9b1f08324b92b91f242d54b035b1bd0486f
  (7,260)
- **k353-end 90cd8469e8978e5af3cc9d3efaff5ea8958d78bf4995129c76b9a0aee5952033
  (7,261 rows)**

Chain rows appended (all adoption-pending, gate-node counts):

```
s5verdict,1157425653990031361,268435456,5,2,3075493   (k351)
s5verdict,1157425104234217473,268435968,5,2,2772057   (k352)
s5verdict,1157425104236314625,268435456,5,2,3989562   (k353)
```

## Next worklist entries (probe_order 40.., class 23964, unmeasured)

k354 1157425108529184769:268435456 legal 95 (s5 690584), k355
1157433900327239681:268435456 legal 102 (s5 693956), k356
1175439502743699457:268435456 legal 99 (s5 697147).

## Status guards

11x11 empty board: **UNKNOWN**. All measurements are
adoption-pending scratch rows only. No verdict adopted, no class
flipped, no board outcome claimed by this log.