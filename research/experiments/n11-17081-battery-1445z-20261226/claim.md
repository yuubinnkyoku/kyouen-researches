claim (1445z): class-17081 battery stake - ownership to the 1445z
long-term-lane session (third battery of the session; the 15750
and 16562 batteries were staked, run and CLOSED by this session
immediately before, STOP_AT_WIN terminal 6/62 (closure
15265f02) and 3/62 (closure 3d218b2a), 4 WIN(1) dual-service
children total. Rank 183 = 17025 was yielded to the 1330z
session per the first-claim precedent (its stake c649df35 +
evidence ae379ee3 detected by this session's pre-push
re-check; no 17025 push was made by this session).

- Queue: viable_rank 184 = 17081@62 (62 unknown, 0 winchild).
  Ranks 155-183 all claimed or closed at the ~15:43Z
  pre-push re-check (173 = 14767 CLOSED; 174 = 14788 CLOSED;
  175 = 14791 1230z takeover #4 active; 176 = 14846 1110z
  takeover #2 active; 177 = 14950 CLOSED db555d6f; 178 = 15052
  CLOSED 8374b9d7; 179 = 15246 CLOSED 5a7550ff; 180 = 15666
  1330z CLOSED; 181 = 15750 CLOSED this session 15265f02;
  182 = 16562 CLOSED this session 3d218b2a; 183 = 17025 1330z
  active stake c649df35). No 17081 claim, experiment directory
  or battery commit existed at the pre-push re-check
  (search_commits "17081" 0 hits).
- Keys extraction (50th consecutive): worklist
  next-bracket-children-r6-u62.csv fetched in full (663,972
  bytes, git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347
  verified on fetch); filter (serves_classes word match on
  class 17081, published priority order) reproduces
  keys-16562.txt byte-exact (direct string compare against
  the published 16562 kit file). keys-17081.txt: 62 keys,
  sha256
  b2136dc4739b4573c29a548efc0a2e9e53b93a2706ebcfa33bae6cb818fe8d1f,
  legal mean 103.452 (min 82 max 113), 0 dup s5_index, 0 dup
  key, 0 is_1500z_winchild keys.
- Serves-classes closure {17081, 16246, 30409, 30613, 31157,
  31542, 31765}: 6 dual-service keys (556418/30613, 562542/
  31157, 562551/31542, 562478/30409, 528830/31765, 547553/
  16246). A WIN on any of them would close a second class.
- Registry cross-check: published-winchild-registry.csv
  (0900z-20261222 registry, 86 rows): 0 WIN rows on all 62 keys
  -> not citation-closable, no WIN conflict. No dual-class kits
  exist (16246/30409/30613/31157/31542/31765: 0 kit
  directories). -> 62 cold-starts, 0 pre-measured.
- Kit: sed 16562 -> 17081 from the published 16562 kit (1445z
  build, commit 3d218b2a state; inverse roundtrip 9/9
  byte-exact, 0 natural 17081 tokens in the 16562 originals,
  engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 15:42:12Z on this host (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean); runner per
  parallel_slice_17081.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 17081 measurement owned by this host (1445z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
