# n11 67th host THIRD LOG: k521..k524 class-8785 LOSS scratches (worklist probe_order 207..210, all 4 LOSS, gate 4/4 + third pairs, two-impl agree, no cutoffs)

Follow-up to the 67th-host second log (commit 1a67e227). Same session,
same environment (no reset): zig 0.13.0 d45312e6, gate trio 154f3b7a,
gate_runner 9e483210, third_impl 08ea958f; k18 calibration trusted
(04975a19, 4/4). Chain and worklist reproduction state as published
in the first log (k512-end c4dd1f46..., worklist 202992f5...).

Standard 11x11 empty board: **UNKNOWN**. Nothing in this log adopts a
verdict, flips a class status, or claims a board outcome. All new
rows are adoption-pending scratch; node counts are df-pn bookkeeping
only.

## New measurements: worklist probe_order 207..210 (k521..k524)

Same protocol (gate 4 fresh-cold passes at 15M + third_impl.js pair
cap 15M wallcap 260 memo-power 22; third re-derives legal and
fail-closes on mismatch). All 4 rows: gate 4/4 node-exact, third
pair node-identical, legal derived == advisory, third tt clean,
quads=95670, no truncation, no 15M-cap INDET. Keys taken from this
host's machine-regenerated worklist 202992f5. This battery reaches
keys with hi != 1 (hi 5 / 8193 / 262145); both implementations
derive legal from the raw mask and agree on all four.

| row | wl order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|----------|-----------|-------|-------|---------|------------------------------|-------------------------------|---------|
| k521 | 207 | 1224979373522681856:5 (s5 312063) | 90 | 8785 | **LOSS(2)** | 5,094,344 | 5,922,011 / 5,922,011 | 127bf71e |
| k522 | 208 | 1224979373522681856:8193 (s5 312103) | 91 | 8785 | **LOSS(2)** | 3,432,741 | 3,938,661 / 3,938,661 | 6ce9d7e6 |
| k523 | 209 | 1224979098644776960:262145 (s5 312210) | 92 | 8785 | **LOSS(2)** | 3,801,379 | 4,393,084 / 4,393,084 | ed3eb621 |
| k524 | 210 | 1224979098644774913:262145 (s5 312253) | 91 | 8785 | **LOSS(2)** | 3,258,665 | 3,726,034 / 3,726,034 | a98d7cda |

Gate raw sha notes (10-hex prefixes, wall_s-only straddles): k521
d7726f83ba x2 + 7da8a18741 x2 (wall_s 10/11); k522 405e37c097 x4
(wall_s 7 x4, fully byte-identical); k523 b95f351ff2 x3 + b71ee11914
x1 (wall_s 8/9); k524 f3a24db9f8 x3 + bf8c431ad8 x1 (wall_s 7/6).
Third tt clean (ttOverwrites 1,753,173 / 273,022 / 503,081 /
195,724; third wall k521 20.32/19.75, k522 13.13/13.25, k523
15.61/15.50, k524 12.85/12.83).

Note: k521/k522 share lo 1224979373522681856 with different hi (5 /
8193) - distinct canonical keys, both independently measured. The
66th host's k497 row is the same lo with hi 129 - also a distinct
key.

Measured scratch tally after this log: class 8785 **31 LOSS vs 1
WIN** (k494..k524; the WIN row k496 is the 65th host's,
owner-adjudication pending). All other class tallies unchanged. All
adoption-pending; class 8785 remains UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the reproduced k520-end state (7,428 rows) from the second
log's pins, continuing:

- k521-end 45ee55738fada405f81fbfb346d669a1719675258e5f96150d308faa6e74e88e (7,429 rows)
- k522-end cc3a1a197b9bf462f2354508ce706642ac247c26e33389ce43bb86cb9b15fe72 (7,430)
- k523-end 9047b7a703d52912e9e4c8aa71c0db8c59bd6a3864ac71374248c3b9186f1623 (7,431)
- **k524-end c69b4c10a0229e4fd0db2f23ce82ed82ead73cc3373a08635f8f5db4d3636136 (7,432 rows)**

Chain rows appended this log (all adoption-pending, gate-node
counts):

```
s5verdict,1224979373522681856,5,5,2,5094344      (k521)
s5verdict,1224979373522681856,8193,5,2,3432741  (k522)
s5verdict,1224979098644776960,262145,5,2,3801379 (k523)
s5verdict,1224979098644774913,262145,5,2,3258665 (k524)
```

## Next worklist entries (probe_order 211..214, class 8785)

Taken from this host's machine-regenerated worklist 202992f5: 211 =
s5 312295 `1224979373522681856:9` legal 84, 212 = s5 312334
`1224979373522681856:16385` legal 80, 213 = s5 312367
`1224979098653163520:262145` legal 88, 214 = s5 312426
`1224979098644779008:262145` legal 86 (all class 8785,
class_unknown_now 51, closure_first 16, closure_third 104).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged). 19 roots, two-stone root
  {60,27}, third moves {100,108}, and all closure classes (16930,
  23964, 8811, 2634, 8785 included) remain UNKNOWN at all times; no
  verdict consumed.
- All k521..k524 rows are adoption-pending scratch; no verdict
  adopted, no class flipped. No WIN rows this session so far (12
  rows, k513..k524, all LOSS(2)). WIN-row adjudication (k444, k487,
  k489, k490, k492, k496 etc.) remains with the chain owner.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All 4 rows closed under the 15M cap on both implementations; no
  cutoff rows, no 30M escalation.
- This host has no access to the owner's computer; everything was
  rebuilt from published bytes only.
