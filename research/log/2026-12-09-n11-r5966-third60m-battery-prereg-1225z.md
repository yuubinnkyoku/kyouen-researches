# n11 r5966 third-60M battery prereg (BEFORE launch)

Published 2026-12-09 ~12:25Z, BEFORE the battery launch. Staged by
the same session that owns the 14170 lane driver (reclaims b9642804 +
b5f22cac).

## Target

- Row `r5966` (class 14170, 178th lane), key
  `1152921504606847008:68753031170`, legal 97, stones 5.
- Worklist row `5966,483957,...` — key unique to this row in the
  pinned worklist (sha 202992f5434aeeaa...); no dup partner.

## Measured state (14170 lane raws, primary)

- gate 15M: 4/4 node-exact INDET (`97,0,15000000,0,15000000`)
- gate 30M: 4/4 node-exact **LOSS(2) @ 27,783,895**
  (`r5966.done` = `2 27783895 30000000`, decided 12:04:41Z)
- third A 15M: `runlimit:cap` (visited 7,586,913, wall 92.01s,
  ttOverwrites=10,805,685)
- third A 30M: `runlimit:cap` (visited 15,147,662, wall 192.70s,
  ttOverwrites=25,805,688)
- `r5966.third.done` = `0 30000001 30000000 indef`; no B runs
- Net: **two-impl-open** (gate-decided LOSS(2), third INDET at 30M)

## Battery

`scripts/third60m_r5966.sh` (published in this prereg, before
launch): pinned third_impl.js (fleet sha `08ea958f...`) pair A/B at
the **60M cap**, no nice (1-core cgroup constraint, erratum
b5f22cac), resume-safe, reset-safe, deadline-guarded. Same 30M
runlimit signature as r1016/r5919/r5931/r5952/r5796/r1399/r1449/
r5964/r5965/r5840, all of which resolved at the 60M cap.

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

## Concurrent dup confirmations (same push)

r5844==r5791 and r5967==r5910 both CONFIRMED byte-exact this session
(see `research/log/2026-12-09-n11-dup-confirmed-r5844-r5791-r5967-r5910-1222z.md`).
