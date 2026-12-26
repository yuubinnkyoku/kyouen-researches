claim (0200z): class-14767 battery stake - ownership to the 0200z
long-term-lane lineage (0010z session family, 14497 takeover #3 +
closure publisher).

- Queue: viable_rank 173 = 14767@62 (62 unknown, 0 winchild,
  groups_served 3). Ranks 155-172 all claimed or closed at the
  01:5xZ pre-push re-check (171 = 14497 CLOSED via STOP_AT_WIN
  terminal 59/62, WIN child 471057, closure 6fd26551; 172 = 14693
  0100z lineage active). No 14767 claim, experiment directory or
  battery commit existed at the pre-push re-check.
- Keys extraction (39th consecutive): worklist
  next-bracket-children-r6-u62.csv bridged in full (663,972 bytes,
  CRLF restored, git blob sha1 121584c039ce... verified); filter
  reproduces keys-14497.txt AND keys-14693.txt byte-exact (2/2).
  keys-14767.txt: 62 keys, sha256 930731fcdca34691bac54b223d1e6178
  b637fc5268eb72a99f50c01f1bb15051, legal mean 108.210 (min 88 max
  115), 0 dup s5_index, 0 dup key, 0 is_1500z_winchild keys.
- Serves-classes closure {4364, 6503, 7486, 9463, 12225, 13080,
  14767}: 6 dual-service keys (350166/12225, 449908/13080,
  268808/7486, 162781/4364, 145128/6503, 252065/9463). A WIN on
  any of them would close a second class.
- Registry cross-check (targeted dual-service intersection):
  350166 (12225 kit 1936z, LOSS(2) @15M gate 7,333,712 / third
  8,589,692, per-key raws published -> reused byte-exact, 5-file
  set, git blob sha1 verified); 145128 (6503 kit 1230z, LOSS(2)
  @15M gate 5,675,245 / third 6,662,663, reused byte-exact,
  verified); 252065 (9463 kit 1330z, LOSS(2) @15M gate 7,264,044
  / third 8,550,450, reused byte-exact, verified); 449908 (13080
  kits: no per-key raws), 162781 (4364 kit: no raws), 268808
  (7486: no kit) -> first cold starts. Registry: 0 WIN rows on
  all 6 dual keys -> not citation-closable. -> 3 pre-measured
  (reused raws) + 59 first cold-starts, no WIN conflict.
- Kit: sed 14497 -> 14767 from the 1522z 14497 kit (inverse
  roundtrip 6/6 byte-exact, 0 natural tokens both directions,
  engine pins unchanged: jsreplay 845856175d... / third_impl
  08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 01:51:56Z (gate 2,794,769 node-exact, third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean); fixed audit
  3/3 PASS on the pre-measured keys (350166 nodes 7,333,712;
  145128 nodes 5,675,245; 252065 nodes 7,264,044, all matching
  the published raws).
- 14767 measurement owned by this host (0200z lineage, same
  long-term lane as the 0010z 14497 takeover #3); parallel
  instances should not duplicate; a foreign publish on this kit
  triggers yield per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

- Takeover #3 (1230z): orphan claim - ~100 min silence since ck25
  (9b4350af, 10:46:07Z, 44/62 complete raws) by the 0850z takeover
  #2 lineage; no commits on this battery path since 10:47Z at the
  12:2xZ pre-push re-check (list_commits path filter 0 hits).
  Concurrent-lane scan at the same re-check: 14791 active (1030z
  takeover #3, r03, ck28 47/62 at 12:19:46Z), 12741 active (1120z
  takeover #9, r19, ck17 31/62 at 12:19:36Z), 14846 staked by the
  1110z session at 11:09Z (77 min, below the ~90 min threshold,
  not touched), 14788 CLOSED (1983a798). 14767 measurement
  ownership moves to the 1230z long-term-lane session; protocol:
  kit re-bridge from main (claim + README + scripts + input +
  224 published raws, git blob sha1 verified per file), k18cal
  START, fixed audit over the 44 done keys, runner resume with
  done-marker skip (STOP_AT_WIN, maxpar 2). 18 keys remain.
  11x11 empty board UNKNOWN; verdicts NOT consumed.

claim (1230z r2): class-14767 battery CLOSED - full-LOSS 62/62.

- Drained 14:04:33Z (30731 14:02:35Z, 465991 14:04:33Z); no
  stop-first-win marker; all 62 keys LOSS(2): 60 @15M standard +
  2 @30M battery (439301, 465991).
- Closure data published and fetch-back blob-sha1 verified:
  k18cal END 8th bracket pins exact 14:05:43Z, merge 256 gate /
  124 third rows, costchild-verdict CSV 62 rows all verdict=2
  0 mismatch (md5 8e506cd0e6a701068eee0ae0ee31f4dc), fixed audit
  62/62 PASS 0 FAIL.
- Ownership lineage: 0200z stake -> 0300z takeover #1 -> 0850z
  takeover #2 -> 1230z takeover #3 (r1 + post-reset r2, this
  session). Kit CLOSED; no further measurement on this class by
  this lane.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
