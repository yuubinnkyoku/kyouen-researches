# n11 66th host FOURTH LOG: k509..k512 class-8785 LOSS scratches (worklist probe_order 195..198, all 4 LOSS, gate 4/4 + third pairs, two-impl agree, no cutoffs) + wl199..202 machine-obtained

Follow-up to the 66th-host third log (commit 7944cbac). Same
session, same environment (no reset): zig 0.13.0 d45312e6, gate trio
154f3b7a, gate_runner 9e483210, third_impl 08ea958f; k18
calibration trusted (04975a19, 4/4).

Standard 11x11 empty board: **UNKNOWN**. Nothing in this log adopts a
verdict, flips a class status, or claims a board outcome. All new
rows are adoption-pending scratch; node counts are df-pn bookkeeping
only.

## New measurements: worklist probe_order 195..198 (k509..k512)

Same protocol (gate 4 fresh-cold passes at 15M + third_impl pair cap
15M wallcap 260 memo-power 22; third re-derives legal and
fail-closes on mismatch). All 4 rows: gate 4/4 node-exact, third
pair node-identical, legal derived == advisory, third tt clean,
quads=95670, no truncation, no 15M-cap INDET. Keys taken from this
host's machine-regenerated worklist 202992f5.

| row | wl order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|----------|-----------|-------|-------|---------|------------------------------|-------------------------------|---------|
| k509 | 195 | 1224979373522747392:1 (s5 273610) | 84 | 8785 | **LOSS(2)** | 4,189,507 | 4,765,406 / 4,765,406 | 33b72994 |
| k510 | 196 | 1224979373526876160:1 (s5 276382) | 91 | 8785 | **LOSS(2)** | 3,248,667 | 3,719,141 / 3,719,141 | 0c33faad |
| k511 | 197 | 1224979373531070464:1 (s5 279713) | 88 | 8785 | **LOSS(2)** | 3,820,746 | 4,418,875 / 4,418,875 | 4f084116 |
| k512 | 198 | 1224979373556236288:1 (s5 285590) | 85 | 8785 | **LOSS(2)** | 2,277,181 | 2,596,897 / 2,596,897 | 1c48ef7c |

Gate raw sha notes (10-hex prefixes, wall_s-only straddles): k509
ff14556e2e x2 + 2c9f9fc53e x2 (wall_s 8/8/9/9); k510 990df6f686 +
2f7d5b2f59 x3 (wall_s 7/6/6/6); k511 1a84a004a5 x4 (wall_s 8 x4,
fully byte-identical); k512 ed8db801b5 + e2b2cff95d x3 (wall_s
5/4/4/4). Third tt clean (ttOverwrites 763,081 / 192,275 / 518,626 /
12,459; third wall k509 16.27/16.15, k510 12.67/12.52, k511
15.30/14.67, k512 8.72/8.74).

Measured scratch tally after this log: class 8785 **19 LOSS vs 1
WIN** (k494..k512; the WIN row k496 is the 65th host's,
owner-adjudication pending). All other class tallies unchanged. All
adoption-pending; class 8785 remains UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the reproduced k496-end state (7,404 rows); k497..k508
pins as published in the earlier 66th-host logs, continuing:

- k509-end aad2fd1487eb60915d7846985c1841b6eb744a1a10b617e5795b565164c9ca37 (7,417 rows)
- k510-end c9a7bc0355bd4ca8513e2e83d930a17f19a1604f77cb6391d448c32f6528fba5 (7,418)
- k511-end 00f485da1cc294d9539b74e9f739b0a04f5846e67c06cddb570fe23195daab2c (7,419)
- **k512-end c4dd1f46e87443f7a0fb98de4d9e6027af99be538aa25a800289dd246c1e12d3 (7,420 rows)**

Chain rows appended this log (all adoption-pending, gate-node
counts):

```
s5verdict,1224979373522747392,1,5,2,4189507      (k509)
s5verdict,1224979373526876160,1,5,2,3248667      (k510)
s5verdict,1224979373531070464,1,5,2,3820746      (k511)
s5verdict,1224979373556236288,1,5,2,2277181      (k512)
```

## Next worklist entries (probe_order 199..202, class 8785)

Taken from this host's machine-regenerated worklist 202992f5: 199 =
s5 290848 `1224979382112616448:1` legal 90, 200 = s5 295771
`1224979407882420224:1` legal 90, 201 = s5 298083
`1224979442242158592:1` legal 86, 202 = s5 300236
`1224979510961635328:1` legal 89 (all class 8785,
class_unknown_now 51, closure_first 16, closure_third 104).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- All k509..k512 rows are adoption-pending scratch; no verdict
  adopted, no class flipped. No WIN rows this session (16 rows,
  k497..k512, all LOSS(2)).
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All 4 rows closed under the 15M cap on both implementations; no
  cutoff rows, no 30M escalation.
- This host has no access to the owner's computer; everything was
  rebuilt from published bytes only.
