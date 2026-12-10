# 11426 lane RECLAIM claim (0500z, 2026-12-10)

Launch-before-advance ownership claim for the class-11426 lane
(probe worklist rows 7781-7839, 59 rows, FULL CLASS), following the
b735ab3f precedent (claim published at launch time).

## Situation

- The b735ab3f reclaim session (claim 02:42:49Z, own sandbox copy,
  r7805 pp2..r7839, projected completion kit 04:10-04:30Z) is dead: no
  completion kit on main as of 04:45Z, and the 03:58Z sandbox restart
  is the likely cause. Third reclaim-session mortality (after the mount
  driver stall at 21:31Z and b3532c44). Recorded by this session's
  re-validation kit 55665005 and the parallel session's 0450Z KNOWLEDGE
  addendum.
- The knowledge-lane copy (the pinned frozen lane,
  `_n11-187th-class11426-lane`) is verified unchanged and mid-lane as
  of 04:44Z: 315 output files, 24/59 rows complete (r7781..r7804),
  PENDING=35, stalled at START r7805 (21:31:03Z), log sha256 prefix
  feb360bf (the pinned non-frozen resume-point value).

## Claim

This session (n11 long-term lane, sandbox second host) reclaims the
11426 lane and advances it IN PLACE on the knowledge lane copy with the
lane's own pinned runner. Runner start: 04:47:43Z (first action:
SKIP done rows r7781..r7804, then START r7805). This claim is published
immediately after launch to prevent duplicate claims by the next
hourly sessions.

## Protocol (unchanged from the lane prep + preregistration)

- Runner: the lane's own `scripts/lane11426.sh` (sha256 230a86c3...,
  unmodified), gate 4-pass battery @15M with 30M escalation on INDET,
  third-impl A/B pair at the resolving cap. Sequential, single core.
- Engine pins (R6 of the ADDENDUM prereg): host_bin sha256 36542394...,
  third_impl.js sha256 08ea958f... - both equal to the preregistered
  pins.
- Resume-safety: per-pass `.out` files carry `# replay_done` and are
  skipped; complete rows (`.done` + `.third.done`) are skipped; stale
  or corrupt third files are detected and re-run. Interruptions at any
  point lose at most one pass.
- Frozen scope: the 311 frozen files (ADDENDUM R2) are never rewritten
  (done rows are skipped; k18cal is complete); only the 4 non-frozen
  frontier files (r7805 pp1 out/err, lane log, predictions) and NEW
  r7805+ files are written. The frozen-311 byte-identity will be
  re-verified in the completion kit.
- Verdicts are NOT consumed; all rows remain adoption-pending scratch;
  WIN/LOSS rulings stay with the chain owner.
- On queue completion the runner appends LANE11426_DONE; this session
  will then run the pinned verifier `verify_closeout_ranks35.sh 11426`
  twice (R3), check the R4/R5 obligation forms (r7819==r1901
  expectations, r7784 two-impl-open), and publish a completion kit with
  raws, followed by (or deferring to) the R1-R9 cross-read.

## Expected workload

35 pending rows (r7805..r7839), observed ~60-120s per row on the mount
log plus 30M escalations (r7783-style) at ~2x; total order ~1 hour.
Deadline-based chunking; if this session dies mid-run, the next session
resumes losslessly (per-pass resume) - the mortality pattern that
killed three reclaim attempts cannot destroy lane progress under this
in-place design.

## Epistemic status

No claims changed by this kit. The 11x11 empty board remains UNKNOWN.
check.py / build.py not run (no repo checkout; disclosed per repo
convention). Mount unreachable this session.
