# n11 r2558 dup-pin side-measurement claim (1230z session, addendum; 2026-12-14 ~13:30Z)

Session: 2026-12-14 long-term-lane session (1230z slot, fifth claim;
the r7026/r7027/r2464 side kits, the census kit, the lane4725
orphan-reclaim claim 2035e4d4 and the lane6239 launch claim 6214c086
are all complete/live). Claim published BEFORE any measurement
start, per the 0845z claim protocol.

## Scope claimed

**r2558==r1415 backward dup pin: early discharge by side
measurement of r2558.** The staged-but-unstarted class-8247 lane
(`_n11-222nd-class8247-lane`, staged 2026-12-13 08:30Z) documents
two backward pins; the measured one is r2558 = r1415 (class 5160,
key 1153485897669279744:0, legal 86, s5_index 193608 — identical in
the pinned worklist lines 2559/1416, verified both directions this
session). The partner r1415 was measured by the 167th-class5160
lane: gate 4/4 WIN(1) @4,318,696 @15M node-exact, third A/B pair
1 @5,010,375 @15M pair-identical (secondary 2,788,918, clean,
ttOverwrites 938,372, quads 95670, memoPower 22). r2558 is unmeasured
(class-8247 lane output dir empty). This claim discharges the pin
early: r2558 must reproduce r1415's node-exact values at the same
caps, BEFORE the lane runs (r2464 precedent, same session; the
lane's own future measurement then gets a third independent
confirmation, r2312 precedent).

Protocol (identical to the r7026/r7027/r2464 side kits):
- gate: 4 independent fresh-cold passes @15M, node-exact on replay
  fields 4-8, expected exactly `86,0,15000000,1,4318696`.
- third: pinned third_impl.js A/B pair @15M, node-identical on
  fields 1-8,10- (wallS excluded), expected result=1 nodes=5,010,375
  pair-identical, secondary 2,788,918, ttOverwrites=938,372, clean.
Any deviation (WIN/LOSS conflict or node mismatch) is reported as a
FINDING, never smoothed.

## Pre-start checks (machine-checked this session)

- worklist sha256 pin 202992f5... match; r2558 line 2559 and r1415
  line 1416 identical key/legal/s5_index (both directions).
- r1415 ledger re-read this session from the 167th-class5160 lane
  raws: r1415.done `1 4318696 15000000`; r1415.third.done
  `1 5010375 15000000 pair-identical`; gate pp1 replay line
  `replay,0,5,86,0,15000000,1,4318696,20,...`.
- bin/host_bin 36542394... and third/third_impl.js 08ea958f... pin
  match (re-verified at run time by the driver).
- No prior r2558 claim/kit on main (searched r2558; only the 8247
  staging README/log hits).
- CPU budget: lane4725 driver + lane6239 driver (2 processes, this
  session's claims) + this measurement (1 foreground, nice 19) = 3
  <= the ~4 guideline.
- Input: `r2558.input.csv` =
  `target,0,5,1153485897669279744,0,86,0,0,0,0,0`.
- Expected wall: ~3 minutes total.

## Epistemic state

Standard 11x11 empty board UNKNOWN. Per-row df-pn gate results only;
nodes are ledger counts, not distances; both rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication chain-owner
only. The 8247 lane's other pins (r2560==r2499 mutual unmeasured,
r2580==r3646 forward unmeasured) are NOT touched by this claim.
check.py/build.py not run (no repo checkout in sandbox; n11-lane
convention). User's computer unreachable (scheduled task run).
