# ADDENDUM: env reset + external main-tree wipe (1905z session, 2026-12-21)

## env reset ~19:42Z (slice1 killed mid-flight)

- Host reset ~19:42Z (the "Failed to execute Koyeb remote command" drop at
  ~19:41Z was the precursor, consistent with the known pattern) killed the
  slice1 launcher and both in-flight workers. The kit FS was lost.
- Published state at the reset: 15/59 done (ck1-ck5, all LOSS(2) two-impl
  @15M, 0 WIN, 0 legal mismatch). Lost unpublished: the in-flight keys
  354538-series none — precisely 354395 and 805744 (launched 19:35:05Z /
  19:38:22Z, not yet done at the reset).
- Recovery (established procedure): kit re-staged from published blobs
  (scripts/input byte-exact from the kit commit 92f12d7d, engines sha-pinned
  fail-closed; 15 done markers re-staged from the post-wipe main raws),
  k18cal reset-recovery bracket rr PASS 19:47:35Z (gate pp1/pp2 node-exact
  2794769, third 3206199/1825665 ttOverwrites=66792 clean — cross-reset
  determinism), slice2 resume 19:47:39Z (skip-grep correctly skipped the 15
  done keys; 354395/805744 re-measured fresh).

## external main-tree wipe 19:05:03Z (not caused by this lane)

- At 19:05:03Z commit a55f337c (Freebuff, "K2903 ...") replaced the entire
  main tree with a stale 17-file checkout, deleting research/knowledge items
  (1000+), AGENTS.md, all experiment kits including this one's non-output
  files, claims and logs. Full diagnosis:
  research/log/2026-12-21-main-tree-wipe-incident-1910z.md (fast-lane 1910z
  session). Git history is intact; the last complete pre-wipe commit is
  85aab98b11 (19:04:42Z).
- Impact on this battery: the kit non-output files (README, MANIFEST,
  scripts, input) and the 1905z claim were removed from the main worktree.
  The per-key raws published after the wipe (ck1-ck5, 19:22Z-19:39Z) were
  additions on top of the wiped tree and were never affected.
- Lane-scoped restoration (this session): the 32595 kit non-output files
  were re-published byte-exact from the kit commit 92f12d7d (commit
  93079be4, k18cal raws including the new rr rows); the 32198 closure kit
  (42 files), the 32198 claim CLOSED + session log (from closure commit
  95b3984b) and this battery's claim (from 85aab98b11) were restored in
  commits 9f669bd9 / 7bad1f0a / 94f289bd / 55631a52.
- Full-tree restoration remains the owner procedure per the incident log
  (`git checkout 85aab98b11 -- .` keeps all post-wipe additions, including
  every file of this battery). This addendum is lane-scoped recovery only.

## Measurement state after recovery

- 16/59 done at 19:50:37Z (805744 LOSS(2) two-impl @15M re-measured fresh:
  gate 4/4 node-exact 2,693,735, third A/B pair-identical 3,098,556 clean).
  354395 in flight. 0 WIN so far in this battery.
- Verdicts are NOT consumed. 11x11 empty board: UNKNOWN (unchanged).
