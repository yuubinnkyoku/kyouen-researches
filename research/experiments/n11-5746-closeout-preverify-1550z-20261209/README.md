# n11 5746 closeout preverify: 191 OK / 0 BAD, 58/58 rows re-derived from primary raws, two-impl closed 58/58, 0 INDET, 0 pending; pinned second-implementation cross-check completion run 574 OK / 0 BAD

Read-only closeout preverify of the 5746 lane (216th lane, mount
_n11-216th-class5746-lane/output/), run AFTER the lane queue completed
(LANE5746_DONE 15:42:28Z Dec-9, 58/58 rows). Adapted from
preverify_14171.py (14171 closeout preverify, 171 OK). Nothing is
written to the lane dir by the preverify; the script writes only its
own snapshot and hash manifest.

## Checks (exit 0 iff PREVERIFY_BAD == 0)

- S1 snapshot: sorted (name, size) listing of the lane output dir
  (793 files: 116 done markers + per-pass raws + consolidated
  transcripts + k18cal + logs).
- S2 worklist: pinned probe-worklist sha (202992f5...); class-5746
  rows = 58; all done rows are pinned worklist rows; queue.txt
  sha-pinned (13350b9e...) and its 58 rows == class-5746 worklist
  rows; whole-worklist dupkey partner scan (recorded).
- S3 gate rows: every .done verdict re-derived from its 4/4 pp
  replays at the done cap (result+nodes node-exact, key/legal vs
  worklist). 0 INDET gates in this lane.
- S4 third rows: every .third.done re-derived from A/B raws (pair
  node-identity on fields 1-8,10-, wall excluded). 0 INDET thirds.
- S5 two-impl: third verdict == gate verdict on every resolved-third
  row (58/58, 0 conflicts).
- S6 sha256 of every file read (verification manifest,
  output/hashes-manifest.txt).
- S7 lane log: 40 surviving START lines for worklist rows, all
  key/legal agree with the worklist (NOTE: the completing
  generation's own START line was lost to the disclosed dual-driver
  mount-sync race; see Incidents).
- S8 dup-partner consistency: both pinned predictions files
  sha-verified (5d00c2b5... / d85079c8...); six cross-class duplicate
  keys key-equal in the pinned worklist and lane verdicts == pinned
  ledger expectations (r5390==r140 LOSS(2), r5391==r178 WIN(1),
  r5412==r360 WIN(1), r5442==r487 LOSS(2), r5443==r491 WIN(1),
  r5445==r384 WIN(1), 6/6 MATCH); r5414 third LOSS(2) @13,469,200
  @15M within the pinned 13.4-13.7M prediction range.

## Results

- gate 58 rows = 14 WIN(1) / 44 LOSS(2) / 0 INDET; third 58 rows =
  14 WIN(1) / 44 LOSS(2) / 0 INDET; two-impl agreement 58/58; 0
  pending rows. Class 5746 is fully measured with in-lane two-impl
  closure on every row (no external battery needed).
- All 3 preregistered dup predictions HIT (r5442 LOSS(2), r5443
  WIN(1), r5445 WIN(1) vs ledger r487/r491/r384); the 3
  already-measured anchors re-confirmed; r5414's node-range
  prediction HIT.
- Second implementation (pinned cross-check verify_closeout_5746.sh,
  published BEFORE completion in
  n11-5746-closeout-crosscheck-1430z-20261209, git blob
  d6fc50db64326887a3b235b8c45f113691e9a2f4, transcription verified
  byte-exact by blob SHA-1 before any run): completion runs
  CLOSEOUT5746_OK=574 BAD=0, x2 byte-identical
  (output/xcheck-closeout-run1/2.txt; final edition also appended to
  the crosscheck kit as README-final.md + closeout5746-final-run1/2).
- Lane's own assembler (assemble_lane5746.py): BAD=0, 58/58,
  two_impl_measured=58 agree=58, dup cross-check 6/6 ledger MATCH
  (output/assemble-verify-report-5746.txt, output/results-gate-5746.csv).

## Completion timeline (three driver generations, all disclosed)

- Gen "sibling" (claim 84402257 14:09:07Z, launch 14:09:10Z, pid
  1214, deadline 17:09:10Z) and gen "this-session" (duplicate claim
  66a0dd78 14:10:58Z, launch ~14:11:04Z, deadline 17:11:04Z, unaware
  of the sibling's claim) ran concurrently over r5414-r5416 with
  deterministic-identical outputs. The sibling disclosed the race
  (404ab828) and its driver stopped contributing after 14:12:36Z
  (r5416 gate). Concurrent duplicate work, machine-verified
  identical: r5414 third ran in BOTH generations (both LOSS(2)
  @13,469,200 pair-identical); r5415's gate 4-pass set mixes passes
  from both sandboxes (driver-verified node-exact across the mixed
  set); r5415 third sibling-gen only; r5416 gate sibling-gen only,
  r5416 third this-gen only.
- SYNC-RACE LOG LOSS: the this-session generation's early log lines
  (its LANE5746_START line, the 14:11:1x SKIP lines, START r5414
  14:11:13, r5414-third 14:12:32, START r5415 14:12:32) were
  clobbered in lane5746.log by the concurrent mount sync and are
  absent from the surviving log. Raw .out/.done files were NOT lost;
  every row is re-derived from raws by S3-S5. The surviving log's
  last LANE5746_START line (14:09:10Z pid 1214) therefore
  misattributes the completing generation; the surviving 14:12:52+
  lines are the this-session generation's.
- ~15:00Z sandbox env reset killed the this-session driver right
  after START r5432 (14:59:49Z; no r5432 artifacts from that
  generation). Generation 3 relaunched 15:06:1xZ (deadline
  18:06:08Z), resume-safe SKIPs confirmed, and carried the queue to
  LANE5746_DONE 15:42:28Z.

## Determinism

Two full preverify runs byte-identical
(output/preverify-output.txt, output/preverify-output-run2.txt;
snapshot.txt and hashes-manifest.txt also identical across runs -
the lane dir is static, driver exited at DONE). Two full cross-check
runs byte-identical.

## Incidents (disclosed)

- Transcription erratum (caught pre-run): this session's first
  hand-transcription of the pinned verify_closeout_5746.sh had two
  deviations from the published blob (S1 `$3` vs `$t3`; one `T8.`
  vs `T9.` label), detected by git blob SHA-1 comparison
  (1a65a297... then a5330d2e... != d6fc50db...) and fixed by
  per-line checksum diff BEFORE any execution; the executed file is
  byte-exact with the published blob. No run ever executed a
  deviating script. (Same lesson as the r5853bat fetch-back erratum:
  blob comparison is mandatory for every transcription.)
- The duplicate-claim/launch race itself (both claims published on
  main ~2 min apart, each session unaware of the other; the sibling
  stood down per its own disclosure 404ab828).

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class UNKNOWN at
all times. Class 5746's 58 rows are measured with two-impl closure
but the verdicts are NOT consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. nodes figures are df-pn bookkeeping, not win/loss
distance. check.py / build.py not run (no repo checkout on this
host; standing disclosure). User's computer unreachable (scheduled
task run).
