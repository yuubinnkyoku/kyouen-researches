# 30541 battery log (0600z session, 2026-12-27)

- 07:3xZ stake prep: rank 201 = 30541@62 per
  queue-prestage-r190-211.csv. keys-30541.txt fetched from the
  2045z prestage (sha256 83e1b2aa... pin verified on fetch; git
  blob f1160b3ae2bb04da3790e37cb8660d36e0f24a49 byte-exact),
  legal mean 107.419 (min 92 max 115), 0 dup s5_index, 0 dup
  key, 0 winchild (cross-check vs the post-addendum-8 WIN kids
  list incl. this session's 892850/900125/896783: 0 hits).
  Serves-closure {30541 34138 34812 34848 34849},
  dual_service_keys 4 per the queue row; dual identities
  confirmed via children-u62.csv (blob 102d34da, 26226
  precedent re-verified): 896978/{30541, 34848} (priority 1),
  887174/{30541, 34849} (priority 2), 902977/{30541, 34812}
  (priority 3), 902997/{30541, 34138} (priority 4) - the first
  four keys of this keyset. 34138 has a published battery kit
  (1915z, 2026-12-22); 34812/34848/34849 partner kits absent
  (remaining-queue ranks 208/209/211, commit search 0 hits).
  Kit sed 30316 -> 30541 (inverse roundtrip 6/6, engine pins
  unchanged: jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce).
- 07:35:00Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- 07:44:42Z KEY_DONE 896978 (keyset priority 1, dual {30541,
  34848}): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 6,678,218 4/4 result=2 (budget-exact); third A/B
  pair-identical 7,917,314 / ttHits 4,013,647 / ttOv 3,723,276
  clean; legal 108=108. LOSS => no witness for 34848 from
  this key.
- 07:47:04Z KEY_DONE 887174 (keyset priority 2, dual {30541,
  34849}): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 8,764,747 4/4 result=2 (budget-exact); third A/B
  pair-identical 10,478,769 / ttHits 5,228,176 / ttOv 6,284,467
  clean; legal 108=108. LOSS => no witness for 34849 from
  this key.
- 07:44:42Z/07:47:04Z runner r1 launched the remaining dual
  keys 902977 ({30541, 34812}, priority 3) and 902997
  ({30541, 34138}, priority 4) - all four dual-service keys of
  this keyset are in the first two waves as claimed. 2/62
  done, 60 unmeasured, STOP_AT_WIN active.
- 07:51:24Z KEY_DONE 902977 (keyset priority 3, dual {30541,
  34812}): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 5,815,924 4/4 result=2 (budget-exact); third A/B
  pair-identical 6,907,270 / ttHits 3,664,370 / ttOv 2,715,408
  clean; legal 108=108. LOSS => no witness for 34812 from
  this key.
- 07:51:09Z KEY_DONE 902997 (keyset priority 4, dual {30541,
  34138}): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 3,700,062 4/4 result=2 (budget-exact); third A/B
  pair-identical 4,256,050 / ttHits 2,356,094 / ttOv 417,888
  clean; legal 104=104. LOSS => no witness for 34138 from
  this key.
- ALL FOUR dual-service keys of this keyset are LOSS(2):
  no fresh partner witnesses for 34848/34849/34812/34138
  from this battery's dual wave. 4/62 done, 58 unmeasured,
  STOP_AT_WIN active; runner r1 on non-dual keys (890309,
  888708 launched 07:51Z).
- 11:24:01Z orphan takeover (1130z lane): last battery publish ck2
  3a82ec31 07:52:41Z, ~3h30m silence vs the ~120 min orphan bar
  (12741/23766/20117/26781/29762/33069 takeover precedents);
  runner r1 dead with the 0600z session sandbox, in-flight
  890309 + 888708 resume-safe cold (no done markers published);
  published ground truth 4/62 done, 4 LOSS(2), WIN 0; bridge
  37/37 blob-sha1-exact (16 kit files + 21 published
  raw/log/battery-log files); engine pins unchanged (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce);
  k18cal TAKEOVER bracket PASS 11:24:01Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOv 66,792 clean); fixed audit 4/4 PASS
  0 FAIL; runner r2 relaunch next (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached); measurement ownership moves
  to the 1130z sandbox lineage, foreign publish triggers yield.
- 11:36:19Z KEY_DONE 888708 (cold re-measure of the r1-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 10,442,317 4/4 result=2 (budget-exact); third A/B
  pair-identical 12,625,651 / ttHits 6,222,552 / ttOv 8,431,347
  clean; legal 114=114. Non-dual key.
- 11:38:06Z KEY_DONE 890309 (cold re-measure of the r1-death
  in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 11,923,252 4/4 result=2 (budget-exact); third A/B
  pair-identical 14,071,315 / ttHits 7,187,002 / ttOv 9,877,011
  clean; legal 105=105. Non-dual key.
- 6/62 done, 6 LOSS(2), WIN 0; fixed audit 6/6 PASS 0 FAIL;
  runner r2 continues (369938 + 454092 launched 11:36-11:38Z),
  STOP_AT_WIN active.
- 11:45:05Z KEY_DONE 369938: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,495,028 4/4 result=2
  (budget-exact); third A/B pair-identical 8,879,611 /
  ttHits 4,656,910 / ttOv 4,685,324 clean; legal 104=104.
  Non-dual key.
- 11:50:15Z KEY_DONE 454092: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 9,984,575 4/4 result=2
  (budget-exact); third A/B pair-identical 11,824,977 /
  ttHits 5,973,790 / ttOv 7,630,673 clean; legal 109=109.
  Non-dual key.
- 8/62 done, 8 LOSS(2), WIN 0; fixed audit 8/8 PASS 0 FAIL;
  runner r2 continues (555062 + 647683 launched 11:45-11:50Z),
  STOP_AT_WIN active.
- 12:00:26Z KEY_DONE 647683: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,279,825 4/4 result=2
  (budget-exact); third A/B pair-identical 9,905,485 /
  ttHits 5,177,952 / ttOv 5,711,181 clean; legal 109=109.
  Non-dual key.
- 12:06:55Z KEY_DONE 555062: LOSS(2) @15M third-esc
  (218829/660015/185861 pattern). Gate pp1-pp4 node-exact
  13,225,382 4/4 result=2 (budget-exact); third A/B @15M
  INDET runlimit:cap pair-identical 15,000,001; escalated
  A30/B30 @30M pair-identical 15,770,350 / ttHits 8,057,563
  result=2 = gate clean; legal 106=106. Non-dual key.
- 10/62 done, 10 LOSS(2), WIN 0; fixed audit 10/10 PASS
  0 FAIL; runner r2 continues (747716 + 822211 launched
  12:00-12:07Z), STOP_AT_WIN active.
- ~12:18Z env reset killed runner r2 mid-flight with its
  session sandbox - completed-but-unpublished 747716
  (KEY_DONE 12:16:44Z, LOSS(2) @15M standard clean observed
  locally: gate 4/4 node-exact 9,276,678, third A/B
  pair-identical 10,902,219, legal 104) lost its raws before
  the ck6 publish; deterministic engines make the cold
  re-measure an exact reproduction (resume-safe). In-flight
  822211 (third phase) + 875564 (gate phase) also lost,
  resume-safe cold. Published ground truth unaffected
  (ck5 1d6f3b8d, 10/62). Recovery: kit re-bridged 68/68
  blob-sha1-exact (16 kit + 10 published per-key raw sets x5
  + runner-r1/r2 logs + raw-k18cal pair), engine pins
  unchanged, k18cal RECOVERY bracket PASS 12:25:50Z (gate
  2,794,769 node-exact pp1/pp2, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean), fixed audit 10/10 PASS
  0 FAIL; runner r3 relaunch next on 747716 (cold
  re-measure) + 822211.
- 12:37:31Z KEY_DONE 747716 (cold re-measure of the
  reset-lost r2 key): LOSS(2) @15M standard clean. Gate
  pp1-pp4 node-exact 9,276,678 4/4 result=2 (budget-exact);
  third A/B pair-identical 10,902,219 / ttHits 5,680,166
  clean; legal 104=104. The r3 cold re-measure reproduces the
  pre-reset r2 local observation node-for-node (gate
  9,276,678 / third 10,902,219) - cross-instances determinism
  record for the reset-loss recovery.
- 12:37:37Z KEY_DONE 822211 (cold re-measure of the
  reset-lost r2 in-flight key): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,981,757 4/4 result=2
  (budget-exact); third A/B pair-identical 10,932,833 /
  ttHits 5,399,669 clean; legal 111=111.
- 12:45:15Z KEY_DONE 875564 (cold re-measure of the
  reset-lost r2 in-flight key): LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 6,217,286 4/4 result=2
  (budget-exact); third A/B pair-identical 7,367,930 /
  ttHits 3,930,439 clean; legal 99=99.
- 12:50:35Z KEY_DONE 901569: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 9,987,365 4/4 result=2
  (budget-exact); third A/B pair-identical 11,795,427 /
  ttHits 6,028,574 clean; legal 98=98.
- 14/62 done, 14 LOSS(2), WIN 0; fixed audit 14/14 PASS
  0 FAIL; runner r3 continues (898344 + 891333 in flight),
  STOP_AT_WIN active.
- 12:55:47Z KEY_DONE 898344: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 6,421,666 4/4 result=2
  (budget-exact); third A/B pair-identical 7,626,385 /
  ttHits 3,923,860 clean; legal 112=112. Non-dual key.
- 13:08:48Z KEY_DONE 891333: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,136,799 4/4 result=2
  (budget-exact); third A/B pair-identical 9,708,861 /
  ttHits 4,892,560 clean; legal 111=111. Non-dual key.
- 16/62 done, 16 LOSS(2), WIN 0; fixed audit 16/16 PASS
  0 FAIL; runner r3 continues (897764 + 901402 in flight),
  STOP_AT_WIN active.
- 18:14:43Z orphan takeover (1800z lane): last battery publish ck7
  7ab96284 13:12:01Z (16/62), ~5h silence vs the ~120 min orphan
  bar; runner r3 dead with the 1130z recovery session sandbox,
  in-flight 897764 + 901402 resume-safe cold (no done markers
  published); published ground truth 16/62 done, 16 LOSS(2),
  WIN 0; bridge 99/99 git-blob-exact (13 kit files + 16
  published per-key raw sets x5 + battery-log + raw-k18cal pair +
  runner-r1/r2/r3 logs); engine pins unchanged (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce);
  k18cal TAKEOVER3 bracket PASS 18:14:43Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOv 66,792 clean); fixed audit 16/16 PASS
  0 FAIL; runner r4 relaunch next (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached); measurement ownership moves
  to the 1800z sandbox lineage, foreign publish triggers yield.
- 18:57:55Z KEY_DONE 897764 (cold re-measure of the r3-death
  in-flight key): LOSS(2) @30M battery clean (15M INDET). Gate
  pp1-pp4 @15M INDET 0 4/4 budget-exact; b1-b4 @30M node-exact
  15,984,664 4/4 result=2; third A/B @30M pair-identical
  18,959,154 / ttHits 9,601,237 / ttOv 14,764,850 clean; legal
  103=103. Non-dual key. Heaviest key of the battery so far
  (r3-era in-flight; ~42 min wall under the co-hosted 33779
  maxpar-1 load, 3 node procs on 2 cores - node counts are the
  deterministic quantity).
- 18:59:34Z KEY_DONE 901402 (cold re-measure of the r3-death
  in-flight key): LOSS(2) @30M battery clean (15M INDET). Gate
  pp1-pp4 @15M INDET 0 4/4 budget-exact; b1-b4 @30M node-exact
  16,552,454 4/4 result=2; third A/B @30M pair-identical
  19,624,471 / ttHits 10,171,756 / ttOv 15,430,167 clean; legal
  98=98. Non-dual key.
- 18/62 done, 18 LOSS(2), WIN 0; fixed audit 18/18 PASS 0 FAIL;
  runner r4 continues (902952 + 902947 in flight), STOP_AT_WIN
  active.
- Cross-kit re-verification (1800z lane, independent): dual key
  902977 raws of this kit vs the 34812 kit (1455z lane ck1)
  compared field-by-field from the published raws of both kits:
  gate pp1-pp4 node-exact 5,815,924 4/4 result=2 in both kits,
  third A/B pair-identical 6,907,270 / ttHits 3,664,370 / ttOv
  2,715,408 in both kits, legal 108 both - all fields identical
  except wall_s. The 34812 ck1 cross-kit node-exact claim is
  independently confirmed from the published ground truth.
- ~19:02Z env reset (6th documented wave, same class as the
  ~18:25Z wave that killed the 1730z lane's 26781 runner r8)
  killed runner r4 and wiped the work tree mid-flight (902952 +
  902947 in measurement, resume-safe cold). Zero
  published-evidence loss (ck8 a73c7b04, 18/62). Recovery: kit
  re-bridged 110/110 git-blob-exact from main, engine pins
  unchanged, k18cal RECOVERY2 bracket PASS 19:38:16Z (gate
  2,794,769 node-exact pp1/pp2, third 3,206,199/1,825,665/
  66,792 clean), fixed audit 18/18 PASS 0 FAIL; runner r5
  relaunch 19:07:14Z (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid detached) on 902952 + 902947 cold.
- 19:23:53Z KEY_DONE 902947 (cold re-measure of the reset-lost
  r4 in-flight key): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 8,360,649 4/4 result=2 (budget-exact); third A/B
  pair-identical 9,765,245 / ttHits 5,144,019 / ttOv 5,570,942
  clean; legal 104=104. Non-dual key.
- 19:31:41Z KEY_DONE 902952 (cold re-measure of the reset-lost
  r4 in-flight key): WIN(1) @15M two-impl. Gate pp1-pp4
  node-exact 12,304,583 4/4 result=1 (budget-exact); third A/B
  pair-identical 14,604,344 / ttHits 7,706,626 / ttOv
  10,410,040 clean result=1 - gate/third verdict concordant
  WIN; legal 92=92 PASS. STOP_FIRST_WIN 19:31:41Z - the
  battery's first WIN child, 20th key measured. Non-dual key:
  WIN witness for class 30541 itself (adoption-pending;
  chain-owner adjudication). Runner r5 launch loop stopped
  (902923 + 902883 already-launched workers run to completion
  per the launch-race precedent 512719/532516/566234/896783).
- 19:37:51Z KEY_DONE 902923 (in-flight completion after
  STOP_FIRST_WIN): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 6,217,143 4/4 result=2 (budget-exact); third A/B
  pair-identical 7,450,374 / ttHits 3,969,612 / ttOv 3,256,758
  clean; legal 107=107. Non-dual key.
- 19:42:58Z KEY_DONE 902883 (in-flight completion after
  STOP_FIRST_WIN): LOSS(2) @15M standard clean. Gate pp1-pp4
  node-exact 5,865,709 4/4 result=2 (budget-exact); third A/B
  pair-identical 6,880,028 / ttHits 3,634,178 / ttOv 2,688,395
  clean; legal 113=113. Non-dual key.
- 19:45-19:47Z closure pipeline: merge_raw 96 gate / 46 third
  rows; build_verdict 22 rows, 0 flagged (all rows gate/third
  verdict-concordant, all third pairs identical; 555062
  third-INDET-at-gate-cap-escalated-30M note); fixed audit 22
  done keys = 21 PASS + 1 known-limit FAIL (902952 WIN row -
  manually verified two-impl WIN: gate 4/4 node-exact
  result=1, third A/B pair-identical result=1;
  892850/900125/896783 precedent). k18cal END PASS 19:47:09Z
  (6 brackets incl. TAKEOVER3/RECOVERY2; gate 2,794,769
  node-exact, third 3,206,199/1,825,665/66,792 clean).
  costchild-verdict-30541.csv (CRLF, 2,070B) published.
- TERMINAL: 22/62 measured - 1 WIN(1) + 21 LOSS(2); 40 keys
  unmeasured (STOP_AT_WIN terminal partial sweep, not a
  full-LOSS closure). 11x11 UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.
