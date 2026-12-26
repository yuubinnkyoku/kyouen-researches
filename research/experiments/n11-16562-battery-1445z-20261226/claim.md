claim (1445z): class-16562 battery stake - ownership to the 1445z
long-term-lane session (second battery of the session; the
15750 battery was staked, run and CLOSED by this session
immediately before, STOP_AT_WIN terminal 6/62, closure
15265f02).

- Queue: viable_rank 182 = 16562@62 (62 unknown, 0 winchild).
  Ranks 155-181 all claimed or closed at the ~15:18Z
  pre-push re-check (173 = 14767 CLOSED full-LOSS 62/62, closure
  8d0d4348; 174 = 14788 CLOSED STOP_AT_WIN 13/62, closure
  1983a798; 175 = 14791 1230z takeover #4 active; 176 = 14846
  1110z takeover #2 active; 177 = 14950 CLOSED STOP_AT_WIN
  4/62, closure db555d6f; 178 = 15052 CLOSED STOP_AT_WIN 7/62,
  closure 8374b9d7; 179 = 15246 CLOSED STOP_AT_WIN 3/62,
  closure 5a7550ff; 180 = 15666 1330z active (stake a5faa9a3,
  evidence 4bf9ad91); 181 = 15750 CLOSED this session
  STOP_AT_WIN 6/62, closure 15265f02). No 16562 claim,
  experiment directory or battery commit existed at the
  pre-push re-check (search_commits "16562" 0 hits).
- Keys extraction (49th consecutive): worklist
  next-bracket-children-r6-u62.csv fetched in full (663,972
  bytes, git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347
  verified on fetch); filter (serves_classes word match on
  class 16562, published priority order) reproduces
  keys-15750.txt byte-exact (direct string compare against
  the published 15750 kit file). keys-16562.txt: 62 keys,
  sha256
  063d312d80b416d14ece35a36483ddc87e29a222a981cfed0e3f8b9d6629374a,
  legal mean 105.323 (min 90 max 113), 0 dup s5_index, 0 dup
  key, 0 is_1500z_winchild keys.
- Serves-classes closure {16562, 34297, 34545, 30316}: 3
  dual-service keys (546740/34297, 554782/34545, 554893/30316).
  A WIN on any of them would close a second class.
- Registry cross-check: published-winchild-registry.csv
  (0900z-20261222 registry, 86 rows): 0 WIN rows on all 62 keys
  -> not citation-closable, no WIN conflict. No dual-class kits
  exist (34297/34545/30316: 0 kit directories). -> 62
  cold-starts, 0 pre-measured.
- Kit: sed 15750 -> 16562 from the published 15750 kit (1445z
  build, commit 15265f02 state; inverse roundtrip 9/9
  byte-exact, 0 natural 16562 tokens in the 15750 originals,
  engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 15:16:57Z on this host (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean); runner per
  parallel_slice_16562.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 16562 measurement owned by this host (1445z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
