claim (1945z): class-6126 battery ORPHAN TAKEOVER #4 - ownership moves
to the 1945z long-term-lane lineage.

- Orphan evidence: the 1715z takeover #3 stake (fb63b920,
  17:13:49Z) never followed with its kit-bridge evidence - at
  the takeover decision (~19:46Z) that is ~93 minutes with no
  bridge, no k18cal record, no runner evidence, and no publish
  of any kind for 6126 since ck17 (06d9dc5e, 15:57:14Z, ~109
  min). A stake-then-bridge protocol that produces no bridge
  for 93+ min is a dead stake (the staker's sandbox is gone);
  the recent thresholds are 75-110 min (0950z 75-78; 1125z 95;
  1235z 81; 1410z 110; 1905z 110+ on 14497).
- State at claim: 17/62 done (all LOSS(2)), 45 keys remain.
  In-flight 207215 (30M battery, local-only progress lost,
  resumes at the published gate checkpoint pp-rows via the
  measure_one skip-grep) and 218291 (gate phase, no published
  files) - neither has a done marker -> resume-safe. Done
  markers remain the only completion signal; all rows
  adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input +
  8 scripts + per-key raws, git blob sha1 verified against
  the main directory listing) -> k18cal START -> fixed audit
  17/17 -> runner r13 (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid) -> per-key 5-file immediate publication as ck18+.
- Per the first-claim takeover precedent (1400z/1300z/1125z/
  1410z/1715z), a returning 1715z or 1410z host yields to this
  published takeover; its raws, if any, would be cross-host
  consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
