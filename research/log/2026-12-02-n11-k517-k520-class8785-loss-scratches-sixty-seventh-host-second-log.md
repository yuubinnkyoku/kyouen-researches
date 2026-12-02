# n11 67th host SECOND LOG: k517..k520 class-8785 LOSS scratches (worklist probe_order 203..206, all 4 LOSS, gate 4/4 + third pairs, two-impl agree, no cutoffs)

Follow-up to the 67th-host first log (commit 82e0f609). Same session,
same environment (no reset): zig 0.13.0 d45312e6, gate trio 154f3b7a,
gate_runner 9e483210, third_impl 08ea958f; k18 calibration trusted
(04975a19, 4/4). Chain and worklist reproduction state as published
in the first log (k512-end c4dd1f46..., worklist 202992f5...).

Standard 11x11 empty board: **UNKNOWN**. Nothing in this log adopts a
verdict, flips a class status, or claims a board outcome. All new
rows are adoption-pending scratch; node counts are df-pn bookkeeping
only.

## New measurements: worklist probe_order 203..206 (k517..k520)

Same protocol (gate 4 fresh-cold passes at 15M + third_impl.js pair
cap 15M wallcap 260 memo-power 22; third re-derives legal and
fail-closes on mismatch). All 4 rows: gate 4/4 node-exact, third
pair node-identical, legal derived == advisory, third tt clean,
quads=95670, no truncation, no 15M-cap INDET. Keys taken from this
host's machine-regenerated worklist 202992f5.

| row | wl order | key lo:hi | legal | class | verdict | gate nodes (4/4 node-exact) | third pair expansion (r0/r1) | csv sha |
|-----|----------|-----------|-------|-------|---------|------------------------------|-------------------------------|---------|
| k517 | 203 | 1224996965708726272:1 (s5 302291) | 89 | 8785 | **LOSS(2)** | 1,497,324 | 1,686,035 / 1,686,035 | 0f1210ae |
| k518 | 204 | 1225014557894770688:1 (s5 304232) | 87 | 8785 | **LOSS(2)** | 2,919,341 | 3,334,595 / 3,334,595 | b5d9dbbe |
| k519 | 205 | 1225120111011037184:1 (s5 307676) | 88 | 8785 | **LOSS(2)** | 1,839,302 | 2,090,336 / 2,090,336 | 4cbbb972 |
| k520 | 206 | 1225260848499392512:1 (s5 309185) | 84 | 8785 | **LOSS(2)** | 6,775,556 | 7,810,736 / 7,810,736 | d14c2342 |

Gate raw sha notes (10-hex prefixes): k517 6f9292ad76 x4 (wall_s 3
x4, fully byte-identical); k518 422f7b5309 x4 (wall_s 6 x4); k519
063eca2dd6 x4 (wall_s 3 x4); k520 f7eec2dd97 x4 (wall_s 14 x4). No
wall_s straddles this battery. Third tt clean (ttOverwrites 307 /
92,947 / 1,739 / 3,616,820; third wall k517 5.90/5.88, k518
11.49/11.54, k519 7.15/7.01, k520 25.35/25.61).

Measured scratch tally after this log: class 8785 **27 LOSS vs 1
WIN** (k494..k520; the WIN row k496 is the 65th host's,
owner-adjudication pending). All other class tallies unchanged. All
adoption-pending; class 8785 remains UNKNOWN.

## Hypothetical chain extension pins (owner-pending)

Built on the reproduced k516-end state (7,424 rows) from the first
log's pins, continuing:

- k517-end ce4da753c96a1a19a4d92039658d5386851fbcd4158bee33c49748e955d32992 (7,425 rows)
- k518-end f14247dc3aed2b28bce8d34555e5834408b16ec0d79725faad223703eaa5df11 (7,426)
- k519-end 0bd9aadac57c8051f9398cd8f4eab082da78953705b1520489dc9d10aedc9b8c (7,427)
- **k520-end b86b673c53a4a40fc483334fae7d7a0727a827e6065c8e240473888fc3cf71a5 (7,428 rows)**

Chain rows appended this log (all adoption-pending, gate-node
counts):

```
s5verdict,1224996965708726272,1,5,2,1497324      (k517)
s5verdict,1225014557894770688,1,5,2,2919341      (k518)
s5verdict,1225120111011037184,1,5,2,1839302      (k519)
s5verdict,1225260848499392512,1,5,2,6775556      (k520)
```

## Next worklist entries (probe_order 207..210, class 8785)

Taken from this host's machine-regenerated worklist 202992f5: 207 =
s5 312063 `1224979373522681856:5` legal 90, 208 = s5 312103
`1224979373522681856:8193` legal 91, 209 = s5 312210
`1224979098644776960:262145` legal 92, 210 = s5 312253
`1224979098644774913:262145` legal 91 (all class 8785,
class_unknown_now 51, closure_first 16, closure_third 104). Note the
lane now reaches keys with hi != 1 (hi 5 / 8193 / 262145).

## Status guards

- 11x11 empty board: UNKNOWN (unchanged). 19 roots, two-stone root
  {60,27}, third moves {100,108}, and all closure classes (16930,
  23964, 8811, 2634, 8785 included) remain UNKNOWN at all times; no
  verdict consumed.
- All k517..k520 rows are adoption-pending scratch; no verdict
  adopted, no class flipped. No WIN rows this session so far (8 rows,
  k513..k520, all LOSS(2)). WIN-row adjudication (k444, k487, k489,
  k490, k492, k496 etc.) remains with the chain owner.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All 4 rows closed under the 15M cap on both implementations; no
  cutoff rows, no 30M escalation.
- This host has no access to the owner's computer; everything was
  rebuilt from published bytes only.
