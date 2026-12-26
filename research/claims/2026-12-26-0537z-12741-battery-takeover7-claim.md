claim (0537z): class-12741 battery ORPHAN TAKEOVER #7 - ownership moves
to the 0537z long-term-lane lineage.

- Orphan evidence: the 0225z takeover #6 lineage has been completely
  silent since its ck9 commit d4241063 (04:02:38Z, 19/62) - at the
  takeover decision (~05:38Z) that is ~95 minutes with no publish, no
  disclosure, and no recovery of any kind for 12741, in contrast to
  the actively publishing 11038 (0415z recovery 280b2558 05:31:11Z,
  ck29 05:39:23Z) and fastlane lineages. Recent takeover thresholds:
  75-110 min (0950z 75-78; 1125z 95; 1235z 81; 1410z 110; 0225z 95 on
  this battery).
- In-flight evidence (runner-r16.log on main, last entry 03:57:38Z):
  436480 (launched 03:57:38Z, ~100 min in flight vs the same-class
  precedents 436477/436479/436485, all published within ~25-35 min
  of launch at maxpar 1). No done marker -> resume-safe as a cold
  re-measurement; the runner host is presumed dead with its sandbox.
- State at claim: 19/62 done per the main listing (18 LOSS(2) incl.
  436506 resolved via 30M gate battery + 60M third escalation, plus
  323428 INDET-at-30M battery-exhausted - 60M lane candidate, NOT a
  resolution), 43 keys remain. Done markers remain the only
  completion signal; all rows adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input + 8 scripts +
  19x done/gate/third/legal/slice raws + k18cal raws + runner logs +
  supp, git blob sha1 verified against the main directory listing)
  -> k18cal START -> fixed audit 18/19 expected (323428 is the audit
  script's disclosed single-key limitation, manually verified per
  the takeover #6 recovery) -> runner r17 (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid) -> per-key immediate publication as ck10+.
- Per the first-claim takeover precedent, a returning 0225z-lineage
  host yields to this published takeover; its raws, if any, would be
  cross-host consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
