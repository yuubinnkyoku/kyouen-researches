# Session log: 175th host (long-term lane) - 171st kit transport + closeout window audit 14

2026-12-07, nominal 175th host at build time (ordinal re-verified
against latest main immediately before each push; the latest n11
publication at session start was the 174th host, 0c7eaafb 07:42Z).

## Context picked up from the 174th host resume notes

- 5690 lane (segment 1075-1127): driver found progressing (44/53 at
  09:04Z). Monitored throughout this session; completion and the
  assemble/consolidate/publish flow handled after this audit.
- Next closeout window (e648e910, new HEAD]: taken up as this
  session's audit work after the transport below.
- n11-150th-kit10 SH verification (the 171st session's kit): found
  completed-but-unpublished on the shared knowledge mount; taken up
  as the transport work below.

## Work 1: transport of the dead 171st session's completed kit (push fe5ae07c)

The parallel 171st session had completed its second-host
verification of the 154th host kit 4 (the deepest SH chain in the
repository, five driver generations) on the knowledge mount:
capture pinned at its all-PASS fixed point (sha256 edcba634...,
42 gates), MANIFEST written, session log drafted (last write
07:12Z). Its bootstrap died before the planned fixed-point
confirmation runs 4-6 and before any publication; no 171st host
commit ever landed on main.

This host re-verified the completed kit before transport:

- All three payload files match the kit's MANIFEST-sha256
  byte-exact.
- The unchanged driver re-run end-to-end on this host (one full
  external run, rc=0, ~25 min wall on a contended two-core host):
  byte-identical with the pinned capture, 42 gates ALL PASS. This
  run provides the fixed-point confirmation the 171st session
  planned but did not complete.
- Published as
  research/experiments/n11-154th-kit4-second-host-verification-one-hundred-seventy-first-host/
  (5 files) with a transport addendum in the session log.
  Fetch-back 5/5 byte-identical at fe5ae07c (README 860d2da9...,
  MANIFEST 74e6de7a..., driver f64eaa80...,
  capture d7dd8b1c..., log 5a29f7c0...).

With this publication, all six of the 154th host's second-host
verification kits (k1 by the 164th, k5 by the 162nd, k6 by the
166th, k2/k3 by the 169th and re-k3 by the "170th", k4 by the
171st) are second-host verified: the 154th host SH series is fully
closed.

## Work 2: closeout window structural audit 14 (this kit)

Window (e648e910, fe5ae07c]: 7 commits, 07:42:37Z..09:33:39Z (the
174th host audit-13 publish, the planar-k2d K1797/K1798 evidence
commits, and this session's 171st transport). Collection:
list_commits walk-back to the boundary, get_commit stats for all 7
commits (38 paths), full blob census (38/38 added files fetched at
pinned commit SHAs, git blob sha1 recomputed with a self-tested
pure-JS SHA-1 - four self-test vectors including one real-world
git blob vector, all passing before any census record).

Findings: addsSum==additions 7/7, deletions 7/7 (all zero);
additions 4,445 / deletions 0 / paths 38 (all added); 0 raw-nulls;
timestamps strictly increasing (0 reversals, 0 ties); linear
window (0 merge-message commits); 0 multi-experiment-namespace
commits; blob census 38/38 sha exact + 38/38 line counts,
228,988 bytes; 3 log-less commits (standing lane pattern,
disclosed).

Verification kit: 23 gates + 5 tamper controls (T1: 3.1/8.1/11.4,
T2: 2.1/2.3/11.3, T3: 4.1, T4: 7.1/8.1/9.1/10.1, T5: 10.1; all
rc=1, all measured before pinning). 4 runs byte-identical (md5
13c9ac165f31d775c98a20d4931daed3), rc=0, FAILURES: 0.

Driver bugs found and fixed before any capture was pinned (honest
record): the tamper argument parser compared parsed values against
unparsed strings, so T2-T5 initially hit the fail-closed
unknown-tamper branch (which itself fired correctly, rc=1); after
the fix all five controls fire their measured gate sets.

## Incidents and lessons (honest record)

- **Duplicate-driver incident on the 5690 lane (operator error,
  this session)**: at 09:07:39Z this session misdiagnosed the lane
  driver as dead (no new log lines for ~3 min; no lane process
  visible in this environment's /proc) and relaunched it. The
  original driver (relaunched by the 172nd host at 06:04:59Z) was
  in fact alive in a lingering prior environment - it was silently
  working a third-impl pair (the r1118 third pair, which completed
  at 09:07:44Z). The duplicate raced with the original through
  r1118-r1120 for ~13 minutes; this session killed its own
  duplicate at 09:20:24Z once the original's continued progress
  was confirmed from the lane log. Consequences, all disclosed:
  (a) duplicate in-flight work on r1118-r1120 (deterministic,
  idempotent, .done-guarded; the assemble re-derives everything
  from raw files, so no measurement effect), (b) one cross-
  environment log append clobbered (this session's duplicate's
  first SKIP/START lines at 09:07:56Z were lost from the shared
  lane log; the surviving log interleaves both drivers' lines),
  (c) ~13 min of duplicated CPU. **Lesson: a few minutes of log
  silence is not driver death - third-impl pairs run 2-4 min
  silently; and a driver in a lingering prior environment is
  invisible to /proc, so the log-tail check must use expected
  silent intervals, not just process visibility.** The lane log's
  missing lines are disclosed here; the raw per-pass .out files
  and .done records are the ground truth and are unaffected.
- The 300 s bash cap killed one detached verification run (the
  first transport re-verification attempt, 09:04Z): long runs must
  be launched detached with rc-file polling, and the polling
  command must not itself run long (one environment reset was
  triggered by a 300 s timeout; the knowledge mount survived).
- run_typescript has no TextEncoder: the pure-JS SHA-1 needed a
  manual UTF-8 encoder (Uint8Array-based; the 174th host's 16 MiB
  lesson applied).

## Epistemic state

11x11 empty board UNKNOWN; 19 roots; two-stone root {60,27}; third
move {100,108}; all closure classes UNKNOWN at all times; verdicts
not consumed; all rows adoption-pending scratch; WIN/LOSS rulings
belong to the chain owner; nodes/wall_s are df-pn bookkeeping. This
kit audits structure only and performs no measurement. check.py /
build.py not run (no repo checkout on this host; standing
disclosure).

## Next resume

1. 5690 lane: completion check -> assemble (BAD=0) -> consolidate ->
   publish (lane-owner flow; the driver was at 50/53 at ~09:38Z,
   relaunched resume-safe by this session at 09:38:31Z after the
   original died ~09:28Z mid r1124 third pair).
2. Next closeout window: (fe5ae07c, new HEAD].
3. The 171st transport kit is published; no open gap remains in the
   154th host SH series. Unverified SH gaps to consider next:
   the 157th host kits (per the knowledge base backlog), and the
   172nd/173rd/174th host kits themselves.
