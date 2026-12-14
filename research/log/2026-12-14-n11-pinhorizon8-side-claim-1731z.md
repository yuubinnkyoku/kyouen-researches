# n11 pin-horizon forward side batch 8 claim (2026-12-14 long-term lane session 1731z, ~17:51Z)

## Scope (claim-before-measure)

Six more cheap future pin obligations from the 1515z dup-audit
pin-horizon decomposition (addendum 49d56e5a,
`output/pin-horizon.json`), selected as the next-cheapest by partner
gate node count among obligations not yet discharged. Discharged so
far: batches 1-3 (1530z/1540z/1545z/1600z, 15 unique rows), 1615z
batch 4 (5 rows), 1620z batches 5+6 (12 rows), and 1620z batch 7
(claimed 732867d2: r36064/r10559/r30048/r54025/r27537/r39956, kit
not yet published at claim time). After batch 7 and this batch 8 the
220-row obligation map is down to 176 undischarged rows (44
discharged). Each target row is the UNMEASURED member of a
duplicate-key group of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
re-verified this session) whose partner is already measured by a
completed lane. None of the six target rows exists in any side bank
on the knowledge mount (checked this session across all
pin-horizon/forwardpin bank dirs, 0 hits per row).

| row | partner | key | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|-------|----------------------|----------------------|
| r52541 | r964 | 1152922604185583616:16778240 | 101 | 23961 | 23482 (154th) |
| r44406 | r939 | 1152921573595283456:16 | 96 | 22239 | 23482 (154th) |
| r40470 | r2092 | 1152921505210826752:66560 | 101 | 23034 | 23960 (212th) |
| r31277 | r893 | 1152922123115692032:32 | 83 | 19723 | 19749 (153rd) |
| r40447 | r2035 | 1152921504908840960:16 | 98 | 23034 | 22637 (210th) |
| r54221 | r962 | 1157425104234217474:269484032 | 101 | 23965 | 23482 (154th) |

Group structure (worklist exact lo:hi awk re-derivation this
session): five groups are exactly-2-member. The sixth
(1157425104234217474:269484032) is a 4-member group: r66 (class
23964, unmeasured, not in the host-era ledger section), r960 (class
23482, MEASURED by the 154th lane: gate 2 @4,035,626 + third pair 2
@4,662,861, re-read this session), r962 (class 23482, measured, the
map's pinned partner), r54221 (unmeasured, this batch's target).
Measuring r54221 adds a third measured member; the r960 ledger gives
a free second already-measured context for cross-checking.

## Expected partner ledgers (pinned verbatim, re-read this session from the lane outputs on the knowledge mount; all partners 4-pass gate node-exact + third A/B pair-identical at 15M/15M)

- r52541 (partner r964, 154th lane): gate fields4-8 =
  `101,0,15000000,2,2702095`; third fields3-8,10- =
  `5,101,101,2,3071934,1790477,1152922604185583616,16778240,clean,quads=95670,ttOverwrites=45888,memoPower=22`
- r44406 (partner r939, 154th lane): gate =
  `96,0,15000000,2,2731538`; third =
  `5,96,96,2,3080874,1846606,1152921573595283456,16,clean,quads=95670,ttOverwrites=43770,memoPower=22`
- r40470 (partner r2092, 212th lane): gate =
  `101,0,15000000,2,2744489`; third =
  `5,101,101,2,3101253,1858283,1152921505210826752,66560,clean,quads=95670,ttOverwrites=49252,memoPower=22`
- r31277 (partner r893, 153rd lane): gate =
  `83,0,15000000,2,2772419`; third =
  `5,83,83,2,3128318,1872800,1152922123115692032,32,clean,quads=95670,ttOverwrites=56672,memoPower=22`
- r40447 (partner r2035, 210th lane): gate =
  `98,0,15000000,2,2779714`; third =
  `5,98,98,2,3141323,1846409,1152921504908840960,16,clean,quads=95670,ttOverwrites=53829,memoPower=22`
- r54221 (partner r962, 154th lane): gate =
  `101,0,15000000,2,2796857`; third =
  `5,101,101,2,3222232,1781333,1157425104234217474,269484032,clean,quads=95670,ttOverwrites=65621,memoPower=22`

All six partners are LOSS-form (result=2) at 15M/15M caps.

## Protocol (identical to the 1530z series / batch 6, kit 3bcbf3b7 driver)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
(15M/15M). HARDENED (empty/short/corrupt output = hard error, never
INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-154th-class23482-lane` (a partner lane; pins re-verified
byte-exact this session). Bank on the knowledge mount:
`_n11-pinhorizon8-side-1731z-20261214-bank`. Partner comparison is
IN-DRIVER against the pinned expected values above; disagreement
would be logged PINHZ_CONFLICT without aborting remaining rows.
Single-threaded, nice 19. Transiently 5 single-thread nice-19
processes while the four relaunched lane drivers (reclaim claim
bb473c445) run; within the ~4-parallel guideline once the batch
finishes (~1 min/row expected at these node counts).

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure).
