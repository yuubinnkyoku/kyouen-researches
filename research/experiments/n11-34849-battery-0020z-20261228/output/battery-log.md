# battery-log (34849, 0020z session)

- 00:43:24Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean). Kit sed 34839 ->
  34849, inverse roundtrip 6/6 byte-exact, engine pins
  unchanged. 0/62 done.
- 00:51:48Z 962312 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 7,247,656 4/4 result=2; third A/B
  pair-identical 8,560,363 / ttHits 4,473,107 / ttOv 4,366,118
  clean result=2 - gate/third verdict concordant; legal
  108=108 PASS). Dual {34848, 34849} priority 3. **CROSS-KIT
  NODE-EXACT reproduction of the 34848 kit published raws**
  (gate 7,247,656 4/4, third 8,560,363, ttHits 4,473,107, ttOv
  4,366,118) - same-engine cross-kit record. 1/62 done,
  1 LOSS(2), WIN 0.
- 00:53:34Z 887174 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 8,764,747 4/4 result=2; third A/B
  pair-identical 10,478,769 / ttHits 5,228,176 / ttOv
  6,284,467 clean result=2 - gate/third verdict concordant;
  legal 108=108 PASS). Dual {30541, 34849} priority 2.
  **CROSS-KIT NODE-EXACT reproduction of the 30541 kit
  published raws** (gate 8,764,747 4/4, third 10,478,769,
  ttHits 5,228,176, ttOv 6,284,467) - same-engine cross-kit
  record. 2/62 done, 2 LOSS(2), WIN 0; 962222 + 957066 in
  flight (runner r1, dual keys priority 45/70 - all four duals
  measured in the first two waves).
- 00:58:11Z 962222 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,728,110 4/4 result=2; third A/B
  pair-identical 6,764,373 / ttHits 3,566,817 clean result=2 -
  gate/third verdict concordant; legal 108=108 PASS). Dual
  {34812, 34849} priority 45. **CROSS-KIT NODE-EXACT
  reproduction of the 34812 kit published raws** (gate
  5,728,110 4/4, third 6,764,373, ttHits 3,566,817) -
  same-engine cross-kit record. 3/62 done, 3 LOSS(2), WIN 0.
- 01:00:52Z 957066 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,499,330 4/4 result=2; third A/B
  pair-identical 7,648,409 / ttHits 4,032,681 clean result=2 -
  gate/third verdict concordant; legal 92=92 PASS). Dual
  {34138, 34849} priority 70, cold (first measurement - the
  34138 kit's 10 published done keys do not include it).
  4/62 done, 4 LOSS(2), WIN 0; **all four dual keys measured in
  the first two waves** (887174/962312/962222 cross-kit
  node-exact + 957066 cold); 839880 + 772850 in flight
  (runner r1).
- 01:03:44Z 839880 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,003,866 4/4 result=2; third A/B
  pair-identical 5,880,976 / ttHits 3,106,771 clean result=2;
  legal 104=104 PASS). 5/62 done, 5 LOSS(2), WIN 0.
- 01:10:14Z 772850 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 8,232,906 4/4 result=2; third A/B
  pair-identical 9,804,230 / ttHits 5,076,650 clean result=2;
  legal 113=113 PASS). 6/62 done, 6 LOSS(2), WIN 0.
- 01:10:58Z 682861 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,540,418 4/4 result=2; third A/B
  pair-identical 7,755,740 / ttHits 4,039,246 clean result=2;
  legal 110=110 PASS). 7/62 done, 7 LOSS(2), WIN 0; 564776 +
  494896 in flight (runner r1); fixed audit 7/7 PASS 0 FAIL.
- 01:19Z ENV RESET (sandbox recreation): local work tree lost; runner r1
  (pid 15680) and its two in-flight workers (564776 launched 01:10:14Z,
  494896 launched 01:10:58Z) died mid-measurement. No done-key data lost
  (7/62 all published through ck3 09028083). Recovery: re-bridge 56/56
  git-blob-exact from main, engine pins sha256-verified (jsreplay
  845856175d..., third_impl 08ea958ff59c..., k18.csv ece228430fce...),
  scripts/input + scripts/output symlinks restored, k18cal RECOVERY
  bracket PASS 01:23:05Z (gate pp1/pp2 node-exact 2,794,769 result=2
  both passes; third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean), fixed audit 7/7 PASS 0 FAIL. 564776 + 494896 requeued cold;
  runner r2 relaunch after the recovery commit. 11x11 UNKNOWN.
- 01:34:03Z 494896 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 8,882,014 4/4 result=2; third A/B
  pair-identical 10,499,064 / ttHits 5,419,768 clean result=2;
  legal 98=98 PASS; cold re-measure after env reset). 8/62 done,
  8 LOSS(2), WIN 0.
- 01:35:38Z 564776 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 10,193,284 4/4 result=2; third A/B
  pair-identical 12,445,624 / ttHits 6,205,965 clean result=2;
  legal 113=113 PASS; cold re-measure after env reset). 9/62 done,
  9 LOSS(2), WIN 0; 946936 + 930771 in flight (runner r2);
  fixed audit 9/9 PASS 0 FAIL.
- 01:45:56Z 946936 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 7,523,568 4/4 result=2; third A/B
  pair-identical 8,839,766 / ttHits 4,628,321 clean result=2;
  legal 111=111 PASS). 10/62 done, 10 LOSS(2), WIN 0.
- 01:46:57Z 930771 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,107,973 4/4 result=2; third A/B
  pair-identical 7,239,483 / ttHits 3,850,635 clean result=2;
  legal 110=110 PASS). 11/62 done, 11 LOSS(2), WIN 0; 904514 +
  961495 in flight (runner r2); fixed audit 11/11 PASS 0 FAIL.
- 02:02:58Z 904514 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 9,616,960 4/4 result=2; third A/B
  pair-identical 11,787,524 / ttHits 5,982,548 clean result=2;
  legal PASS). 12/62 done, 12 LOSS(2), WIN 0.
- 02:14:49Z 958578 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,334,939 4/4 result=2; third A/B
  pair-identical 7,283,024 / ttHits 3,902,400 clean result=2;
  legal PASS). 13/62 done, 13 LOSS(2), WIN 0; 961495 (legal
  probe hang killed at 02:13:39Z after complete output,
  gate resumed) + 955970 in flight (runner r2); fixed audit
  13/13 PASS 0 FAIL.
- ~05:46Z TAKEOVER2 (0500z lane): the 0020z lane is dead (last
  publish ck6 b6ef7e73 02:19:37Z, 13/62, ~3.5 h silent vs the
  ~120 min bar; same-wave recoveries landed only for
  32518/33779 at 03:41Z). Kit rebuilt from main: 91/91 files
  git-blob-sha1-exact, engine pins sha256-verified (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce),
  fixed audit 13/13 PASS 0 FAIL. k18cal TAKEOVER2 bracket PASS
  05:45:56Z (gate 2,794,769 node-exact pp1/pp2, third
  3,206,199/1,825,665/66,792 clean). In-flight 961495 (r2
  legal-probe-hang partials lost unpublished) + 955970
  resume-safe cold. Runner r3 maxpar 2 relaunched after the
  stake (961495 + 955970 cold first). Published tally stays
  13/62, 13 LOSS(2), WIN 0.
- ~06:00Z ENV RESET (13th wave) recovery: container
  re-provisioning killed runner r3 mid-flight (961495 + 955970
  partials, no raws published - full cold, zero evidence
  loss). Kit rebuilt from main: 94/94 files git-blob-sha1-exact
  (engine pins sha256-verified), fixed audit 13/13 PASS 0 FAIL.
  k18cal RECOVERY2 bracket PASS 06:09:47Z (gate 2,794,769
  node-exact pp1/pp2, third 3,206,199/1,825,665/66,792 clean).
  Runner r4 maxpar 2 relaunched after the recovery commit
  (961495 + 955970 cold). Published tally stays 13/62, 13
  LOSS(2), WIN 0.
- 06:15:53Z 955970 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 4,928,927 4/4 result=2, third A/B
  pair-identical 5,770,766 / ttHits 3,139,479 clean result=2 -
  gate/third verdict concordant; legal 102=102 PASS; cold
  re-measure of the r2/r3 in-flight key). 14/62 done, 14
  LOSS(2), WIN 0; fixed audit 14/14 PASS 0 FAIL. 961495 in
  flight (runner r4).
- 06:18:03Z 961495 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,102,906 4/4 result=2, third A/B
  pair-identical 7,156,506 / ttHits 3,862,662 clean result=2 -
  gate/third verdict concordant; legal 103=103 PASS; cold
  re-measure of the r2 legal-probe-hang key, full standard
  protocol completed). 15/62 done, 15 LOSS(2), WIN 0; fixed
  audit 15/15 PASS 0 FAIL. 962310 + 961484 in flight (runner
  r4).
- 06:27:36Z 961484 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 4,116,697 4/4 result=2, third A/B
  pair-identical 4,817,886 / ttHits 2,643,469 clean result=2 -
  gate/third verdict concordant; legal 104=104 PASS; cold first
  measurement). 16/62 done, 16 LOSS(2), WIN 0; fixed audit
  16/16 PASS 0 FAIL. 962310 + 961692 in flight (runner r4).
- 06:29:33Z 962310 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,063,736 4/4 result=2, third A/B
  pair-identical 7,234,145 / ttHits 3,774,612 clean result=2 -
  gate/third verdict concordant; legal 112=112 PASS; cold
  first measurement). 17/62 done, 17 LOSS(2), WIN 0; fixed
  audit 17/17 PASS 0 FAIL. 961692 + 948673 in flight (runner
  r4).
- 06:41:07Z 948673 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 4,812,996 4/4 result=2, third A/B
  pair-identical 5,643,392 / ttHits 3,037,869 clean result=2 -
  gate/third verdict concordant; legal 113=113 PASS; cold
  re-measure of the r2/r3 in-flight key). 18/62 done, 18
  LOSS(2), WIN 0; fixed audit 18/18 PASS 0 FAIL. 961692 +
  845156 in flight (runner r4).
- 06:54:03Z 961692 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 10,722,186 4/4 result=2, third A/B
  pair-identical 12,679,154 / ttHits 6,292,245 clean result=2 -
  gate/third verdict concordant; legal 112=112 PASS; cold
  re-measure of the r2/r3 in-flight key). 19/62 done, 19
  LOSS(2), WIN 0.
- 06:54:29Z 845156 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,618,061 4/4 result=2, third A/B
  pair-identical 6,598,652 / ttHits 3,523,847 clean result=2 -
  gate/third verdict concordant; legal 112=112 PASS; cold
  re-measure of the r2/r3 in-flight key). 20/62 done, 20
  LOSS(2), WIN 0; fixed audit 20/20 PASS 0 FAIL. 426679 +
  852133 in flight (runner r4).
- 12:48Z TAKEOVER3 (1215z lane): the 0500z lane is dead (last
  publish ck11 f6c2c31a 06:57:23Z, ~5h50m silent;
  14th/15th/16th-wave env resets, no 34849 recovery). Kit
  rebuilt from main: 137/137 files git-blob-sha1-exact, engine
  pins sha256-verified, fixed audit 20/20 PASS 0 FAIL. k18cal
  TAKEOVER3 bracket PASS 12:46:59Z (gate 2,794,769 node-exact,
  third 3,206,199/1,825,665/66,792 clean). In-flight 426679 +
  852133 resume-safe cold. Runner r4 maxpar 1 relaunched
  12:47:15Z (426679 cold, legal 101=101 PASS; co-running 34070
  r10 maxpar 1 on this host). Published tally stays 20/62, 20
  LOSS(2), WIN 0.
- 12:58Z ck12 (r4, 1215z lane): keys 21/62 - +426679
  LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  5,869,480 4/4 result=2, third A/B pair-identical 6,915,860 /
  ttHits 3,745,501 clean result=2 - gate/third verdict
  concordant; legal 101=101 PASS; cold re-measure of the 0500z
  r4 in-flight key). 21 LOSS(2), WIN 0; fixed audit 21/21 PASS
  0 FAIL (audit-ck12-1258z.log). 852133 in flight (runner r4).
- 13:06Z ck13 (r4, 1215z lane): keys 22/62 - +852133
  LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  4,432,252 4/4 result=2, third A/B pair-identical 5,156,150 /
  ttHits 2,805,132 clean result=2 - gate/third verdict
  concordant; legal 112=112 PASS; cold re-measure of the 0500z
  r4 in-flight key). 22 LOSS(2), WIN 0; fixed audit 22/22 PASS
  0 FAIL (audit-ck13-1305z.log). 949645 in flight (runner r4).
- 13:16Z ck14 (r4, 1215z lane): keys 23/62 - +949645
  LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  7,163,120 4/4 result=2, third A/B pair-identical 8,475,131 /
  ttHits 4,358,408 clean result=2 - gate/third verdict
  concordant; legal 113=113 PASS; cold re-measure of the 0500z
  r4 in-flight key). 23 LOSS(2), WIN 0; fixed audit 23/23 PASS
  0 FAIL (audit-ck14-1316z.log). 961771 in flight (runner r4).
- 14:04Z TAKEOVER4 (1315z lane): the 1215z lane is dead (last
  publish ck14 cfd9a1ec 13:13:58Z, ~50 min silent at the
  14:04Z pre-stake re-check vs its own 8-13 min ck cadence;
  session age ~98 min matching the hourly-lineage lifespan).
  Early takeover below the 120 min bar with disclosure (32518
  takeover6 precedent; first-claim yield if the owner lane
  returns). Kit rebuilt from main: 157/157 files
  git-blob-sha1-exact, engine pins sha256-verified, fixed
  audit 23/23 PASS 0 FAIL. k18cal TAKEOVER4 bracket PASS
  13:43:01Z (gate 2,794,769 node-exact, third
  3,206,199/1,825,665/66,792 clean). In-flight 961771
  resume-safe cold. Runner r5 maxpar 1 relaunched 14:00:43Z
  (961771 cold, legal 107=107 PASS). Published tally stays
  23/62, 23 LOSS(2), WIN 0.
- 14:21Z ck15 (r5, 1315z lane): keys 24/62 - +961771
  LOSS(2) @15M standard clean (cold re-measure of the 1215z
  r4-death in-flight key; gate pp1-pp4 node-exact 6,107,146
  4/4 result=2, third A/B pair-identical 7,144,587 clean
  result=2 - gate/third verdict concordant; legal 107=107
  PASS). 24 LOSS(2), WIN 0; fixed audit 24/24 PASS 0 FAIL
  (audit-ck15-1315z.log). Runner r5 continues: next key
  launching, STOP_AT_WIN active.

- 16:52Z TAKEOVER5 (1630z lane): the 1315z lane is dead (last publish
  ck15 d197549e 14:21:01Z, ~2h31m silent at the 16:52Z pre-stake
  re-check, past the 120 min orphan bar). Kit rebuilt from main:
  166/166 files git-blob-sha1-exact, engine pins sha256-verified,
  fixed audit 24/24 PASS 0 FAIL. k18cal TAKEOVER5 bracket PASS
  16:50:53Z (gate 2,794,769 node-exact pp1/pp2, third
  3,206,199/1,825,665/66,792 clean). In-flight r5 next key (961883,
  no raws on main) resume-safe cold. Runner r6 maxpar 2 relaunched
  after the stake (961883 cold first). Published tally stays 24/62,
  24 LOSS(2), WIN 0.

- 16:58Z ck16 (r6, 1630z lane): keys 26/62 - +961883 +961992 both
  LOSS(2) @15M standard clean (961883: gate pp1-pp4 node-exact
  4,856,991 4/4 result=2, third A/B pair-identical 5,635,361 /
  ttHits 3,154,617 clean result=2 - gate/third verdict concordant;
  legal 106=106 PASS; cold re-measure of the 1315z r5 in-flight key.
  961992: gate pp1-pp4 node-exact 5,874,566 4/4 result=2, third A/B
  pair-identical 6,914,935 / ttHits 3,703,429 clean result=2 -
  gate/third verdict concordant; legal 100=100 PASS; cold first
  measurement). 26 LOSS(2), WIN 0; fixed audit 26/26 PASS 0 FAIL
  (audit-ck16-1658z.log). 962082 + 962170 in flight (runner r6).

- 17:08Z ck17 (r6, 1630z lane): keys 28/62 - +962082 +962170 both
  LOSS(2) @15M standard clean (962082: gate pp1-pp4 node-exact
  7,500,381 4/4 result=2, third A/B pair-identical 8,813,844 /
  ttHits 4,679,969 clean result=2 - gate/third verdict concordant;
  legal 104=104 PASS. 962170: gate pp1-pp4 node-exact 7,916,794
  4/4 result=2, third A/B pair-identical 9,467,558 / ttHits
  4,847,588 clean result=2 - gate/third verdict concordant; legal
  98=98 PASS. Both cold first measurements). 28 LOSS(2), WIN 0;
  fixed audit 28/28 PASS 0 FAIL (audit-ck17-1707z.log). 959400 +
  933269 in flight (runner r6).

- 17:16Z ck18 (r6, 1630z lane): keys 30/62 - +933269 +959400 both
  LOSS(2) @15M standard clean (933269: gate pp1-pp4 node-exact
  4,388,976 4/4 result=2, third A/B pair-identical 5,167,838 /
  ttHits 2,769,500 clean result=2 - gate/third verdict concordant;
  legal 94=94 PASS. 959400: gate pp1-pp4 node-exact 8,277,769 4/4
  result=2, third A/B pair-identical 9,895,849 / ttHits 5,045,272
  clean result=2 - gate/third verdict concordant; legal 115=115
  PASS. Both cold first measurements). 30 LOSS(2), WIN 0; fixed
  audit 30/30 PASS 0 FAIL (audit-ck18-1715z.log). 779514 + 337920
  in flight (runner r6).

- 17:23Z ck19 (r6, 1630z lane): keys 32/62 - +779514 +337920 both
  LOSS(2) @15M standard clean (  779514: gate pp1-pp4 node-exact
  8287920 4/4 result=2, third A/B pair-identical 9836229 /
  ttHits 5001806 clean result=2 - gate/third verdict concordant;
  legal 113=113 PASS. Cold first measurement.
    337920: gate pp1-pp4 node-exact
  6062809 4/4 result=2, third A/B pair-identical 7023534 /
  ttHits 3735404 clean result=2 - gate/third verdict concordant;
  legal 114=114 PASS. Cold first measurement.) 32 LOSS(2), WIN 0; fixed
  audit 32/32 PASS 0 FAIL (audit-ck19-1723z.log). 791989 + 936226 in
  flight (runner r6).

- 17:31Z ck20 (r6, 1630z lane): keys 34/62 - +791989 +936226 both
  LOSS(2) @15M standard clean (  791989: gate pp1-pp4 node-exact
  7582422 4/4 result=2, third A/B pair-identical 9180078 /
  ttHits 4478012 clean result=2 - gate/third verdict concordant;
  legal 102=102 PASS. Cold first measurement.
    936226: gate pp1-pp4 node-exact
  5087326 4/4 result=2, third A/B pair-identical 5972556 /
  ttHits 3183950 clean result=2 - gate/third verdict concordant;
  legal 108=108 PASS. Cold first measurement.) 34 LOSS(2), WIN 0; fixed
  audit 34/34 PASS 0 FAIL (audit-ck20-1731z.log). Next pair in
  flight (runner r6).

- ~17:35Z ENV RESET (sandbox recreation): local work tree lost; runner
  r6 (pid 4636) and its two in-flight workers (959669 launched
  17:28:13Z, 961983 launched 17:30:22Z) died mid-measurement. No
  done-key data lost (34/62 all published through ck20 af0a13b7,
  fixed audit 34/34 PASS 0 FAIL). In-flight 959669 + 961983 have no
  raws on main - resume-safe cold re-measurement. Recovery: kit
  re-bridge from main, k18cal RECOVERY bracket, fixed audit, runner
  r7 relaunch after the recovery commit (959669 + 961983 cold
  first). Published tally stays 34/62, 34 LOSS(2), WIN 0. 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch.

- 17:39Z RECOVERY6 complete (1630z lane): kit re-bridge from main
  224/224 files git-blob-exact (222 direct fetch; raw-k18cal-gate /
  raw-k18cal-third merged = main full history + local RECOVERY6
  bracket block appended, no data loss, 64 gate lines / 8 third
  lines). k18cal RECOVERY6 bracket PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean)
  (k18cal-recovery6-1740z.log). Runner r7 relaunched 17:39:17Z
  (maxpar 2, STOP_AT_WIN, budget 100000s): in-flight 959669 +
  961983 cold re-measurement first. Published tally stays 34/62,
  34 LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts NOT consumed.

- 17:54Z ck21 (r7, 1630z lane): keys 37/62 - +959669 +961983
  +960118 all LOSS(2) @15M standard clean (  959669: gate pp1-pp4 node-exact
  6610324 4/4 result=2, third A/B pair-identical 7822155 /
  ttHits 4104921 / ttOv 3628201 clean result=2 - gate/third verdict
  concordant; legal 115=115 PASS. Cold first
  measurement.
  961983: gate pp1-pp4 node-exact
  7793386 4/4 result=2, third A/B pair-identical 9321149 /
  ttHits 4713630 / ttOv 5126862 clean result=2 - gate/third verdict
  concordant; legal 107=107 PASS. Cold first
  measurement.
  960118: gate pp1-pp4 node-exact
  5406373 4/4 result=2, third A/B pair-identical 6333594 /
  ttHits 3281706 / ttOv 2150138 clean result=2 - gate/third verdict
  concordant; legal 104=104 PASS. Cold first
  measurement.)
  37 LOSS(2), WIN 0; fixed audit 37/37 PASS 0 FAIL
  (audit-recovery6-1800z.log). 956697 in flight (gate pp1-pp3
  done at publish time) + 907891 launched 17:53:28Z (runner r7,
  maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right; check.py/build.py not run (PC
  unreachable, scheduled task).

- 17:57Z timestamp corrigendum (1630z lane): the ck21 entry above
  was first stamped 18:05Z from a drifted wall-clock estimate;
  actual publish time of ck21 (e2afb4f6) was ~17:54Z (corrected
  in-place). The premature "session end" note is withdrawn -
  session still alive, runner r7 continues (956697 done 17:55:48Z,
  690583 launched 17:55:48Z).

- 17:58Z ck22 (r7, 1630z lane): keys 38/62 - +956697 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact
  6240571 4/4 result=2, third A/B pair-identical 7357358 /
  ttHits 3896120 / ttOv 3164358 clean result=2 - gate/third verdict
  concordant; legal 108=108 PASS. Cold first
  measurement.) 38 LOSS(2), WIN 0; fixed audit 38/38 PASS 0 FAIL
  (audit-ck22-1758z.log). 907891 (launched 17:53:28Z) + 690583
  (launched 17:55:48Z) in flight (runner r7, maxpar 2). 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right; check.py/build.py not run (PC unreachable, scheduled
  task).

- 18:01Z ck23 (r7, 1630z lane): keys 39/62 - +907891 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact
  5822972 4/4 result=2, third A/B pair-identical 6963840 /
  ttHits 3632073 / ttOv 2772730 clean result=2 - gate/third verdict
  concordant; legal 114=114 PASS. Cold first
  measurement.) 39 LOSS(2), WIN 0; fixed audit 39/39 PASS 0 FAIL
  (audit-ck23-1801z.log). 690583 (launched 17:55:48Z) in flight
  (runner r7, maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right; check.py/build.py not run (PC
  unreachable, scheduled task).

- 18:04Z ck24 (r7, 1630z lane): keys 40/62 - +690583 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact
  6188165 4/4 result=2, third A/B pair-identical 7321819 /
  ttHits 3920913 / ttOv 3128885 clean result=2 - gate/third verdict
  concordant; legal 103=103 PASS. Cold first
  measurement.) 40 LOSS(2), WIN 0. 16418 (launched 18:00:23Z) +
  706138 (launched 18:03:00Z) in flight (runner r7, maxpar 2).
  11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right; check.py/build.py not run (PC
  unreachable, scheduled task).

- 20:35Z takeover6 stake (1905z lane): orphan takeover - last
  publish ck24 b80c2e5af 18:03:34Z (40/62), ~2h15m silence past the
  120 min bar at the 20:10Z pre-stake re-check; 1630z owner lane
  dead. Functional bridge 178/178, static pins byte-exact (11/11),
  fixed audit 40/40 PASS 0 FAIL (audit-takeover6-2035z.log), k18cal
  TAKEOVER6 PASS (gate 2,794,769 node-exact pp1/pp2, third
  3,206,199/1,825,665/66,792 clean; bracket split disclosure in
  claim.md). Runner r8 maxpar 2 STOP_AT_WIN budget 100000s setsid
  relaunched 20:26:44Z (16418 + 706138 cold first, r7 in-flight
  resume-safe cold). 34849 ownership -> 1905z lane; foreign publish
  triggers yield. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right; check.py/build.py not run (PC
  unreachable, scheduled task).

- 20:49Z ck25 (r8, 1905z lane): keys 42/62 - +16418 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact 7,916,987 4/4 result=2,
  third A/B pair-identical 9,501,011 / ttHits 4,874,040 clean result=2
  - gate/third verdict concordant; legal 114=114 PASS. Cold
  re-measurement of the ck24 r7 in-flight key.) +706138 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact 6,792,975 4/4 result=2,
  third A/B pair-identical 8,048,203 / ttHits 4,083,838 clean
  result=2; legal 115=115 PASS. Cold re-measurement of the ck24 r7
  in-flight key.) 42 LOSS(2), WIN 0. Fixed audit 42/42 PASS 0 FAIL
  (audit-ck25-2048z.log). 912067 + 950612 in flight (runner r8,
  maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right; check.py/build.py not run (PC
  unreachable, scheduled task).

- 22:59Z takeover7 stake (2254z lane): orphan takeover - last publish
  ck25 7fb1743b 20:48:01Z (42/62), ~2h11m silence past the 120 min bar
  at the 22:57Z re-check; 1905z owner lane dead (last overall publish
  1182b081 20:59:01Z, 22nd env-reset wave class). Claim-first stake;
  functional bridge + engine pin verification + k18cal TAKEOVER7
  bracket + fixed audit + runner r9 relaunch (maxpar 2, STOP_AT_WIN,
  912067 + 950612 cold first) follow in the resume commit. 34849
  ownership -> 2254z lane; foreign publish triggers yield. 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right;
  check.py/build.py not run (PC unreachable, scheduled task).

- 23:06Z takeover7 resume (2254z lane): bridge complete - functional
  184/184 (raw byte total 89,376 exact vs main listing), engine pins
  sha256-verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34849 a19fa050), k18cal TAKEOVER7 bracket
  PASS 23:05:00Z (gate 2,794,769 node-exact, third 3,206,199/1,825,665/
  66,792 clean), fixed audit 42/42 PASS 0 FAIL (kit-root copy
  invocation, audit-takeover7-2254z.log). Runner r9 maxpar 2 STOP_AT_WIN
  budget 100000s setsid relaunched 23:05:06Z (912067 + 950612 cold first,
  r8 in-flight resume-safe cold). Published tally stays 42/62, 42
  LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right; check.py/build.py not run (PC unreachable, scheduled
  task).

- 23:18Z ck26 (r9, 2254z lane): keys 44/62 - +912067 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact 10,542,101 4/4 result=2, third
  A/B pair-identical 12,343,792 / ttHits 6,254,259 clean result=2 -
  gate/third verdict concordant; legal 113=113 PASS. Cold re-measurement
  of the takeover6 r8 in-flight key.) +950612 LOSS(2) @15M standard
  clean (gate pp1-pp4 node-exact 6,022,067 4/4 result=2, third A/B
  pair-identical 7,163,436 / ttHits 3,710,022 clean result=2 -
  gate/third verdict concordant; legal 97=97 PASS. Cold re-measurement
  of the takeover6 r8 in-flight key.) 44 LOSS(2), WIN 0. Fixed audit
  44/44 PASS 0 FAIL (audit-ck26-2254z.log). 937481 + 913899 in flight
  (runner r9, maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right; check.py/build.py not run (PC unreachable, scheduled
  task).

- 23:29Z ck27 (r9, 2254z lane): keys 47/62 - +937481 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact 9,058,861 4/4 result=2, third
  A/B pair-identical 10,832,655 clean result=2; legal 115=115 PASS.
  Cold first measurement.) +889780 LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 4,457,640 4/4 result=2, third A/B pair-identical
  5,208,214 clean result=2; legal 110=110 PASS. Cold first
  measurement.) +913899 LOSS(2) @15M standard clean (gate pp1-pp4
  node-exact 8,381,443 4/4 result=2, third A/B pair-identical
  9,953,615 clean result=2; legal 115=115 PASS. Cold first
  measurement.) 47 LOSS(2), WIN 0. Fixed audit 47/47 PASS 0 FAIL
  (audit-ck27-2254z.log). 574061 + 238775 in flight (runner r9, maxpar
  2). 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right;
  check.py/build.py not run (PC unreachable, scheduled task).

- 23:41Z ck28 (r9, 2254z lane): keys 49/62 - +238775 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact 7,334,766 4/4 result=2, third
  A/B pair-identical 8,613,808 clean result=2; legal 104=104 PASS. Cold
  first measurement.) +574061 LOSS(2) @15M standard clean (gate pp1-pp4
  node-exact 11,297,445 4/4 result=2, third A/B pair-identical
  13,363,519 clean result=2; legal 111=111 PASS. Cold first
  measurement.) 49 LOSS(2), WIN 0. Fixed audit 49/49 PASS 0 FAIL
  (audit-ck28-2254z.log). 592956 + 894313 in flight (runner r9, maxpar
  2). 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right;
  check.py/build.py not run (PC unreachable, scheduled task).

- 23:52Z ck29 (r9, 2254z lane): keys 51/62 - +592956 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact 6,216,528 4/4 result=2, third
  A/B pair-identical 7,551,915 clean result=2; legal 115=115 PASS. Cold
  first measurement.) +854933 LOSS(2) @15M standard clean (gate pp1-pp4
  node-exact 4,950,624 4/4 result=2, third A/B pair-identical
  5,846,948 clean result=2; legal 111=111 PASS. Cold first
  measurement.) 51 LOSS(2), WIN 0. Fixed audit 51/51 PASS 0 FAIL
  (audit-ck29-2254z.log). 894313 + 795253 in flight (runner r9, maxpar
  2). 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right;
  check.py/build.py not run (PC unreachable, scheduled task).

- 00:05Z recovery r9->r10 (2254z lane): 23rd env-reset wave ~23:54Z
  wiped the sandbox with runner r9 mid-flight on 894313 + 795253 (no
  raws on main - resume-safe cold). Published state through ck29
  ec7c4afd (51/62) safe. Re-bridge functional 220/220 (raw byte total
  107,731 exact), pins re-verified, k18cal RECOVERY-2254Z bracket PASS
  00:04:20Z (gate 2,794,769 node-exact, third 3,206,199/1,825,665/
  66,792 clean), fixed audit 51/51 PASS 0 FAIL. Runner r10 relaunched
  00:04:22Z (maxpar 2, STOP_AT_WIN, budget 100000s, setsid; 894313 +
  795253 cold first). 51/62, 51 LOSS(2), WIN 0. 11x11 UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right; check.py/build.py
  not run (PC unreachable, scheduled task).

- 00:20Z ck30 (r10, 2254z lane): keys 53/62 - +795253 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact 8,024,940 4/4 result=2, third
  A/B pair-identical 9,559,018 clean result=2; legal 110=110 PASS. Cold
  re-measurement of the r9 wave-loss key.) +710278 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact 3,898,438 4/4 result=2, third
  A/B pair-identical 4,508,556 clean result=2; legal 111=111 PASS. Cold
  first measurement.) 53 LOSS(2), WIN 0. Fixed audit 53/53 PASS 0 FAIL
  (audit-ck30-2254z.log). 894313 (third phase) + 597840 in flight
  (runner r10, maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right; check.py/build.py not run (PC unreachable,
  scheduled task).

- 00:29Z ck31 (r10, 2254z lane): keys 54/62 - +597840 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact 6,427,763 4/4 result=2, third
  A/B pair-identical 7,607,464 clean result=2; legal 111=111 PASS. Cold
  first measurement.) 54 LOSS(2), WIN 0. Fixed audit 54/54 PASS 0 FAIL
  (audit-ck31-2254z.log). 894313 (30M battery b-phase: INDET 4/4 @15M
  budget-exact, b1 LOSS(2) @16,189,357 nodes under the 30M cap) +
  501524 in flight (runner r10, maxpar 2). 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right; check.py/build.py not run (PC
  unreachable, scheduled task).

- 00:38Z ck32 (r10, 2254z lane): keys 56/62 - +894313 LOSS(2) @30M
  battery clean (first 30M-battery key of this battery: gate pp1-pp4
  INDET 4/4 @15M budget-exact 15,000,000, b1-b4 LOSS(2) node-exact
  16,189,357 under the 30M cap, third A/B @30M pair-identical
  19,550,296 clean result=2 - gate/third verdict concordant; legal
  108=108 PASS. Cold re-measurement of the r9 wave-loss key.) +501524
  LOSS(2) @15M standard clean (gate pp1-pp4 node-exact 11,273,975 4/4
  result=2, third A/B pair-identical 13,676,433 clean result=2; legal
  108=108 PASS. Cold first measurement.) 56 LOSS(2), WIN 0. Fixed
  audit 56/56 PASS 0 FAIL (audit-ck32-2254z.log). 131011 + 415993 in
  flight (runner r10, maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right; check.py/build.py not run (PC unreachable,
  scheduled task).

- 00:52Z ck33 (r10, 2254z lane): keys 59/62 - +131011 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact 7,813,167 4/4 result=2, third
  A/B pair-identical 9,292,790 clean result=2; legal 113=113 PASS.
  Cold first measurement.) +415993 LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 10,378,648 4/4 result=2, third A/B pair-identical
  12,455,324 clean result=2; legal 109=109 PASS. Cold first
  measurement.) +325765 LOSS(2) @15M standard clean (gate pp1-pp4
  node-exact 5,704,852 4/4 result=2, third A/B pair-identical
  6,672,074 clean result=2; legal 106=106 PASS. Cold first
  measurement.) 59 LOSS(2), WIN 0. Fixed audit 59/59 PASS 0 FAIL
  (audit-ck33-2254z.log). 1980 + 225852 in flight, 117154 queued
  (runner r10, maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right; check.py/build.py not run (PC unreachable,
  scheduled task).

- ~02:57Z takeover8 (0158z lane): orphan takeover - last publish ck33
  03d2e3ce 00:51:19Z (59/62), ~2h06m silent at the 02:53Z pre-push
  re-check (0 kit commits since; no foreign claim). Bridge functional
  252/252 git-blob-SHA-1-exact (root docs 3 + battery-log 1 + input 2 +
  scripts 8 + raw 238); engine pins re-verified (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-34849
  a19fa050); k18cal TAKEOVER8 bracket PASS 02:55:39Z (gate 2,794,769
  node-exact res=2 both passes, third 3,206,199/1,825,665/66,792
  clean, wall 52s/53s co-host contention with the 10897 r5 runner);
  fixed audit 59/59 PASS 0 FAIL (audit-takeover8-0158z.log). Runner r11
  (parallel_slice_34849.sh, maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid detached): 1980 + 225852 cold first (r10 in-flight partials
  never published), 117154 queued. 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right; check.py/build.py not run (PC
  unreachable, scheduled task).

- ~03:07Z 24th-wave recovery (0158z lane): the env-reset wave (~02:59Z)
  wiped the sandbox with runner r11 mid-flight on 1980 + 225852 (gate
  partials local only, no raws on main - resume-safe cold
  re-measurement). All published state through the takeover8 stake
  9fb0aecb 02:57:07Z (59/62) is safe. Re-bridge: functional 252/252
  git-blob-SHA-1-exact (root docs 3 + battery-log 1 + input 2 +
  scripts 8 + done/gate/third/legal 59x4 + raw-k18cal 2); engine pins
  re-verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34849 a19fa050); k18cal RECOVERY-0158Z
  bracket PASS 03:05:34Z (gate pp1/pp2 node-exact 2,794,769 result=2,
  third 3,206,199/1,825,665/66,792 clean); fixed audit 59/59 PASS
  0 FAIL (audit-recovery-0158z.log). Runner r12 relaunched 03:05:40Z
  (parallel_slice_34849.sh, maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid detached): 1980 + 225852 cold first, 117154 queued. 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right;
  check.py/build.py not run (PC unreachable, scheduled task).

- 03:35Z ck34 (r12, 0158z lane): keys 61/62 - +1980 LOSS(2) @15M
  standard clean (gate pp1-pp4 node-exact 11,466,277 4/4 result=2,
  third A/B pair-identical 13,454,332 clean result=2; legal 107=107
  PASS. Cold first measurement.) +225852 LOSS(2) @15M standard clean
  (gate pp1-pp4 node-exact 9,862,224 4/4 result=2, third A/B
  pair-identical 11,643,895 clean result=2; legal 111=111 PASS. Cold
  first measurement.) 61 LOSS(2), WIN 0. Fixed audit 61/61 PASS 0 FAIL
  (audit-ck34-0158z.log). 117154 in flight (last unmeasured key,
  launched 03:29:12Z, runner r12 maxpar 2). Corrigendum: the ~02:59Z
  env-reset wave is the 25th (the 03:07Z recovery entry and its commit
  message mislabeled it 24th; the 0016z lane's 24th was ~01:12Z). 11x11
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right;
  check.py/build.py not run (PC unreachable, scheduled task).

## takeover9 (0510z lane, 06:15Z 2026-12-29)

- Orphan takeover after the 27th/28th waves: last owner publish
  ck34 03:34:01Z, bar expired 05:34Z. 61/62 done, 61 LOSS(2),
  WIN 0; only 117154 remains.
- Partial bridge (scripts 5 + input 2 + done markers 61;
  per-key raws and audit scripts to follow before closure -
  disclosed in the claim). k18cal TAKEOVER9 bracket PASS
  06:11:37Z (gate 2,794,769 node-exact both passes; third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean).
- Runner r13 launched on 117154 cold (maxpar 1, STOP_AT_WIN,
  budget 100000s, setsid). Fixed audit deferred to full bridge.
- 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## takeover10 (0909z lane, 09:21Z 2026-12-29)

- Orphan takeover after the 29th wave: last owner publish
  takeover9 stake 649ac354 06:27:11Z (0510z lane), bar expired
  08:27Z, no kit commits since; the 29th wave (~08:03Z) wiped the
  0510z sandbox with runner r13 mid-flight on 117154
  (unpublished, resume-safe cold). 61/62 done, 61 LOSS(2), WIN 0;
  only 117154 remains. Prior attempts both wave-lost unpublished:
  r12 launch 03:29:12Z (0158z lane), r13 launch ~06:27Z (0510z
  lane) - neither closed the key, so 117154 is expected to be a
  30M-battery/escalation key; disclosed.
- Bridge phase 1: 75/75 git-blob-SHA-1-exact (root docs 3 +
  battery-log 1 + input 2 + scripts 8 + done markers 61); engine
  pins re-verified (jsreplay 845856175d / third_impl 08ea958ff59c
  / k18.csv ece228430fce / keys-34849 a19fa050). Per-key
  gate/third/legal raws and the fixed audit are deferred to the
  full bridge before closure (takeover9 partial-bridge
  precedent; disclosed).
- k18cal TAKEOVER10 bracket PASS 09:19:30Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes, wall 14s/14s low
  contention; third 3,206,199 / ttHits 1,825,665 / ttOv 66,792
  clean).
- Runner r14 launched 09:19:54Z on 117154 cold (maxpar 1,
  STOP_AT_WIN, budget 100000s, setsid detached); legal probe
  derived=108 expected=108 PASS.
- 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right; check.py/build.py not run (PC unreachable, scheduled
  task).

- 09:32Z full bridge + fixed audit + audit ROOT fix (0909z lane):
  bridge now 260/260 git-blob-SHA-1-exact (phase-1 75 + per-key
  gate/third/legal 61x3 + raw-k18cal 2; slice/audit logs not
  re-fetched, functional bridge). Fixed audit 61/61 PASS 0 FAIL
  via the kit-root workaround copy (audit-takeover10-0909z.log).
  audit_34849.py line-19 ROOT bug fixed (single dirname ->
  double dirname, same lineage fix as 34070 4cdeebe7 / 10897
  898a1879 / 34848 45fd1a34); verified the fixed script run
  from scripts/ produces output identical to the workaround
  copy. 117154 in flight on r14: gate pp1-pp4 node-exact
  12,602,932 4/4 result=2 @15M; third A/B @15M INDET
  runlimit:cap pair-identical 7,543,593; A30/B30 @30M
  escalation running. 11x11 UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## ck35 - battery complete (0909z lane, 09:31Z 2026-12-29)

- 62/62 - +117154 LOSS(2) @15M with third-escalation record
  (gate pp1-pp4 node-exact 12,602,932 4/4 result=2, legal
  108=108 PASS; third A/B @15M INDET runlimit:cap
  pair-identical nodes 7,543,593 / ttOv 10,805,686; A30/B30
  @30M pair-identical result=2 nodes 15,062,953 clean, ttHits
  7,579,720 / ttOv 10,868,649; cold first measurement on r14,
  slice wall 471s, STOP_AT_WIN no win). 62 LOSS(2), WIN 0 -
  BATTERY COMPLETE, 0 keys remaining.
- Closure pipeline: merge_raw 252 gate rows / 126 third rows;
  build_verdict 62 rows, 0 gate==third verdict mismatches, 0
  pair mismatches (NOTE 117154:
  third-INDET-at-gate-cap-escalated-30M, third_cap=30000000);
  fixed audit 62/62 PASS 0 FAIL (audit-ck35-0909z.log).
- costchild-verdict-34849.csv published (62 rows, the
  battery's complete verdict product; adoption/adjudication
  remains the chain owner's exclusive right).
- 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right; check.py/build.py not run (PC
  unreachable, scheduled task).
