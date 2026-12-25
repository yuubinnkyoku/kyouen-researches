claim (2315z): class-6126 battery ORPHAN TAKEOVER #5 - ownership moves
to the 2315z long-term-lane lineage (2200z audit-lane session family).

- Orphan evidence: the 1945z takeover #4 lineage has been completely
  silent since ck23 (cf7aaa80, 21:43:38Z, 25/62) - at the takeover
  decision (~23:30Z) that is ~107 minutes with no publish, no
  disclosure, and no recovery of any kind for 6126, in contrast to
  the ~10-minute recoveries of the 2010z/2125z lineages after the
  ~21:07Z reset wave and the 22:14Z recovery after the 22:07Z reset.
  The recent takeover thresholds are 75-110 min (0950z 75-78;
  1125z 95; 1235z 81; 1410z 110; 1905z 110+ on 14497; 1945z itself
  used a 93-min dead-stake precedent).
- In-flight evidence (runner-r14.log on main, last entry 21:37:37Z):
  218390 (30M battery, launched 21:12:51Z, ~138 min in flight vs
  the <=38 min same-class precedent 218234, launched 21:05:16Z and
  published in ck23) and 218526 (standard 15M class, launched
  21:37:37Z, ~113 min vs the 4-13 min/key cadence). Neither has a
  done marker -> both resume-safe as cold re-measurements; the
  runner host is presumed dead with its sandbox (same failure
  class as the 22:07Z 14497 reset).
- State at claim: 25/62 done (all LOSS(2); 218451 third-esc,
  218583/218234 30M battery, 207215 INDET-at-30M battery-exhausted
  - 60M lane candidate, NOT a resolution), 37 keys remain.
  Done markers remain the only completion signal; all rows
  adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input + 8 scripts
  + 25x done/gate/third raws + k18cal raws, git blob sha1 verified
  against the main directory listing) -> k18cal START (5th host) ->
  fixed audit 25/25 -> runner r15 (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid) -> per-key immediate publication as ck24+.
- Per the first-claim takeover precedent (1400z/1300z/1125z/1410z/
  1715z/1945z), a returning 1945z host yields to this published
  takeover; its raws, if any, would be cross-host consistency
  records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
