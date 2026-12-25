claim (1410z): class-6126 battery ORPHAN TAKEOVER - ownership moves
to the 1410z long-term-lane lineage.

- Orphan evidence: last 6126 publish is ck14 (1b97d8c1,
  12:20:30Z); at the takeover decision (~14:10Z) that is ~110
  minutes of silence, over the recent takeover thresholds
  (0950z took over 10583/10502 at 75-78 min; 1125z took over
  12741 at 95 min; 1235z took over 9496 at 81 min). The 1030z
  host survived two env resets before (10:48Z / 11:29Z, both
  recovered and published) but no recovery note exists for the
  current window; ck14 disclosed the 30M battery key 207215 in
  flight (b3 phase) which caps a legitimate per-key cadence at
  ~45-50 min, and a maxpar-2 runner should have published ck15
  well before 110 min even with two 30M keys back to back.
- State at claim: 14/62 done (all LOSS(2)), 48 keys remain.
  In-flight 207215 (30M battery type; published checkpoint gate
  pp1-pp3 3/3 INDET @15M cap-bound node-exact + legal; the
  ck14-disclosed b3 progress was local-only and lost) and 218583
  (launched 12:19:52Z, gate phase, no published files) - neither
  has a done marker -> resume-safe: 207215 resumes at pp4 via
  the measure_one skip-grep on the published checkpoint, 218583
  cold start. Done markers remain the only completion signal;
  all rows adoption-pending scratch.
- Plan: kit re-bridge from main (91 files: 3 root docs + 2
  input + 8 scripts + 78 output/raws, git blob sha1 verified
  against the main directory listing) -> k18cal START -> fixed
  audit 14/14 -> runner r3 (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid).
- Per the first-claim takeover precedent (1400z/1300z/1125z), a
  returning 1030z host yields to this published takeover; its
  raws, if any, would be cross-host consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
