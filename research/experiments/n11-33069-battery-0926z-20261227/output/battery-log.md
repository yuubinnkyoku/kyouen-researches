# 33069 battery log (0926z session, 2026-12-27)

- 09:2xZ stake prep: rank 205 = 33069@62 per
  queue-prestage-r190-211.csv. keys-33069.txt fetched from the
  2045z prestage (git blob
  69af6f874862a6f102c3e1eb4639141583fbf29b byte-exact on fetch;
  sha256
  0da05f665031e0ca78eb1bcb43db15ae2fb731ee4498b74db26b050e9ee
  e0f08 matches the committed LF file directly - no erratum),
  legal mean 105.919 (min 86 max 115), 0 dup s5_index, 0 dup
  key, 0 winchild (cross-check vs the post-addendum-8 WIN kids
  list incl. 892850/900125/896783: 0 hits).
  Serves-closure {16831 32518 32892 33069 33072},
  dual_service_keys 4 per the queue row; 16831 1550z kit,
  32518 in flight (0730z lane), 32892 2020z stake kit, 33072
  CLOSED 1355z. Kit sed 32518 -> 33069 (inverse roundtrip 6/6,
  engine pins unchanged: jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce).
- Dual-service identity confirmation (pre-stake):
  children-u62.csv lookup (0900z measure-order-validation kit
  input, git blob 102d34da47e23eb3fdfb9a5799f7139e14914aef,
  fetched byte-exact, re-verified vs the 32518 claim precedent
  937848/{32518,33069}) confirms the 4 dual keys: 546969
  serves {16831, 33069} (priority 20), 937848 serves {32518,
  33069} (priority 21), 943586 serves {32892, 33069} (priority
  73), 945226 serves {33069, 33072} (priority 176) - the first
  four keys of this keyset; the runner's first wave (546969,
  937848) is dual-heavy. 937848 was already measured LOSS(2)
  @15M standard clean by the 0730z 32518 kit (ck1 07:52Z, gate
  pp1-pp4 node-exact 7,490,627 4/4 result=2) - this battery
  re-measures it from scratch as a cross-kit node-exact
  reproducibility record (562112/562139 same-engine precedent).
- 09:31:21Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- 09:32:48Z runner r1 launched (parallel_slice_33069.sh,
  maxpar 2, budget 100000s, STOP_AT_WIN, setsid detached).
  First wave: 546969 + 937848 (both dual keys).
- 09:41:20Z 937848 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 7,490,627 4/4 result=2, third A/B
  pair-identical 8,854,804 / ttHits 4,524,213 / ttOv 4,660,515
  clean result=2 - gate/third verdict concordant; legal 108=108
  PASS). CROSS-KIT NODE-EXACT vs the 0730z 32518 kit ck1
  (gate 7,490,627 / third 8,854,804 / ttHits 4,524,213 / ttOv
  4,660,515 all identical) - same-engine determinism record on
  the shared dual key {32518, 33069}; LOSS, no witness change
  (32518 in-flight, 33069 this kit). 1st key measured,
  cold-start.
- 09:42:49Z 546969 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 8,937,685 4/4 result=2, third A/B
  pair-identical 10,514,914 / ttHits 5,534,031 / ttOv 6,320,610
  clean result=2 - gate/third verdict concordant; legal 104=104
  PASS). Dual-service {16831, 33069}: LOSS, no witness for
  16831 (1550z kit owner adjudication). 2nd key measured,
  cold-start. First wave (both dual keys) complete: 2/62
  LOSS(2), WIN 0. 943586 (dual {32892, 33069}) and 945226
  (dual {33069, 33072}) in flight.
- 09:44:23Z 943586 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 2,897,862 4/4 result=2, third A/B
  pair-identical 3,292,659 / ttHits 1,883,942 / ttOv 76,181
  clean result=2; legal 100=100 PASS). Dual-service {32892,
  33069}: LOSS, no witness for 32892 (2020z stake kit owner
  adjudication). 3rd key, cold-start.
- 09:46:54Z 870640 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 2,361,216 4/4 result=2, third A/B
  pair-identical 2,679,598 / ttHits 1,562,800 / ttOv 18,832
  clean result=2; legal 109=109 PASS). Not dual. 4th key,
  cold-start.
- 09:48:21Z 945226 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 4,889,180 4/4 result=2, third A/B
  pair-identical 5,685,505 / ttHits 3,122,557 / ttOv 1,525,785
  clean result=2; legal 98=98 PASS). Dual-service {33069,
  33072}: LOSS, no witness change (33072 already CLOSED 1355z).
  5th key, cold-start. ALL 4 dual keys measured LOSS(2) @15M
  standard clean: dual wave complete, 5/62 LOSS(2), WIN 0.
  815787 + 738937 in flight.
- 09:51:49Z 738937 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 3,114,762 4/4 result=2, third A/B
  pair-identical 3,588,700 / ttHits 1,965,775 / ttOv 143,817
  clean result=2; legal 104=104 PASS). Not dual. 6th key,
  cold-start.
- 09:53:36Z 815787 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,704,245 4/4 result=2, third A/B
  pair-identical 6,662,578 / ttHits 3,605,159 / ttOv 2,473,066
  clean result=2; legal 111=111 PASS). Not dual. 7th key,
  cold-start.
- 09:56:43Z 633969 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 4,178,279 4/4 result=2, third A/B
  pair-identical 4,810,870 / ttHits 2,660,131 / ttOv 784,819
  clean result=2; legal 102=102 PASS). Not dual. 8th key,
  cold-start.
- 10:02:51Z 945114 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,669,038 4/4 result=2, third A/B
  pair-identical 7,771,773 / ttHits 4,187,171 / ttOv 3,577,761
  clean result=2; legal 101=101 PASS). Not dual. 9th key,
  cold-start. 9/62 LOSS(2), WIN 0. 943251 + 923735 in flight
  (note: from ~10:03Z this host also runs the 29762 takeover
  runner r4 at maxpar 2 - 4 node processes on 2 cores, within
  the lane 4-parallel guideline; per-key wall time roughly
  doubles, node counts unaffected).
- 10:09:55Z 943251 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 8,204,375 4/4 result=2, third A/B
  pair-identical 9,542,817 / ttHits 5,150,281 / ttOv 5,348,524
  clean result=2; legal 92=92 PASS). Not dual. 10th key,
  cold-start.
- 10:15:21Z 923735 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,191,813 4/4 result=2, third A/B
  pair-identical 7,087,110 / ttHits 3,919,900 / ttOv 2,894,647
  clean result=2; legal 98=98 PASS). Not dual. 11th key,
  cold-start. 11/62 LOSS(2), WIN 0. 901428 + 945215 in flight.
- 10:18:25Z 901428 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 3,633,963 4/4 result=2, third A/B
  pair-identical 4,165,543 / ttHits 2,343,567 / ttOv 365,817
  clean result=2; legal 98=98 PASS). Not dual. 12th key,
  cold-start. 12/62 LOSS(2), WIN 0. 945215 + 945224 in
  flight.
- 10:26:39Z 945224 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 3,600,547 4/4 result=2, third A/B
  pair-identical 4,128,764 / ttHits 2,341,763 / ttOv 352,050
  clean result=2; legal 109=109 PASS). Not dual. 13th key,
  cold-start. 13/62 LOSS(2), WIN 0. 945215 + 945227 in
  flight.
- 11:04Z takeover (1104z lane): the 0926z session ended with r1
  mid-flight (945215/945227, no done markers on main - resume-safe
  cold). Bridge 68/68 blob-exact from main (engine pins unchanged).
  k18cal START takeover bracket PASS 11:12:26Z (gate 2,794,769
  node-exact x2, third 3,206,199/1,825,665/66,792 clean). Fixed audit
  13/13 PASS 0 FAIL. Runner r2 relaunched (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid); 945215/945227 cold re-measure first.
  Ownership: 1104z lane (foreign publish triggers yield).
- 11:31:53Z 945215 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 7,989,438 4/4 result=2, third A/B
  pair-identical 9,326,971 / ttHits 4,690,698 / ttOv 5,132,673
  clean result=2 - gate/third verdict concordant; legal 112=112
  PASS). r1-death in-flight key cold re-measured by r2 (0926z
  session end, no done marker on main - resume-safe). 14/62
  LOSS(2), WIN 0. 945227 (r1-death in-flight) + 945228 in flight.
- 11:35:48Z 945227 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 9,299,547 4/4 result=2, third A/B
  pair-identical 11,087,051 / ttHits 5,560,596 / ttOv 6,892,747
  clean result=2 - gate/third verdict concordant; legal 113=113
  PASS). Second r1-death in-flight key cold re-measured by r2 -
  both lost in-flight keys recovered with zero evidence loss.
  15/62 LOSS(2), WIN 0. 945228 + 931131 in flight.
- 11:40:34Z 931131 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 2,072,406 4/4 result=2, third A/B
  pair-identical 2,368,752 / ttHits 1,336,356 / ttOv 6,213 clean
  result=2 - gate/third verdict concordant; legal 106=106 PASS).
  16/62 LOSS(2), WIN 0. 945228 + 932277 in flight.
- 11:51:38Z 945228 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 8,204,188 4/4 result=2, third A/B
  pair-identical 9,732,143 / ttHits 4,982,416 / ttOv 5,537,839
  clean result=2 - gate/third verdict concordant; legal 108=108
  PASS). 17/62 LOSS(2), WIN 0. 932277 + 933364 in flight.
- 12:34:01Z HOST DEATH RE-STAKE (1104z lane, host 3): sandbox reset
  ~12:06Z wiped the kit with r2 mid-flight (932277 gate pp4 done
  11:59:33Z, 933364 gate pp1 done 11:58:39Z; no done markers on
  main). Full kit rebuilt from published main (104 files
  blob-sha exact), k18cal START takeover2 bracket PASS 12:28:44Z,
  fixed audit 17/17 PASS. Runner r3 relaunched 12:34:01Z; 932277 +
  933364 cold re-measured. 17/62 LOSS(2), WIN 0 unchanged.
- 12:59:17Z 932277 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 10,311,338 4/4 result=2, third A/B
  pair-identical 12,264,292 / ttHits 6,159,488 / ttOv 8,069,988
  clean result=2 - gate/third verdict concordant; legal 114=114
  PASS). Host-death in-flight key cold re-measured by r3 (12:06Z
  sandbox reset, no done marker on main - resume-safe). 18/62
  LOSS(2), WIN 0. 933364 in flight.
- 14:15Z takeover (1345z lane): the 1104z host-3 sandbox died
  after ck11 (13:00:27Z; in-flight 933364 + 934423, no done
  markers on main - resume-safe cold). Bridge 113 files from
  main, 111/113 blob-exact + the 2 k18cal raws carrying the
  new bracket. k18cal TAKEOVER3 bracket PASS 14:12:49Z (gate
  2,794,769 node-exact x2, third 3,206,199/1,825,665/66,792
  clean). Fixed audit 18/18 PASS 0 FAIL. Runner r4 relaunched
  (maxpar 1 - this host also runs the 1345z 34070 battery at
  maxpar 2 and the 29762 takeover runner at maxpar 1; 4 node
  processes on 2 cores within the lane guideline); 933364 +
  934423 cold re-measured first. 18/62 LOSS(2), WIN 0
  unchanged. Ownership: 1345z lane (foreign publish triggers
  yield).
- 17:00Z TAKEOVER 4 (1630z lane): second orphan takeover - the
  1345z lane died in the ~15:57Z env-reset wave (last publish
  15:41:43Z snapshot, no recovery for 60+ min vs its own 17-min
  precedent). Bridge 117/117 git-blob-exact, engine pins
  unchanged; fixed audit 18/18 PASS 0 FAIL; k18cal TAKEOVER4
  bracket PASS 17:00:25Z (gate 2,794,769 node-exact pp1/pp2,
  third 3,206,199/1,825,665/66,792 clean). Runner r6 relaunched
  17:00:37Z maxpar 1 (host also runs 34070 r3 maxpar 2 + 29762
  r9 maxpar 1 = 4 procs / 2 cores, lane guideline). 933364
  resumed at b3 via the snapshot partials (published blob:
  pp1-pp4 INDET 0 @15M budget-exact + b1/b2 result=2 16,228,238
  @30M - the snapshot message text was stale, blob is
  authoritative); b3/b4 done 16,228,238 result=2, third A
  result=2 clean 18,994,006 / ttHits 9,614,217 (B in flight).
  18/62 done, 18 LOSS(2), WIN 0 unchanged.
- 20:19Z TAKEOVER 5 (2000z lane): third orphan takeover - the
  1630z lane died after the 17:23:34Z takeover4 stake (no
  publish for ~165 min; runner r6 was mid-933364 third B).
  Bridge 119/119 git-blob-exact, engine pins unchanged; fixed
  audit 18/18 PASS 0 FAIL; k18cal TAKEOVER5 bracket PASS
  20:19:05Z (gate 2,794,769 node-exact pp1/pp2, third
  3,206,199/1,825,665/66,792 clean). Runner r7 relaunched
  maxpar 2 (solo host, 2 node procs / 2 cores, lane guideline).
  933364 resumes at third B (gate b1-b4 + third A published by
  the 1630z stake); 934423 cold. 18/62 done, 18 LOSS(2), WIN 0
  unchanged. Ownership: 2000z lane (foreign publish triggers
  yield).
- 20:21:56Z 933364 KEY_DONE LOSS(2) @30M battery (gate
  pp1-pp4 INDET 0 @15M budget-exact + b1-b4 node-exact
  16,228,238 4/4 result=2 @30M, third A/B pair-identical
  18,994,006 / ttHits 9,614,217 / ttOv 14,799,702 clean
  result=2 - gate/third verdict concordant two-impl LOSS(2);
  legal 98=98 PASS). The 1630z r6 in-flight key completed by
  r7 via skip-grep resume (only third B + done marker were
  missing; b3/b4 + third A partials were published by the
  1630z stake - zero duplicated compute). 19/62 LOSS(2),
  WIN 0. 934423 in flight.
- 20:28:46Z 934423 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 7,256,268 4/4 result=2, third A/B
  pair-identical 8,547,315 / ttHits 4,429,450 / ttOv 4,353,075
  clean result=2 - gate/third verdict concordant; legal
  112=112 PASS). The 1345z r5 in-flight key cold re-measured
  by r7 (no raws were on main - full cold, zero evidence
  loss). 20/62 done, 20 LOSS(2), WIN 0; fixed audit 20/20
  PASS 0 FAIL. 862244 + 449223 in flight (runner r7).
- 20:37:31Z 449223 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 4,554,901 4/4 result=2, third A/B
  pair-identical 5,279,824 / ttHits 2,888,706 / ttOv
  1,160,770 clean result=2 - gate/third verdict concordant;
  legal 110=110 PASS). 21/62 LOSS(2), WIN 0.
- 20:38:17Z 862244 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 9,953,798 4/4 result=2, third A/B
  pair-identical 11,680,539 / ttHits 6,091,110 / ttOv
  7,486,235 clean result=2 - gate/third verdict concordant;
  legal 110=110 PASS). 22/62 done, 22 LOSS(2), WIN 0; fixed
  audit 22/22 PASS 0 FAIL. 863765 + 935392 in flight
  (runner r7).
- 20:41:40Z 863765 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 1,771,616 4/4 result=2, third A/B
  pair-identical 2,013,605 / ttHits 1,166,339 / ttOv 1,322
  clean result=2 - gate/third verdict concordant; legal
  106=106 PASS). 23/62 done, 23 LOSS(2), WIN 0; fixed audit
  23/23 PASS 0 FAIL. 935392 + 936178 in flight (runner r7).
- 20:53:30Z 936178 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,105,646 4/4 result=2, third A/B
  pair-identical 5,924,087 / ttHits 3,153,445 / ttOv
  1,752,446 clean result=2 - gate/third verdict concordant;
  legal 105=105 PASS). 24/62 LOSS(2), WIN 0.
- 20:55:06Z 935392 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 7,113,697 4/4 result=2, third A/B
  pair-identical 8,447,624 / ttHits 4,343,397 / ttOv
  4,253,367 clean result=2 - gate/third verdict concordant;
  legal 115=115 PASS). 25/62 done, 25 LOSS(2), WIN 0; fixed
  audit 25/25 PASS 0 FAIL. 937078 + 938612 in flight
  (runner r7).
- 21:06:32Z 937078 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,309,182 4/4 result=2, third A/B
  pair-identical 7,469,467 / ttHits 3,970,165 / ttOv
  3,275,876 clean result=2 - gate/third verdict concordant;
  legal 110=110 PASS). 26/62 done, 26 LOSS(2), WIN 0; fixed
  audit 26/26 PASS 0 FAIL. 938612 in flight (runner r7).
- 21:08:35Z 938612 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 6,137,872 4/4 result=2, third A/B
  pair-identical 7,310,380 / ttHits 3,854,433 / ttOv
  3,117,009 clean result=2 - gate/third verdict concordant;
  legal 114=114 PASS). 27/62 done, 27 LOSS(2), WIN 0; fixed
  audit 27/27 PASS 0 FAIL. Next pair launching (runner r7).
- ~21:08-21:11Z ENV RESET (8th wave) recovery: the sandbox
  container was re-provisioned (boot 21:07:47Z; tool switch
  ~21:11Z) and killed runner r7 mid-flight. Lost unpublished:
  939307 (fully measured LOSS(2) @15M standard clean pre-reset
  at 21:10:16Z - gate 1,634,971 4/4 result=2, third 1,853,087
  / ttHits 1,084,640 / ttOv 730 pair-identical, legal 99=99 -
  raws lost before the ck18 push), 940025 + 804486 (partial,
  no raws). Kit rebuilt from main: 12 core files + 27 keys x 4
  raws bridged (length-verified 120/120, engine pins sha256
  845856175d.../08ea958ff59c... verified, fixed audit 27/27
  PASS 0 FAIL). Runner r8 maxpar 2 relaunched 21:27:39Z;
  939307 + 940025 cold re-measurement in flight. Published
  tally stays 27/62, 27 LOSS(2), WIN 0.
- 21:31:27Z 939307 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 1,634,971 4/4 result=2, third A/B
  pair-identical 1,853,087 / ttHits 1,084,640 / ttOv 730
  clean result=2 - gate/third verdict concordant; legal
  99=99 PASS). Cross-reset reproducibility: identical
  node-for-node to the pre-reset r7 measurement lost in the
  8th wave (same gate nodes, third nodes, ttHits, ttOv,
  legal). 28/62 done, 28 LOSS(2), WIN 0; fixed audit 28/28
  PASS 0 FAIL. 940025 + 804486 in flight (runner r8).
- 21:45:06Z 804486 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,895,349 4/4 result=2, third A/B
  pair-identical 6,894,621 / ttHits 3,629,444 / ttOv
  2,703,487 clean result=2 - gate/third verdict concordant;
  legal 113=113 PASS). 29/62 done, 29 LOSS(2), WIN 0; fixed
  audit 29/29 PASS 0 FAIL. 940025 + 364541 in flight (runner
  r8).
- 21:53:29Z 364541 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 3,771,118 4/4 result=2, third A/B
  pair-identical 4,359,972 / ttHits 2,379,490 / ttOv
  474,852 clean result=2 - gate/third verdict concordant;
  legal 108=108 PASS). 30/62 done, 30 LOSS(2), WIN 0; fixed
  audit 30/30 PASS 0 FAIL. 940025 + 807173 in flight (runner
  r8).
- 22:02:00Z 807173 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 3,757,373 4/4 result=2, third A/B
  pair-identical 4,322,232 / ttHits 2,412,235 / ttOv
  455,815 clean result=2 - gate/third verdict concordant;
  legal 106=106 PASS). 31/62 done, 31 LOSS(2), WIN 0; fixed
  audit 31/31 PASS 0 FAIL. 940025 (30M battery in flight) +
  940304 in flight (runner r8).
- 22:08:14Z 940304 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 2,758,890 4/4 result=2, third A/B
  pair-identical 3,160,532 / ttHits 1,764,986 / ttOv
  57,849 clean result=2 - gate/third verdict concordant;
  legal 104=104 PASS). 32/62 done, 32 LOSS(2), WIN 0; fixed
  audit 32/32 PASS 0 FAIL. 940025 (30M battery) + 940793 in
  flight (runner r8).
- 00:35Z TAKEOVER6 (0000z lane): the 2000z lane is dead (last
  publish ck22 22:08:37Z, ~110 min silent; the 9th-wave env
  resets at ~22:51Z/~23:25Z killed its sandbox with no
  recovery publish while the same-wave recoveries for
  26781/29762/32518/33779 landed 23:35-23:40Z). Kit rebuilt
  from main: 189/189 files git-blob-sha1-exact, engine pins
  sha256-verified, fixed audit 32/32 PASS 0 FAIL. k18cal
  TAKEOVER6 bracket PASS 00:32:22Z (gate 2,794,769 node-exact,
  third 3,206,199/1,825,665/66,792 clean). In-flight 940025
  (30M battery, partials lost unpublished) + 940793
  resume-safe cold. Runner r9 maxpar 2 relaunched after the
  stake (co-running the 34070 takeover3 runner + gate60
  battery - 4 node procs on 2 cores, within the lane
  guideline). Published tally stays 32/62, 32 LOSS(2), WIN 0.
- 00:54:15Z 940793 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 8,376,001 4/4 result=2, third A/B
  pair-identical 9,751,846 / ttHits 5,163,898 / ttOv 5,557,543
  clean result=2 - gate/third verdict concordant; legal 109=109
  PASS). The dead r8's in-flight key cold re-measured by r9 (no
  raws were on main - full cold, zero evidence loss). 33/62
  done, 33 LOSS(2), WIN 0; fixed audit 33/33 PASS 0 FAIL.
  940025 (30M battery) + 941394 in flight (runner r9).
- ~00:57Z ENV RESET (10th wave) recovery: container
  re-provisioning killed runner r9 mid-flight (940025 30M
  battery partial + 941394 partial, no raws published - full
  cold, zero evidence loss; ck23 a350b041 with 940793 was
  already on main). Kit rebuilt from main: 195/195 files
  git-blob-sha1-exact (engine pins sha256-verified), fixed
  audit 33/33 PASS 0 FAIL. k18cal RECOVERY bracket PASS
  01:22:22Z (gate 2,794,769 node-exact, third
  3,206,199/1,825,665/66,792 clean). Runner r10 maxpar 2
  relaunched 01:22:24Z (940025 + 941394 cold). Published tally
  stays 33/62, 33 LOSS(2), WIN 0.
- 01:29:15Z 941394 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,609,857 4/4 result=2, third A/B
  pair-identical 6,484,175 / ttHits 3,655,199 / ttOv 2,297,151
  clean result=2 - gate/third verdict concordant; legal 86=86
  PASS). The reset-lost r9 in-flight key cold re-measured by
  r10. 34/62 done, 34 LOSS(2), WIN 0; fixed audit 34/34 PASS
  0 FAIL. 940025 (30M battery) + 942395 in flight (runner r10).
- 01:34:19Z 942395 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 3,815,277 4/4 result=2, third A/B
  pair-identical 4,406,334 / ttHits 2,442,809 / ttOv 504,538
  clean result=2 - gate/third verdict concordant; legal 108=108
  PASS). 35/62 done, 35 LOSS(2), WIN 0; fixed audit 35/35 PASS
  0 FAIL. 940025 (30M battery: pp1-pp4 INDET 0 @15M
  budget-exact x4 reproduced - cross-reset same-engine
  determinism vs the r8 observation) + 942818 in flight
  (runner r10).
- 01:54:14Z 942818 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 8,367,452 4/4 result=2, third A/B
  pair-identical 9,872,242 / ttHits 5,126,704 / ttOv 5,677,939
  clean result=2 - gate/third verdict concordant; legal 112=112
  PASS). 36/62 done, 36 LOSS(2), WIN 0; fixed audit 36/36 PASS
  0 FAIL. 940025 (30M battery: b1 LOSS(2) node-exact
  19,773,366 @30M, b2-b4 in flight) + 943258 in flight
  (runner r10).
- 05:20Z TAKEOVER7 (0505z lane): the 0000z lane is dead (last
  publish ck25 cad9f781 01:56:00Z, 3h20m+ silent at the 05:18Z
  pre-stake re-check vs its 4-20 min ck cadence; the
  11th/12th-wave env resets killed the co-running sandboxes per
  the 0220z/0345z recovery commits, no 33069 recovery). Kit
  rebuilt from main: 211/211 files git-blob-sha1-exact, engine
  pins sha256-verified, fixed audit 36/36 PASS 0 FAIL. k18cal
  TAKEOVER7 bracket PASS 05:18:50Z (gate 2,794,769 node-exact,
  third 3,206,199/1,825,665/66,792 clean). In-flight 940025
  (30M battery, b1 partial lost unpublished) + 943258
  resume-safe cold. Runner r11 maxpar 2 relaunched 05:18:59Z
  (940025 + 943258 cold first, legal 99=99 / 97=97 PASS).
  Published tally stays 36/62, 36 LOSS(2), WIN 0.
- ~06:05Z ENV RESET (13th wave) recovery (0505z lane): container
  re-provisioning killed runner r11 mid-flight (940025 30M
  battery partial + 943258 30M battery partial, no raws
  published - full cold, zero evidence loss). Kit rebuilt from
  main: 214/214 files git-blob-sha1-exact (engine pins
  sha256-verified), fixed audit 36/36 PASS 0 FAIL. k18cal
  RECOVERY2 bracket PASS 06:18:22Z (gate 2,794,769 node-exact,
  third 3,206,199/1,825,665/66,792 clean). Runner r12 maxpar 2
  relaunched 06:18:26Z (940025 + 943258 cold). Published tally
  stays 36/62, 36 LOSS(2), WIN 0.
- 10:55:09Z TAKEOVER8 (r12 -> r13, 0930z long-term lane): orphan
  takeover at 4h36m publish silence since the r12 recovery
  (0cdf9135 06:19:04Z, 0505z lane session death in the 13th-wave
  reset; >120 min bar). Kit re-bridged 217/217 git-blob-exact;
  engine pins unchanged; k18cal TAKEOVER8 bracket PASS 10:55:09Z
  (gate pp1/pp2 node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean); fixed audit
  36/36 PASS 0 FAIL (audit-takeover8-1055z.log, kit-root copy
  invocation). Runner r13 relaunch (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached) on 940025 (30M battery cold
  re-measure) + 943258 cold.
- 11:27:08Z KEY_DONE 943258 (r13, cold re-measure of the
  r12-death in-flight key): LOSS(2) @30M battery (15M pp1-pp4
  INDET result=0 budget-exact -> BATTERY30M b1-b4; newly
  discovered 30M battery key). Gate b1-b4 node-exact 15,951,829
  4/4 result=2 (budget-exact); third A/B pair-identical
  18,735,205 / ttHits 9,762,842 / ttOv 14,540,901 clean; legal
  97=97. Non-dual key.
- 37/62 done, 37 LOSS(2), WIN 0; fixed audit 37/37 PASS 0 FAIL;
  runner r13 continues (940025 30M battery third phase +
  918700 launched 11:27:08Z), STOP_AT_WIN active.
- 11:31:18Z KEY_DONE 940025 (r13, cold re-measure of the
  r12-death in-flight key): LOSS(2) @30M battery (15M pp1-pp4
  INDET result=0 budget-exact -> BATTERY30M b1-b4). Gate b1-b4
  node-exact 19,773,366 4/4 result=2 (budget-exact); third A/B
  pair-identical 23,043,062 / ttHits 11,999,020 / ttOv
  18,848,758 clean; legal 99=99. Non-dual key. Both r12-death
  in-flight keys (940025 + 943258) now recovered cold by r13.
- 38/62 done, 38 LOSS(2), WIN 0; fixed audit 38/38 PASS 0 FAIL;
  runner r13 continues (918700 + 721592 launched 11:31:18Z),
  STOP_AT_WIN active.
- 13:59Z TAKEOVER9 (1315z lane): the 0930z lane is dead (last
  publish ck27 e3638362 11:31:57Z, 2h27m silent at the 13:58Z
  pre-stake re-check vs its own 4-30 min ck cadence; no other
  lane staked 33069 in the window). Kit rebuilt from main:
  232/232 files git-blob-sha1-exact, engine pins
  sha256-verified, fixed audit 38/38 PASS 0 FAIL. k18cal
  TAKEOVER9 bracket PASS 13:58:25Z (gate 2,794,769
  node-exact, third 3,206,199/1,825,665/66,792 clean).
  In-flight 918700 + 721592 resume-safe cold. Runner r14
  maxpar 2 relaunched 13:58:56Z (918700 + 721592 cold, legal
  114=114 / 100=100 PASS). Published tally stays 38/62, 38
  LOSS(2), WIN 0.
- 14:12Z ck28 (r14, 1315z lane): keys 40/62 - +918700 and
  +721592, both LOSS(2) @15M standard clean (cold re-measure
  of the r13-death in-flight keys; 918700: gate pp1-pp4
  node-exact 5,561,406 4/4 result=2, third A/B pair-identical
  6,466,321 clean result=2, legal 114=114; 721592: gate
  pp1-pp4 node-exact 3,203,338 4/4 result=2, third A/B
  pair-identical 3,656,077 clean result=2, legal 100=100;
  gate/third verdict concordant on both). 40 LOSS(2), WIN 0;
  fixed audit 40/40 PASS 0 FAIL (audit-ck28-1315z.log).
  Runner r14 continues: 48091 (launched 14:05:36Z) + 728309
  (launched 14:11:52Z), STOP_AT_WIN active.
- 14:21Z ck29 (r14, 1315z lane): keys 41/62 - +48091
  LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  3,588,362 4/4 result=2, third A/B pair-identical clean
  result=2, legal 103=103; gate/third verdict concordant).
  41 LOSS(2), WIN 0; fixed audit 41/41 PASS 0 FAIL
  (audit-ck29-1315z.log). Runner r14 continues: 728309 in
  flight, STOP_AT_WIN active.
- 15:12Z TAKEOVER10 (1515z lane): the 1315z lane is dead (last
  publish 34848 ck31 890d8cce 14:44:40Z, ~28 min silent at the
  15:12Z pre-stake re-check vs its own 4-20 min ck cadence; session
  age ~117 min beyond the 95-105 min hourly-lineage lifespan; the
  1415z lane is alive and publishing 26781 ck38 at 14:59:10Z; no
  other lane staked 33069 in the window). Kit rebuilt from main:
  252/252 files git-blob-sha1-exact (237 raw SHAs re-verified
  locally), engine pins sha256-verified, fixed audit 41/41 PASS
  0 FAIL. k18cal TAKEOVER10 bracket PASS 15:12:28Z (gate 2,794,769
  node-exact, third 3,206,199/1,825,665/66,792 clean). In-flight
  728309 resume-safe cold. Runner r15 maxpar 2 relaunched 15:12:38Z
  (728309 + 919450 cold). Published tally stays 41/62, 41 LOSS(2),
  WIN 0.

- ~15:15-15:24Z ENV RESET (15th/16th wave) + 15:58Z RECOVERY NOTE
  (1515z lane): container re-provisioning killed runner r15
  mid-flight (728309 + 919450 partials, no raws published -
  full cold, zero evidence loss; published tally stays 41/62,
  41 LOSS(2), WIN 0). A post-reset re-bridge of the 255-file
  kit was started but cut at ~15:56Z: with ~35 min of session
  life left no cold key could finish the 15M/30M battery
  pattern and reach a ck publish before the ~95-105 min
  session lifespan, so the lane published this note instead of
  relaunching a runner that would die unpublished. No runner is
  alive; nothing is in flight; the next lane may take over
  immediately without waiting for the 120-min stake bar (this
  note is the dead-runner disclosure, not a runner publish).
  Remaining 21 cold keys: 728309 919450 944534 943468 924537
  898528 611941 267912 620628 899255 873631 819718 744616
  643943 533073 161852 459354 375597 62735 281525 176457.
  Resume protocol: re-bridge the kit (255 files, git-blob-sha1
  exact), fixed audit 41/41 expected PASS, k18cal RECOVERY
  bracket, runner r16 (maxpar 2, STOP_AT_WIN, done-marker
  skip), ck publishes every 2 keys per the ck28/ck29 pattern.
  Bridge lesson (github_app get_file_contents, 1515z): ~66
  files per 60s sandbox budget at parallel 3 - write each
  batch to disk immediately; on budget overrun the fetched
  texts survive in the run_typescript tool-results JSON and
  can be salvaged locally without refetch. 11x11 empty board
  remains UNKNOWN; no verdict consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication remains the
  chain owner's exclusive right.

- 15:49Z RESUMPTION (1515z lane): the recovery-note cutoff was
  premature - the note's timestamps (cut ~15:56Z, note 15:58Z)
  came from an inflated local clock estimate; the actual push
  was 15:32Z (commit 257acfa0 author date) and the session
  outlived the estimate. Kit re-bridged from main: 255/255
  git-blob-sha1-exact (66 files salvaged from the
  tool-results JSON of a budget-overrun fetch call, the rest
  fetched at parallel 3-6, 0 CRLF fixes needed), engine pins
  3/3. k18cal RECOVERY3 bracket PASS 15:41:20Z (gate 2,794,769
  node-exact pp1/pp2, third 3,206,199/1,825,665/66,792
  clean); fixed audit 41/41 PASS 0 FAIL. Runner r16
  relaunched 15:41:42Z maxpar 2 (728309 + 919450 cold). A
  brief duplicate launch at 15:41:45Z was detected and killed
  within 60s (both duplicate workers were in their first gate
  pass; partials removed; zero published impact). The
  immediate-takeover authorization in the previous note is
  superseded: standard stake-bar rules apply from this
  publish. Published tally stays 41/62, 41 LOSS(2), WIN 0.

- 15:50Z ck30 (r16, 1515z lane): keys 43/62 - +728309 and
  +919450, both LOSS(2) @15M standard clean (cold re-measure
  of the r15-death in-flight keys; 728309: gate pp1-pp4
  node-exact 4,153,900 4/4 result=2, third A/B pair-identical
  4,795,335 / ttHits 2,646,749 / ttOv 768,418 clean result=2,
  legal 107=107; 919450: gate pp1-pp4 node-exact 4,353,496
  4/4 result=2, third A/B pair-identical 5,041,757 / ttHits
  2,770,995 / ttOv 960,991 clean result=2, legal 115=115;
  gate/third verdict concordant on both). 43 LOSS(2), WIN 0;
  fixed audit 43/43 PASS 0 FAIL (audit-ck30-1515z.log).
  Runner r16 continues: 944534 (launched 15:46:55Z) + 943468
  (launched 15:47:17Z) in flight, STOP_AT_WIN active.

- 16:00Z ck31 (r16, 1515z lane): keys 46/62 - +944534,
  +943468 and +924537, all LOSS(2) @15M standard clean
  (944534: gate pp1-pp4 node-exact 8,116,052 4/4 result=2,
  third A/B pair-identical 9,579,949 / ttHits 5,035,723 /
  ttOv 5,385,648 clean result=2, legal 115=115; 943468: gate
  pp1-pp4 node-exact 1,777,420 4/4 result=2, third A/B
  pair-identical 1,997,743 / ttHits 1,218,412 / ttOv 1,609
  clean result=2, legal 105=105; 924537: gate pp1-pp4
  node-exact 5,674,991 4/4 result=2, third A/B pair-identical
  6,590,418 / ttHits 3,563,712 / ttOv 2,401,239 clean
  result=2, legal 106=106; gate/third verdict concordant on
  all three). 46 LOSS(2), WIN 0; fixed audit 46/46 PASS
  0 FAIL (audit-ck31-1515z.log). Runner r16 continues:
  898528 (15:55:45Z) + 611941 (15:56:40Z) in flight,
  STOP_AT_WIN active.

- 16:07Z ck32 (r16, 1515z lane): keys 49/62 - +898528,
  +611941 and +267912, all LOSS(2) @15M standard clean
  (898528: gate pp1-pp4 node-exact 1,825,402 4/4 result=2,
  third A/B pair-identical 2,073,692 / ttHits 1,225,088 /
  ttOv 2,274 clean result=2, legal 107=107; 611941: gate
  pp1-pp4 node-exact 6,926,700 4/4 result=2, third A/B
  pair-identical 8,076,791 / ttHits 4,251,711 / ttOv
  3,882,652 clean result=2, legal 112=112; 267912: gate
  pp1-pp4 node-exact 4062892 4/4 result=2, third A/B
  pair-identical 4490964 / ttHits 2543757 / ttOv 554987 clean result=2, legal 101=101; gate/third
  verdict concordant on all three). 49 LOSS(2), WIN 0;
  fixed audit 49/49 PASS 0 FAIL (audit-ck32-1515z.log).
  Runner r16 continues: 620628 (16:02:32Z) + 899255
  (16:04:50Z) in flight, STOP_AT_WIN active.

- 16:13Z ck33 (r16, 1515z lane): keys 51/62 - +620628 and
  +899255, both LOSS(2) @15M standard clean (620628: gate
  pp1-pp4 node-exact 7,556,494 4/4 result=2, third A/B
  pair-identical 8,820,102 / ttHits 4,596,567 / ttOv
  4,625,820 clean result=2, legal 109=109; 899255: gate
  pp1-pp4 node-exact 3,708,165 4/4 result=2, third A/B
  pair-identical 4,288,788 / ttHits 2,354,174 / ttOv 440,235
  clean result=2, legal 104=104; gate/third verdict
  concordant on both). 51 LOSS(2), WIN 0; fixed audit
  51/51 PASS 0 FAIL (audit-ck33-1515z.log). Runner r16
  continues: 873631 (16:09:08Z) + 819718 (16:11:33Z) in
  flight, STOP_AT_WIN active. End-of-session note: the 1515z
  lane session is near its lifespan end; r16's later results
  beyond this ck are resume-safe cold for the next takeover
  lane (done-marker files on main are authoritative).

- 16:18Z ck34 (r16, 1515z lane): keys 53/62 - +873631 and
  +744616, both LOSS(2) @15M standard clean (873631: gate
  pp1-pp4 node-exact 3,083,217 4/4 result=2, third A/B
  pair-identical 3,552,656 / ttHits 1,945,905 / ttOv
  134,167 clean result=2, legal 100=100; 744616: gate
  pp1-pp4 node-exact 3171888 4/4 result=2, third A/B
  pair-identical 3599994 / ttHits 2092643 / ttOv 147962 clean result=2, legal 104=104; gate/third
  verdict concordant on both). 53 LOSS(2), WIN 0; fixed
  audit 53/53 PASS 0 FAIL (audit-ck34-1515z.log). Runner
  r16 continues: 819718 (16:11:33Z) + 643943 in flight,
  STOP_AT_WIN active.

- 16:21Z ck35 (r16, 1515z lane): keys 55/62 - +819718 and
  +643943, both LOSS(2) @15M standard clean (819718: gate
  pp1-pp4 node-exact 6,339,124 4/4 result=2, third A/B
  pair-identical 7,405,317 / ttHits 3,896,059 / ttOv
  3,211,966 clean result=2, legal 114=114; 643943: gate
  pp1-pp4 node-exact 3,326,657 4/4 result=2, third A/B
  pair-identical 3,810,535 / ttHits 2,115,749 / ttOv
  215,062 clean result=2, legal 108=108; gate/third verdict
  concordant on both). 55 LOSS(2), WIN 0; fixed audit
  55/55 PASS 0 FAIL (audit-ck35-1515z.log). Runner r16 continues: 533073
  (16:19:02Z) + 161852 (16:20:04Z) in flight, STOP_AT_WIN
  active. 1515z session end imminent: r16's results beyond
  this ck are resume-safe cold for the next takeover lane.
- 17:06Z takeover (1700z lane): 1515z lane dead (r16 died at session end
  mid-flight on 533073+161852, resume-safe cold; last publish ck35
  ac829789 16:20:27Z, 55/62). Recovery note 257acfa0 allows immediate
  takeover. Bridge 183/183 git-blob-sha1-exact (legal/slice/history logs
  unbridged, disclosed). k18cal TAKEOVER11 bracket PASS 17:06:00Z (gate
  2,794,769 node-exact x2, third 3,206,199/1,825,665/66,792 clean).
  Fixed audit 55/55 PASS 0 FAIL. Runner r17 launched (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) on 533073 + 161852 cold.
- 17:10:51Z 161852 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 3,480,931 4/4 result=2, third A/B pair-identical
  3,999,358 clean result=2 - gate/third verdict concordant; legal
  101=101 PASS). 56th key, cold-start re-measure (r16 in-flight loss).
- 17:20:18Z 533073 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 8,290,052 4/4 result=2, third A/B pair-identical
  9,668,682 clean result=2; legal 105=105 PASS). 57th key, cold-start
  re-measure (r16 in-flight loss). 58/62 LOSS(2), WIN 0.
- 17:18:44Z 459354 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 4,325,252 4/4 result=2, third A/B pair-identical
  4,970,624 clean result=2; legal 109=109 PASS). 58th key, cold-start.
  375597 + 62735 in flight (r17).
- 17:27:23Z 375597 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 3,652,689 4/4 result=2, third A/B pair-identical
  4,171,244 clean result=2; legal 99=99 PASS). 59th key, cold-start.
- 17:33:20Z 62735 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 5,560,861 4/4 result=2, third A/B pair-identical
  6,433,064 clean result=2; legal 113=113 PASS). 60th key, cold-start.
- 17:34:19Z 281525 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 3,051,795 4/4 result=2, third A/B pair-identical
  3,495,416 clean result=2; legal 99=99 PASS). 61st key, cold-start.
  61/62 LOSS(2), WIN 0. 176457 in flight (r17, last key).
- 17:37:39Z 176457 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 2,122,024 4/4 result=2, third A/B pair-identical
  2,411,274 clean result=2; legal 108=108 PASS). 62nd key,
  cold-start. 62/62 LOSS(2), WIN 0 - TERMINAL full-LOSS closure state
  reached; r17 SLICE_END done=62/62 elapsed=1852s.
- 17:41:28Z closure pipeline: merge_raw full rebuild (260 gate/124
  third rows), build_verdict 62 rows 0 mismatches
  (costchild-verdict-33069.csv), fixed audit 62/62 PASS 0 FAIL,
  k18cal END bracket PASS. 33069 candidate full-LOSS class closure
  (adoption-pending, chain-owner adjudication).
