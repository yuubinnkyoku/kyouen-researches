# n11 185th class-14102 lane: HARVEST kit (0910z long-lane session, 2026-12-16)

Harvest publication for the completed 185th class-14102 lane
(`_n11-185th-class14102-lane`, queue rows r3284..r3339, 56 rows,
class 14102 uniform). Lane completion: **LANE14102_DONE 09:09:52Z**
(launch-6 driver, resumed by the 0855z session after death #5;
claim 203dead0). Harvest claim: af0d248f (09:13:52Z,
claim-before-measure, 0910z session).

Kit: `research/experiments/n11-185th-lane-harvest-0910z-20261216/`
(output 15 + scripts 4 + evidence 4 + README + MANIFEST-sha256).

## 1. What this kit publishes (the publication layer)

The 0855z session performed the on-mount harvest verification and
explicitly yielded the KIT PUBLICATION to this session (its log
`research/log/2026-12-16-n11-185th-lane-launch5-audit3-harvestverify-0855z.md`,
commit b600c506). The 0840z session independently published the
post-harvest X5 open-set re-derivation addendum
(`research/experiments/n11-185th-lane-x5harvest-addendum-0840z-20261216`,
X5HARVEST_OK checks=28 BAD=0). This kit re-derives every harvest
artifact independently from the lane raws (local stage, LANE path
diff only) and publishes them:

- **assemble (BAD=0)**: `scripts/assemble_stage.py` (one-line LANE
  path diff vs the lane's own `scripts/assemble_lane14102.py`),
  run 3x byte-identical against a local read-only stage of the
  lane output. Final state: **rows_total=56 measured=56 pending=0,
  win=14 loss=40 indef=2 (r3310, r3326), two_impl_measured=52
  agree=52, BAD=0**. The stage assemble output is byte-identical to
  the driver's own final assemble synced on the mount
  (`evidence/driver-final-comparison.txt`: CSV sha256
  abbe78df28f95e589..., report sha256 68bcaf2712f969fd...).
  The mid-flight CSV/verify-report seen at 09:11Z (55-line CSV,
  r3337 None row, BAD=1 "r3337: 15M passes incomplete") was the
  known mid-write artifact, superseded by the final assemble.
- **r3338 backward-pin discharge (0610z MUST obligation)**:
  `scripts/check_r3338_pin.sh` byte-identical to the 0610z
  midflight-audit kit script (git blob 0ff097ba...), run 3x
  byte-identical: **PIN_CHECK PASS=7 BAD=0** — 143rd ref row 634
  exact; r3338 facts key/legal match pin; fresh gate 15M
  node-exact vs pin (`2 7230832 15000000`, LOSS); gate 4/4
  node-exact; third pair node-identical result=2 @8,342,021
  (FIRST third measurement of this key); two-impl verdict agrees;
  third key matches. **r634 group backward pin DISCHARGED.**
- **consolidate**: `scripts/consolidate_stage.py` (LANE path diff),
  3x byte-identical: raw-gate-passes.txt (1,104 lines),
  raw-third.txt (128 lines), raw-k18cal.txt (9 lines).
- **X5 open-set re-derivation (independent vantage)**:
  `scripts/x5_harvest_closeout.py` + fresh whole-mount walk
  (evidence/walk-index-0913z.txt, 09:16Z, 6,688 marker lines:
  std 3,436 + third 3,233 + esc 13 + variant 6): **X5HARVEST_OK
  checks=36 BAD=0, 3x byte-identical**. Agrees line-by-line with
  the 0840z addendum (different walk timestamp, same criterion).

## 2. Certified post-harvest state

- **Pre-harvest open set {r634 group far r3338 (gate-only),
  r2026 group far r30015 (indef-third)}: FULLY DISCHARGED.**
- **NEW forward-side open item born with this lane's own r3293
  measurement** (r1717 mechanism): partner r3293 (gate 15M
  result=2 @3,694,271; third pair node-identical result=2
  @4,296,829) has an unmeasured forward dup at **r26286
  (class 12301)** — a same-cap qualifying node-exact reproduction
  obligation at 15M. Open set == 1 group / 1 far row / 1
  qualifying / 0 exclusions. The next class-12301 lane must
  reproduce r3293's values exactly.
- Cross-cap 8 partners + 11 far rows all marked (unchanged).
- Walk delta vs the published 0419z walk-index fully explained
  (`evidence/walk-diff-vs-0419z.txt`): +101 lane markers, +11
  0419z-xcheck stage copies, 0 removed.

## 3. Indef rows (explicit handling, 0610z/0855z obligations)

- **Complete-INDEF (gate and third both INDET at all caps)**:
  r3310 (`0 30000000 30000000 indef` / `0 30000001 30000000
  indef`), r3326 (same shape). Counted as indef=2 in assembly.
- **Gate-decisive / third-INDET (r3294 shape)**: r3294 (gate
  LOSS(2) 4/4 node-exact @30M, 26,587,382; third both caps INDET),
  r3333 (gate WIN(1) 4/4 node-exact @30M, 26,138,845; third both
  caps INDET). Counted in loss/win by gate; two-impl coverage
  incomplete at lane caps (52 of 56 rows have two-impl agreement).
  40M escalation (b41 precedent) is the chain-owner's call, NOT
  adjudicated here.
- Escalation estimate (prediction, not adjudication): r3294
  26,587,382 x ~1.19 ≈ 31.6M and r3333 26,138,845 x ~1.19 ≈ 31.1M
  exceed the 30M third cap; a 40M cap would likely resolve both.

## 4. Erratum (parallel log, prose only)

The 0855z session log states r3338 third "result=2 @8,343,021";
the raw value is **8,342,021** (r3338.third.done, lane log, and the
assemble CSV agree). Prose transposition in that log only; no
evidence or verification was affected (its pincheck PASS=7 BAD=0
recorded the correct value).

## 5. Verification layers now in place for this lane

0610z midflight audit (26 rows) → 0735z audit2 (43 rows) → 0840z
preharvest audit (51 rows frozen) + X5-harvest addendum (open set)
→ 0855z audit3 (53 rows) + on-mount harvest verification →
**this kit (56/56 final, publication)**. All layers BAD=0.

## 6. Epistemic status

- **11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT
  consumed; all 56 rows adoption-pending scratch; WIN/LOSS
  adjudication is chain-owner only; result=1/2 are per-row df-pn
  gate results, NOT board verdicts.
- check.py/build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task); mount used
  read-only; the lane was never touched by this session.
