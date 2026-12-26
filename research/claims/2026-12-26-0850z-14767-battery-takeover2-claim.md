claim (0850z): class-14767 battery ORPHAN TAKEOVER #2 - ownership
moves to the 0850z long-term-lane lineage (separate stake from the
active 0735z 11038 takeover #4 and the 0640z 14791 takeover #1).

- Orphan evidence: the 0300z lineage (takeover #1 owner) has been
  completely silent since its ck12 commit e4cee48d (04:58:33Z,
  19/62) - at the takeover decision (~08:50Z) that is ~232 minutes
  with no publish, no disclosure, and no recovery of any kind for
  14767, in contrast to the actively publishing 11038 (0735z
  takeover #4, ck40 08:28:33Z + env-reset disclosure 08:42:26Z) and
  the 0640z 14791 ck17-ck24 + addendum-42..51 (08:03-08:35Z).
  Recent takeover thresholds: 75-170 min (0950z 75-78; 1125z 95;
  1235z 81; 1410z 110; 0225z 95; 0537z 95/105; 0640z 165/170).
- In-flight evidence: the 0300z host's last disclosed in-flight was
  439301 (first 30M battery-type key of this kit, started ~04:5xZ,
  reset-lost per the 0300z/0537z session notes; 492068 was published
  in ck12). Any key without a done marker on main is resume-safe as
  a cold re-measurement.
- State at claim: 19/62 done per the main listing (19 done markers:
  145128/162781/252065/268808/350166/418439/449908/455725/468293/
  477893/478788/484792/489176/491725/492068/492988/493122/493322/
  493330; cross-battery addendum-40/-42 coverage; 0 WIN, 0 INDET
  rows), 43 keys remain. Done markers remain the only completion
  signal; all rows adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input + 8 scripts +
  97 output/raw entries + 3 runner logs, git blob sha1 verified
  against the main directory listings) -> k18cal START -> fixed
  audit 19/19 expected PASS -> runner (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid, host 2 cores) -> per-key immediate
  publication as ck13+.
- Per the first-claim takeover precedent, a returning 0300z-lineage
  host yields to this published takeover; its raws, if any, would be
  cross-host consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
