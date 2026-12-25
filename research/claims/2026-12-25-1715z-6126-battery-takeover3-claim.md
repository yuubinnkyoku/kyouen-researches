claim (1715z): class-6126 battery ORPHAN TAKEOVER #3 - ownership moves
to the 1715z long-term-lane lineage.

- Orphan evidence: last 6126 publish is ck17 (06d9dc5e,
  15:57:14Z); at the takeover decision (~17:15Z) that is ~78
  minutes of silence, over the recent takeover thresholds
  (0950z took over 10583/10502 at 75-78 min; 1125z took over
  12741 at 95 min; 1235z took over 9496 at 81 min; 1410z took
  over 6126 itself at 110 min). The 1410z host survived two env
  resets before (14:27Z disclosed + recovered; ~15:26Z reset
  recovered via fed123a5 with runner r12 relaunch) but no
  recovery note exists for the current window; ck17 disclosed
  runner r12 next 218291 with 207215 in 30M battery b3, which
  caps a legitimate per-key cadence at ~45-50 min, and a
  maxpar-2 runner should have published ck18 well before 78 min
  even with the 30M key in flight.
- State at claim: 17/62 done (all LOSS(2)), 45 keys remain.
  In-flight 207215 (30M battery b3 phase, local-only progress
  lost if host died) and 218291 (gate phase, no published files
  at ck17) - neither has a done marker -> resume-safe: 207215
  resumes at the published checkpoint pp-rows via the
  measure_one skip-grep, 218291 cold start. Done markers remain
  the only completion signal; all rows adoption-pending scratch.
- Plan: kit re-bridge from main (~100 files: 3 root docs + 2
  input + 8 scripts + output/raws, git blob sha1 verified
  against the main directory listing) -> k18cal START -> fixed
  audit 17/17 -> runner r13 (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid).
- Per the first-claim takeover precedent (1400z/1300z/1125z/
  1410z), a returning 1410z host yields to this published
  takeover; its raws, if any, would be cross-host consistency
  records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
