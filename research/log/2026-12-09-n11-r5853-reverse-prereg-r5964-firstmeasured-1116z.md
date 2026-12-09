# n11 reverse prereg: r5853 (14165) must reproduce r5964's measured values (first-measured side)

Published 2026-12-09 ~11:16Z, BEFORE the 14165 driver reaches r5853
(driver at r5840 as of 11:15:52Z; r5853 is the queue's last row,
~13 rows ahead). This is the reverse direction of the third-party
dup-partner prereg aab72372 (14170 remaining-queue, published 09:35Z,
which predicted r5964 from r5853's worklist facts before either side
was measured).

## Pair identity (pinned worklist, sha 202992f5434aeeaa...)

- `5853,483946,1152921504606847008,68719542274,104,14165,58,5,80,2`
- `5964,483946,1152921504606847008,68719542274,104,14170,58,5,100,2`
- Same key `1152921504606847008:68719542274`, legal 104, stones 5.
  Same worklist, unique to these two rows (no other partner).

## First-measured side: r5964 (14170 lane, primary raws, 11:14Z)

- gate 15M: 4/4 node-exact INDET,
  `replay,0,5,104,0,15000000,0,15000000,115,...` (fields 4-8
  `104,0,15000000,0,15000000`)
- gate 30M: 4/4 node-exact **LOSS(2) @ 28,217,209**,
  fields 4-8 `104,0,30000000,2,28217209`; `r5964.done` =
  `2 28217209 30000000` (decided 11:09:08Z)
- third A 15M: `runlimit:cap`, field6=0, nodes 15000001, visited
  7536422, quads=95670, ttOverwrites=10805688, memoPower=22
- third A 30M: `runlimit:cap`, field6=0, nodes 30000001, visited
  14942236, quads=95670, ttOverwrites=25805688, memoPower=22
- `r5964.third.done` = `0 30000001 30000000 indef`
- No third B files (A never decisive in-lane; driver only runs B on
  a decisive A)
- Net status: **gate-decided LOSS(2), third INDET at 30M →
  two-impl-open**

## Prediction for r5853 (14165 lane, same pinned engines, same key)

The gate engine and third_impl.js are the fleet-pinned deterministic
binaries (36542394eb3f7ab0... / 08ea958f...), so byte-exact
reproduction is expected:

1. gate 15M: 4/4 node-exact INDET, fields 4-8
   `104,0,15000000,0,15000000`
2. gate 30M: 4/4 node-exact, fields 4-8 `104,0,30000000,2,28217209`;
   `r5853.done` = `2 28217209 30000000` **byte-exact**
3. third A 15M: node-identical to r5964's on fields 1-8,10- modulo
   the row label (field 2 `5853`): field6=0, nodes 15000001, visited
   7536422, quads=95670, ttOverwrites=10805688, memoPower=22,
   status `runlimit:cap`
4. third A 30M: field6=0, nodes 30000001, visited 14942236,
   quads=95670, ttOverwrites=25805688, memoPower=22, `runlimit:cap`
5. `r5853.third.done` = `0 30000001 30000000 indef`; no third B files
6. Net: r5853 also **gate-decided LOSS(2), third INDET →
   two-impl-open**, identical to r5964

Any deviation (different verdict, different node count, pair
mismatch) is a machine-detectable engine/cache anomaly and must be
reported as such, not silently re-run.

## Consequence on confirmation

Both rows then share one two-impl-open state on the same key. A single
third-60M battery on key `1152921504606847008:68719542274` (legal 104)
would close both rows at once; its prereg will be published separately
BEFORE launch, per repo policy. No verdict is consumed by this prereg;
11x11 remains UNKNOWN; WIN/LOSS adjudication is chain-owner only.
