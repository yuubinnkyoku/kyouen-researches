# n11 class-11602 battery (2330z, 2026-12-18): COMPLETE — WIN child 404294
# two-impl confirmed at the 13th key (worklist priority 52), stop-at-first-WIN
# halt after 12 LOSS keys; class 11602 excluded_now under measurement
# adoption (adoption-pending projection, chain-owner adjudication only)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. "11602 excluded_now" is a projection under
  measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 11602 (viable_rank
11 under ifadopted_r6/r6w, unknown_now 56, groups_served 4) — the
highest-priority UNCLAIMED item of the r6 fail-closed queue at claim time,
after the WIN-excluded 5343/13342/15601/5473/16957/11566 (11566 excluded at
the FIRST key by the 2315z session), 8816 (r6w-excluded), and the in-flight
3392 (2050z) / 6547 (1915z+2230z) / 25487+26776 (2010z) / 9211 (2130z).
Claim pushed before the battery
(`research/claims/2026-12-18-2330z-11602-battery-claim.md`, commit 57ab4b28).
In-progress snapshot 1 (3 keys) published at 1de89f24; this is the final
complete kit.

Targets: the 56 worklist rows of
`n11-next-bracket-r6-worklist-1700z-20261218` (next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38)
where serves_classes contains 11602. All 56 keys are serves_count 1 (no
dual-service keys); machine cross-checked at staging against the published
key files of every in-flight battery (3392/6547/9211/25487/26776): overlap 0.
Worklist priorities 40..1058, mean legal 95.7 (min 82, max 104).

## Result (23:22-00:05Z, 13 keys measured, battery halted at first WIN)

`output/costchild-verdict-11602.csv` (gate 4/4 node-exact each; third A/B
pair-identical each; nodes gate/third):

- 12 LOSS(2) two-impl: 404168 (legal 90, @5,619,315 / @6,532,947), 404199
  (98, @4,331,353 / @4,990,406), 404216 (98, @5,351,576 / @6,188,279),
  404242 (98, @5,879,886 / @6,824,708), 404254 (90, @6,883,082 /
  @8,000,165), 404263 (101, @3,228,014 / @3,702,895), 404278 (100,
  @8,342,725 / @9,697,662), 404281 (93, @4,136,068 / @4,757,813), 404290
  (102, @10,558,149 / @12,324,170), 404291 (102, @5,064,816 / @5,878,775),
  404292 (98, @5,127,313 / @5,964,398), 404293 (104, @9,577,113 /
  @11,389,504).
- **404294** `1152921504606912512:68719542273` legal 100 — **WIN(1)
  two-impl confirmed**: gate 4/4 fresh-cold passes @15M node-exact, all
  result 1 @9,701,019 nodes; third A/B pair at 15M node-identical, both
  result 1 @11,455,206 nodes (ttOverwrites=7,260,902 both). Stop-at-first-WIN
  halt (STOP_AT_WIN=1 only, no deliberate continuation).

All legal probes matched the worklist legal (fail-closed, 0 mismatches).
All 13 measured keys share the lo=1152921504606912512 prefix (the
class_lo neighborhood; consistent with the lane-wide "WIN children share
the class lo" structural observation — observation only, no guarantee).
The remaining 43 keys are 11602-exclusive (serves_count 1), so the halt
strands no measurement value for other classes.

## k18cal brackets (all byte-exact against the lane pins)

- START (before the battery): gate `88,0,15000000,2,2794769` 2 passes
  node-exact; third `third,k18cal,5,88,88,2,3206199,1825665` node-exact
  (ttOverwrites=66792).
- END (after the halt, run manually because the driver exits at
  stop-at-first-WIN before its END block — the 2315z lesson): gate pin 2
  passes node-exact; third pin node-exact. 4 gate runs + 2 third runs
  total, all byte-exact against the pins.

## Engines (sandbox disclosure, same pins as all prior batteries)

Primary jsreplay.js sha256
845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
(published node-exact replica of the cpp exact-replay path; the pinned host
bin 36542394eb3f7ab0 is a native cpp build unavailable in this sandbox — no
compiler). Third third_impl.js sha256
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998. Both
copied from the published 2315z 11566 kit (978f0e4e) and sha-verified in
this session before any measurement (byte-exact).

## Bank status (adoption-pending)

11602: **13/56 measured, 1 WIN child** — excluded_now under measurement
adoption (projection). Under r6, the fail-closed queue head moves to the
next unclaimed class: 17061@56 (viable_rank 12), then 23426/29046, with
3392/6547/25487+26776/9211 batteries still in flight.

## Reproduction

`bash scripts/measure_11602.sh [budget_seconds]` — resume-safe driver (per-key
done markers + append-only raw transcripts, foreground slices with a wall
budget). With the published done markers present it skips measured keys; a
fresh staging of this kit reproduces the raw transcripts from the engines +
inputs. Engine sha pins are enforced fail-closed at driver start.
