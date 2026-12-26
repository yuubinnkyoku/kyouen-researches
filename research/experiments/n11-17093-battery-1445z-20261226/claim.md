claim (1445z): class-17093 battery stake - ownership to the 1445z
long-term-lane session (fourth battery of the session; the
15750, 16562 and 17081 batteries were staked, run and CLOSED by
this session immediately before, STOP_AT_WIN terminal 6/62
(closure 15265f02), 3/62 (closure 3d218b2a) and 3/62 (closure
8a6840a6), 7 WIN(1) dual-service children total).

- Queue: viable_rank 185 = 17093@62 (62 unknown, 0 winchild).
  Ranks 155-184 all claimed or closed at the ~16:12Z
  pre-push re-check (177 = 14950 CLOSED db555d6f; 178 = 15052
  CLOSED 8374b9d7; 179 = 15246 CLOSED 5a7550ff; 180 = 15666
  CLOSED 6acdf638; 181 = 15750 CLOSED 15265f02; 182 = 16562
  CLOSED 3d218b2a; 183 = 17025 1330z active stake c649df35;
  184 = 17081 CLOSED this session 8a6840a6). No 17093 claim,
  experiment directory or battery commit existed at the
  pre-push re-check (search_commits "17093" 0 hits).
- Keys extraction (51st consecutive): worklist
  next-bracket-children-r6-u62.csv fetched in full (663,972
  bytes, git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347
  verified on fetch after CRLF restore); filter (serves_classes
  word match on class 17093, published priority order)
  reproduces keys-17081.txt byte-exact (direct string compare
  against the published 17081 kit file). keys-17093.txt: 62
  keys, sha256
  72efcd671a4365d5839f2805a33d99040fb01c019d08b6d5101e0e7ad027d08c,
  legal mean 104.29 (min 84 max 113), 0 dup s5_index, 0 dup
  key, 0 is_1500z_winchild keys.
- Serves-classes closure {17093, 15750, 30208, 32198, 32595,
  32858}: 5 dual-service keys (562595/32198, 562608/32595,
  562616/32858, 562474/30208, 532507/15750). A WIN on any of
  them would close a second class.
- Registry cross-check: published-winchild-registry.csv
  (0900z-20261222 registry, 86 rows): 0 WIN rows on all 62 keys
  -> no registry conflict, not registry-citation-closable.
- Prior-measurement disclosure: 532507 (dual-service
  {15750, 17093}, priority position 5) was measured WIN(1)
  @15M two-impl in the 15750 battery (closure 15265f02, ck4
  35a52a51): gate pp1-pp4 node-exact 5,402,761 result=1, third
  A/B pair-identical 6,291,573 result=1, legal 98=98, same
  engine pins as this kit (jsreplay 845856175d... / third_impl
  08ea958ff59c...). Per the 17025-prep same-engine precedent
  (562112/562139) it is re-measured cold here for a cross-kit
  reproducibility record; STOP_AT_WIN applies from key 1.
  Cross-kit sweep of the other dual keys: 32198 kit (1845z)
  has no 562595 row, 32858 kit (0845z) has no 562616 row, no
  30208/32595 kits exist -> 61 cold-starts + 1 prior-measured.
- Kit: sed 17081 -> 17093 from the published 17081 kit (closure
  8a6840a6 state; inverse roundtrip 6/6 byte-exact, 0 natural
  17093 tokens in the 17081 originals, engine pins unchanged:
  jsreplay sha256 845856175d... / third_impl 08ea958ff59c... /
  k18.csv ece228430fce...).
- k18cal START PASS 16:14:25Z + 16:15:11Z on this host (gate
  pp1/pp2 node-exact 2,794,769, third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean); runner per
  parallel_slice_17093.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 17093 measurement owned by this host (1445z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
