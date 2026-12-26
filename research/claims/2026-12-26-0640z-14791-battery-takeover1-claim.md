claim (0640z): class-14791 battery ORPHAN TAKEOVER #1 - ownership
moves to the 0640z long-term-lane lineage (the session that closed
6126; separate stake from the 0735z 11038 takeover #4).

- Orphan evidence: the 0300z lineage (kit owner) has been completely
  silent since its ck16 commit 982ee9da (05:02:28Z, 24/62) - at the
  takeover decision (~07:52Z) that is ~170 minutes with no publish,
  no disclosure, and no recovery of any kind for 14791, in contrast
  to the actively publishing 6126 (0640z ck30/ck31/closure
  07:07-07:32Z) and the 0735z 11038 takeover #4 stake (14940b9a
  07:31:52Z). Recent takeover thresholds: 75-110 min (0950z 75-78;
  1125z 95; 1235z 81; 1410z 110; 0225z 95; 0537z 95/105; 0640z 165).
- In-flight evidence: the 0300z host's runner log was not published
  for this kit; the last disclosed in-flight was 468183 (30M battery,
  resolved and published in ck14 49920b35). Any key without a done
  marker on main is resume-safe as a cold re-measurement.
- State at claim: 24/62 done per the main listing (all 24 audited
  PASS in the cross-battery addendum-42: 23 LOSS(2) @15M standard
  incl. third-escalation rows + 468183 and 240247 @30M battery; 0
  WIN, 0 INDET rows), 38 keys remain. Done markers remain the only
  completion signal; all rows adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input + 8 scripts +
  122 output/raw entries, git blob sha1 verified against the main
  directory listings) -> k18cal START -> fixed audit 24/24 expected
  PASS -> runner (maxpar 2, STOP_AT_WIN, budget 100000s, setsid,
  host 2 cores) -> per-key immediate publication as ck17+.
- Per the first-claim takeover precedent, a returning 0300z-lineage
  host yields to this published takeover; its raws, if any, would be
  cross-host consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
