# n11 r5965 third-60M battery prereg (BEFORE launch)

Published 2026-12-09 ~11:45Z, BEFORE the battery launch. Staged by
the same session that owns the 14170 lane driver (reclaim b9642804,
re-relaunch b5f22cac).

## Target

- Row `r5965` (class 14170, 178th lane), key
  `1152921504606847008:68736253954`, legal 104, stones 5.
- Worklist row `5965,483952,...` — key unique to this row in the
  pinned worklist (sha 202992f5434aeeaa...); no dup partner.

## Measured state (14170 lane raws, primary)

- gate 15M: 4/4 node-exact INDET (`104,0,15000000,0,15000000`)
- gate 30M: 4/4 node-exact **WIN(1) @ 25,162,746**
  (`r5965.done` = `1 25162746 30000000`, decided 11:37:38Z)
- third A 15M: `runlimit:cap` (visited 7,396,857, wall 152.91s,
  ttOverwrites=10,805,687)
- third A 30M: `runlimit:cap` (visited 14,762,384, wall 193.60s,
  ttOverwrites=25,805,690)
- `r5965.third.done` = `0 30000001 30000000 indef`; no B runs
- Net: **two-impl-open** (gate-decided WIN(1), third INDET at 30M)

## Battery

`scripts/third60m_r5965.sh` (published in this prereg, before
launch): pinned third_impl.js (fleet sha `08ea958f...`) pair A/B at
the **60M cap**, no nice (1-core cgroup constraint, see erratum
b5f22cac), resume-safe, reset-safe, deadline-guarded. Same 30M
runlimit signature as r1016/r5919/r5931/r5952/r5796/r1399/r1449/
r5964, all of which resolved at the 60M cap.

## Predictions (preregistered before launch)

1. If the third decides at 60M: **WIN(1)**, A/B pair node-identical
   on fields 1-8,10- (walls excluded), two-impl agreement with the
   gate's WIN(1). A LOSS(2) or A/B mismatch would be a
   machine-detectable anomaly to report as-is.
2. If the third again hits `runlimit:cap` at 60M: the row stays
   two-impl-open and becomes an indef-100M escalation candidate
   (r5950/r5961 precedent).
3. Either way the verdict is NOT consumed; adoption-pending scratch;
   11x11 empty board remains UNKNOWN; WIN/LOSS adjudication is
   chain-owner only.
