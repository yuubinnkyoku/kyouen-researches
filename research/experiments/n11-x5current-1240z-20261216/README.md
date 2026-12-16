# n11 X5 current snapshot: post-b33 forward-side obligation set re-derived at 12:33Z (1155z, 2026-12-16)

X5-style re-derivation of the post-b33 pin-horizon forward-side
obligation set from a fresh whole-mount marker walk at
2026-12-16T12:33Z (6,785 marker lines), after a period of active
parallel lanes. Derivation logic follows the published
x5_empty_closeout.py (0910z r26286 battery kit); the forward-side
criterion is unchanged (an open far row is an unmeasured dup member
with a LARGER id than the min measured id of its key group, r1717
mechanism).

## Finding: the forward-side open set, EMPTY at 09:30Z, has 4 new qualifying groups

All four were born from the in-flight 223rd class-10237 lane
(1105z launch, rows 3060-3115): its newly measured rows have
unmeasured dup partners with larger ids. Same-cap qualifying @15M,
zero exclusions:

| far row | class | key | legal | partner (10237 lane) | partner gate pin @15M | partner third pin @15M |
|---------|-------|-----|-------|----------------------|----------------------|------------------------|
| r4772 | 12914 | 1152921504607445024:0 | 78 | r3073 | 2 @2,846,165 | 2 @3,234,635 pair-identical |
| r11063 | 6475 | 1152921504607444992:128 | 82 | r3064 | 2 @2,073,229 | 2 @2,331,248 pair-identical |
| r12981 | 7305 | 1152921779485351936:0 | 90 | r3065 | 2 @3,180,906 | 2 @3,668,036 pair-identical |
| r17433 | 9435 | 1152921504607444992:262144 | 92 | r3067 | 2 @3,184,828 | 2 @3,637,048 pair-identical |

Any future measurement of r4772/r11063/r12981/r17433 must reproduce
the partner gate and third values node-exactly (r1717 mechanism,
213th-kit precedent). The 10237 lane is still IN FLIGHT (~17/56
rows at walk time), so further obligations may be born as it
completes; this snapshot is the 12:33Z state, not a closeout.

## Walk diff vs the published 0930z walk (0910z kit, sha256 59f37e45...)

+95 new markers, 0 gone, fully attributed by directory:
- _n11-184th-class8816-lane/output: +42 (1100z launch)
- _n11-223rd-class10237-lane/output: +35 (1105z launch)
- _n11-175th-class4725-lane/output: +7 (1200z resume)
- _n11-221st-class6239-lane/output: +6 (1200z resume)
- _n11-222nd-class8247-lane/output: +1 (1150z resume, r2596)
- _n11-185th-indefesc-third-1155z-20261216-bank/output: +4
  (this session's battery esc.done variants; the four
  r*.third.esc.done files do not match the std/third/esc walk
  patterns and are counted as variants, disclosed)

Structural invariants verified: worklist sha256 pin 202992f5...,
63,758 rows, 3,597 dup groups, r634/r2026 groups still closed,
r26286 measured. Walk shape: std 3,483 / third 3,279 / esc 13 /
variant 10 (4 new from this session's battery + 6 pre-existing).

## Verification

scripts/x5current_1240z.py: X5CURRENT1240Z_OK checks=28 BAD=0,
3 runs byte-identical (sha256 c773665a...), rc=0. The walk index
(evidence/walk-index-1240z.txt, 341,684 bytes, sha256
c0de406ca0ff524d854341c7aa0d6cbed78ee676c938c4a781059b2ab73df5a5)
was regenerated with `find . -name "r*.done" -type f | sort` over
the knowledge mount and is the primary snapshot evidence (the
mount keeps changing as lanes progress; the file pins the 12:33Z
state). The 0930z baseline walk was fetched from the published
0910z kit and staged byte-identically (sha256 59f37e45... match).

## Epistemic state

- Verdicts are NOT consumed; rows remain adoption-pending scratch;
  WIN/LOSS adjudication is chain-owner-only.
- result=1/2 is a per-row engine result, not a board verdict.
- **The 11x11 empty board remains UNKNOWN.**
- check.py/build.py not run (no repo checkout; standing disclosure).
