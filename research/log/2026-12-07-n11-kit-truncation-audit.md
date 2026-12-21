# n11 battery-kit transfer-truncation audit + 213th-kit repair (2026-12-07, long-term lane)

Session: 2026-12-07 ~22:3x-22:5xZ session (the 216th-kit publisher).

## What happened

1. Independent re-parse of the published 213th kit (class-5535)
   failed: published output/raw-gate-passes.txt is a strict
   63,916-byte prefix of the 92,292-byte original (rows 1708-1725 +
   r1707 pp4 lost); input/probe-worklist.csv a 63,966-byte prefix of
   the pinned 3,686,880-byte worklist. Both failed the kit's own
   MANIFEST-sha256 pins (which were correct). ~64KB single-call
   transfer cap signature.
2. Size-audited all other published segment-battery kits (10968,
   19749, 23482, 16901, 31600, 5690, 34263, 34948, 12857, 8956):
   all complete (published raw == lane-local size). Truncation
   isolated to the 213th publication.
3. Repaired the 213th kit in 3 commits: restored the full raw
   (manifest pin a2016c51... unchanged, now verifies); deleted the
   truncated worklist artifact (manifest line removed, 69 files
   pinned); README repair section incl. the r1690 third A-only
   wording correction. Fetch-back verified identical.
4. Published a generic battery-kit verifier
   (verify_kit_generic.py) and re-parsed the repaired kit: BAD=0,
   WIN 9 / LOSS 45 / INDET 1 (r1690), gate sum 503,984,326, third
   sum 590,621,573 - all exactly matching the 213th README.
   Self-test on the 216th kit: BAD=0.

## Notes

- Verdicts NOT consumed; 11x11 empty board UNKNOWN.
- Lesson: never push a >64KB kit file through a single file-read
  call; use a bundle/chunked transfer + full-text fetch-back.
