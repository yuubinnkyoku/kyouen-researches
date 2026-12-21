Session log (2026-12-09 ~17:55-18:1xZ, long-lane session, scheduled task):

1. Re-established local state after sandbox replacement: the 1445Z
   snapshot parts, ledger CSV parts, 5746 closeout files and census
   outputs were re-fetched from main and git-blob-verified byte-exact
   (20/20). The 1016 real-midlane files were NOT in the surviving
   tool-results and were re-fetched from the 1016 kit (8b63bc15):
   real-midlane-16of55-v2-run1.txt (261c9be5), preverify run1
   (70a9512e), README-real-midlane (4558360d) -- 3/3 blob-verified.
2. Verified the delta is computable without the (unpublished,
   mount-only) probe worklist: the v4 parser's worklist filter is a
   no-op on published snapshots (unfiltered scan = 2,163 gate /
   2,028 third rows, exactly the published filtered counts).
3. Built scripts/delta_census.py (S0-S7, 104 checks): baseline
   reproduction, 5746 pre/post cross-checks (snapshot vs results CSV
   vs preverify S3/S4 vs assemble vs lane log), 1016 pre/post
   (snapshot vs real-midlane preverify/v2), 6 ledger anchors
   (key+verdict MATCH, partners absent from raw), delta computation,
   post-state conflict scan. Two runs byte-identical.
4. Findings that correct the previous session's interim predictions:
   row-secured 50 -> 51 (not 52); closed dup groups unchanged at 49
   (not +3) -- the 6 anchor pairs close at verdict level only, their
   partner rows are ledger-measured but never raw.
5. Published this kit + research/log entry directly to main (no
   branch/PR, per repo policy). No verdict consumed; 11x11 UNKNOWN.
