# n11 r5840 third-60M battery prereg (BEFORE launch)

Published 2026-12-09 ~11:50Z, BEFORE the battery launch. Staged by
the same session that owns the 14165 lane driver (reclaims b9642804 +
b5f22cac).

## Target

- Row `r5840` (class 14165, 176th lane), key
  `1152921504606847008:65542`, legal 110, stones 5.
- Worklist row `5840,483837,...` — key unique to this row in the
  pinned worklist (sha 202992f5434aeeaa...); no dup partner.

## Measured state (14165 lane raws, primary)

- gate 15M: 4/4 node-exact INDET (`110,0,15000000,0,15000000`)
- gate 30M: 4/4 node-exact **LOSS(2) @ 29,642,973**
  (`r5840.done` = `2 29642973 30000000`, decided 11:39:42Z)
- third A 15M: `runlimit:cap` (visited 7,491,016, wall 100.12s,
  ttOverwrites=10,805,685)
- third A 30M: `runlimit:cap` (visited 14,838,492, wall 194.08s,
  ttOverwrites=25,805,687)
- `r5840.third.done` = `0 30000001 30000000 indef`; no B runs
- Net: **two-impl-open** (gate-decided LOSS(2), third INDET at 30M)

## Battery

`scripts/third60m_r5840.sh` (published in this prereg, before
launch): pinned third_impl.js (fleet sha `08ea958f...`) pair A/B at
the **60M cap**, no nice (1-core cgroup constraint, erratum
b5f22cac), resume-safe, reset-safe, deadline-guarded. Same 30M
runlimit signature as r1016/r5919/r5931/r5952/r5796/r1399/r1449/
r5964/r5965, all of which resolved at the 60M cap.

## Predictions (preregistered before launch)

1. If the third decides at 60M: **LOSS(2)**, A/B pair node-identical
   on fields 1-8,10- (walls excluded), two-impl agreement with the
   gate's LOSS(2). A WIN(1) or A/B mismatch would be a
   machine-detectable anomaly to report as-is.
2. If the third again hits `runlimit:cap` at 60M: the row stays
   two-impl-open and becomes an indef-100M escalation candidate
   (r5950/r5961 precedent).
3. Either way the verdict is NOT consumed; adoption-pending scratch;
   11x11 empty board remains UNKNOWN; WIN/LOSS adjudication is
   chain-owner only.

## CPU disclosure

This is the 4th concurrent heavy process (14165 + 14170 lane
drivers, r5965 battery, this battery) on the 1-core sandbox; each
gets ~25%. Within the ~4-way parallelism guideline.
