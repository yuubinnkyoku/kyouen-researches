# session-log: e5 second-host re-execution (n11 long-term lane, 2026-12-10)

- 03:44Z: e4 second-host re-exec kit pushed (a1e37aea) and fetch-back
  verified 8/8 byte-exact. Continuing the s11 e-series re-exec backlog
  in order: e5 (published a844d1b1, K1994/K1995) is next.
- 03:46Z: e5 kit fetched zero-transcription. git blob SHA-1 5/5 MATCH;
  MANIFEST pins re-verified against staged bytes. Dependencies (7 e3
  files, e4 run1 log) already staged byte-exact for the e4 re-exec.
- 03:47Z: first launch ENOENT: the local e4 dependency directory used a
  short alias; the script resolves ../e4-global-neither-threshold-20261209/
  by relative path. Renamed the staging directory to the published kit
  name; no content touched, no script modified (disclosed).
- 03:47Z: run1 `node scripts/e5_zclass_pattern.js`: exit 0, ~2.8 s,
  TOTAL_BAD=0, S0 pins 8/8 OK (7 e3 + e4.log).
- 03:48Z: run2 (`run2` argument): exit 0. run1 == run2 == published
  run1 == published run2, all byte-identical (sha256 50462d03...,
  23,282 B). Reproduced: 117,170 classes, dichotomy failures 0,
  172/172 orbits single-class, scooped bound updates, canonical known
  sum 193 (e4 S6b erratum), pos(121138,35369) 6/6 hard-neither.
- 03:49Z: kit authored (README, session-log, verify x2, output x2,
  MANIFEST). Push to main as
  research/experiments/e5-zclass-pattern-second-host-reexec-0355z-20261210/
  plus companion log research/log/2026-12-10-e5-second-host-reexec.md,
  after the pre-push main re-fetch and path-collision check.
- Standing items: 11426 reclaim completion kit still pending on main
  (expected ~04:10-04:30Z); cross-read protocol R1-R9 with pre-staged
  instruments remains ready. e6-e9 remain in the re-exec backlog.
- 11x11 UNKNOWN; verdicts not consumed; check.py/build.py not run
  (no repo checkout, mount unreachable, disclosed per convention).
