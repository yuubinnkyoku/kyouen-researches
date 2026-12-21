# session-log: e6 second-host re-execution (n11 long-term lane, 2026-12-10)

- 03:50Z: e5 second-host re-exec kit pushed (63ae2e4b) and fetch-back
  verified 8/8 byte-exact. Continuing the s11 e-series re-exec backlog
  in order: e6 (published 764630e0, K1996/K1997).
- 03:52Z: e6 kit fetched zero-transcription. git blob SHA-1 5/5 MATCH;
  MANIFEST pins re-verified against staged bytes. Dependencies (7 e3
  files, e4.log, e5.log) already staged byte-exact for the e4/e5
  re-execs; relative layout ../e3-.../../e4-.../../e5-... satisfied.
- 03:54Z: run1 `node scripts/e6_zclass_three_unit.js`: exit 0, ~2.9 s,
  TOTAL_BAD=0, S0 pins 9/9 OK.
- 03:55Z: run2: exit 0. run1 == run2 == published run1 == published
  run2, all byte-identical (sha256 44121319..., 31,311 B).
  Reproduced: scooped 95/95, DEAD 37,974, MIXED 44,254, boundLive
  79,196, dichotomy 0 failures, e5 full reproduction 95/95, bound
  updates on all 95 branches, hard-neither ledgers.
- 03:56Z: kit authored (README, session-log, verify x2, output x2,
  MANIFEST). Push to main as
  research/experiments/e6-zclass-three-unit-second-host-reexec-0400z-20261210/
  plus companion log research/log/2026-12-10-e6-second-host-reexec.md,
  after the pre-push main re-fetch and path-collision check.
- Standing items: 11426 reclaim completion kit still pending on main
  (expected ~04:10-04:30Z); cross-read protocol R1-R9 with pre-staged
  instruments remains ready. e7, e8, e9 remain in the re-exec backlog.
- 11x11 UNKNOWN; verdicts not consumed; check.py/build.py not run
  (no repo checkout, mount unreachable, disclosed per convention).
