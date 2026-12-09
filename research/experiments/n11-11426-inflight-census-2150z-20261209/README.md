# n11 11426 lane mid-flight census + first live mid-lane run of the pinned ranks35 closeout verifier (2150z, 2026-12-09)

Third-party (repo-side scheduled task, no mount access) mid-flight
verification of the IN-FLIGHT class-11426 lane (`_n11-187th-class11426-lane`,
rows r7781-r7839, 59 rows, launched ~20:32Z by the mount session, claim
e61a5a7d). Two independent instruments, both run for the first time against
a live in-flight lane:

1. **The pinned, pre-registered closeout verifier** (`verify_closeout_ranks35.sh`,
   sha256 `c083eeb69f49633b28dc017ea03edc98ae521fc0d4130920c9e0179bbfd24cff`,
   kit `n11-ranks35-closeout-verifier-1650z-20261209`) was run against the
   live lane dir **while the lane was still running** -- the first real
   (non-fixture, non-post-DONE) execution of its documented mid-lane mode
   ("Runnable mid-lane: pending rows print STATE, not FAIL; S6 degrades to a
   STATE line"). Result: `CLOSEOUT11426V1_OK=270 BAD=0`, exit 0, stderr
   empty, run1 == run2 byte-identical (13,895 B each), S6 correctly degraded
   (PENDING=35, gate-done=24, third-done=24). Diff vs the pre-launch baseline
   `real-11426-run1.txt` (080bee69, OK=31 BAD=0) is progress-only: 269 added
   lines (PASS/CLOSED for completed rows), 35 removed lines (all
   PENDING/absent STATEs + the old SUMMARY), 0 FAILs added, 0 PASSes removed
   (`output/baseline-diff.txt`).

2. **A new frozen-scope census** (`scripts/midflight_census_11426.py`, pure
   stdlib): the 24 rows DONE at freeze time (r7781-r7804) were frozen by
   sha256 manifest (`input/freeze-manifest-11426.csv`, 305 row files + 6
   k18cal files + the frozen-row log-line hash); every census check is scoped
   to the immutable frozen set, so the census is deterministic while the lane
   progresses. Result: `MIDFLIGHT11426_OK=303 BAD=0`, exit 0, stderr empty,
   2 runs byte-identical (sha256 `c0ca073c...`).

## Headline findings (all verdict-level only; adoption is chain-owner only)

- 24/59 rows measured at freeze: 23 CLOSED (gate == third decisive, 4/4
  node-exact, A/B pair-identical), verdicts WIN(1)=2 / LOSS(2)=22.
- **Backward-dup obligations 3/4 verified node-exact mid-flight**: r7783 ==
  r1682 (gate `2 15410484 30000000` + third `2 17725822 30000000
  pair-identical`, including the pinned 30M escalation with the 15M rung
  4/4 INDET), r7785 == r1779, r7786 == r6389. r7819 (vs r1901) pending
  (row 39, driver had not reached at freeze).
- **Cross-pair B closed condition met mid-flight**: r7788 == r7721 (class
  9001) gate AND third node-exact (gate `2 4990242 15000000`, third
  `2 5835523 15000000 pair-identical`), read from the 9001 lane raws
  directly.
- **r7784 is TWO-IMPL-OPEN** (gate `1 26104448 30000000` decisive @30M
  after 15M 4/4 INDET escalation; third `0 30000001 30000000 indef` @30M,
  single-impl INDET): the r2182/r7695 precedent class. The parallel
  mount-side session ALREADY published the third-60M battery
  preregistration (commit 71cf1999, 21:34:19Z, log
  `2026-12-09-n11-r7784-third60m-prereg-2140z.md`) BEFORE this kit; this
  kit does not duplicate it and instead cross-confirms all four of its
  r7784 baseline sha256 pins against this kit's independently generated
  freeze manifest: **4/4 MATCH**
  (`output/prereg-71cf1999-crosscheck.txt`).
- All 311 frozen files byte-integrity-clean (final newline, no CR/NUL, no
  torn lines -- the 1845z byte-boundary split bug class), and immutable
  across the whole session (freeze-manifest re-hash on every census run).
- 11779 readiness re-verified: predictions pin `3970e60d...` intact, output
  dir contains only the predictions file, queue.txt = 59 rows r7899-r7957,
  NOT launched (queue order 9001 -> 11426 -> 11779).

## Driver-liveness observation (operational; RESOLVED by the parallel session)

The last artifacts synced to this sandbox were r7805's pp1 pair written
21:31:10Z (wall_s=6) and the log line `21:31:03 START r7805`; nothing further
had synced by ~21:43Z (12+ min vs ~2.3 min/row recent pace). At authoring
time this looked like driver death vs sync lag. The parallel mount-side
session's r7784 prereg (71cf1999, pushed 21:34:19Z) resolves it: the lane
driver (pid 470) was alive and concurrently running the remaining rows at
~21:40Z. The gap was knowledge-root sync lag toward this sandbox, not
driver death. The frozen rows are verified immutable either way, and the
verifier/census are read-only, so nothing in this kit depends on the
resolution.

## Provenance

Primary data is the synced knowledge-root copy of the mount session's own
lane output (`/home/user/knowledge/kyouen-research/_n11-187th-class11426-lane`),
NOT a repo-published blob (2030z-kit convention, disclosed). The verifier,
its MANIFEST, and the pre-launch baseline were fetched from pinned repo
blobs zero-transcription (batch fetch -> saved tool-result JSON -> jq -j
byte-exact extraction; all 13 kit files sha256-matched the published
MANIFEST before use). The census reads only the frozen manifest, the lane
dir, the 9001 lane raws (r7721), and the 11779 lane staging.

## Epistemic state

Standard 11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only; nodes
are df-pn ledger counts, not distances. check.py/build.py not run (no repo
checkout in sandbox; n11-lane convention). Mount unreachable (scheduled
task).
