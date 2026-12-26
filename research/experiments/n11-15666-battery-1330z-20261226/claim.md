claim (1330z): class-15666 battery stake - ownership to the 1330z
long-term-lane session (same host as the 14950 + 15052 + 15246
STOP_AT_WIN closures, db555d6f / 8374b9d7 / 5a7550ff; kit
lineage 14788 -> 14846 -> 14950 -> 15052 -> 15246 -> 15666).

- Queue: viable_rank 180 = 15666@62 (62 unknown, 0 winchild).
  Rank 179 = 15246 CLOSED this session (STOP_AT_WIN terminal
  3/62, WIN child 514033, closure 5a7550ff). Rank 181 = 15750
  staked by the 1445z session at e51a9812 just before this
  push (not touched by this session). No 15666 claim,
  experiment directory or battery commit existed at the
  pre-push re-check (search_commits "15666" 0 hits; latest 30
  commits scanned).
- Keys extraction (47th consecutive): worklist
  next-bracket-children-r6-u62.csv fetched in full (663,972
  bytes); filter (serves_classes word match on class 15666,
  published priority order) reproduces keys-15246.txt
  byte-exact (direct string compare against the published
  15246 kit file, evidence 0167fe11). keys-15666.txt: 62
  keys, sha256
  61880e4adae49356b468a39f7bfc80faedbc1ac45166214b0f08439d4d1d450e,
  legal mean 104.274 (min 90 max 113), 0 dup s5_index, 0 dup
  key, 0 is_1500z_winchild keys.
- Serves-classes closure {15666, 17113, 30158, 34217, 34337,
  34513}: 5 dual-service keys (529355/17113, 529373/30158,
  529352/34217, 494148/34337, 527680/34513). A WIN on any of
  them would close a second class.
- Registry cross-check: published-winchild-registry.csv
  (0900z-20261222 registry, 86 rows): 0 rows on all 62 keys;
  cross-battery raw audit addendum-53 ledger (771 records,
  763 unique): 0 hits on all 62 keys -> not
  citation-closable, no WIN conflict.
- Dual-class kit sweep: 17113 and 30158 have no kits. The
  34217 kit (n11-34217-battery-0040z-20261220, 56/56 done,
  full-LOSS) measured 529352: LOSS(2) @15M standard clean
  (gate 4,148,149 node-exact, third A/B pair-identical
  4,805,306, ttOv 770,007, legal 90, done 09:51:59Z) - but
  under an older engine build (jsreplay git blob 6f307796 vs
  current 12eac695). Policy: 62 cold-starts with the current
  engines; 529352's cold re-measurement doubles as a
  cross-version reproducibility check against the published
  34217 values (474374 cold-remeasurement precedent). The
  34337 kit (2020z, 59 keys) has no 494148 files; the 34513
  kit (1500z, 18 done) has no 527680 rows -> both cold.
- Kit: sed 15246 -> 15666 from the published 15246 kit (1330z
  build, evidence commit 0167fe11; inverse roundtrip 6/6
  byte-exact, 0 natural 15666 tokens in the 15246 originals,
  engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS on this host (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean); runner per parallel_slice_15666.sh (maxpar 2,
  done-marker skip, STOP_AT_WIN, budget 100000s, setsid
  detached).
- 15666 measurement owned by this host (1330z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
