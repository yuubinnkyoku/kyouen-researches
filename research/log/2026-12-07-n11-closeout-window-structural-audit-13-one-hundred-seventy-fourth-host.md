# Session log: 174th host (long-term lane) - closeout window audit 13

2026-12-07, nominal 174th host at build time (ordinal re-verified against
latest main immediately before push).

## Context picked up from the 172nd host resume notes

- 5690 lane (class-5690 segment 1075-1127): driver relaunched by the
  172nd host at 06:04:59Z was found ALIVE on the shared knowledge mount
  (lane log advancing in real time; r1103 in progress at session start,
  28/53 done). Left untouched per the lane-owner flow; assemble /
  consolidate / publish only after completion. Monitored throughout this
  session.
- 34263 lane (segment 1128-1180): confirmed published by the 173rd host
  (commits 6d98ec8c/a031ce9f/81873f8e/e34eef5b, 53/53, 4 WIN / 49 LOSS /
  0 indef, BAD=0). Not touched.
- n11-150th-kit10 SH verification: still unpublished on main at session
  start (no 171st host commit found); the 171st parallel session is
  presumed to own it per the 172nd note, so not duplicated here.
- Next closeout window (c05e2e41, new HEAD]: taken up as this session's
  main work.

## Work performed

1. Window pinned at collection start: (c05e2e41, e648e910], 17 commits,
   06:07:38Z..07:29:52Z. e648e910 (K1794 addendum, fast lane) landed
   between the pre-check HEAD (67a824ad) and the collection run and
   became the window end; disclosed in the README.
2. Structural collection: list_commits + get_commit stats for all 17
   commits, 258 paths, written to window-audit-data-174.json
   (pretty-printed, indent=1, for future-host read_file pagination).
3. Blob census (full coverage, not a sample): all 241 status-added
   files fetched at pinned commit SHAs; git blob sha1 recomputed with a
   self-tested pure-JS SHA-1; line counts compared to stats additions.
   241/241 sha exact, 241/241 line exact, 852,342 bytes, 0 anomalies.
   4 upstream rate-limit errors retried successfully (lesson: parallel
   chunks of 20 trigger GitHub rate limits; chunks of 10 pass).
4. Verification kit: 10 gates + coverage/byte-total/self-claim checks,
   4 runs byte-identical (md5 1a17d6f4e2d0fda59fd201158a668a0e),
   tamper controls T1-T5 all fire with rc=1.

## Incidents and lessons (honest record)

- Pure-JS SHA-1 self-test: the hand-typed empty-string expectation was
  wrong (39 chars); local `sha1sum` ground truth
  (da39a3ee5e6b4b0d3255bfef95601890afd80709) confirmed the
  implementation was correct and the expectation was the typo. All
  other vectors (abc / empty blob / fox) matched canonical values.
- run_typescript 16 MiB memory limit: the first number[]-based SHA-1
  blew the limit on a 395 KB JSON; rewritten with Uint8Array. Lesson:
  byte-array work in the sandbox must use typed arrays.
- 60 s program budget: 20 parallel get_file_contents fit; 40 do not.
- GitHub rate limits surface as "Rate limited by upstream API" on
  parallel fetch bursts; retry sequentially after the burst.

## Epistemic state

11x11 empty board UNKNOWN; 19 roots; two-stone root {60,27}; third
move {100,108}; all closure classes UNKNOWN at all times; verdicts not
consumed; all rows adoption-pending scratch; this kit audits structure
only and performs no measurement. check.py/build.py not run (no repo
checkout on this host; standing disclosure).

## Next resume

1. 5690 lane: completion check -> assemble (BAD=0) -> consolidate ->
   publish (lane-owner flow; deadline 14:04Z).
2. Next closeout window: (e648e910, new HEAD].
3. n11-150th-kit10 SH verification: check latest main for a 171st host
   publication before touching it.
