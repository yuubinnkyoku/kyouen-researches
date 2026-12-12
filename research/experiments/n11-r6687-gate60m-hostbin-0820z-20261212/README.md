# n11-r6687-gate60m-hostbin-0820z-20261212

r6687 gate-side 60M measurement with the ACTUAL fleet binary host_bin
-- the substitution-free third-implementation cross-check of the only
two-impl-open row of the completed class-18683 lane.

**Result: r6687 @60M gate = `1 30861702 60000000`, 4/4 fresh-cold
passes node-exact (replay fields 4-8 = `103,0,60000000,1,30861702`,
wall_s excluded). The row that was INDET at 30M on both
implementations resolves at 60M with result code 1, at 30,861,702
nodes -- 2.9% beyond the 30M cap.**

Session: 2026-12-12 ~08:10Z repo-side long-term-lane session (same
session as the 19299 laneside xcheck kit, commit bc091a00). Claim
pushed to the knowledge mount BEFORE launch:
`_claim-r6687-gate60m-hostbin-20261212.md` (transported in input/).

## Complementarity (no overlap with the 0810z two-impl battery)

The 0810z session (prereg 3c9cc2d3 + erratum ef5e2658, claim
`_claim-r6687-twoimpl60m-20261212.md`, dir
`_n11-r6687-twoimpl60m-battery-20261212/`) runs the two-impl 60M
battery with the published node-exact JS replica jsreplay.js on the
gate side because host_bin was not available in their container
(disclosed in their prereg). THIS container has the fleet binary on
the knowledge mount (`_n11-180th-class18683-lane/bin/host_bin`), so
the gate side was additionally measured with the original C++ binary
that produced the 18683 lane records. Their battery is untouched
(read-only cross-reading only). Cross-implementation status at kit
time: their 30M repro calibration passed (08:12:17Z log line) and their
jsreplay gate 60M was in flight; no claim is made here about their
in-flight results. If their jsreplay 60M gate and third_impl 60M third
agree with result 1, the row closes two-impl + fleet-binary; any
disagreement is a WIN/LOSS or node conflict to flag immediately.

## Protocol (pre-registered in the claim, all forms fixed before launch)

1. Fleet pins verified before staging: host_bin sha256
   `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`,
   k18.input.csv sha256
   `40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629`,
   r6687.input.csv sha256
   `082b2bab126871f657188c225a5e85177a0a04b03f7d88bdac5d7c31860ddef6`.
2. Mandatory calibrations (ABORT on mismatch), both PASSED:
   - k18 gate @15M == `88,0,15000000,2,2794769` (fleet expectation),
     key 1152921504606848033:268435456 (wall 6s).
   - r6687 gate 1 pass @30M reproduces the lane-recorded INDET form
     exactly: `103,0,30000000,0,30000000`, key
     1152922054363713536:32 (wall 55s) -- i.e. the binary reproduces
     its own lane record before being asked for more budget.
3. Battery: 4 fresh-cold host_bin passes @60M
   (--exact-replay-budget=60000000), sequential, nice -n 19, single
   core. All four passes node-exact:
   `103,0,60000000,1,30861702` (walls 61/60/58/66s). Decisive form
   `103,0,60000000,{1|2},<nodes>` as pre-registered; marker
   `r6687.hostbin60m.done` = `1 30861702 60000000`.

## Independent verification

`scripts/verify_hostbin60m.py` (stdlib only, independently authored
after the battery completed): checks both calibrations, the 4/4
node-exact battery, key-exactness, `# replay_done` markers, and the
done marker. **FINALHOSTBIN60M_OK=4 BAD=0, exit 0; run1 == run2
byte-identical; live-mount == self-contained (RAW_DIR) mode identical
modulo the mode line.** Raw files transported in input/ (flat) and
output/ (as produced).

## Epistemic discipline

- Result codes are df-pn ledger outcomes (1/2), NOT consumed verdicts;
  r6687 remains adoption-pending scratch; WIN/LOSS adjudication is
  chain-owner only; adoption of the 60M result into lane-level
  bookkeeping (the 18683 lane markers `r6687.done` /
  `r6687.third.done`, which stay `0 30000000 30000000 indef` /
  `0 30000001 30000000 indef`) is the chain owner's call (r3005 / r7784
  precedents: lane markers stay).
- nodes are df-pn ledger counts, not distances. No verdict for the
  11x11 empty board is implied by any row outcome. **11x11 empty
  board: UNKNOWN.**
- check.py / build.py not run (no repo checkout; customary
  disclosure). User's computer unreachable (scheduled task).
