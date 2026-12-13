# n11 class-20417 lane completion (2026-12-13 0815z): LANE20417_DONE, owner-side completion record

Owner-side completion record for the class-20417 closeout lane
(`_n11-182nd-class20417-lane/`, probe worklist rows 6840-6897, 58
rows, FULL CLASS), published by the 2026-12-13 ~07:55Z long-term
lane session that resumed it (resume claim `4fe3af7b`,
`research/log/2026-12-13-n11-20417-20423-lane-resume-claim-0755z.md`).

## Completion facts

- The lane was launched 2026-12-12 08:39:35Z (launch claim
  `research/log/2026-12-12-n11-20417-lane-launch-claim-0840z.md`),
  suffered four driver mortalities in the 2026-12-12 container-reset
  wave (claim Addenda 1-3: ~09:09Z, ~09:46Z, ~10:13:30Z, and the
  ~10:50Z reset that also killed the 20423 lane), and was resumed
  by this session at 07:54:38Z from 50/58 rows complete (plus the
  partial r6890). **LANE20417_DONE 2026-12-13 08:14:46Z**: 58/58
  rows gate + third complete, zero progress loss across all
  mortalities (per-pass guards).
- Pinned-assembler run (this session, from raws only): **BAD=0**,
  rows_total=58, measured=58, pending=0, **win=0 loss=58 indef=0**,
  two-implementation agreement 58/58. All rows resolved at the 15M
  cap (zero 30M escalations); every row result=2 (LOSS-side battery
  code). Verdicts NOT consumed; adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only; nodes are df-pn ledger counts, not
  distances.
- Raw transcripts (pinned consolidate script): 928 gate lines /
  116 third lines / 9 k18 lines. Gather: 708 files / 222,154 bytes
  / sha256 `c0f6f9b1...`.
- k18 calibration recorded in-lane: gate `88,0,15000000,2,2794769`
  x2 passes, third prefix `third,k18cal,5,88,88,2,3206199,1825665`.

## Obligation discharges (machine-verified node-exact from the results CSV)

- **r6849 == r842** (class 16901, 153rd-lane pin): gate 15M
  result=2 @6,115,460; third pair result=2 @7,010,880
  pair-identical. MATCH (first observed mid-flight by the 0900z
  laneside xcheck).
- **r6884 == r912** (class 19749, 153rd-lane pin): gate 15M
  result=2 @2,448,637; third pair result=2 @2,748,333
  pair-identical. MATCH.
- **r6876 == r6838** (class 19299, 0835z forward valuepin): gate
  15M result=2 @5,873,953; third pair result=2 @6,805,505
  pair-identical, key 1152921643119542272:66048, legal 100. Both
  sides now measured; the dup group closes node-exact with zero
  WIN/LOSS conflicts (see the 19299 completion record, same session).
- **r6894 == r8248** (class 20418, record-only forward anchor):
  r6894 gate 15M result=2 @7,381,639; third pair result=2
  @8,632,350 pair-identical, key 1155173373140008961:131072, legal
  102. Registers the expectation a future class-20418 lane must
  reproduce.
- **r6896 == r6951** (class 20423, MUTUAL r1717 pair): r6896 gate
  15M result=2 @5,905,403; third pair result=2 @6,862,801
  pair-identical, key 1155173373156786176:131072, legal 100. The
  20423 side (r6951) is measured by the 20423 lane resumed by this
  same session; the cross-lane node-identical check lands when
  that lane reaches r6951.
- r6851 == r1995 (class 16686) and r6869 == r6723 (class 18683):
  r1717 forward pairs; r6723 was measured by the 18683 lane
  (completion kit 1776dd87 lineage) -- cross-check at the next
  block-pin registry edition; r1995 unmeasured (no obligation).

## Relation to the standing plan

With 18683, 19299 and 20417 fully measured and 20423 in flight
(resumed by this session; its r6921 landed the lane pair's first
WIN-form row: gate 30M result=1 @23,876,171 + third pair result=1
@28,293,332 node-identical, adoption-pending scratch), the 0415Z
census closeout-queue head block is 3/4 closed on the lane side.
The 11th census edition over the post-block measured set remains a
future census session's duty. No verdict is consumed anywhere; the
standard 11x11 empty board, every central-reply root, the two-stone
root {60,27}, the third-move pair {100,108} and every closure class
(including 20417) remain UNKNOWN.

## Epistemic status

Standard 11x11 empty board: **UNKNOWN**. result=1/2 rows are
adoption-pending scratch battery values; WIN/LOSS adjudication
chain-owner only; nodes are df-pn ledger counts, not distances.
check.py / build.py not run (no repo checkout; n11-lane
convention). The user's computer is not reachable (scheduled
task); publication is via the GitHub API only.
