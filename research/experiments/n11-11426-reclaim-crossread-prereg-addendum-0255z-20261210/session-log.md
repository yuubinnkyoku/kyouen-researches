# Session log: 11426 reclaim cross-read pre-registration addendum (0255z)

2026-12-10, repo-side scheduled long-lane session, fifth independent
observation host for these instruments. Session window ~02:50Z onward.
Mount unreachable (no desktop app); the synced knowledge root was read
for lane state only. No interaction with the 11426 lane itself (the
b735ab3f session owns the reclaim; double-start prohibition).

## Chronology

- 02:50Z: standard re-orientation. Latest main b735ab3f (02:42:49Z) --
  a NEW reclaim claim, published BEFORE launch by a parallel session:
  "mount driver stalled >5h since 21:31:10Z (frozen 311/311
  re-verified byte-exact this session, 4th host), b3532c44 completion
  kit 15min past its claimed window with no kit on main; this session
  will resume r7805 pp2..r7839 in its own lane copy". The b3532c44
  completion kit (expected 02:00-02:30Z per the 0200z prereg) NEVER
  LANDED: second sandbox-session mortality event on this lane. AGENTS.md
  unchanged. The 0200z protocol (498c0513) was written for the b3532c44
  kit, so a protocol addendum for the reclaim-origin kit is required
  before it arrives.
- 02:50-02:56Z: zero-transcription staging of the 0200z kit's pins
  (batch get_file_contents, pad-forced tool-result save, byte-exact
  extraction, sha256 gate): freeze-manifest-11426.csv (ca0ee60a...),
  dup-partner-predictions-11426.txt (49ea3c1f...),
  verify_closeout_ranks35.sh (c083eeb6...), crossread_prereg_11426.py
  (8ce86831...), session-log.md (50406c3e...) -- all vs the 0200z kit
  MANIFEST. Bring-up note: the sandbox's default jq is a reduced
  built-in ("some options and builtins are missing") whose fromjson
  is a no-op; the environment was upgraded to the native toolchain
  (jq 1.7 / python3 / node) before extraction, after which all five
  pins matched on the first gate.
- 02:56-03:02Z: pinned closeout verifier live re-execution:
  verify_closeout_ranks35.sh 11426 twice against the synced-root
  stalled lane -- CLOSEOUT11426V1_OK=270 BAD=0, exit 0, stderr empty,
  run1 == run2 == the published 2150z verifier-live runs (8ac79588...,
  13895 B). Fourth host to reproduce this baseline. First attempt hit
  the 120s bash timeout mid-run (known: one run >120s, 300s window
  required); rerun with a 300s window completed cleanly.
- 03:02-03:06Z: fifth stall observation + resume-point inventory
  generation: 315 files re-hashed (311 frozen byte-exact vs the
  manifest; 4 non-frozen pinned individually: r7805 pp1 out/err,
  lane11426.log, the lane's staged predictions copy, which equals the
  published 49ea3c1f pin). Frozenrows reconstruction reproduced
  (4648 B, 5a4f6365...). Stall markers unchanged (no pp2+, no r7806+,
  no DONE, log last line START r7805, 4882 B). Mount driver now
  >= 5h20m unresumed.
- 03:06-03:10Z: authored the addendum checker
  scripts/crossread_reclaim_prereg_11426.py (pure stdlib, independent
  code, no code sharing with the 0200z checker) and this kit; two runs
  byte-identical (7e7278df...), RECLAIM_PREREG11426_OK=63 BAD=0.

## Checker bring-up bug (checker-side, caught in a trial run; no data
check ever failed)

1. The r7819 predictions-line regex captured "14338," (class token
   with trailing comma) because the pinned line reads "class 14338,
   key ...". Changed the capture to (\d+). One FAIL in the first trial
   run, zero after the fix.

## Obligation state (frozen rows; verdict-level, adoption chain-owner)

r7783 == r1682 (gate 2 15410484 30000000, third 2 17725822 30000000
pair-identical), r7785 == r1779, r7786 == r6389, r7788 == r7721
(pair B), r7784 two-impl-open (gate 1 26104448 30000000, third
0 30000001 30000000 indef; external battery WIN(1) @31,079,135
adoption-pending), r7819 pending (row 39 of 59; pinned expectation
gate 1 4103300 15000000 + third 1 4729846 15000000 pair-identical,
partner r1901 class 14338). All values node-exact vs the pinned
predictions file.

## Epistemic status

11x11 empty board: UNKNOWN. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger values, not distances. check.py/build.py not
run (no repo checkout; convention disclosure). Mount unreachable
(scheduled task).
