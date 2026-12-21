# n11 class-13080 battery (0345z, 2026-12-19): IN-PROGRESS snapshot 1 —
1/56 banked (LOSS two-impl, cross-reset node-exact), hard key 449938 in
flight (15M 4/4 INDET -> 30M battery), no WIN child yet

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. No projection is asserted yet (no WIN child
  found so far; if all 56 resolve LOSS, class 13080 becomes a free-closure
  candidate under ifadopted_r6 — adjudication chain-owner only).
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 13080 (viable_rank
18 under ifadopted_r6/r6w, unknown_now 56, groups_served 15) — the
highest-priority UNCLAIMED item of the r6 fail-closed queue after the
WIN-excluded 5343/13342/15601/5473/16957/11566/11602/23426/29046/12914 and
8816 (r6w-excluded), with the in-flight 3392 (claim closed), 6547, 9211,
25487+26776, 17061, 7948 and 10814. Claim pushed before the battery
(`research/claims/2026-12-19-0345z-13080-battery-claim.md`, commit
85b970df).

Targets: the 56 class-13080 rows of the published r6 worklist
(`n11-next-bracket-r6-worklist-1700z-20261218`,
next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38).
All 56 keys are serves_count 1; machine cross-checked at staging: 0 key/kid
overlap against the published key files of the in-flight batteries
10814/9211/17061/6547/12914/25487/26776. Worklist priorities 84..1198,
mean legal 96.5 (min 86, max 104).

## Environment reset (recorded as experimental fact, 04:05-04:09Z)

The first staging of this battery (03:46-04:05Z) was lost to an environment
reset AFTER 1 key was fully measured (449916 LOSS(2) two-impl @15M, gate
4/4 node-exact @5,809,771, third A/B pair-identical) and DURING the second
key (449938: 15M 4/4 INDET + 30M b1 INDET). Nothing had been published at
that point. The battery was re-staged from the published 12914 kit
(engines byte-identical to the lane pins, sha-verified again) and re-run
from scratch. **449916 reproduced node-exact post-reset** (gate 4/4
@5,809,771, third @6,849,320 — same values as the pre-reset run recorded
in this README), a fresh-cold cross-reset mutual verification of both
engines. 449938 restarted from its legal probe.

## Progress (snapshot 1, 04:09-04:30Z): 1 key banked, hard key in flight

- k18cal START bracket: both pins byte-exact (gate
  `88,0,15000000,2,2794769` 2 passes node-exact; third
  `third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792, clean).
- 449916 (`1152921504607010848:4`, legal 104, worklist priority 84):
  LOSS(2) two-impl @15M — gate 4/4 fresh-cold node-exact @5,809,771; third
  A/B pair-identical @6,849,320, clean. Legal probe matched (104).
- 449938 (`1152921504607010848:8`, legal 95, priority 85) IN FLIGHT:
  gate 15M 4/4 INDET (all passes hit the 15M cap node-exact); 30M battery
  in progress (b1 INDET @30M cap; b2-b4 pending). Expected to be the first
  30M-escalation key of this battery.
- No WIN child yet. Stop-at-first-WIN armed (STOP_AT_WIN=1 only).

## Resume-safety

Per-key done markers + append-only raw transcripts. The driver
(`scripts/measure_13080.sh`, foreground slices with a wall budget; this
host kills background processes between tool calls and resets the
filesystem occasionally) skips completed gate passes / third runs / keys on
resume. If this session ends mid-battery, the next session resumes from
this published raw state (claim continues, no re-claim needed). Engines
staged from the published 12914 kit, sha-verified before any measurement
(byte-exact):
jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
