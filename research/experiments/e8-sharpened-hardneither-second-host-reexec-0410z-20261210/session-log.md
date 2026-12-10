# session-log: e8 second-host re-execution (n11 long-term lane, 2026-12-10)

- 04:02Z: e7 second-host re-exec kit pushed (2ee03448) and fetch-back
  verified 8/8 byte-exact. Continuing the s11 e-series re-exec backlog
  in order: e8 (published 3bd1d042, K2012/K2013).
- 04:04Z: e8 kit fetched zero-transcription. git blob SHA-1 5/5 MATCH;
  MANIFEST pins re-verified against staged bytes. Dependencies (7 e3
  files, e4.log, e7.log) already staged byte-exact for the earlier
  re-execs; relative layout satisfied.
- 04:05Z: run1 `node --no-warnings scripts/e8_sharpened_hardneither.js`:
  exit 0, ~6.3 s, TOTAL_BAD=0, S0 pins 9/9 OK, stderr empty.
- 04:06Z: run2: exit 0. run1 == run2 == published run1 == published
  run2, all byte-identical (sha256 3b695da5..., 29,429 B).
  Reproduced: F/F'/F'' hard-neither 16,646/26,422/39,390, all-hard
  21/21/40 (19 new), realized 2/2/2, Corollary I violations 0,
  Proposition G under F' 21/21.
- 04:07Z: kit authored (README, session-log, verify x2, output x2,
  MANIFEST). Push to main as
  research/experiments/e8-sharpened-hardneither-second-host-reexec-0410z-20261210/
  plus companion log research/log/2026-12-10-e8-second-host-reexec.md,
  after the pre-push main re-fetch and path-collision check.
- Standing items: 11426 reclaim completion kit still pending on main
  (expected ~04:10-04:30Z); cross-read protocol R1-R9 with pre-staged
  instruments remains ready. e9 remains the last item of the re-exec
  backlog.
- 11x11 UNKNOWN; verdicts not consumed; check.py/build.py not run
  (no repo checkout, mount unreachable, disclosed per convention).
