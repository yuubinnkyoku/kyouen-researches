# n11 r5964 third-60M battery prereg (BEFORE launch)

Published 2026-12-09 ~11:19Z, BEFORE the battery launch. Staged by the
~11:18Z session (the 14170 lane's chain owner died ~10:20Z; this
session reclaimed it at b9642804 and is running it).

## Target

- Row `r5964` (class 14170, 178th lane), key
  `1152921504606847008:68719542274`, legal 104, stones 5.
- Dupkey partner `r5853` (class 14165, 176th lane) shares the key
  (worklist rows `5853,483946,...` / `5964,483946,...`; key unique to
  these two rows in the pinned worklist sha 202992f5434aeeaa...).
- Reverse prereg 41902921 (published 11:16Z, before the 14165 driver
  reaches r5853) predicts r5853 reproduces r5964's in-lane values
  byte-exact.

## Measured state (primary raws, 14170 lane)

- gate 15M: 4/4 node-exact INDET (`104,0,15000000,0,15000000`)
- gate 30M: 4/4 node-exact **LOSS(2) @ 28,217,209**
  (`r5964.done` = `2 28217209 30000000`, decided 11:09:08Z)
- third A 15M: `runlimit:cap` (field6=0, nodes 15000001, visited
  7,536,422, wall 125.60s, ttOverwrites=10,805,688)
- third A 30M: `runlimit:cap` (field6=0, nodes 30000001, visited
  14,942,236, wall 210.99s, ttOverwrites=25,805,688)
- `r5964.third.done` = `0 30000001 30000000 indef`; no B runs
- Net: **two-impl-open** (gate-decided LOSS(2), third INDET at 30M)

## Battery

`scripts/third60m_r5964.sh` (published in this prereg, before launch):
re-runs the pinned third_impl.js (fleet sha
`08ea958ff59c3234...`) pair A/B (independent runs) at the **60M cap**
on the key, following the r5931/r5952 (89859915/616fb772) and
236th/237th precedents. Resume-safe, reset-safe, deadline-guarded,
nice -n 19. Same 30M runlimit signature as r1016/r5919/r5931/r5952/
r5796, all of which resolved at the 60M cap.

## Predictions (preregistered before launch)

1. If the third decides at 60M: **LOSS(2)**, A/B pair node-identical
   on fields 1-8,10- (walls excluded), consistent with the gate's
   LOSS(2) (two-impl agreement). A WIN(1) or any A/B mismatch would be
   a machine-detectable anomaly to report as-is.
2. If the third again hits `runlimit:cap` at 60M: the row stays
   two-impl-open and becomes an indef-100M escalation candidate
   (r5950/r5961 precedent).
3. Either way the row's verdict is NOT consumed; adoption-pending
   scratch; 11x11 empty board remains UNKNOWN; WIN/LOSS adjudication
   is chain-owner only.

## Consequence on a decisive LOSS(2) pair

The key's third side closes for BOTH r5964 and r5853 (same key).
r5964 becomes closed two-impl (gate LOSS(2) @28,217,209 @30M 4/4 +
third LOSS(2) @60M pair-identical). r5853's own closure additionally
requires its in-lane gate reproduction (reverse prereg 41902921) when
the 14165 driver reaches it; the battery result does not bypass that
check.
