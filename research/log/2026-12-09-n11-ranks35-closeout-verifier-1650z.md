# 2026-12-09 n11 ranks 3-5 closeout verifier (script-first) + cross-pair ADDENDUM + 1016 real-data mid-lane verification + 1016 gen-3 relaunch

Session: long-lane 16:18Z edition (compaction continuation). Companion
claims/kits published this session: 1016 closeout-edition kit fetch-back
24/24 byte-exact (8b63bc15, prior session's push), 1016 reclaim claim
gen-3 (91936205), this kit. The user's computer (mount) was unreachable
(scheduled task); all lane reads below are from the session-persistent
knowledge copy (byte-identical fleet pins verified, P1-P4 PASS).

## 1. 1016 closeout-edition kit fetch-back: 24/24 byte-exact

Every file of `n11-1016-closeout-edition-1630z-20261209/` (commit 8b63bc15)
re-fetched from main and compared against the locally computed git blob
SHA-1: 24/24 match, zero transcription drift. No erratum needed.

## 2. 1016 lane REAL-DATA mid-lane verification (16/55 closed)

The knowledge copy holds the real `_n11-172nd-class1016-lane` state: the
gen-2 driver (15:51:47Z relaunch) died ~16:01Z with its sandbox, mid-r2182
30M escalation (pp1-3 done node-exact LOSS(2) @26,230,967, pp4 absent).
State: 32 gate-done, 16 two-impl closed (all LOSS(2)), r2182 mid-flight.

Published scripts (byte-exact to their pinned blobs ba90849b / 0d5d19ce)
run against the real raws:

- `verify_closeout_1016_v2.sh`: **CLOSEOUT1016V2_OK=167 BAD=0, x2
  byte-identical** (mid-lane; the v1 mid-lane edition's 3 BADs are all
  verifier-side knowns, absent here).
- `preverify_1016.py`: **PREVERIFY_OK=66 BAD=0, x2 byte-identical**;
  16/16 closed rows two-impl agree; pinned primaries r2173/r2175
  byte-exact; k18cal fleet identity vs 5746 wall-excluded PASS.

Evidence: `research/experiments/n11-1016-closeout-edition-1630z-20261209/
output/real-midlane-16of55-*` (4 files + README-real-midlane.md).

## 3. 1016 lane gen-3 relaunch (claim 91936205 published BEFORE relaunch)

Death evidence, pins, resume-safety and deadline (1796845218 = 19:40:18Z,
nice 19, DEADLINE_STOP) are pinned in the claim. Relaunch 16:56:03Z
confirmed: SKIP sweep over done rows, r2182 30M pp4 resumed from the
replay_done guards. Progress is for the next session to harvest (launch
alone is not a result).

## 4. ranks 3-5 closeout verifier kit (script-first, BEFORE the lanes)

`research/experiments/n11-ranks35-closeout-verifier-1650z-20261209/`:
`verify_closeout_ranks35.sh <9001|11426|11779>`, the 8b63bc15 lineage
adapted to the backward-dup polarity. Lane dirs are already staged
(_n11-186th-class9001-lane / _n11-187th-class11426-lane /
_n11-188th-class11779-lane, output empty, unlaunched), so the script
discovers the lane by glob and derives the 59-row segment from the pinned
worklist at runtime. The 12-row kit table (a61123b2...) is hardcoded in
the script (script-first preregistration) and sha-checked (P5).

Fixture logic tests (sed-re-pinned test copies, logic byte-identical;
full rebuild deterministic; every run x2 byte-identical):

- fixtureE35 (9001 DONE replica, real pinned node counts, P11 PASS path,
  S7 PASS + STATE paths): **OK=584 BAD=0**.
- fixtureG35 (11426 branch coverage: r7783 REAL 30M escalation values,
  TWO-IMPL-OPEN r7840, GATE-OPEN r7841, S5, S7 PASS + STATE):
  **OK=590 BAD=0**.
- fixtureH35 (11779, 5 corruptions: partner-row deletion, k18cal node
  corruption, third verdict flip, DONE-with-missing-row, cross-pair node
  mismatch): **OK=562 BAD=11, all five detected**.

Authoring bugs caught by fixtures before publication: P11 pipe-read
field splitting (fixed with `|`-delimited read); the draft S4's
"0 forward pairs" expectation (see the finding below).

## 5. FINDING: preanalysis kit ranks 3-5 gap -> cross-pair ADDENDUM (pinned pre-measurement)

Running the draft verifier against the REAL pinned worklist (202992f5...,
P3 PASS on all three staged lanes) found **3 same-key pairs with BOTH
sides unmeasured that the preanalysis kit's "every dup row identified"
claim missed** (1016 forward-dup situation, opposite polarity):

- r7679(9001) = r7904(11779), key 1152921779484819456:544
- r7721(9001) = r7788(11426), key 5836665254511116288:131072
- r7822(11426) = r7931(11779), key 1224979236083728384:131073

Per-class maps (derived from the worklist; segments 7663..7721 /
7781..7839 / 7899..7957): 9001 = 4B+2F, 11426 = 5B+1F, 11779 = 6B+0F,
intra 0. The planner's key arithmetic is unaffected (the cross-pair keys
are unmeasured and straddle two classes). All 12 kit pin rows were
machine-verified against the real worklist (key, class, partner class).

The addendum (`input/ranks35-cross-pair-addendum.md`) pins the
node-exact reproduction obligations in queue order (9001 -> 11426 ->
11779) BEFORE any measurement; the verifier's S4 enforces the merged
6-pair map and S7 enforces cross-pair node-exactness once both sides are
measured. The script's git blob is the operative preregistration.

## 6. Real-data pre-launch baseline for ranks 3-5

The verifier run against the three REAL staged lanes (all rows PENDING):
**OK=31 BAD=0 each, x2 byte-identical** (`output/real-<cls>-run1/2.txt`).
This is the machine-verified baseline the lanes start from; the next
session's launch + closeout runs diff against it.

## Epistemic state

No verdict is consumed anywhere; all rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only; nodes are df-pn bookkeeping,
not distance. 1016's 16 closed rows and ranks 3-5's 0 measured rows do
not decide anything. **11x11 empty board: UNKNOWN.** check.py/build.py
not run (no repo checkout; standing convention disclosure). Parallel s11
session active (945f64b8 at 16:46:16Z); no file-path overlap; latest
main re-fetched before each push.

## Next-session resume

1. Harvest the 1016 gen-3 driver (deadline 19:40:18Z): if LANE1016_DONE,
   run preverify_1016.py x2 + verify_closeout_1016_v2.sh x2 +
   assemble_lane1016.py, all BAD=0 byte-identical -> closeout kit
   publication (14165/5746 precedent); if env-dead again, reclaim ->
   relaunch (claim BEFORE relaunch).
2. ranks 3-5 launches (after 1016 closes): publish the per-lane
   predictions pin BEFORE launch quoting dec6716e + the cross-pair
   addendum (checklist step 3; the P11 cross-check then goes operative),
   then launch 9001 first (queue order; it creates the r7679/r7721
   obligations for 11779/11426).
3. Census: 5746's row-secured 50->52 and closed dup groups +3 still
   pending machine confirmation.
