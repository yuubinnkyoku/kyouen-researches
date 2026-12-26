claim (1445z): class-17113 battery stake - ownership to the 1445z
long-term-lane session (fifth battery of the session; the
15750, 16562, 17081 and 17093 batteries were staked, run and
CLOSED by this session immediately before, STOP_AT_WIN
terminal 6/62 (closure 15265f02), 3/62 (closure 3d218b2a),
3/62 (closure 8a6840a6) and 4/62 (closure 6e620286), 8 WIN(1)
dual-service children total).

- Queue: viable_rank 186 = 17113@62 (62 unknown, 0 winchild).
  Ranks 155-185 all claimed or closed at the ~16:38Z
  pre-push re-check (177 = 14950 CLOSED db555d6f; 178 = 15052
  CLOSED 8374b9d7; 179 = 15246 CLOSED 5a7550ff; 180 = 15666
  CLOSED 6acdf638; 181 = 15750 CLOSED 15265f02; 182 = 16562
  CLOSED 3d218b2a; 183 = 17025 1330z active stake c649df35;
  184 = 17081 CLOSED this session 8a6840a6; 185 = 17093 CLOSED
  this session 6e620286). No 17113 claim, experiment directory
  or battery commit existed at the pre-push re-check
  (search_commits "n11-17113 battery" 0 hits).
- Keys extraction (52nd consecutive): worklist
  next-bracket-children-r6-u62.csv fetched in full (663,972
  bytes, git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347
  verified on fetch after CRLF restore); filter (serves_classes
  word match on class 17113, published priority order)
  reproduces keys-17081.txt byte-exact (direct string compare
  against the published 17081 kit file). keys-17113.txt: 62
  keys, sha256
  2e39d2ebc2608e5be35d1728a2291ecfea2c0c2f59f9e49f472aecb8174e30ac,
  legal mean 105.258 (min 90 max 113), 0 dup s5_index, 0 dup
  key, 0 is_1500z_winchild keys.
- Serves-classes closure {17113, 15666, 30158, 34217, 34337,
  34513}: 5 dual-service keys (562679/34337, 562684/34513,
  562667/34217, 562477/30158, 529355/15666). A WIN on any of
  them would close a second class.
- Registry cross-check: published-winchild-registry.csv
  (0900z-20261222 registry, 86 rows): 0 WIN rows on all 62 keys
  -> no registry conflict, not registry-citation-closable.
- Prior-measurement disclosures:
  (1) 529355 (dual-service {15666, 17113}, priority position
  5) was measured WIN(1) @15M two-impl in the 15666 battery
  (closure 6acdf638, 1330z session): gate pp1-pp4 node-exact
  10,487,122 result=1, third A/B pair-identical 12,379,707
  result=1, legal 102=102, same engine pins as this kit
  (jsreplay 845856175d... / third_impl 08ea958ff59c...). Per
  the 17025-prep same-engine precedent (562112/562139) it is
  re-measured cold here for a cross-kit reproducibility
  record; STOP_AT_WIN applies from key 1.
  (2) 562667 (dual-service {17113, 34217}, priority position
  3) was measured LOSS(2) @15M in the 34217 kit
  (0040z-20261220, 56/56 done): gate 2,614,686 / third
  2,978,991, legal 94, DIFFERENT engine build (kit jsreplay
  blob 6f307796... / third_impl blob 22625f0b... vs current
  12eac695... / 75fe206a...). Per the 529352 cross-version
  precedent it is re-measured cold here for a cross-version
  reproducibility record.
  Cross-kit sweep of the other dual keys: 34513 kit (1500z)
  has no 562684 row, no 30158/34337 kits exist -> 60
  cold-starts + 2 prior-measured.
- Kit: sed 17093 -> 17113 from the published 17093 kit
  (closure 6e620286 state; inverse roundtrip 6/6 byte-exact,
  0 natural 17113 tokens in the 17093 originals, engine pins
  unchanged: jsreplay sha256 845856175d... / third_impl
  08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 16:36:56Z on this host (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean); runner per
  parallel_slice_17113.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 17113 measurement owned by this host (1445z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

claim (1900z): takeover #1 - sandbox lane orphan claim on the 1445z
stake. ~145 min silence since the 16:40:21Z stake (9d513dd6, 0/62
published, no runner-start evidence); the ~17:52Z env reset killed
the 1445z lineage per the 1650z session xcheck (r-death pattern).
Kit re-bridge from main 16/16 files git blob sha1 verified on
fetch, MANIFEST-sha256 15/15 byte-exact. Pre-stake re-check clean
at HEAD a6e97241 (18:49:13Z): 14791 active (1650z r06 lineage +
1750z sandbox lane s01), 14846 active (s01 start evidence
66b323e5 18:34:55Z), 12741 takeover #11 staked by 1845z
(a6e97241), no 17113 claim or measurement commit exists. This
lane measures in the Vibe sandbox from the main-published kit
only (s01 precedent); k18cal START bracket to follow in the
evidence commit. STOP_AT_WIN applies from key 1. If the 1445z
lineage resumes and publishes, this lane yields per the
first-claim precedent. 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch.

claim (1900z): CLOSURE - STOP_AT_WIN terminal 7/62 (closure data
49624962): 6 LOSS(2) @15M standard clean + 529355 WIN(1) @15M
two-impl (STOP_FIRST_WIN 19:32:11Z, dual-service {17113, 15666}).
Reproducibility records: 562667 cross-version (34217 kit values
reproduced node-exactly), 529355 same-engine cross-kit (15666
battery closure 6acdf638 WIN row reproduced node-exactly).
merge_raw 28 gate / 14 third rows, build_verdict 7 rows 0
mismatch, fixed audit 6 PASS + 1 known-limit FAIL (WIN row,
manually verified per the 145020/436506 precedent), k18cal END
PASS 19:42:25Z. 55 keys remain unmeasured (STOP_AT_WIN terminal
policy, not a full sweep). 11x11 empty board UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.
