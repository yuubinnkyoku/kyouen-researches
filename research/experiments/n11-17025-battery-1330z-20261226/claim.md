claim (1330z): class-17025 battery stake - ownership to the 1330z
long-term-lane session (same host as the 14950 + 15052 + 15246
+ 15666 STOP_AT_WIN closures, db555d6f / 8374b9d7 / 5a7550ff /
6acdf638; kit lineage 14788 -> 14846 -> 14950 -> 15052 -> 15246
-> 15666 -> 17025).

- Queue: viable_rank 183 = 17025@62 (62 unknown, 0 winchild).
  Rank 180 = 15666 CLOSED this session (STOP_AT_WIN terminal
  6/62, 2 WIN children, closure 6acdf638). Rank 181 = 15750
  CLOSED by the 1445z session (15265f02). Rank 182 = 16562
  staked and active by the 1445z session (d361f3d6, ck1 52f06c91
  +546740 WIN(1)) - not touched by this session. No 17025
  claim, experiment directory or battery commit existed at the
  pre-push re-check (search_commits "17025 battery" 0 battery
  hits; the single "17025" hit is the unrelated F128 base-change
  commit 9720ca25, point range 16129-17025 in PG(3,128)).
- Keys extraction (50th consecutive): worklist
  next-bracket-children-r6-u62.csv fetched in full (663,972
  bytes); filter (serves_classes word match on class 17025,
  published priority order) reproduces keys-15666.txt
  byte-exact (direct string compare against the published
  15666 kit file, evidence 4bf9ad91; the 1445z 16562 stake
  counted the 49th). keys-17025.txt: 62 keys, sha256
  fa4efe08421e0335ea222ef16904a22116bb2b8b58a09774c316cb6648872e4d,
  legal mean 102.242 (min 84 max 113), 0 dup s5_index, 0 dup
  key, 0 is_1500z_winchild keys.
- Serves-classes closure {17025, 16310, 21286, 22150, 22886,
  23426, 23763, 23766}: 7 dual-service keys (556365/23763,
  547177/23766, 562071/21286, 562112/22150, 562139/22886,
  562158/23426, 549332/16310). A WIN on any of them would
  close a second class.
- Registry cross-check: published-winchild-registry.csv
  (0900z-20261222 registry, 86 rows): 0 rows on all 62 keys;
  cross-battery raw audit addendum-53 ledger (771 records):
  0 hits on all 62 keys -> not citation-closable, no WIN
  conflict.
- Dual-class kit sweep (direct verdict-CSV checks, not just
  directory listings): 22150 kit (n11-22150-battery-1310z-
  20261220, COMPLETE 58/58 all LOSS(2)) measured 562112
  LOSS(2) @15M two-impl (gate 3,314,816, third 3,790,509,
  legal 90, identical); 22886 kit (n11-22886-battery-0300z-
  20261220, COMPLETE 57/57 all LOSS(2)) measured 562139
  LOSS(2) @15M two-impl (gate 4,046,405, third 4,613,379,
  legal 88, identical). Both kits pin the SAME engine builds
  as this kit (jsreplay sha256 845856175d... / third_impl
  08ea958ff59c..., verified against their MANIFEST-sha256), so
  these two keys are same-engine prior measurements: this
  battery cold re-measures all 62 keys fresh-cold on this host,
  and 562112/562139 double as same-engine cross-kit
  reproducibility checks (node-exact reproduction expected,
  15666/529352 precedent). The other 5 dual keys are unmeasured
  in their kits (23763 STOP_AT_WIN terminal 9/61: no 556365
  row; 21286 6 measured rows: no 562071; 23426 terminal 2/56:
  no 562158; 16310 terminal 1/57: no 549332; 23766: no kit).
- Kit: sed 15666 -> 17025 from the published 15666 kit (1330z
  build, evidence commit 4bf9ad91; inverse roundtrip 6/6
  byte-exact, 0 natural 17025 tokens in the 15666 originals,
  engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS on this host 15:29:41Z (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; class-closure adjudication is the
  chain owner's exclusive right.
