# 2026-12-09 n11 dup-group supplement D (0745Z, third-party session)

Long-term lane, third-party session (~07:45Z). Immediate follow-up to
supplement C (`16a75608`).

- Re-probed the 5 census-closed groups that supplement C had declared
  "partner raws not on this host" (r560==r1264, r696==r3014,
  r703==r1137, r845==r1998, r870==r1980). **All markers and primary
  raws are on this host**; the C claim was a host-scan mapping defect:
  r560 lives in the 120th lane (older generation, `rNNN.ppI.out`
  naming), r696/r703 gate raws are in the 143rd gate lane, and
  r1998/r1980 are in the 208th class-16686 lane (a class->single-lane
  map picks the older 207th lane). Lesson: row-level directory
  resolution is required for completeness claims on long-lived hosts.
- Published supplement D
  (`n11-dup-group-supplement-d-5groups-0745z-20261209`): pinned
  read-only verifier for those 5 groups - 2 at FULL standard
  (r845==r1998, r870==r1980: gate 4/4 node-exact both lanes + third
  pair-identical both lanes + cross-lane third raw identity), 3 at
  GATE+1THIRD (r560==r1264, r696==r3014, r703==r1137).
- Result: **40/40 PASS, SUPPD_BAD=0**, 2-run byte-identical.
- Census effect: with D, **39 of the 39 expected closed groups
  (35 census + 4 post-census) carry the from-primary-raws standard
  from this host**. The next census gather should count 39 closed
  groups and can cite supplements C+D for the raws-level verification
  of all of them.
- Also this session (before D): supplement C published (`16a75608`,
  25 groups, 208/208 PASS, fetch-back blob 5/5), host scan v2
  confirmed no new both-measured groups and 0 conflicts, and the 7
  open dup obligations (14170: r5954/r5960/r5967/r5969; 14165:
  r5844/r5850/r5851) remain unmeasured (owner-side work).

Epistemic state: standard 11x11 empty board UNKNOWN; all closure
classes UNKNOWN at all times; no verdict consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. nodes figures are df-pn bookkeeping, not win/loss distance.
check.py/build.py not run (no repo checkout; computer unreachable).
