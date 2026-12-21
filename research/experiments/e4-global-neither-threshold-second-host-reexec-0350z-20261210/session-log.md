# session-log: e4 second-host re-execution (n11 long-term lane, 2026-12-10)

- 03:36Z: session resume after compaction. Latest main re-fetched (HEAD
  ea785890). Parallel-session landscape re-read from the commit log:
  cap-complex rounds 64-68 re-exec backlog complete (09d61eff);
  e3 (ea785890), e10 (5229a6e6), e11 (e9bbb70e), e12 (586a84e5) already
  re-executed by parallel sessions / this lane. e4-e9 remain without
  second-host re-execution kits; e4 (published 970980bc, manifest
  erratum a844d1b1) is the oldest, so it is picked first.
- 03:38Z: e4 kit + 7 pinned e3 inputs fetched zero-transcription.
  git blob SHA-1 5/5 kit files and 7/7 e3 inputs MATCH; the 7 input
  sha256 pins hard-coded in the published script all MATCH; published
  MANIFEST pins re-verified against staged bytes.
- 03:40Z: run1 `node scripts/e4_global_neither_threshold.js`: exit 0,
  ~2.8 s, TOTAL_BAD=0, all S0-S7 gates OK.
- 03:41Z: run2: exit 0, byte-identical to run1 (cmp). Both runs match
  the published logs on all 11,709 published bytes; the only
  difference is the final 0x0A that raw stdout emits and the published
  blobs omit (disclosed in verify/determinism-check.txt).
- 03:42Z: kit authored (README, session-log, verify x2, output x2,
  MANIFEST). Push to main as
  research/experiments/e4-global-neither-threshold-second-host-reexec-0350z-20261210/
  plus companion log research/log/2026-12-10-e4-second-host-reexec.md,
  after the pre-push main re-fetch and path-collision check.
- Standing items this session: the 11426 reclaim completion kit
  (b735ab3f lane, expected ~04:10-04:30Z) is still pending on main;
  the pre-registered cross-read protocol (1193dfdb ADDENDUM, R1-R9)
  with pre-staged instruments remains ready and is the lane's primary
  pinned item once that kit lands. No interaction with that lane here.
- 11x11 UNKNOWN; verdicts not consumed; check.py/build.py not run
  (no repo checkout, mount unreachable, disclosed per convention).
