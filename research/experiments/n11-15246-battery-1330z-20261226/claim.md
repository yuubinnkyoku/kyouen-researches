claim (1330z): class-15246 battery stake - ownership to the 1330z
long-term-lane session (same host as the 14950 + 15052
STOP_AT_WIN closures, db555d6f / 8374b9d7; 14788/14846/14950/
15052 kit lineage).

- Queue: viable_rank 179 = 15246@62 (62 unknown, 0 winchild).
  Ranks 155-178 all claimed or closed at the ~14:2xZ pre-push
  re-check (173 = 14767 CLOSED full-LOSS 62/62, closure
  8d0d4348; 174 = 14788 CLOSED; 175 = 14791 1230z takeover #4
  active (stake 98e126a2); 176 = 14846 1230z takeover #2 active
  ck1 3/62; 177 = 14950 CLOSED this session via STOP_AT_WIN
  terminal 4/62, WIN child 500383, closure db555d6f; 178 =
  15052 CLOSED this session via STOP_AT_WIN terminal 7/62, WIN
  child 505766, closure 8374b9d7). No 15246 claim, experiment
  directory or battery commit existed at the pre-push
  re-check (search_commits "15246" 0 hits).
- Keys extraction (46th consecutive): worklist
  next-bracket-children-r6-u62.csv fetched in full (663,972
  bytes, git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347
  verified on fetch); filter (serves_classes word match on
  class 15246, published priority order) reproduces
  keys-15052.txt byte-exact (direct string compare against the
  published 15052 kit file). keys-15246.txt: 62 keys, sha256
  c025dd7115883dfd5492473860767b06e2a7766c6d8523a36522c30886068d95,
  legal mean 104.629 (min 82 max 113), 0 dup s5_index, 0 dup
  key, 0 is_1500z_winchild keys.
- Serves-classes closure {15246, 16982, 28003, 28750, 29046,
  29231}: 5 dual-service keys (514033/16982, 493784/28003,
  512719/28750, 513353/29046, 514031/29231). A WIN on any of
  them would close a second class.
- Registry cross-check: published-winchild-registry.csv
  (0900z-20261222 registry, 86 rows): 0 WIN rows on all 62 keys
  -> not citation-closable, no WIN conflict. No dual-class kits
  exist (16982/28003/28750/29046/29231: 0 kit directories). ->
  62 cold-starts, 0 pre-measured.
- Kit: sed 15052 -> 15246 from the published 15052 kit (1330z
  build, commit 7980041a; inverse roundtrip 9/9 byte-exact, 0
  natural 15246 tokens in the 15052 originals, engine pins
  unchanged: jsreplay sha256 845856175d... / third_impl
  08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 14:22:04Z on this host (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean); runner per
  parallel_slice_15246.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 15246 measurement owned by this host (1330z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
