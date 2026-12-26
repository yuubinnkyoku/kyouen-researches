claim (0640z): class-6126 battery ORPHAN TAKEOVER #7 - ownership moves
to the 0640z long-term-lane lineage.

- Orphan evidence: the 0210z takeover #6 lineage has been completely
  silent since its ck29 commit 2820827d (03:57:17Z, 33/62) - at the
  takeover decision (~06:42Z) that is ~165 minutes with no publish, no
  disclosure, and no recovery of any kind for 6126, in contrast to the
  actively publishing 11038 (0415z lineage ck35 f0762bc2 06:09:33Z)
  and 12741 (0537z lineage ck11 008c42e8 06:21:41Z) batteries. Recent
  takeover thresholds: 75-110 min (0950z 75-78; 1125z 95; 1235z 81;
  1410z 110; 0225z 95; 0537z 95/105).
- In-flight evidence (runner-r18.log on main, last entry 03:53:30Z):
  74775 (launched 03:27:34Z) and 218867 (launched 03:53:30Z) were in
  flight at host death; neither has a done marker on main ->
  resume-safe as cold re-measurements; the runner host is presumed
  dead with its sandbox.
- State at claim: 33/62 done per the main listing (32 LOSS(2) rows +
  207215 INDET-at-30M battery-exhausted per the registry, a 60M lane
  candidate, NOT a resolution), 29 keys remain. Done markers remain
  the only completion signal; all rows adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input + 8 scripts +
  179 output/raw entries, git blob sha1 verified against the main
  directory listings) -> k18cal START -> fixed audit (32/33 expected
  PASS; 207215 is the INDET-at-30M known-limit category, manually
  verified per the takeover precedents) -> runner r19 (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid, host 2 cores) -> per-key
  immediate publication as ck30+.
- Per the first-claim takeover precedent, a returning 0210z-lineage
  host yields to this published takeover; its raws, if any, would be
  cross-host consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
