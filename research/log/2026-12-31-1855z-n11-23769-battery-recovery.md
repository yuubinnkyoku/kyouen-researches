# 2026-12-31 1855z n11-23769 battery env-death recovery addendum (1700z long-term lane)

- ~18:45Z (last healthy check 18:44Z-class; sandbox reset,
  the day's 4th wave after ~16:50Z / ~17:00Z / ~17:30Z): runner
  r3 (pid 1587, launched 17:53:15Z) killed, local kit wiped.
- Evidence loss: ZERO published evidence. ck1-ck5 (b85af86a,
  680a1879, 87b0d960, 39d3009e, 8f87f628) were all on main
  with byte-exact fetch-back (12/12, 11/11+prefix, 16/16).
  Lost local-only in-flight progress, none of it published:
  - 723463: gate pp1-pp4 complete + third A done (18:39:14Z
    class) - unpublished, discarded, fresh-cold re-measurement
    by r4.
  - 638687: gate partial - unpublished, discarded.
  Published state stays 10/63 (all LOSS(2)), unchanged.
- Kit restore from main: 11 stake pins byte-exact (9 scripts +
  k18.csv ece228430f + keys 5edd95f4; engines jsreplay
  845856175d / third_impl 08ea958ff5), 10 done markers + 30
  per-key raws (gate/third/legal for all 10 published keys)
  + 2 k18cal raws restored from the published ck commits;
  audit_23769.py on the restored raws: 10 keys PASS=10 FAIL=0
  (machine confirmation the restored evidence parses
  identically).
- k18cal REPRO PASS x2 (18:49:34Z and 18:52:10Z, the second
  under r4 contention, walls 44-50s): gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199 / 1,825,665 / ttOv
  66,792 clean - all lane pins matched, both brackets.
- runner r4 launched 18:49:37Z (setsid detached, maxpar 2,
  budget 100000s, STOP_AT_WIN, done-marker skip): first wave
  723463 + 638687 fresh-cold; the 10 published keys skipped
  via restored done markers.
- recovery publish (this commit): k18cal-repro-1855z.log,
  runner-r4-1850z.log snapshot, this addendum.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
