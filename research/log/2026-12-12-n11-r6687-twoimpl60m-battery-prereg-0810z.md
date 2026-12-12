# 2026-12-12 n11 r6687 two-impl 60M battery pre-registration (0810z)

Session: 2026-12-12 ~08:05Z repo-side long-term-lane session (scheduled
task; user's computer unreachable; no lane-dir mount in this container).
This pre-registration is pushed BEFORE the battery launch. Knowledge-mount
claim: `_claim-r6687-twoimpl60m-20261212.md` (knowledge root, no competing
r6687 claim/dir at 08:0xZ).

## Target

r6687 (class-18683, 180th lane, row 22 of 58; key 1152922054363713536:32,
legal 103, s5_index 603857) -- the ONLY two-impl-open row of the completed
class-18683 lane (LANE18683_DONE 07:02:01Z; Addendum 3, commit 97b7d5be:
55 LOSS(2) / 2 WIN(1) / 1 INDET, all adoption-pending, NOT consumed):

- gate 30M INDET: `r6687.done` = `0 30000000 30000000 indef`
- third 30M INDET: `r6687.third.done` = `0 30000001 30000000 indef`

Following the external-battery precedents (r3005 indef-100m battery
2026-12-08; r2182+r7695 third-60m battery 2100z 2026-12-09; r7784
third-60m battery 2330z 2026-12-09), this session runs the next
escalation step for r6687: a two-implementation 60M battery.

## Engines (and one honest substitution, disclosed)

- Third side: the pinned third_impl.js, sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (fleet pin; byte-identical to the r7784 battery kit copy, git blob
  `75fe206adf8fba5a37b4154b43ffaeb7d1bfc385`). Verified byte-exact in
  this container before staging.
- Gate side: the fleet binary host_bin (sha256
  `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`)
  is NOT available in this container (no lane-dir mount; the binary is
  pinned-but-unpublished, 14,559,624 bytes). INSTEAD, the gate side uses
  the published node-exact JS replica jsreplay.js (sha256
  `845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df`,
  byte-identical published copies at
  `research/experiments/n11-s4bd-fresh-corpus-regen-20261121/scripts/jsreplay.js`
  and
  `research/experiments/n11-sixthcost-k38-l50m-thirdimpl-20261126/scripts/jsreplay.js`),
  a replica of the STANDALONE EXACT REPLAY code path of
  `cpp/solvers/kyouen_dfpn_root.cpp` whose output rows match the C++
  driver exactly except wall_s. This substitution is behavioral-pinned
  by TWO mandatory calibrations (ABORT on any mismatch):
  1. k18 gate 2/2 @15M == the fleet expectation `88,0,15000000,2,2794769`
     (the same k18cal every lane launch runs; k18.input.csv sha256
     `40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629`
     == fleet pin), plus the k18 third prefix
     `third,k18cal,5,88,88,2,3206199,1825665`;
  2. r6687 gate 1 pass @30M reproduces the lane-recorded INDET form
     exactly: replay fields 4-8 == `103,0,30000000,0,30000000`
     (a replica-vs-fleet pin on the very target row, possible because
     the 30M INDET exploration is recorded in the lane's r6687.done).

## Battery design (all forms pre-registered)

- gate: 4 fresh-cold passes @60M via jsreplay.js, node-exact on replay
  fields 4-8 (wall_s excluded). Decisive form:
  `103,0,60000000,{1|2},<nodes <= 60000000>`. INDET form:
  `103,0,60000000,0,60000000` -> recorded indef-60m, no further
  escalation in this battery.
- third: A/B independent pair @60M via third_impl.js, node-identical on
  fields 1-8,10- (wallS excluded). Decisive: result {1|2} at
  expansion <= 60,000,000, reason `clean`. INDET: runlimit:cap at
  60,000,001 nodes -> recorded indef-60m.
- Cross-implementation: if both sides resolve, the verdicts must agree
  (same result code); a disagreement is a WIN/LOSS conflict flag to be
  reported immediately, not resolved here.
- Modest parallelism: at most 2 concurrent node processes, all
  `nice -n 19`. Resume-safe per pass/side; reset-safe (outputs on the
  knowledge mount). Deadline-bounded.

## Non-goals / epistemic discipline

- Verdicts NOT consumed; r6687 remains adoption-pending scratch; WIN/LOSS
  adjudication is chain-owner only.
- The 18683 lane markers (`r6687.done` / `r6687.third.done`) in the owner
  container are NOT touched by this battery; adoption of any 60M result
  into lane-level bookkeeping is the chain owner's call (r3005 / r7784
  precedents: lane markers stay).
- nodes are df-pn ledger counts, not distances; no verdict for the 11x11
  empty board is implied by any row outcome. 11x11 empty board: UNKNOWN.
- check.py / build.py not run (no repo checkout; customary disclosure).

## Erratum (before any battery row was run)

The first push of this pre-registration (commit 3c9cc2d3) contained a
transcription typo in the k18 third prefix expectation: `1825655`
instead of the correct `1825665` (the value recorded in the published
primary records: r3005 battery kit output/k18cal.third.txt, r5961
battery kit, and the 11779 lane completion kit raw-k18cal.txt, all
`third,k18cal,5,88,88,2,3206199,1825665,...,ttOverwrites=66792`).
The battery script's calibration gate ABORTED on the typo at 08:06:01Z
exactly as designed, before any r6687 row was attempted. This erratum
corrects the expectation. The k18 gate 2/2 expectation
(`88,0,15000000,2,2794769`) was unaffected. Relaunch follows this
correction; no battery result predates it.
