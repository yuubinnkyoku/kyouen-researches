# n11 class-11566 battery (2315z, 2026-12-18): COMPLETE — WIN child 403869
# two-impl confirmed at the FIRST key (worklist priority 798), stop-at-first-WIN
# halt; class 11566 excluded_now under measurement adoption (adoption-pending
# projection, chain-owner adjudication only)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. "11566 excluded_now" is a projection under
  measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 11566 (viable_rank
10 under ifadopted_r6/r6w, unknown_now 56, groups_served 4) — the
highest-priority UNCLAIMED item of the r6 fail-closed queue at claim time,
after the WIN-excluded 5343/13342/15601/5473/16957, 8816 (r6w-excluded), and
the in-flight 3392 (2050z) / 6547 (1915z+2230z) / 25487+26776 (2010z) / 9211
(2130z). Claim pushed before the battery
(`research/claims/2026-12-18-2315z-11566-battery-claim.md`, commit 56ffbc8f).

Targets: the 56 worklist rows of
`n11-next-bracket-r6-worklist-1700z-20261218` (next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38)
where serves_classes contains 11566. All 56 keys are serves_count 1 (no
dual-service keys); machine cross-checked at staging against the published
key files of every in-flight battery (3392/6547/9211/25487/26776): overlap 0.
Worklist priorities 798..963, mean legal 98.1 (min 88, max 105).

## Result (23:14-23:20Z, 1 key measured, battery halted at first WIN)

`output/costchild-verdict-11566.csv`:

- **403869** `1188950301625876480:1099511627777` legal 88 — **WIN(1)
  two-impl confirmed**: gate 4/4 fresh-cold passes @15M node-exact, all
  result 1 @5,426,981 nodes; third A/B pair at 15M node-identical, both
  result 1 @6,228,412 nodes (ttOverwrites=2,047,025 both). The FIRST key in
  worklist priority order (798) — the cheapest possible exclusion for this
  class (1/56 measured).

Legal probe matched the worklist legal (88, fail-closed, 0 mismatches).
Stop-at-first-WIN halt as claimed (STOP_AT_WIN=1 only; no deliberate
continuation — the 1910z lesson is recorded). The remaining 55 keys are
11566-exclusive (serves_count 1), so their measurement would not serve any
other viable class; the halt leaves no stranded value.

## k18cal brackets (all byte-exact against the lane pins)

- START (before the battery): gate `88,0,15000000,2,2794769` 2 passes
  node-exact; third `third,k18cal,5,88,88,2,3206199,1825665` node-exact
  (ttOverwrites=66792).
- END (after the halt, run manually because the driver exits at
  stop-at-first-WIN before its END block): gate pin 2 passes node-exact;
  third pin node-exact. 4 gate runs + 2 third runs total, all byte-exact
  against the pins.

## Engines (sandbox disclosure, same pins as all prior batteries)

Primary jsreplay.js sha256
845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
(published node-exact replica of the cpp exact-replay path; the pinned host
bin 36542394eb3f7ab0 is a native cpp build unavailable in this sandbox — no
compiler). Third third_impl.js sha256
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998. Both
copied from the published 2130z 9211 kit (e2f9a32f) and sha-verified in this
session before any measurement (byte-exact).

## Bank status (adoption-pending)

11566: **1/56 measured, 1 WIN child** — excluded_now under measurement
adoption (projection). Under r6, the fail-closed queue head moves to the
next unclaimed class: 11602@56 (viable_rank 11), then 17061/23426/29046,
with 3392/6547/25487+26776/9211 batteries still in flight.

## Reproduction

`bash scripts/measure_11566.sh [budget_seconds]` — resume-safe driver (per-key
done markers + append-only raw transcripts, foreground slices with a wall
budget). With the published done markers present it skips measured keys; a
fresh staging of this kit reproduces the raw transcripts from the engines +
inputs. Engine sha pins are enforced fail-closed at driver start.
