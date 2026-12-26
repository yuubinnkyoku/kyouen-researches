claim (1030z): class-14791 battery ORPHAN TAKEOVER #2 - ownership
moves to the 1030z long-term-lane lineage (separate stake from the
0640z takeover #1, b28ef59d).

- Orphan evidence: the 0640z lineage (takeover #1 owner) has been
  completely silent since its last 14791 publish - ck24 170ada15 and
  addendum-51 a7e2f272 (08:35:46Z, 40/62). At the takeover decision
  (~10:41Z) that is ~126 minutes with no publish, no disclosure, and
  no recovery of any kind for 14791, in contrast to the actively
  publishing 14767 (0850z takeover #2, ck23 8a1d090d 10:32:48Z) and
  14788 (0915z takeover #2, ck8 7741f62e 10:26:28Z). Recent takeover
  thresholds: 75-170 min (0537z 95/105; 0640z 165; 0830z 175; 0915z
  200). The 0640z host's runner r01 was detached on a host that has
  since been recycled; its runner log was published at ck24
  (runner-r01.log, 1023 bytes) and shows no post-ck24 completions.
- In-flight evidence: any key without a done marker on main is
  resume-safe as a cold re-measurement. 22 keys remain (492586,
  490868, 487549, 290805, 482102, 474374, 463547, 449426, 431578,
  493427, 493346, 492806, 491283, 488379, 186570, 483368, 476130,
  465885, 452579, 435340, 18162, 30688).
- State at claim: 40/62 done per the main listing (all 40 audited
  PASS across cross-battery addenda 42-51: 40 LOSS(2) incl.
  third-escalation 461012 and 30M battery 240247/468183/439301;
  0 WIN, 0 INDET rows), 22 keys remain. Done markers remain the only
  completion signal; all rows adoption-pending scratch.
- Plan: kit re-bridge from main (3 root docs + 2 input + 8 scripts +
  204 output/raw entries + costchild CSV, git blob sha1 verified
  against the main directory listings) -> k18cal START -> fixed
  audit 40/40 expected PASS -> runner (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid) -> per-key immediate publication as ck25+.
- Per the first-claim takeover precedent, a returning 0640z-lineage
  host yields to this published takeover; its raws, if any, would be
  cross-host consistency records.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
