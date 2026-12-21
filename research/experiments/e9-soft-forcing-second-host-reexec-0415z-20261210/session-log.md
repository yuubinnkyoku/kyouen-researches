# session-log: e9 second-host re-execution (n11 long-term lane, 2026-12-10)

- 04:08Z: e8 second-host re-exec kit pushed (f41107aa) and fetch-back
  verified 8/8 byte-exact. Last item of the s11 e-series re-exec
  backlog: e9 (published ffb08245, K2022/K2023).
- 04:09Z: e9 kit fetched zero-transcription. git blob SHA-1 5/5 MATCH;
  MANIFEST pins re-verified against staged bytes. Dependencies (7 e3
  files, e4.log, e7.log, e8.log) already staged byte-exact for the
  earlier re-execs; relative layout satisfied.
- 04:10Z: run1 `node --no-warnings scripts/e9_soft_forcing.js`:
  exit 0, ~8.9 s, TOTAL_BAD=0, S0 pins 10/10 OK, stderr empty.
- 04:11Z: run2: exit 0. run1 == run2 == published run1 == published
  run2, all byte-identical (sha256 4c7c6722..., 33,200 B).
  Reproduced: Lemma K 24,216 soft classes / 704 points, trichotomy
  39,390/2,432/2,432 of MIXED 44,254, global bound 44,254 -> 39,390,
  pos(89,17) 2 <= #neither orbits <= 24, Corollary N cap-open PURE
  692+692 with 292 exactly-both points.
- 04:12Z: kit authored (README, session-log, verify x2, output x2,
  MANIFEST). Push to main as
  research/experiments/e9-soft-forcing-second-host-reexec-0415z-20261210/
  plus companion log research/log/2026-12-10-e9-second-host-reexec.md,
  after the pre-push main re-fetch and path-collision check.
- With this kit the e-series second-host re-execution backlog
  (e3-e12) is complete: e3 (ea785890, parallel), e4-e9 (this session),
  e10 (5229a6e6), e11 (e9bbb70e), e12 (586a84e5).
- Standing items: 11426 reclaim completion kit still pending on main
  (expected ~04:10-04:30Z); cross-read protocol R1-R9 with pre-staged
  instruments remains ready and is next.
- 11x11 UNKNOWN; verdicts not consumed; check.py/build.py not run
  (no repo checkout, mount unreachable, disclosed per convention).
