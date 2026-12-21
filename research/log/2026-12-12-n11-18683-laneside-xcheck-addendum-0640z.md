# 2026-12-12 n11 18683 laneside xcheck addendum: OB3 discharge (0640z)

Session: repo-side long-term-lane session, started ~05:54Z (fresh
container; the lane driver relaunched 05:11Z by the 0510z successor
session was confirmed alive by log cadence throughout). Third-party
to the class-18683 lane (owner lineage 0450z claim 86cccf90 -> 0510z
relaunch addendum 9ea474ef); the lane output dir was read READ-ONLY.

## What happened

The 18683 lane landed OB3's row r6706 at 06:30:10Z (gate) / 06:30:42Z
(third). This session re-ran the byte-exact published laneside
verifier (verify_18683_laneside.py, sha256 dccc7a80... == the 0530z
kit MANIFEST pin) against the live lane output:

- OB3 r6706: gate done `2 4569398 15000000` == pin, battery 4/4
  node-exact, key 1152922123082141696:32, legal 90; third A/B
  pair-identical `2 5261541 15000000` == third.done == pin.
- FINAL18683LANESIDE_OK=9 BAD=0 PENDING=0, exit 0, deterministic 2x,
  self-contained (LANE_OUTPUT_DIR=input, 24 raws + obligations CSV)
  == live-mount byte-identical.

All three backward obligations of the 18683 prereg (86cccf90) are now
discharged node-exactly on both sides (partner: 0450z kit + 0500z
rerun; lane: 0530z kit 8cab704b + this addendum). Zero WIN/LOSS or
node conflicts. Group closure/adoption is the chain owner's call;
verdicts are NOT consumed (the OB3 result-2 reproduction is a
node-exactness fact, not a verdict adoption).

Same session, earlier: the 19299 groundwork r6701 value-pin addendum
(802a0c15) registered FW1's value pin from primary raws.

## Epistemic state

11x11 empty board UNKNOWN. No verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger counts, not distances. check.py/build.py not
run (no repo checkout; n11-lane convention).
