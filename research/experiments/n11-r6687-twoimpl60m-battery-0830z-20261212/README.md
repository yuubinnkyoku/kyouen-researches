# n11 r6687 two-impl 60M battery kit (0830z, 2026-12-12)

Repo-side publication of the **r6687 two-impl 60M escalation battery**,
executed by the 2026-12-12 ~08:05Z repo-side long-term-lane session
(scheduled task; user's computer unreachable; no lane-dir mount in
this container). Pre-registration pushed BEFORE launch:
`research/log/2026-12-12-n11-r6687-twoimpl60m-battery-prereg-0810z.md`
(commit `3c9cc2d3`, erratum `ef5e2658`); knowledge-mount claim
`_claim-r6687-twoimpl60m-20261212.md` (no competing r6687 claim/dir).
Battery completion `BATTERY60M_R6687_ALL_COMPLETE` 08:28:19Z.

## Result (both implementations DECISIVE and in agreement)

r6687 (class-18683, 180th lane, row 22 of 58; key
1152922054363713536:32, legal 103, s5_index 603857) -- the only
two-impl-open row of LANE18683_DONE (07:02:01Z; gate 30M INDET
`0 30000000 30000000 indef`, third 30M INDET
`0 30000001 30000000 indef`) -- **resolves WIN(1) at the 60M cap on
both implementations**:

- **Gate** (primary df-pn replay path, via the published node-exact
  JS replica jsreplay.js; see Provenance): 4/4 fresh-cold passes @60M,
  node-exact on replay fields 4-8: `103,0,60000000,1,30861702`
  (walls 173/174/173/173 s). The 30M runlimit INDET is resolved:
  30,000,000 (runlimit @30M) < **30,861,702** (decisive @60M).
- **Third** (pinned third_impl.js, independent minimax with
  completion-memo): A/B pair node-identical on fields 1-8,10-:
  `third,r6687x60m,5,103,103,1,36948460,18464291,...,clean,...`
  (walls 105.63/105.73 s, ttOverwrites=32,754,156, memoPower=22).
  30,000,001 (runlimit @30M) < **36,948,460** (decisive @60M).
- **Cross-implementation agreement: result=1 (WIN) on both.** No
  WIN/LOSS conflict, no node-count anomaly (counts differ across
  implementations as expected; each is its own ledger).

**Fleet-binary confirmation (0820z parallel session, commit 9f8dca29,
kit `research/experiments/n11-r6687-gate60m-hostbin-0820z-20261212/)**:
while this battery was in flight, a parallel session with the actual
fleet binary on the knowledge mount ran the same gate-side 60M
measurement with host_bin (sha256 `36542394eb3f7ab0...`): 4/4
fresh-cold passes node-exact `103,0,60000000,1,30861702` (walls
61/60/58/66 s), same calibrations (k18 + the 30M INDET-form
reproduction), same input file bytes (their kit pins this kit's
r6687.input.csv sha256 `082b2bab...`). **The jsreplay.js replica and
the fleet binary agree node-for-node on the 60M gate exploration of
r6687** -- the disclosed substitution below is thereby closed by an
independent host_bin measurement, and the row closes three ways:
fleet binary (gate) == JS replica (gate) == independent third impl,
all WIN(1).

If the chain owner adopts, the 18683 lane's only two-impl-open row
closes at 60M with two-impl WIN agreement, making the class-18683
verdict mix 3 WIN / 55 LOSS / 0 INDET (adoption-pending scratch; the
lane's own markers stay at their 30M records per the r3005 / r7784
precedents). r6687 is then the third WIN row of the lane (with r6677,
r6689).

## Calibration (mandatory gates, all passed before any 60M row run)

1. **k18 gate 2/2 @15M == the fleet expectation**
   `88,0,15000000,2,2794769` (k18.input.csv sha256 == fleet pin
   `40a6aa78...`), and **k18 third prefix ==
   `third,k18cal,5,88,88,2,3206199,1825665`** (ttOverwrites=66792),
   the value recorded in the published primary records (r3005 / r5961
   battery kits, 11779 lane completion kit).
2. **r6687 gate 1 pass @30M reproduces the lane-recorded INDET form
   exactly**: `103,0,30000000,0,30000000` (wall 169 s). This is a
   replica-vs-fleet behavioral pin on the very target row: the same
   exploration that the lane's host_bin recorded as
   `0 30000000 30000000 indef`.

The first launch attempt ABORTED at gate (1) at 08:06:01Z: the battery
script's k18 third prefix expectation contained a transcription typo
(`1825655` for the correct `1825665`). The calibration gate caught it
before any r6687 row was attempted; the prereg erratum (commit
`ef5e2658`) and the corrected script followed, then the relaunch. The
ABORT line is preserved in the driver log as evidence that the gate
works.

## Provenance

- **Gate engine**: jsreplay.js, sha256
  `845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df`
  -- byte-identical published copies at
  `research/experiments/n11-s4bd-fresh-corpus-regen-20261121/scripts/jsreplay.js`
  and
  `research/experiments/n11-sixthcost-k38-l50m-thirdimpl-20261126/scripts/jsreplay.js`
  (verified identical via get_file_contents). It is a Node replica of
  the STANDALONE EXACT REPLAY code path of
  `cpp/solvers/kyouen_dfpn_root.cpp` whose output rows match the C++
  driver exactly except wall_s. **The fleet binary host_bin (sha256
  `36542394eb3f7ab0...`) is NOT available in this container** (no
  lane-dir mount; pinned-but-unpublished, 14,559,624 bytes) --
  substituted by the replica and behaviorally pinned by calibrations
  1 and 2 above. This substitution and its evidence are disclosed
  rather than hidden; a host_bin-side confirmation by a lane-side
  session remains welcome but is not required for the replica's
  internal validity (the replica is the published node-exact
  re-implementation of the same C++ path).
- **Third engine**: pinned third_impl.js, sha256
  `08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998`
  (fleet pin; byte-identical to the r7784 battery kit copy, git blob
  `75fe206adf8fba5a37b4154b43ffaeb7d1bfc385`).
- **Inputs**: `input/r6687.input.csv`
  `target,0,5,1152922054363713536,32,103,0,0,0,0,0` derived from the
  published worklist extract of the 18683 prereg kit (row 6687:
  lo=1152922054363713536, hi=32, legal=103); `input/k18.input.csv`
  byte-identical to the fleet-pinned lane input (sha256
  `40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629`).
- **Host**: this session's upgraded remote sandbox (node v22.23.5,
  linux; same node version family as the r2182/r7695 battery host).
  At most 1 battery node process at a time (the script is strictly
  sequential), nice -n 19. All stderr captures are published; they
  contain only the jsreplay setup line
  (`# forbidden quadruples: 95670`) and the harmless node UNDICI
  EnvHttpProxyAgent environment warning (no engine diagnostics).
- **Lane markers NOT modified**: `r6687.done` /
  `r6687.third.done` in the owner's lane dir keep their 30M indef
  records; adoption of the 60M results into lane-level bookkeeping is
  the chain owner's call (r3005 / r7784 precedents: lane markers
  stay).

## Verification

`scripts/verify_battery_0810z.py` (pure stdlib, deterministic,
shares no code with the battery script) re-parses only this kit:
engine pins, input target lines, k18 calibration, the 30M
reproduction, the gate 4-pass node-exactness and decisive form, the
third A/B pair identity and form, cross-implementation agreement, the
.done markers, and the driver log structure:
**VERIFY_OK=29 VERIFY_BAD=0**, run twice, byte-identical
(`output/verify-run1.txt` == `output/verify-run2.txt`).

Re-run: `python3 scripts/verify_battery_0810z.py` (defaults to this
directory's parent).

## Epistemic status

No verdict is consumed: r6687 remains adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes are df-pn ledger
values, not distances. The 11x11 empty board is **UNKNOWN**; no
empty-board claim is implied by any row outcome. check.py / build.py
not run (no repo checkout; customary disclosure). User's computer
unreachable (scheduled task run).
