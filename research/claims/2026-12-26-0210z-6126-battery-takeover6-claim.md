claim (0210z): class-6126 battery ORPHAN TAKEOVER #6 - ownership moves
to the 0210z long-term-lane lineage.

- Orphan evidence: the 2315z takeover #5 lineage has been completely
  silent since ck27 (0e60df60, 00:42:38Z, 31/62) - at the takeover
  decision (~02:10Z) that is ~85 minutes with no publish, no
  disclosure, and no recovery of any kind for 6126, in contrast to
  the actively publishing 0200z 14767 lineage (ck3 bf85ceff,
  02:05:38Z) and the 0155z 11038 takeover #2 evidence (3e1bb0ac,
  02:07:36Z). The recent takeover thresholds are 75-110 min (0950z
  75-78; 1125z 95; 1235z 81; 1410z 110; 0010z ~85 on 14497; 0035z
  150 on 12741).
- In-flight evidence (runner-r16.log on main, last entry 00:38:14Z):
  74775 (30M battery, launched 00:24:05Z, gate pp1-4 completed
  00:38:22Z per the ck27 message, ~106 min in flight vs the <=38 min
  same-class precedent 218234) and 218620 (standard 15M class,
  launched 00:38:14Z, ~92 min vs the 4-13 min/key cadence). Neither
  has a done marker -> both resume-safe as cold re-measurements; the
  runner host is presumed dead with its sandbox (same failure class
  as the repeated env-reset losses in this battery's history).
- State at claim: 31/62 done (all LOSS(2); incl. 218451 third-esc,
  218583/218234/218390 30M battery, 207215 INDET-at-30M
  battery-exhausted - 60M lane candidate, NOT a resolution), 31 keys
  remain. Done markers remain the only completion signal; all rows
  adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input + 8 scripts +
  31x done/gate/third raws + k18cal raws + runner-r16.log, git blob
  sha1 verified against the main directory listing) -> k18cal START
  (7th host) -> fixed audit 31/31 -> runner r17 (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) -> per-key immediate
  publication as ck28+.
- Per the first-claim takeover precedent (1400z/1300z/1125z/1410z/
  1715z/1945z/2315z), a returning 2315z-lineage host yields to this
  published takeover; its raws, if any, would be cross-host
  consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
