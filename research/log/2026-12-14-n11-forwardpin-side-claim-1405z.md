# n11 forward-pin side-measurement claim (1230z session, addendum; 2026-12-14 ~14:05Z)

Session: 2026-12-14 long-term-lane session (1230z slot, seventh
claim; r7026/r7027/r2464/r2558/batch side kits, census kit, lane4725
reclaim, lane6239/lane8247 launches, session log all complete/live).
Claim published BEFORE any measurement start, per the 0845z claim
protocol.

## Scope claimed

Early discharge, by side measurement, of the two ARMED forward dup
pins of the completed 224th-class7791 lane. Direction note: unlike
this session's backward-pin kits (staged lane row measured against
a completed lane's ledger), here the PARTNER rows (r2504/r2549) were
measured by the completed lane7791, and the rows to be side-measured
(r3550/r7149) belong to lanes (6372/9330) that are NOT YET STAGED.
When those lanes are staged and run, their own measurements of
these rows must reproduce the values below (pin obligation ARMED at
lane7791 completion; verified independently by the 1230z third-party
xcheck of the 7791 completion kit).

1. **r3550 == r2504** (lane class 6372, unstaged; partner class 7791,
   key 1152921780575272960:128, legal 84, s5_index 221590 — pinned
   worklist lines 3551/2505, verified both directions). r2504 was
   measured by lane7791: gate 4/4 LOSS(2) @2,589,016 @15M, third A/B
   pair 2 @2,964,101 @30M pair-identical (secondary 1,689,276,
   clean, ttOverwrites 33,933, quads 95670).
2. **r7149 == r2549** (lane class 9330, unstaged — 1200z erratum
   class confirmed; partner class 7791, key
   1152921780575272960:262144, legal 88, s5_index 281367 — worklist
   lines 7150/2550). r2549 was measured by lane7791: gate 4/4
   LOSS(2) @3,322,371 @15M, third A/B pair 2 @3,804,910 @30M
   pair-identical (secondary 2,195,223, clean, ttOverwrites 204,958,
   quads 95670).

Protocol per row (same as this session's side kits, with third cap
raised to match the partner's 30M third): gate 4 independent
fresh-cold passes @15M node-exact on replay fields 4-8; third
pinned third_impl.js A/B pair @30M node-identical on fields
1-8,10- (wallS excluded). Expected:
- r3550: gate `84,0,15000000,2,2589016`; third result=2
  nodes=2,964,101 pair-identical.
- r7149: gate `88,0,15000000,2,3322371`; third result=2
  nodes=3,804,910 pair-identical.
Any deviation is reported as a FINDING, never smoothed.

## Pre-start checks (machine-checked this session)

- Worklist sha256 pin 202992f5434aeeaa... match; both dup pairs
  verified both directions from the pinned worklist.
- Partner ledgers re-read this session from the lane7791 output dir
  (`_n11-224th-class7791-lane/output`): r2504/r2549 .done and
  .third.done markers + pp1-4 + third A/B raws as quoted.
- bin/host_bin 36542394eb3f7ab0... and third/third_impl.js
  08ea958ff59c3234... pin match (re-verified at run time by the
  driver).
- No prior side-measurement claims/kits for r3550 / r7149 on main
  (commit search: only the 7791 completion kit and its class erratum
  mention them).
- CPU budget: lane4725 + lane6239 + lane8247 drivers (3 processes,
  this session's claims) + this batch (1 foreground process at a
  time, nice 19) = 4, at the ~4 guideline.
- Inputs derived from the pinned worklist (11-field format):
  `3550,0,5,1152921780575272960,128,84,0,0,0,0,0` and
  `7149,0,5,1152921780575272960,262144,88,0,0,0,0,0`.
- Expected wall: ~3-4 minutes total (r3550 ~5s/pass gate + ~9s
  third; r7149 ~15s/pass gate + ~28s third).

## Epistemic state

Standard 11x11 empty board UNKNOWN. Per-row df-pn gate results only;
nodes are ledger counts, not distances; all rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication chain-owner
only. The future 6372/9330 lane-side measurements of these rows must
reproduce the same values. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). User's computer
unreachable (scheduled task run).
