# n11 pin-horizon forward side batch 7 claim (2026-12-14 long-term lane session 1620z, ~17:25Z)

## Scope (claim-before-measure)

Six more cheap future pin obligations from the 1515z dup-audit
pin-horizon decomposition (kit 454bcc55 / addendum 49d56e5a,
`output/pin-horizon.json`), selected as the next-cheapest by
partner gate node count among obligations not yet discharged
(1530z/1540z/1545z/1600z batches: 15 unique rows; 1615z batch 4:
r9629/r15030/r8024/r16683/r54091, claim 1f1f2565, kit 0b1639c8;
1620z batch 5: r24342/r32524/r44971/r40247/r13404/r12655, claim
ece93268, kit 2e592f10+dd6f50d1; 1620z batch 6: r15133/r54009/
r17691/r40571/r15111/r40913, claim 93d9fe5f, kit 3bcbf3b7+
34e10bc6). The 220-row obligation map is thereby down to 188
undischarged rows (32 discharged). Each target row is the
UNMEASURED member of a duplicate-key group of the pinned probe
worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
re-verified this session) whose partner is already measured by a
completed lane:

| row | partner | key | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|-------|----------------------|----------------------|
| r36064 | r2094 | 1152921521853825024:66560 | 103 | 23337 | 23960 (212th) |
| r10559 | r1499 | 1154047404513755136:67108865 | 96 | 11605 | 11490 (168th) |
| r30048 | r2081 | 1152921504673972224:66560 | 90 | 22309 | 23960 (212th) |
| r54025 | r2101 | 1152956689046044672:66560 | 102 | 23737 | 23960 (212th) |
| r27537 | r2255 | 1153064475478196224:128 | 86 | 6004 | 6203 (173rd) |
| r39956 | r2255 | 1153064475478196224:128 | 86 | 6037 | 6203 (173rd) |

Group structure (worklist exact lo:hi grep re-verified this
session): four groups are exactly-2-member (r2094+r36064 s5
751073; r1499+r10559 s5 401832; r2081+r30048 s5 721693;
r2101+r54025 s5 759622); one group is 3-member (r2255+r27537+
r39956, all s5_index 216782) — like batch 5's r2198 group,
measuring both unmeasured members closes the whole group. None
of the six target rows exists in any side bank on the knowledge
mount (checked this session, 0 hits per row across all eight
pin-horizon/forwardpin bank dirs).

## Expected partner ledgers (pinned verbatim, re-read this session from the lane outputs on the knowledge mount; all partners verified 4-pass gate node-exact + third A/B pair-identical)

- r36064 (partner r2094, 212th lane): gate fields4-8 =
  `103,0,15000000,2,2636256`; third fields3-8,10- =
  `5,103,103,2,3000839,1740770,1152921521853825024,66560,clean,quads=95670,ttOverwrites=41247,memoPower=22`
- r10559 (partner r1499, 168th lane): gate =
  `96,0,15000000,2,2642909`; third =
  `5,96,96,2,3017063,1725055,1154047404513755136,67108865,clean,quads=95670,ttOverwrites=40743,memoPower=22`
- r30048 (partner r2081, 212th lane): gate =
  `90,0,15000000,2,2654298`; third =
  `5,90,90,2,2989764,1785203,1152921504673972224,66560,clean,quads=95670,ttOverwrites=37355,memoPower=22`
- r54025 (partner r2101, 212th lane): gate =
  `102,0,15000000,2,2667932`; third =
  `5,102,102,2,3031034,1756075,1152956689046044672,66560,clean,quads=95670,ttOverwrites=40881,memoPower=22`
- r27537 (partner r2255, 173rd lane): gate =
  `86,0,15000000,2,2688370`; third =
  `5,86,86,2,3040151,1803822,1153064475478196224,128,clean,quads=95670,ttOverwrites=40472,memoPower=22`
- r39956 (partner r2255, 173rd lane): gate and third identical
  to r27537's partner values (same partner row r2255).

## Protocol (identical to the 1530z series, kit 2aa7bc5a)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
(15M/15M). HARDENED (empty/short/corrupt output = hard error, never
INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-212th-class23960-lane` (a partner lane; both pins re-verified
byte-exact this session, and cross-verified against the 168th and
173rd lane copies). Bank on the knowledge mount:
`_n11-pinhorizon7-side-1620z-20261214-bank`. Partner comparison is
IN-DRIVER against the pinned expected values above; disagreement
would be logged PINHZ_CONFLICT without aborting remaining rows.
Single-threaded, nice 19; within the ~4-parallel guideline.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure).
