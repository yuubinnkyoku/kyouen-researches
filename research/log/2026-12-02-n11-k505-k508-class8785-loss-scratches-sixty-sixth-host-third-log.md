# n11 66th host THIRD LOG: k505..k508 class-8785 LOSS scratches (worklist probe_order 191..194, all 4 LOSS, gate 4/4 + third pairs, two-impl agree, no cutoffs) + wl195..198 machine-obtained

Follow-up to the 66th-host second log (commit 4ca756b0). Same
session, same environment (no reset): zig 0.13.0 d45312e6, gate trio
154f3b7a, gate_runner 9e483210, third_impl 08ea958f; k18
calibration trusted (04975a19, 4/4).

Standard 11x11 empty board: **UNKNOWN**. Nothing in this log adopts a
verdict, flips a class status, or claims a board outcome. All new
rows are adoption-pending scratch; node counts are df-pn bookkeeping
only.

## New measurements: worklist probe_order 191..194 (k505..k508)

Same protocol (gate 4 fresh-cold passes at 15M + third_impl pair cap
15M wallcap 260 memo-power 22; third re-derives legal and
fail-closes on mismatch). All 4 rows: gate 4/4 node-exact, third
pair node-identical, legal derived == advisory, third tt clean,
quads=95670, no truncation, no 15M-cap INDET. Keys taken from this
host's machine-regenerated worklist 202992f5.

| row | wl order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|----------|-----------|-------|-------|---------|------------------------------|-------------------------------|---------|
| k505 | 191 | 1224979373522685952:1 (s5 259270) | 84 | 8785 | **LOSS(2)** | 7,674,538 | 8,839,717 / 8,839,717 | b13523cd |
| k506 | 192 | 1224979373522690048:1 (s5 263355) | 91 | 8785 | **LOSS(2)** | 2,973,001 | 3,407,936 / 3,407,936 | fa7ddef3 |
| k507 | 193 | 1224979373522698240:1 (s5 267293) | 82 | 8785 | **LOSS(2)** | 3,847,039 | 4,398,604 / 4,398,604 | 5b604bb6 |
| k508 | 194 | 1224979373522714624:1 (s5 271059) | 88 | 8785 | **LOSS(2)** | 4,280,650 | 4,923,476 / 4,923,476 | 4c5a1d92 |

Gate raw sha notes (10-hex prefixes, wall_s-only straddles): k505
d1d2d09d4c x2 + 69ce04d0da x2 (wall_s 17/17/16/16); k506 4b45b1e3a4
x4 (wall_s 6 x4, fully byte-identical); k507 279d0466ab +
1762ce83fb x3 (wall_s 7/8/8/8); k508 160ffe835e x4 (wall_s 9 x4).
Third tt clean (ttOverwrites 4,645,432 / 103,507 / 512,330 / 878,205;
third wall k505 28.42/28.37, k506 11.64/11.55, k507 14.53/14.88,
k508 17.57/17.25).

Measured scratch tally after this log: class 8785 **15 LOSS vs 1
WIN** (k494..k508; the WIN row k496 is the 65th host's,
owner-adjudication pending). All other class tallies unchanged. All
adoption-pending; class 8785 remains UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the reproduced k496-end state (7,404 rows); k497..k504
pins as published in the first/second logs, continuing:

- k505-end 36dc842e9c3f8248e196a26bfa3c8a5b585381d3767da2e54f89aba944a30411 (7,413 rows)
- k506-end 2e517531e4f454913fa8ca1c68e979a7a7c3ee0bd820d610050c37cc64b2091e (7,414)
- k507-end 26d661c7d51ccfb40c803e17285e30fecc6a610e4113ee7bc26aa1d48f894a87 (7,415)
- **k508-end 64c852075f9084608bdf0740d3cf2cb02c804d95640ef3d06376dc2c57eb1d22 (7,416 rows)**

Chain rows appended this log (all adoption-pending, gate-node
counts):

```
s5verdict,1224979373522685952,1,5,2,7674538      (k505)
s5verdict,1224979373522690048,1,5,2,2973001      (k506)
s5verdict,1224979373522698240,1,5,2,3847039      (k507)
s5verdict,1224979373522714624,1,5,2,4280650      (k508)
```

## Next worklist entries (probe_order 195..198, class 8785)

Taken from this host's machine-regenerated worklist 202992f5: 195 =
s5 273610 `1224979373522747392:1` legal 84, 196 = s5 276382
`1224979373526876160:1` legal 91, 197 = s5 279713
`1224979373531070464:1` legal 88, 198 = s5 285590
`1224979373556236288:1` legal 85 (all class 8785,
class_unknown_now 51, closure_first 16, closure_third 104).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- All k505..k508 rows are adoption-pending scratch; no verdict
  adopted, no class flipped. No WIN rows this session.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All 4 rows closed under the 15M cap on both implementations; no
  cutoff rows, no 30M escalation.
- This host has no access to the owner's computer; everything was
  rebuilt from published bytes only.
