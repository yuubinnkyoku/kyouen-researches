claim (0225z): class-12741 battery ORPHAN TAKEOVER #6 - ownership moves
to the 0210z long-term-lane lineage (the same session that just completed
the 6126 takeover #6; this host runs 6126 r17 maxpar 2 + 12741 maxpar 1 =
3 workers on 2 cores, the 0035z precedent configuration).

- Orphan evidence: the 0035z takeover #5 lineage has been completely
  silent since its evidence commit 65f4cf10 (00:47:49Z, 17/62) - at the
  takeover decision (~02:25Z) that is ~95 minutes with no publish, no
  disclosure, and no recovery of any kind for 12741, in contrast to the
  actively publishing 14767 (0200z ck3 02:05:38Z), 11038 (0155z
  evidence 02:07:36Z) and 6126 (0210z stake f7727283 / evidence
  2fa60c24) lineages. The recent takeover thresholds are 75-110 min
  (0950z 75-78; 1125z 95; 1235z 81; 1410z 110; 0010z ~85 on 14497;
  0035z itself used 150 on this battery).
- In-flight evidence (runner-r14.log on main, last entry 00:47:35Z):
  436481 (standard 15M class, launched 00:47:35Z, ~95 min in flight
  vs the same-class precedents 436477/436479, both published within
  24 min of launch). No done marker -> resume-safe as a cold
  re-measurement; the runner host is presumed dead with its sandbox.
- State at claim: 17/62 done per the main listing (16 audited
  LOSS(2) incl. 436506 resolved via 30M gate battery + 60M third
  escalation, plus 323428 INDET-at-30M battery-exhausted - 60M lane
  candidate, NOT a resolution), 45 keys remain. Done markers remain
  the only completion signal; all rows adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input + 8 scripts +
  17x done/gate/third/legal raws + k18cal raws + runner-r14.log, git
  blob sha1 verified against the main directory listing) -> k18cal
  START (12th host) -> fixed audit 16/17 expected (436506 is the
  audit script's disclosed single-key limitation, manually verified
  per the 0035z addendum-1) -> runner r15 (maxpar 1, STOP_AT_WIN,
  budget 100000s, setsid) -> per-key immediate publication as ck8+.
- Per the first-claim takeover precedent, a returning 0035z-lineage
  host yields to this published takeover; its raws, if any, would be
  cross-host consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
