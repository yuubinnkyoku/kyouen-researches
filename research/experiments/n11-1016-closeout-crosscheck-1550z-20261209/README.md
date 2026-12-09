# n11 1016-lane FULL-CLASS closeout cross-check, second implementation (script-first, PRE-COMPLETION edition)

`verify_closeout_1016.sh` is the independent third-party structural
verifier for the 1016 lane (`_n11-172nd-class1016-lane`, rows r2166..r2220,
55 rows), published BEFORE the relaunched driver completes the class
(script-first policy; 9df5d2ad / ce00c8fe / d4097ba8 precedent). It is the
1016 counterpart of `verify_closeout_5746.sh` (d4097ba8) and closes the
"1016 verifier not yet created" item recorded by the 14:0xZ long-lane
session.

The 1016 lane was reclaimed and relaunched at 14:16:32Z (claim 983ecd72,
predictions pinned BEFORE launch, sha256
315ff084edd29a979c011172395c03b55728208ee2019df20cf2348ac09f4b59).
This kit was authored ~15:0xZ from repo data only (the authoring session
could not reach the shared mount; see Limitations).

## What the verifier checks

- **P-block pins**: host_bin 36542394..., third_impl.js 08ea958f...,
  probe-worklist.csv 202992f5... (63,758 rows / 59,962 unique keys,
  re-derived structurally in P9/P10), k18.input.csv 40a6aa78..., the
  predictions pin (P5), k18cal.gate.ok (P6), the k18cal third calibration
  (P7, see Limitations), and the 55-row class-1016 segment (P8).
- **T-block generic per-row (r2166..r2220)**: no verdict expectations
  hardcoded. Per row: done-format (decisive 3-field vs `0 ... indef`),
  4-pass gate node-exactness at the max budget, done-vs-replay
  re-derivation, lower-budget escalation passes (4/4, node-exact,
  `0 <budget>` runlimit form), empty .err files, third A/B pair identity
  (fields excluding name/wall), third.done re-derivation, two-impl
  gate/third agreement, and the row-state classification (CLOSED /
  GATE-OPEN / TWO-IMPL-OPEN / INFLIGHT / PENDING as STATE lines, not
  FAILs). Runnable mid-lane.
- **S-block pinned expectations, read from the pinned predictions file**:
  - S1: pinned primaries with gate + third (r2173:
    `2 2280500 15000000` + `2 2577372 15000000 pair-identical`) must
    match lane raws byte-exact.
  - S2: pinned gate-only primary r2175 (`2 2578893 15000000`) byte-exact;
    its third, once present, must carry the pinned verdict LOSS(2) with
    `pair-identical` suffix. A WIN(1) third is a pinned-expectation FAIL
    (and the generic T9 two-impl check independently flags the
    gate-vs-third conflict).
  - S3: the 12-pair forward-dup map is NOT trusted from the comment: it
    is re-derived from the pinned worklist (string keys `$3":"$4`, per
    the dupkey_census.py column layout), classified intra / backward /
    forward, and compared pair-by-pair (row, partner, partner class)
    against the pinned comment map. Exactly 12 forward, 0 backward,
    0 intra expected.

## Authoring-time repo-side pre-verification (independent sources)

1. **Pinned primaries vs the 1445Z census snapshot** (raw-done-snapshot
   in n11-coverage-census-1445z-50-row-secured-20261209, commit
   d2d2b3b0): r2166..r2174 all gate+third done, and the pinned values
   r2173 `2 2280500 15000000` / `2 2577372 15000000 pair-identical`,
   r2175 `2 2578893 15000000` (third absent) match the snapshot
   byte-for-byte. The "10 rows fully closed + r2175 gate-done" reclaim
   state is independently confirmed.
2. **12 pinned partner rows vs class-planner.csv** (same census kit):
   every partner row sits inside its stated partner class's row range
   (12/12 OK; e.g. r24342 in class 919 rows 24331-24423, r40913 in
   class 1018 rows 40896-40996, ..., r18064 in class 12225 rows
   18064-18126). Five partners are the first row of their class.
3. **Predictions file byte-exactness**: the pinned predictions file
   round-trips from main at sha256
   315ff084edd29a979c011172395c03b55728208ee2019df20cf2348ac09f4b59
   (verified in the authoring sandbox).

## Logic tests (synthetic fixtures; the mount was unreachable)

The verifier's logic was validated against synthetic fixtures built by
`scripts/build_fixtureA.sh` plus the documented mutations. Test copies of
the script differ from the published script ONLY by sed-substituting the
ROOT path, the four engine/input pin sha256 constants (dummy fixture
bytes), and the P9/P10 worklist-size expectations (98 rows / 86 unique
keys in the fixture). The S/T-block logic and the predictions pin are
byte-identical to the published script.

- **fixture-A** (faithful replica of the lane's reclaim state; r2166..2174
  CLOSED with the REAL snapshot node counts, r2175 gate-only):
  `CLOSEOUT1016_OK=105 BAD=0`, two runs byte-identical
  (sha256 0f306679... both runs).
- **fixture-B** (branch coverage; r2170 with a 5M escalation, r2172
  GATE-OPEN full-INDET, r2174 TWO-IMPL-OPEN): `OK=108 BAD=0`; T5
  escalation checks, the no-B third protocol, indef node conventions
  (gate replay nodes==budget, third nodes==cap+1) and all three
  row-state STATE lines exercised.
- **fixture-C** (corruption detection): r2173 primary node corrupted,
  r2175 third flipped to WIN(1) against the pinned LOSS(2), partner
  class 919->999, an extra same-key forward partner: `BAD=7`, every
  planted corruption caught (S1.2173, T4.2173, S2.2175 verdict-vs-pin,
  T9.2175 two-impl conflict, S3.forward-pairs, S3.map-exact with an
  informative diff, P10).
- **fixture-D** (backward-dup detection): a same-key partner at row 100
  (<2166): `S3.backward-pairs` FAIL as designed.

## Limitations (disclosed)

- The authoring session ran as a scheduled task with NO mount access:
  the verifier has not yet been executed against the real 1016 lane
  raws. A mount-capable session should run it mid-lane now and re-run
  at LANE1016_DONE for the closeout (the 5746 precedent ran mid-lane
  with CLOSEOUT5746_OK=262 BAD=0).
- **P7 exact pin is inherited, not lane-read**: the 1016 lane's
  k18cal.third.txt was not readable at authoring time. The pinned value
  `third,k18cal,5,88,88,2,3206199,1825665` (cut -d, -f1-8) is inherited
  from the 5746 lane's published calibration pin (d4097ba8 P7): both
  lanes share byte-identical engine+input pins (P2/P4), so the
  deterministic calibration must agree. If the file is absent the check
  degrades to a STATE line; if it differs, treat the FAIL as an
  investigation signal (calibration-parameter divergence or file
  replacement), not as a verdict-chain error. A mount session may
  re-pin P7 from the lane's own raw and republish.
- The 12 forward partners were UNMEASURED at pin time; no verdict
  expectations exist for them by design (first measurement creates the
  node-exact reproduction obligation for the other side).

## Epistemic status

11x11 empty board remains UNKNOWN. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's;
nodes are df-pn ledger bookkeeping. check.py/build.py not executed in
the authoring sandbox (no repo checkout, disclosed per convention).
Personal computer unreachable (scheduled task run).
