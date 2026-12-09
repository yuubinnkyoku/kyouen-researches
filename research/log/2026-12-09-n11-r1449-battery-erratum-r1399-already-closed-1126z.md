# n11 erratum + r1449-only third-60M battery prereg (BEFORE launch)

Published 2026-12-09 ~11:26Z, BEFORE the r1449 battery launch and
BEFORE the r5964 battery relaunch. Same push as the 14165/14170
reclaim claim.

## Erratum 1: r1399 was already closed (prereg 20480378 and the 5160 closeout preverify both missed it)

The 10:50Z r1399+r1449 prereg (20480378) and the 5160 closeout
preverify (fb0eed93, 10:21Z) both listed r1399 as one of class 5160's
"two two-impl-open rows". That is wrong for r1399:

- r1399 was closed on **2026-12-08** by the 224th host kit
  (`research/experiments/n11-third60m-battery-r1399-two-hundred-twenty-fourth-host/`,
  commit baf9aa52): third **LOSS(2) @ 31,336,736 @ 60M**, A/B pair
  node-identical (walls 383.49/330.89), clean, quads=95670,
  ttOverwrites=27,142,432, memoPower=22.
- Independently re-parsed second-host
  (`research/experiments/n11-224th-kit-reparse-20261208/`):
  REPARSE_BAD=0, 11/11 pins byte-exact, pair node-identity and
  two-impl agreement with the gate LOSS(2) @25,884,778 @30M re-derived.
- The 5160 closeout preverify's S5 statement "2 two-impl-open rows:
  r1399 and r1449" should read "**1 two-impl-open row: r1449 only**;
  r1399 is closed two-impl (gate LOSS(2) @30M + third LOSS(2) @60M,
  224th kit)". The preverify's other checks (174 OK / 0 BAD) are
  unaffected: they verify lane-internal consistency, and the lane's
  own r1399 third @30M runlimit record is correct as an in-lane fact.

Consequence: the r1399 side of the 10:50 battery was redundant. It
ran 29 min wall with only 28.8s CPU (see Erratum 2) and produced zero
output before the ~11:22Z env reset killed it. No data loss, no
verdict lines written. The battery is superseded by this r1449-only
battery.

## Erratum 2 (operational): nice -n 19 starves batteries on this 1-core sandbox

Measured this session: the sandbox cgroup caps CPU at **1 core**
(`cpu.max 100000 100000`; /proc/stat sampling ~1.06 cores busy).
With two lane gate processes at normal priority saturating the core,
a `nice -n 19` battery node process receives ~1.6% CPU (r1399 A:
28.8s CPU in 29 min; projected ~20 h to complete). The earlier
batteries (r5931/r5952/r5950/r5961) completed because their scripts
do NOT use nice. All battery scripts in this push have nice removed;
all heavy processes (2 lane drivers + 2 batteries) run at normal
priority and share the single core (~25% each). The user-side
guideline of ~4-way parallelism is respected as process count; the
core count is an environment fact, now recorded.

## r1449-only third-60M battery (prereg)

- Target: `r1449` (class 5160, 167th lane), key
  `1747396724139229184:65536`, legal 102, stones 5. Class 5160's
  ONLY two-impl-open row after the erratum.
- Measured state (5160 lane raws): gate 15M 4/4 INDET -> gate 30M 4/4
  node-exact **WIN(1) @ 26,964,405** (`r1449.done` =
  `1 26964405 30000000`); third A @30M `runlimit:cap` (visited
  15,310,523, wall 85.55s, ttOverwrites=25,805,688;
  `r1449.third.done` = `0 30000001 30000000 indef`; no B runs).
- Battery: `scripts/third60m_r1449.sh` (published in this push,
  BEFORE launch): pinned third_impl.js (08ea958f...) pair A/B at the
  **60M cap**, no nice, resume-safe, reset-safe, deadline-guarded.
- Prediction (preregistered): if the third decides at 60M: **WIN(1)**,
  A/B pair node-identical on fields 1-8,10- (walls excluded),
  two-impl agreement with the gate's WIN(1). Same 30M runlimit
  signature as r1016/r5919/r5931/r5952/r5796/r1399, all of which
  resolved at 60M (r1399: LOSS(2) @31,336,736). A LOSS(2) or A/B
  mismatch would be a machine-detectable anomaly to report as-is.
  If runlimit again at 60M: indef-100M escalation candidate
  (r5950/r5961 precedent).

## r5964 battery relaunch (script corrected, same prereg a3f1dac6)

The r5964 third-60M battery (prereg a3f1dac6, launched 11:17:32Z) died
in the same ~11:22Z env reset with zero output. The published script
is corrected in this push (nice removed; everything else identical,
same key 1152921504606847008:68719542274, legal 104, 60M A/B pair,
same predictions: LOSS(2) pair-identical if decisive) and relaunched
after this push. No output existed before the death, so nothing is
invalidated.

11x11 empty board UNKNOWN. Verdicts NOT consumed; rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
