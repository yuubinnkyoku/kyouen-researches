# 2027-01-01 1120z: n11-31764 xcheck count-basis correction - coverage is 27 kits / 26 distinct keys, not 26/25

Count-basis correction for the coverage statements published in the
1120z lane's 11 xcheck kit READMEs/logs/commit messages (818474,
743088, 600093, 872738, 905001, 926832, 712150, 896422, 924200,
923940, 926836). This follows the count-basis correction precedent
of the 1045z session (901584 log note).

## What is wrong

Every "N xcheck kits / N-1 distinct keys" coverage count published by
the 1120z lane is ONE TOO LOW on both numbers. The error entered at
the session's first kit (818474: published "19 kits / 18 keys",
actual 20/19) and propagated through all subsequent kits (final kit
926836: published "26 kits / 25 keys", actual 27/26). Root cause:
the session started from a coverage snapshot that undercounted the
pre-session state by one kit (the pre-session baseline is 16 kits /
16 distinct keys, not 15/15).

## Verified actual state (commit-history enumeration)

All 27 n11-31764 xcheck kit commits on 2027-01-01 (path
research/experiments, verified via list_commits enumeration; every
kit directory confirmed to exist):

- 0720z lane (4): 328952 (0ea3cf75), 926834 (587842cf), 926824
  (13141de4), 925556 (41ecaf8b)
- 0605z/0610z lanes (2): 418735 (528570c6), 918433 (6cd88b70)
- 0830z-1030z lanes (5): 495348 (8ffe8dc4), 774395 (9c5dd0e4),
  926803 (5d5b793d), 887283 (267a8715), 916578 (d4e6a1f0)
- 1045z lane (5): 547568 (6c417ca9), 5880 (3370628a), 901584
  (fb5b2713), 872738 (954799dc), 229273 (f9cde7a8)
- 1120z lane (11): 818474 (57e6bc85), 743088 (e3e96706), 600093
  (33708752), 872738 (14d9f158), 905001 (bc85616a), 926832
  (c07ccf13), 712150 (94f2a06e), 896422 (c66010e5), 924200
  (6dbed37e), 923940 (ff3e14da), 926836 (d19db253)

Total: 27 kits / 26 distinct keys (872738 is double-covered by the
1045z and 1120z lanes, an intentionally disclosed independent
second-lane confirmation). The correct running chain (kits/keys):
pre-session 16/16 -> 818474 17/17 -> 743088 18/18 -> 600093 19/19
-> 872738 20/19 -> 905001 21/20 -> 926832 22/21 -> 712150 23/22 ->
896422 24/23 -> 924200 25/24 -> 923940 26/25 -> 926836 27/26.
Final: 27 kits / 26 distinct keys of 55 done in the battery as of
ck35 (11:04:51Z).

## What is NOT affected

- All measurement rows, verify gates, tamper results, and
  fetch-back blob-SHA verifications in the 11 kits are unaffected:
  the error is purely in the coverage-count prose.
- The dual-service coverage completion claim is unaffected and now
  verified: all four dual-service keys have third-party coverage
  (905001/30688, 926832/31762, 923940/31542 in-band G6; 926836
  no-kit dual).
- The "of 55 done keys" denominator and the UNKNOWN epistemic state
  are unaffected.

## Epistemic state

11x11 empty board UNKNOWN. Verdicts NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right. This note is a record-keeping correction,
not a verdict.
