claim (0537z): class-14788 battery ORPHAN TAKEOVER #1 - ownership moves
to the 0537z long-term-lane lineage (the same session that just staked
the 12741 takeover #7; this host runs 12741 r17 maxpar 2 + 14788 maxpar
1 = 3 workers on 2 cores, the 0225z precedent configuration).

- Orphan evidence: the 0210z stake lineage has been completely silent
  since its ck3 commit 1854a6f0 (04:08:00Z, 3/62) - at the takeover
  decision (~05:53Z) that is ~105 minutes with no publish, no
  disclosure, and no recovery of any kind for 14788. Recent takeover
  thresholds: 75-110 min (0950z 75-78; 1125z 95; 1235z 81; 1410z 110;
  0225z 95 on 12741; 0537z 95 on 12741).
- In-flight evidence (runner-r2.log on main, last entry 04:05:04Z):
  145020 (launched 04:05:04Z, ~108 min in flight vs the same-kit
  precedents 350057/334590/127165, all published within ~11-15 min of
  launch at maxpar 1). No done marker -> resume-safe as a cold
  re-measurement; the runner host is presumed dead with its sandbox
  (same host death as the 12741 r16 runner: both were the 03:07Z
  recovery runners on the 0210z/0225z hosts).
- State at claim: 3/62 done per the main listing (350057/334590/
  127165, all LOSS(2) @15M standard clean per ck1-ck3), 59 keys
  remain. 145020 is a dual-service key (6532+14788), first cold
  start. Done markers remain the only completion signal; all rows
  adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input + 8 scripts +
  18 raws incl. the 3 done-key 5-file sets + k18cal raws + runner-r2
  log + session log, git blob sha1 verified against the main
  directory listing) -> k18cal START -> fixed audit 3/3 expected ->
  runner r3 (maxpar 1, STOP_AT_WIN, budget 100000s, setsid) ->
  per-key immediate publication as ck4+.
- Per the first-claim takeover precedent, a returning 0210z-lineage
  host yields to this published takeover; its raws, if any, would be
  cross-host consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
