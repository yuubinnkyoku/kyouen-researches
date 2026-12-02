# n11 67th host FIFTH LOG (final): k529..k532 class-8785 LOSS scratches (worklist probe_order 215..218, all 4 LOSS, gate 4/4 + third pairs, two-impl agree, no cutoffs)

Follow-up to the 67th-host fourth log (commit 122f56f6). Same session,
same environment (no reset throughout all five logs): zig 0.13.0
d45312e6, gate trio 154f3b7a, gate_runner 9e483210, third_impl 08ea958f;
k18 calibration trusted (04975a19, 4/4). Chain and worklist
reproduction state as published in the first log (k512-end c4dd1f46...,
worklist 202992f5...).

Standard 11x11 empty board: **UNKNOWN**. Nothing in this log adopts a
verdict, flips a class status, or claims a board outcome. All new
rows are adoption-pending scratch; node counts are df-pn bookkeeping
only.

## New measurements: worklist probe_order 215..218 (k529..k532)

Same protocol (gate 4 fresh-cold passes at 15M + third_impl.js pair
cap 15M wallcap 260 memo-power 22; third re-derives legal and
fail-closes on mismatch). All 4 rows: gate 4/4 node-exact, third
pair node-identical, legal derived == advisory, third tt clean,
quads=95670, no truncation, no 15M-cap INDET. Keys taken from this
host's machine-regenerated worklist 202992f5.

| row | wl order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|----------|-----------|-------|-------|---------|------------------------------|-------------------------------|---------|
| k529 | 215 | 1224979098644774914:262145 (s5 312457) | 90 | 8785 | **LOSS(2)** | 8,192,164 | 9,904,985 / 9,904,985 | 3365f962 |
| k530 | 216 | 1224979373522681856:32769 (s5 312495) | 89 | 8785 | **LOSS(2)** | 3,192,514 | 3,655,647 / 3,655,647 | 50bb1919 |
| k531 | 217 | 1224979098661552128:262145 (s5 312536) | 87 | 8785 | **LOSS(2)** | 2,761,769 | 3,140,707 / 3,140,707 | e6f16370 |
| k532 | 218 | 1224979098644783104:262145 (s5 312599) | 90 | 8785 | **LOSS(2)** | 3,029,748 | 3,472,393 / 3,472,393 | 3ecbae5e |

Gate raw sha notes (10-hex prefixes, wall_s-only straddles): k529
ece0c454fd x3 + 2ad8526b26 x1 (wall_s 18/17, session max); k530
0afc5e4661 x4 (wall_s 6 x4, fully byte-identical); k531 85e7f686f0
x3 + 787eed9571 x1 (wall_s 6/5); k532 9f74335dc0 x4 (wall_s 6 x4,
fully byte-identical). Third tt clean (ttOverwrites 5,710,684 /
167,295 / 57,251 / 118,308; third wall k529 32.72/32.53, k530
11.80/12.34, k531 10.62/10.30, k532 11.87/12.50).

Note: the shared-lo family 1224979373522681856 now has five measured
distinct-hi keys (k521 hi 5, k522 hi 8193, k525 hi 9, k526 hi 16385,
k530 hi 32769), all LOSS(2) - each an independent canonical key.

## Session summary (67th host, five logs)

- 20 rows k513..k532 measured this session, **all LOSS(2)**, each with
  gate 4/4 fresh-cold node-exact passes + third_impl node-identical
  pair, legal re-derivation agreement, tt clean, no cutoffs, no
  30M escalation.
- Chain: k314-end rebuilt one-shot (12th independent reconstruction),
  k315..k512 ladder with 13 published pins byte-exact, k512-end
  c4dd1f46... reproduced; this session's hypothetical extension pins
  run k513-end 3794f761... through k532-end below. All owner-pending.
- Worklist regeneration reproduced byte-exact (11th host); all
  session keys machine-obtained from this host's own worklist.
- Measured scratch tally after this log: class 8785 **39 LOSS vs 1
  WIN** (k494..k532; the WIN row k496 is the 65th host's,
  owner-adjudication pending). Other class tallies unchanged (16930
  21L/4W, 23964 49L/1W, 8811 51L/1W, 2634 41L/5W). All
  adoption-pending; class 8785 remains UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the reproduced k528-end state (7,436 rows) from the fourth
log's pins, continuing:

- k529-end a42c8ff85524592b941fdf40a4434dcea979c1b1ac3b099144ea08fb25f1105e (7,437 rows)
- k530-end b2c86e228afb2493a39ed18021b84bed16cb55edd4984ea7b4731551be1d1d0b (7,438)
- k531-end 5cf528b0f1b626700680db584cde51a6c26fb7e68c9ddf6741667316515e911a (7,439)
- **k532-end e024582ac17db8d0293981a52dbab517cf701ab5e120790be3421a5d3ed0454e (7,440 rows)**

Chain rows appended this log (all adoption-pending, gate-node
counts):

```
s5verdict,1224979098644774914,262145,5,2,8192164 (k529)
s5verdict,1224979373522681856,32769,5,2,3192514 (k530)
s5verdict,1224979098661552128,262145,5,2,2761769 (k531)
s5verdict,1224979098644783104,262145,5,2,3029748 (k532)
```

## Next worklist entries (probe_order 219..222, class 8785)

Taken from this host's machine-regenerated worklist 202992f5: 219 =
s5 312620 `1224979098644774916:262145` legal 92, 220 = s5 312670
`1224979373522681856:33` legal 89, 221 = s5 312687
`1224979373522681856:65537` legal 84, 222 = s5 312723
`1224979098678329344:262145` legal 87 (all class 8785,
class_unknown_now 51, closure_first 16, closure_third 104).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged). 19 roots, two-stone root
  {60,27}, third moves {100,108}, and all closure classes (16930,
  23964, 8811, 2634, 8785 included) remain UNKNOWN at all times; no
  verdict consumed.
- All k529..k532 rows are adoption-pending scratch; no verdict
  adopted, no class flipped. No WIN rows this session (20 rows,
  k513..k532, all LOSS(2)). WIN-row adjudication (k444, k487, k489,
  k490, k492, k496 etc.) remains with the chain owner.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All 4 rows closed under the 15M cap on both implementations; no
  cutoff rows, no 30M escalation.
- This host has no access to the owner's computer; everything was
  rebuilt from published bytes only.
