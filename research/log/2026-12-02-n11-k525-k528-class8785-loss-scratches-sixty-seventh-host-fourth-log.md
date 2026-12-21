# n11 67th host FOURTH LOG: k525..k528 class-8785 LOSS scratches (worklist probe_order 211..214, all 4 LOSS, gate 4/4 + third pairs, two-impl agree, no cutoffs)

Follow-up to the 67th-host third log (commit 89a1a790). Same session,
same environment (no reset): zig 0.13.0 d45312e6, gate trio 154f3b7a,
gate_runner 9e483210, third_impl 08ea958f; k18 calibration trusted
(04975a19, 4/4). Chain and worklist reproduction state as published
in the first log (k512-end c4dd1f46..., worklist 202992f5...).

Standard 11x11 empty board: **UNKNOWN**. Nothing in this log adopts a
verdict, flips a class status, or claims a board outcome. All new
rows are adoption-pending scratch; node counts are df-pn bookkeeping
only.

## New measurements: worklist probe_order 211..214 (k525..k528)

Same protocol (gate 4 fresh-cold passes at 15M + third_impl.js pair
cap 15M wallcap 260 memo-power 22; third re-derives legal and
fail-closes on mismatch). All 4 rows: gate 4/4 node-exact, third
pair node-identical, legal derived == advisory, third tt clean,
quads=95670, no truncation, no 15M-cap INDET. Keys taken from this
host's machine-regenerated worklist 202992f5.

| row | wl order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|----------|-----------|-------|-------|---------|------------------------------|-------------------------------|---------|
| k525 | 211 | 1224979373522681856:9 (s5 312295) | 84 | 8785 | **LOSS(2)** | 6,574,619 | 7,632,046 / 7,632,046 | 19f3b09a |
| k526 | 212 | 1224979373522681856:16385 (s5 312334) | 80 | 8785 | **LOSS(2)** | 6,146,971 | 7,169,959 / 7,169,959 | 7fd9eb41 |
| k527 | 213 | 1224979098653163520:262145 (s5 312367) | 88 | 8785 | **LOSS(2)** | 3,162,294 | 3,635,559 / 3,635,559 | 3a1b83d0 |
| k528 | 214 | 1224979098644779008:262145 (s5 312426) | 86 | 8785 | **LOSS(2)** | 6,008,849 | 6,931,407 / 6,931,407 | a18cd07d |

Gate raw sha notes (10-hex prefixes, wall_s-only straddles): k525
b9168ff91e x3 + 2dd134bf48 x1 (wall_s 14/16); k526 e3eef197df x1 +
8b476914b7 x3 (wall_s 12/13); k527 cabbe52b58 x3 + 2e8e6cac94 x1
(wall_s 6/7); k528 e0e079f1e8 x3 + 5bf1f12e1c x1 (wall_s 13/12).
Third tt clean (ttOverwrites 3,438,222 / 2,977,269 / 162,882 /
2,740,117; third wall k525 24.63/25.35, k526 23.98/23.43, k527
12.37/12.33, k528 23.29/22.97).

Note: k521/k522/k525/k526 all share lo 1224979373522681856 with
distinct hi (5 / 8193 / 9 / 16385) - four distinct canonical keys,
each independently measured and LOSS.

Measured scratch tally after this log: class 8785 **35 LOSS vs 1
WIN** (k494..k528; the WIN row k496 is the 65th host's,
owner-adjudication pending). All other class tallies unchanged. All
adoption-pending; class 8785 remains UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the reproduced k524-end state (7,432 rows) from the third
log's pins, continuing:

- k525-end 185ffb621ab83009ed28db89b8e6ab5d4dbb963e6d3c0d13820db7d57c30a483 (7,433 rows)
- k526-end 6d544016930102d60f7ffd9f4a068bb8fabb907fac2f5e5103edc0c7b85f7d18 (7,434)
- k527-end bcbe343a24a550008da453e3544d12837cbce7c6d64a05c629959026cd4cbcd1 (7,435)
- **k528-end c1b938f3992989761e60bf7de7edfe3dfbc25fd5cc92b1e2ddabfe459a0c3bc9 (7,436 rows)**

Chain rows appended this log (all adoption-pending, gate-node
counts):

```
s5verdict,1224979373522681856,9,5,2,6574619      (k525)
s5verdict,1224979373522681856,16385,5,2,6146971 (k526)
s5verdict,1224979098653163520,262145,5,2,3162294 (k527)
s5verdict,1224979098644779008,262145,5,2,6008849 (k528)
```

## Next worklist entries (probe_order 215..218, class 8785)

Taken from this host's machine-regenerated worklist 202992f5: 215 =
s5 312457 `1224979098644774914:262145` legal 90, 216 = s5 312495
`1224979373522681856:32769` legal 89, 217 = s5 312536
`1224979098661552128:262145` legal 87, 218 = s5 312599
`1224979098644783104:262145` legal 90 (all class 8785,
class_unknown_now 51, closure_first 16, closure_third 104).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged). 19 roots, two-stone root
  {60,27}, third moves {100,108}, and all closure classes (16930,
  23964, 8811, 2634, 8785 included) remain UNKNOWN at all times; no
  verdict consumed.
- All k525..k528 rows are adoption-pending scratch; no verdict
  adopted, no class flipped. No WIN rows this session (16 rows,
  k513..k528, all LOSS(2)). WIN-row adjudication (k444, k487, k489,
  k490, k492, k496 etc.) remains with the chain owner.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All 4 rows closed under the 15M cap on both implementations; no
  cutoff rows, no 30M escalation.
- This host has no access to the owner's computer; everything was
  rebuilt from published bytes only.
