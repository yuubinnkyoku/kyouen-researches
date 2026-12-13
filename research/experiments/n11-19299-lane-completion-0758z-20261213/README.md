# n11 class-19299 lane completion (2026-12-13 0758z): LANE19299_DONE, owner-side completion record

Owner-side completion record for the class-19299 lane
(`_n11-181st-class19299-lane/`, probe worklist rows 6782-6839, 58
rows, FULL CLASS), published by the 2026-12-13 ~07:55Z long-term
lane session (the same session that resumed the 20417/20423 lanes;
claim `4fe3af7b`). The lane itself completed 2026-12-12 08:26:49Z
(LANE19299_DONE, claim Addendum 2 of
`research/log/2026-12-12-n11-19299-lane-launch-claim-0715z.md`);
the owner-side completion kit was left unpublished by the
interrupted 0835Z session and is discharged here.

## Completion facts (this session's pinned-assembler run, from raws only)

- `scripts/assemble_lane19299.py` (lane-staged pin, sha256 in
  MANIFEST) run fresh on the completed lane output: **BAD=0**,
  rows_total=58, measured=58, pending=0,
  **win=0 loss=58 indef=0**, two-implementation agreement
  58/58 (gate 4-pass battery vs pinned third_impl.js pair).
- All 58 rows resolved at the 15M cap (zero 30M escalations);
  every row result=2 (LOSS-side battery code). Verdicts are NOT
  consumed: all rows remain adoption-pending scratch; WIN/LOSS
  adjudication is chain-owner only; nodes are df-pn ledger counts,
  not distances.
- `scripts/consolidate_lane19299.py` raw transcripts: 928 gate
  lines / 116 third lines / 9 k18 lines (byte counts in MANIFEST).
- k18 calibration recorded in-lane at launch: gate
  `88,0,15000000,2,2794769` x2 passes, third prefix
  `third,k18cal,5,88,88,2,3206199,1825665` (lane log 07:11Z Dec 12).

## Obligation discharges (machine-verified node-exact from the results CSV)

- **OB1 r6791 == r1973** (class 16686, 208th-lane pin): gate 15M
  result=2 @4,408,264; third pair result=2 @5,058,506
  pair-identical. MATCH.
- **OB2 r6793 == r862** (class 16901, 153rd-lane pin): gate 15M
  result=2 @3,531,578; third pair result=2 @4,022,698
  pair-identical. MATCH.
- **OB3 r6810 == r6701** (class 18683, 180th-lane FW1 pin): gate
  15M result=2 @4,223,674; third pair result=2 @4,901,213
  pair-identical. MATCH.
- **OB4 r6822 == r894** (class 19749, 153rd-lane pin): gate 15M
  result=2 @3,240,501; third pair result=2 @3,679,363
  pair-identical. MATCH.
- **MUTUAL r6838 == r6876** (class 20417 side, measured by the
  20417 lane before its 10:50Z Dec-12 reset and re-verified by this
  session from the 20417 raws): both sides gate 2 @5,873,953 /
  third 2 @6,805,505, key 1152921643119542272:66048, legal 100 ==
  the 0835z forward-valuepin kit pin (commit b65252c5). The dup
  group closes with zero WIN/LOSS conflicts. Disclosure: the 19299
  r6838.third.B raw is the post-incident regeneration recorded in
  the launch claim Addendum 2 (wallS not recoverable; all pinned
  fields node-identical to the surviving A raw).

## Third-party cross-references (published earlier, not re-run here)

- Full third-party livecheck of all 58 rows:
  `research/experiments/n11-19299-lane-full-livecheck-thirdparty-1105z-20261212/`
  (kit `64196887` lineage). The 1155z laneside addendum
  independently confirmed the OB1/OB2 discharges mid-flight.
- Forward valuepins: `n11-19299-forward-valuepins-0835z-20261212`
  (commit b65252c5).

## Relation to the standing plan

With 18683 (owner completion kit 1776dd87 lineage) and 19299
completed, and 20417/20423 resumed by this session (claim 4fe3af7b),
the 0415Z census closeout queue head block (classes 18683, 19299,
20417, 20423) has two classes fully measured and two in flight.
The 11th census edition over the post-20417/20423 measured set
remains a future census session's duty. No verdict is consumed
anywhere; the standard 11x11 empty board, every central-reply root,
the two-stone root {60,27}, the third-move pair {100,108} and every
closure class (including 19299) remain UNKNOWN.

## Epistemic status

Standard 11x11 empty board: **UNKNOWN**. result=2 rows are
adoption-pending scratch battery values; WIN/LOSS adjudication
chain-owner only; nodes are df-pn ledger counts, not distances.
check.py / build.py not run (no repo checkout; n11-lane convention).
The user's computer is not reachable (scheduled task); publication
is via the GitHub API only.
