claim (1445z): class-15750 battery stake - ownership to the 1445z
long-term-lane session (u62 band rank 181; parallel to the 1330z
session which owns 15246 closure and has declared 15666 as its
next candidate).

- Queue: viable_rank 181 = 15750@62 (62 unknown, 0 winchild).
  Ranks 155-180 all claimed, closed or declared at the ~14:53Z
  pre-push re-check (173 = 14767 CLOSED full-LOSS 62/62, closure
  8d0d4348; 174 = 14788 CLOSED STOP_AT_WIN 13/62, closure
  1983a798; 175 = 14791 1230z takeover #4 active (stake
  98e126a2, evidence 2fb0977d); 176 = 14846 1110z takeover #2
  active ck2 5/62 (77a9d4b7); 177 = 14950 CLOSED STOP_AT_WIN
  4/62, WIN child 500383, closure db555d6f; 178 = 15052 CLOSED
  STOP_AT_WIN 7/62, WIN child 505766, closure 8374b9d7; 179 =
  15246 1330z STOP_AT_WIN terminal 3/62 (514033 WIN(1)
  dual-service {15246,16982}), closure 5a7550ff published
  during this session's pre-push re-check; 180 = 15666 declared next
  candidate by the 1330z session, not staked at re-check). No
  15750 claim, experiment directory or battery commit existed
  at the pre-push re-check (search_commits "15750" 0 hits).
- Keys extraction (48th consecutive): worklist
  next-bracket-children-r6-u62.csv fetched in full (663,972
  bytes, git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347
  verified on fetch); filter (serves_classes word match on
  class 15750, published priority order) reproduces
  keys-15246.txt byte-exact (direct string compare against the
  published 15246 kit file). keys-15750.txt: 62 keys, sha256
  4b68677c6530981e9b5941195d776de604ced05c6756d44d750a6dee85348401,
  legal mean 102.774 (min 86 max 113), 0 dup s5_index, 0 dup
  key, 0 is_1500z_winchild keys.
- Serves-classes closure {15750, 32198, 32595, 32858, 30208,
  17093}: 5 dual-service keys (494223/32198, 527715/32595,
  532041/32858, 532525/30208, 532507/17093). A WIN on any of
  them would close a second class.
- Registry cross-check: published-winchild-registry.csv
  (0900z-20261222 registry, 86 rows): 0 WIN rows on all 62 keys
  -> not citation-closable, no WIN conflict. No dual-class kits
  exist (32198/32595/32858/30208/17093: 0 kit directories). ->
  62 cold-starts, 0 pre-measured.
- Kit: sed 15246 -> 15750 from the published 15246 kit (1330z
  build, commit 0167fe11; inverse roundtrip 9/9 byte-exact, 0
  natural 15750 tokens in the 15246 originals, engine pins
  unchanged: jsreplay sha256 845856175d... / third_impl
  08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 14:51:13Z on this host (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean); runner per
  parallel_slice_15750.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 15750 measurement owned by this host (1445z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
