# 2026-12-30 u63 citation re-xcheck (0245z long-term lane)

## Session context

- 0245z long-term-lane session (2026-12-30, start ~02:40Z). Latest main at
  start: 501623f52 (02:37:36Z). Active fleet at start: 11868 (19/63, 0104z
  lane ck19 02:35Z), 12243 (15/63, 0030z lane ck11 02:12Z), 12166 (9/63,
  0030z lane ck8 02:12Z), 34848 (55/62, 0104z lane takeover16 + 42nd-wave
  recovery 02:03Z), 6526 (takeover17 by the 0104z lane 02:43Z, 40/63).
  9399/12016/12124 in flight by the 2245z/2330z lanes. No lane was working
  on the citation registry.

## What was done and why

1. Re-derived the u63 queue state from the frozen band scan
   (per-class-summary ranks 212-281) and the latest claims: ranks 212-221
   resolved (6526/8459/9399/9486-skip/10897/11868/12016/12124/12166/12243),
   rank 222 = 14251 next.
2. Pre-stake cross-reference of 14251's keyset (63 keys from the children
   CSV) against published WIN verdicts found that 14251's FIRST priority
   key (28) is 304116 - the WIN(1) child of the 8459 STOP_AT_WIN terminal
   closure (d39df082, 12-28 16:17Z, third-party xchecked a2276d4b), which
   postdates the 1515z citation xcheck cut-off (d05a59fe, 12-28 15:22Z)
   by ~55 minutes. A full re-sweep of ALL post-1515z WIN keys (5 total:
   304116, 496101, 383911, 885619, 562666 - each verified in its own
   closure/terminal commit) against the frozen children CSV found a second
   new case: 562666 (34070 closure 9c25e41244, xchecked 3061101f8c)
   serves 17121 (rank 233).
3. Published the u63 citation re-xcheck kit
   (n11-u63-citation-rexcheck-0245z-20261230): 2 new citation-closable
   classes (14251 rank 222, 17121 rank 233), the 1630z registry-note
   corrigendum (304116 IS in the frozen u63 children CSV at priority 28;
   the note's "no citation value for u62/u63" must not be propagated),
   the 5-key sweep record, audit 6/6 PASS, reproduction script.
4. Consequence for the queue: rank 222 (14251) and rank 233 (17121) join
   the citation-closable skip set (chain-owner citation adjudication);
   the next unclaimed fail-closed battery item is rank 223 = 14425.
   Verified 14425 is not citation-closable (no swept key serves it; the
   1515z 132-key sweep found no witness for it; 0 winchild rows).
5. Staked the 14425 battery (separate kit, see the 14425 battery log):
   63 keys (legal mean 109.1746, 0 dup, 0 winchild, 5 dual keys with 3
   published prior LOSS measurements - 185858 in the 4933 kit, 383892 in
   the 10897 kit, 349606 in the 11868 kit - and 2 cold duals 144609/466810),
   kit sed 12243 -> 14425 from the published 12243 kit (engine pins
   sha256-verified byte-exact: jsreplay 845856175d / third_impl
   08ea958ff5; k18.csv pin ece228430fce reproduced), k18cal START PASS
   (gate 2,794,769 node-exact both passes, third 3,206,199 / ttHits
   1,825,665 / ttOverwrites 66,792 clean), fixed audit 0 done keys
   PASS=0 FAIL=0, runner r1 maxpar 2 STOP_AT_WIN budget 100000s setsid
   detached (185858 + 383892 cold first - the dual keys).

## Lessons

- A citation xcheck is only as current as its cut-off: every STOP_AT_WIN
  terminal closure publishes a new WIN key that may serve OTHER band
  classes. The 8459 closure's own commit message named the dual service
  ("dual-service {8459,14251} = first WIN witness for BOTH classes") but
  the 1630z registry note then mis-recorded the CSV absence, and no
  follow-up sweep ran for 40+ hours. Re-sweeping the post-cut-off WIN
  keys after every terminal closure is a cheap standing task (one CSV
  grep per new WIN key).
- The 14251 case was caught only because the pre-stake keyset
  cross-reference is mandatory in this lane's stake protocol; a lane
  that staked 14251 without it would have spent a 63-key battery to
  rediscover a published WIN (the runner would have terminated at key 1
  via STOP_FIRST_WIN, but the k18cal + bridge + claim overhead is pure
  waste, and the cold re-measure would have re-derived 304116 instead of
  citing it).

## State left behind

- 14251 and 17121: NOT staked, left for chain-owner citation adjudication
  (this kit is the evidence).
- 14425 battery: runner r1 in flight (185858 + 383892 measuring), claim
  + evidence published; see the 14425 battery log for the ck cadence.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right; check.py/build.py not run (PC unreachable, scheduled
  task).
