# Session log: 1016 closeout execution (1845Z, 2026-12-09)

Long-lane mount session (started ~18:11Z). Mount reachable; repo via
GitHub connector; no repo checkout (check.py/build.py not run,
convention disclosure).

Chronology (UTC):

- 18:12Z: confirmed both lane drivers ALIVE on the mount (1016 gen-5 at
  r2208, 9001 gen-2 at r7674; logs advancing in real time). Fetched
  latest main: the parallel 1810Z session (NO mount access, repo-data
  only) had just published the queue-drain expectations + r2182
  re-measure pin (b1818757, 18:09:32Z) and the CSV line-ending fixup
  (6d46d2f4, 18:12:14Z). Division of labor: mount-dependent execution
  (closeout verification, census gather) belongs to this session.
- 18:13-18:16Z: machine-verified the r2182 re-measure against the 1810Z
  pin directly from the mount raws: gate done-marker `2 26230967 30000000`
  (4/4 node-exact @30M, 15M escalation INDET 4/4) and third INDET form
  `0 30000001 30000000 indef` -- both byte-exact vs the pin. The pin's
  disclosed pp4 gap is closed (mount raws dated 15:55-17:06Z complete).
- 18:16-18:22Z: transcribed verify_closeout_1016_v2.sh and
  preverify_1016.py from the published 1630Z kit (8b63bc15) with git
  blob SHA-1 verification BEFORE any execution (ba90849b / 0d5d19ce).
  Blob comparison caught a `$t3`->`$3` transcription collapse in v2 S1
  (fixed, re-verified) -- transcription without blob comparison is not
  verification (r5853ba/1a65a297 erratum line).
- ~18:20Z: BOTH drivers died simultaneously (environment reset of the
  hosting sandbox; 1016 last write 18:20 r2211 gate, 9001 last write
  18:20 r7677 pp2). 46/55 and 14/59 rows closed at death.
- 18:23:41Z: relaunched both drivers (gen-6 / gen-3) with
  `setsid nohup nice -n 19`, deadlines 19:40:18Z / 23:00Z, after
  re-verifying pins 36542394/08ea958f/202992f5 and `bash -n`. No new
  claim (standing reclaim claim 91936205; gen-4/gen-5 precedent).
  Drivers SKIP-walked and resumed mid-row (resume-safe design held).
- 18:24Z: v2 mid-lane sanity run on the resuming lane: 449 OK / 0 BAD
  (PENDING=8) -- the transcribed v2 script is sound in this environment.
- 18:49:40Z: **LANE1016_DONE** (r2220 third pair-identical @4,504,339).
- 18:50-18:52Z: closeout verification stack, all BAD=0, all x2
  byte-identical: preverify_1016.py 195 OK / 0 BAD; v2 525 OK / 0 BAD
  (S4 completeness enforced); assemble BAD=0 (54/54 two-impl agree);
  consolidate emitted raw transcripts (gate 896 / third 110 / k18cal 9).
- 18:52Z: launched the 1845Z census gather (fresh snapshot, 1016
  complete + 9001 in flight, disclosed) in the background; drain_check.py
  (9f0f5115) and the expectations CSV (2636c59d) transcribed with blob
  verification for the post-gather stage check.
- 18:5xZ: published this kit + the research/log entry to main.

Environment lessons: (1) the pinned gather script needs ~30-50 min on
the mount for 81 DIRS (virtiofs per-file open cost; two drivers running
concurrently add I/O contention) -- background it and interleave other
work; (2) `A && B &` in one bash call backgrounds the whole chain, so
the foreground cwd does not follow the cd (use absolute paths after
launching).

11x11 empty board: UNKNOWN. Verdicts NOT consumed.
