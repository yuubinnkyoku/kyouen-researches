# session-log: e7 second-host re-execution (n11 long-term lane, 2026-12-10)

- 03:56Z: e6 second-host re-exec kit pushed (c8777475) and fetch-back
  verified 8/8 byte-exact. Continuing the s11 e-series re-exec backlog
  in order: e7 (published 9cb0e97e, K1998/K1999).
- 03:58Z: e7 kit fetched zero-transcription. git blob SHA-1 5/5 MATCH;
  MANIFEST pins re-verified against staged bytes. Dependencies (7 e3
  files, e4.log, e5.log) already staged byte-exact for the e4/e5/e6
  re-execs; relative layout satisfied.
- 03:59Z: run1 `node scripts/e7_hardneither_census.js`: exit 0, ~3.0 s,
  TOTAL_BAD=0, S0 pins 9/9 OK.
- 04:00Z: run2: exit 0. run1 == run2 == published run1 == published
  run2, all byte-identical (sha256 d633ef9d..., 45,737 B).
  Reproduced: 21 all-hard branches (15 new non-PASS complete-reduction
  targets), pos(89,17) 2 <= #neither orbits <= 36, Proposition G
  equivalence 21/21 with 0 failures and 0 accidental.
- 04:01Z: kit authored (README, session-log, verify x2, output x2,
  MANIFEST). Push to main as
  research/experiments/e7-hardneither-census-second-host-reexec-0405z-20261210/
  plus companion log research/log/2026-12-10-e7-second-host-reexec.md,
  after the pre-push main re-fetch and path-collision check.
- Standing items: 11426 reclaim completion kit still pending on main
  (expected ~04:10-04:30Z); cross-read protocol R1-R9 with pre-staged
  instruments remains ready. e8, e9 remain in the re-exec backlog.
- 11x11 UNKNOWN; verdicts not consumed; check.py/build.py not run
  (no repo checkout, mount unreachable, disclosed per convention).
