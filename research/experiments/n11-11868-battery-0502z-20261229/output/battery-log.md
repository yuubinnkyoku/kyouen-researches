# battery-log (11868, 0500z session)

- 05:02:47Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean). Kit sed 10897 ->
  11868, inverse roundtrip 6/6 byte-exact, engine pins
  unchanged. 0/63 done.
- 05:14:36Z KEY_DONE 185851: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,981,706 4/4 result=2; third A/B
  pair-identical 10,685,562 clean (ttHits 5,490,616, ttOv
  6,491,259); legal 104=104. Dual {4933, 11868} priority 116.
  CROSS-KIT NODE-EXACT reproduction of the 4933 kit published
  raws (gate 8,981,706 4/4, third 10,685,562, ttOv 6,491,259,
  done 07:18:10Z 2026-12-23) - same-engine cross-kit record
  (12-23 -> 12-29). 1/63 done, 1 LOSS(2), WIN 0.
- 05:16:26Z KEY_DONE 349606: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 10,155,310 4/4 result=2; third A/B
  pair-identical 12,157,146 clean (ttHits 5,939,058, ttOv
  7,962,842); legal 108=108. Dual {11868, 14425} priority 121,
  cold (partner 14425 u63-new, no kit). 2/63 done, 2 LOSS(2),
  WIN 0; 409792 + 383887 in flight (runner r1; 383887 is the
  10897-kit cross-kit reproduction candidate, dual {10897,
  11868} p518). Fixed audit 2/2 PASS 0 FAIL.
- 05:28:23Z KEY_DONE 383887: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 9,223,315 4/4 result=2; third A/B
  pair-identical 10,981,986 clean (ttHits 5,497,685, ttOv
  6,787,683); legal 106=106. Dual {10897, 11868} priority 518.
  CROSS-KIT NODE-EXACT reproduction of the 10897 kit published
  raws (gate 9,223,315 4/4, third 10,981,986, ttOv 6,787,683,
  done 19:34:36Z 2026-12-28) - second same-engine cross-kit
  record of this battery. 3/63 done, 3 LOSS(2), WIN 0; 409792
  gate pp1-pp4 INDET budget-exact 4/4 @15M -> 30M battery b1-b4
  in flight (first 30M-battery key of this kit); 168046 in
  flight (dual {6126, 11868} p624). Fixed audit 3/3 PASS 0 FAIL.
- 05:50:13Z KEY_DONE 168046: LOSS(2) @15M gate + 30M
  third-escalation (THIRD_INDET_AT_CAP pattern, 218829/660015/
  185861 precedent). Gate pp1-pp4 node-exact 13,361,191 4/4
  result=2 @15M; third A/B at cap INDET runlimit:cap
  pair-identical 15,000,001 / ttHits 7,496,174; A30/B30 @30M
  pair-identical 15,890,437 clean result=2 (ttHits 7,936,479,
  ttOv 11,696,133); legal 106=106. Dual {6126, 11868} priority
  624, cold (6126 was STOP_AT_WIN terminal 36/62, key never
  measured there). 4/63 done, 4 LOSS(2), WIN 0 - all four
  published dual keys LOSS(2), partner witness records for
  4933/14425/10897/6126; 409792 (dual {11868, 13547} p516) in
  30M battery b3 (first 30M-battery key); 404350 launched.
  Fixed audit 4/4 PASS 0 FAIL (third-escalation record
  accepted). Closure pipeline dry-run on the partial state
  PASS (merge_raw 18 gate / 6 third rows -> build_verdict CSV
  3 rows at that point, 0 gate==third mismatch, 0 pair
  mismatch - endgame de-risked, 1130z precedent).
- ~05:57Z 27th-wave env reset: artifact-save failure wiped the
  sandbox with runner r1 mid-flight on 409792 (30M battery b3
  done 05:52:51Z locally, b4 in flight - b3 NOT published, lost)
  and 404350 (pp1 done 05:53:19Z locally, pp2-pp4 in flight -
  not published, lost). Published state safe: 4/63 done, 4
  LOSS(2), WIN 0; both in-flight keys resume-safe cold (no done
  markers; 409792 keeps published partials pp1-pp4 INDET
  budget-exact 4/4 @15M + b1/b2 INDET budget-exact 2/2 @30M).
- 06:03:15Z k18cal RECOVERY bracket PASS (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean - pins exact).
  Re-bridge 46/46 published kit files byte-exact (engine pins
  verified: jsreplay 845856175d / third_impl 08ea958ff5 / k18
  ece228430fce / keys 37b97ab188). Fixed audit 4/4 PASS 0 FAIL.
  Runner r2 relaunched 06:03:17Z (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid): 409792 resumes at b3 (skip-grep on
  published b1/b2 rows), 404350 cold re-measure.
- 06:17:27Z KEY_DONE 404350: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 12,578,580 4/4 result=2; third A/B
  pair-identical 14,887,468 clean (ttHits 7,431,342, ttOv
  10,693,164); legal 110=110. First single-service key
  (priority 2473). 5/63 done, 5 LOSS(2), WIN 0.
- 06:28:48Z KEY_DONE 409792: INDET-at-30M trap key (810161/
  956122/885619 pattern) - dual {11868, 13547} priority 516.
  Gate pp1-pp4 INDET budget-exact 4/4 @15M (15,000,000); 30M
  battery b1-b4 INDET budget-exact 4/4 @30M (30,000,000);
  third A/B + A30/B30 @30M all pair-identical INDET
  runlimit:cap 30,000,001 / ttHits 14,564,547 / ttOv
  25,805,686; legal 104=104. No verdict at 30M; next
  escalation is gate c1-c4 @60M supp60 (956122 precedent,
  supp60-956122-resume.sh pattern) - later lane / chain-owner
  call. 6/63 done, 5 LOSS(2) + 1 INDET-at-30M, WIN 0. 405458
  in flight (third A done 06:29:23Z); 406565 launched.
  Fixed audit 6/6 PASS 0 FAIL (409792 accepted as
  INDET-at-30M record, result=0 nodes=30,000,000).
- 06:31:05Z KEY_DONE 405458: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 12,373,966 4/4 result=2; third A/B
  pair-identical 14,656,251 clean (ttHits 7,272,560, ttOv
  10,461,947); legal 114=114. 7/63 done, 6 LOSS(2) + 1
  INDET-at-30M, WIN 0. 406565 + 407520 in flight (runner r2).
  Fixed audit 7/7 PASS 0 FAIL. supp60-409792-resume.sh
  published at kit root (956122 precedent; header documents
  the build_verdict gate-side c1-consumption gap of the 10897
  lineage vs the 34070 674e94be fix).
- 06:37:42Z KEY_DONE 406565: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 7,850,277 4/4 result=2; third A/B
  pair-identical 9,405,296 clean (ttHits 4,785,316, ttOv
  5,211,003); legal 114=114. 8/63 done, 7 LOSS(2) + 1
  INDET-at-30M, WIN 0. 407520 + 408432 in flight. Fixed audit
  8/8 PASS 0 FAIL.
- 06:43:02Z KEY_DONE 407520: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 10,768,016 4/4 result=2; third A/B
  pair-identical 12,623,634 clean (ttHits 6,423,517, ttOv
  8,429,330); legal 114=114. 9/63 done,
  8 LOSS(2) + 1 INDET-at-30M, WIN 0. 408432 + 409359 in
  flight. Fixed audit 9/9 PASS 0 FAIL.
- 06:47:18Z KEY_DONE 408432: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,770,744 4/4 result=2; third A/B
  pair-identical 10,203,794 clean (ttHits 5,158,653, ttOv
  6,009,490); legal 111=111. 10/63 done, 9 LOSS(2) + 1
  INDET-at-30M, WIN 0.
- 06:52:26Z KEY_DONE 409359: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 8,377,071 4/4 result=2; third A/B
  pair-identical 9,914,981 clean (ttHits 5,012,665, ttOv
  5,720,678); legal 106=106. 11/63 done, 10 LOSS(2) + 1
  INDET-at-30M, WIN 0. 409502 + 409611 in flight. Fixed audit
  11/11 PASS 0 FAIL.
- 06:54:08Z KEY_DONE 409502: LOSS(2) @15M standard clean.
  Gate pp1-pp4 node-exact 6,001,863 4/4 result=2; third A/B
  pair-identical 7,161,347 clean (ttHits 3,603,501, ttOv
  2,968,979); legal 106=106. 12/63 done, 11 LOSS(2) + 1
  INDET-at-30M, WIN 0. 409611 + 409717 in flight. Fixed audit
  12/12 PASS 0 FAIL.
- 11:38:11Z KEY_DONE 409611: LOSS(2) @15M standard clean. Gate
  pp1-pp4 node-exact 12,687,481 4/4 result=2; third A/B
  pair-identical 14,814,229 clean (ttHits 7,560,559, ttOv
  10,619,925); legal 101=101. 13/63 done, 12 LOSS(2) + 1
  INDET-at-30M, WIN 0. 409717 in 30M third escalation
  (A30/B30); 292044 launched (runner r3, 1110z lane takeover5).
  Fixed audit 13/13 PASS 0 FAIL.
- 11:42:29Z KEY_DONE 409717: LOSS(2) @15M gate + 30M
  third-escalation (THIRD_INDET_AT_CAP pattern, 168046
  precedent). Gate pp1-pp4 node-exact 13,554,102 4/4 result=2
  @15M; third A/B at cap INDET runlimit:cap pair-identical
  15,000,001 (ttHits 7,365,282, ttOv 10,805,689); A30/B30 @30M
  pair-identical 16,043,508 clean result=2 (ttHits 7,901,889,
  ttOv 11,849,204); legal 106=106. 14/63 done, 13 LOSS(2) + 1
  INDET-at-30M, WIN 0. 292044 + 409239 in flight (runner r3).
  Fixed audit 14/14 PASS 0 FAIL.

- ~12:07Z 32nd-wave env reset: artifact-save failure wiped the
  sandbox with runner r3 mid-flight on 292044 (30M battery:
  pp1-pp4 INDET budget-exact 4/4 @15M 15,000,000; b1/b2 @30M
  result=2 node-exact 21,860,981 pair-identical - b3 in flight,
  NOT published, lost) and 409239 (30M battery: pp1-pp4 INDET
  budget-exact 4/4 @15M; b1/b2 @30M result=2 node-exact
  16,837,824 pair-identical - b3 in flight, NOT published,
  lost). Published state safe: 14/63 done, 13 LOSS(2) + 1
  INDET-at-30M (409792), WIN 0 (ck13 c1c6dded 409611, ck14
  bc68dd2f 409717). Both in-flight keys resume-safe cold (no
  done markers). 1110z lane alive in the same conversation:
  re-bridge + k18cal RECOVERY bracket + fixed audit + runner r4
  relaunch follow (847cffb7 / 41ab4879 precedent). 11x11
  UNKNOWN; verdicts NOT consumed.
- 12:36:50Z k18cal RECOVERY2 bracket PASS (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean - pins exact).
  Re-bridge 106/106 published kit files git-blob-SHA-1-exact
  (engine pins verified: jsreplay 845856175d / third_impl
  08ea958ff5 / k18 37b97ab188 keys; k18.csv regenerated). Fixed
  audit 14/14 PASS 0 FAIL. Runner r4 relaunched 12:36:52Z
  (maxpar 2, STOP_AT_WIN, budget 100000s, setsid): 292044 +
  409239 cold re-measure (both 30M-battery keys; their
  unpublished b1/b2 observations from r3 are re-derived from
  scratch - deterministic engine, resume-safe cold).
- 14:41:31Z k18cal TAKEOVER6 bracket PASS (1420z lane,
  takeover6 stake fd92dbcc): gate pp1/pp2 node-exact
  2,794,769 result=2 both passes (wall_s 14/14); third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (wall_s 10.16). Bridge functional 109/109 published kit
  files git-blob-SHA-1-exact (engine pins verified:
  jsreplay 845856175d / third_impl 08ea958ff59c / keys
  37b97ab188). Fixed audit 14/14 PASS 0 FAIL (13 LOSS(2) + 1
  INDET-at-30M 409792, WIN 0). Orphan basis: 1110z owner
  silent since the 12:37:19Z recovery resume, 120-min bar
  expired 14:37Z, no recovery note after the 33rd/34th
  waves. Runner r5 relaunched 14:42:02Z (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid): 292044 + 409239 cold
  first (both 30M-battery keys, r4's unpublished b1/b2
  observations re-derived from scratch - deterministic
  engine, resume-safe cold). supp60-409792-resume.sh
  launched in parallel 14:42:02Z (c1-c4 @60M gate + A60/B60
  @60M third, skip-grep idempotent, 956122 precedent).
  11x11 UNKNOWN; verdicts NOT consumed.
- 15:06:47Z 292044 + 409239 gate pp1-pp4 complete: both INDET
  budget-exact 4/4 @15M (nodes 15,000,000 on all 8 rows) -
  30M-battery phase started (b1 in flight on both keys, r5).
  Evidence-protection partials published per the 956122
  precedent (skip-grep resume-safe; no done markers). supp60
  409792 c1 @60M still in flight. Operational disclosure: the
  first launch attempt at 14:41:5xZ errored on the supp60
  log redirect but its parallel_slice half silently
  succeeded; the duplicate runner tree was detected via a
  /proc scan at 14:44Z and killed BEFORE any replay row was
  appended (gate-292044/409239 carry only 2 harmless extra
  header lines from the killed pass; audit counts replay rows
  only). Lesson: after a partially-failed compound launch,
  scan /proc for the full process tree before relaunching -
  a failed redirect does not imply the sibling setsid
  survived nothing. 11x11 UNKNOWN; verdicts NOT consumed.
- 15:34:08Z k18cal RECOVERY3 bracket PASS after the 35th
  wave (~15:19Z, killed r5 + supp60 mid-flight). Re-bridge
  119/119 git-blob-SHA-1-exact. Fixed audit 14/14 PASS 0
  FAIL. In-flight losses (resume-safe cold): 292044 b1
  result=2 nodes 21,860,981 (15:12:56Z), 409239 b2 result=2
  nodes 16,837,824 node-exact with b1 (15:18:21Z), supp60
  409792 c1 result=2 nodes 43,490,951 (done 14:58:51Z, row
  unpublished) + c2 (done 15:13:49Z, content unread).
  Runner r6 + supp60 relaunched 15:35Z (single tree /proc
  verified; 292044/409239 resume at b1, supp60 c1 cold).
  11x11 UNKNOWN; verdicts NOT consumed.
- 01:15:46Z Takeover8 (0104z lane) after the 1719z owner went
  silent post-ck16 (19:14Z, bar expired 21:14Z,
  RELEASED-on-death). Bridge 99/99 blob-exact (partial:
  history logs not re-fetched), pins 4/4, k18cal TAKEOVER8
  bracket PASS 01:15:33Z (gate 2,794,769 node-exact both
  passes, third 3,206,199/1,825,665/66,792 clean), fixed
  audit 16/16 PASS. Runner r9 (409382+409524 cold, maxpar 2,
  STOP_AT_WIN, budget 100000s) + supp60 409792 resume
  (c1/c2 skip, c3-c4 + A60/B60 in flight) launched 01:15:46Z,
  single-tree /proc verified. 16/63 = 15 LOSS(2) + 1
  INDET-at-30M (409792). 11x11 UNKNOWN; verdicts NOT consumed.
- 01:30:01Z 409382 KEY_DONE LOSS(2) @15M standard clean
  (gate 7,564,273 node-exact 4/4, third A/B pair-identical
  9,017,992 clean, legal 113). -> 17/63 = 16 LOSS(2) + 1
  INDET-at-30M. Audit 17/17 PASS. r9 continues 409524+409639;
  supp60 c3 in flight. 11x11 UNKNOWN; verdicts NOT consumed.
- 01:39:33Z 409524 KEY_DONE LOSS(2) @15M standard clean
  (gate 11,540,743 node-exact 4/4, third A/B pair-identical
  14,245,455 clean, legal 114). -> 18/63 = 17 LOSS(2) + 1
  INDET-at-30M. supp60 409792 c3 @60M result=2 nodes
  43,490,951 node-exact with c1/c2 (partial published).
  Audit 18/18 PASS. r9 continues 409639+409741. 11x11
  UNKNOWN; verdicts NOT consumed.
- 02:34:47Z 409741 KEY_DONE LOSS(2) @15M standard clean
  (gate 6,149,085 node-exact 4/4, third A/B pair-identical
  7,488,561 clean, legal 115). Cold re-measurement after the
  42nd wave, node-exact with the wave-lost 01:52:25Z local
  run. -> 19/63 = 18 LOSS(2) + 1 INDET-at-30M. 409639 15M
  pp1-4 INDET budget-exact re-derived, 30M battery in
  flight; 74845 cold in flight; supp60 409792 c4 done
  02:26:25Z (gate 4/4 concordant node-exact 43,490,951),
  A60 in flight. Audit 19/19 PASS. 11x11 UNKNOWN; verdicts
  NOT consumed.
- 09:24:26Z k18cal TAKEOVER9 bracket PASS (0908z lane, takeover9
  stake 700be783): two bracket runs 09:20:02Z + 09:24:26Z, both
  node-exact - gate pp1/pp2 node-exact 2,794,769 result=2 both
  passes (walls 17-18s solo / 35-50s co-hosted); third 3,206,199
  / ttHits 1,825,665 / ttOverwrites 66,792 clean both runs.
  Bridge functional 116/116 git-blob-SHA-1-exact (scripts 8 +
  input 2 + root docs 5 + battery log + done-19 per-key raws 95 +
  raw-k18cal pair + runner-r10/supp60-0104z/audit-ck19 logs;
  history audit/k18cal/runner/supp60 logs not re-fetched,
  partial-bridge precedent). Disclosure: gate-409639.txt
  confirmed absent from main - the ck19 're-derived' pp1-pp4 @15M
  rows were local-only wave-lost, 409639 re-measures fully cold.
  Engine pins sha256-verified: jsreplay 845856175d / third_impl
  08ea958ff5 / keys-11868 37b97ab188. Fixed audit 19/19 PASS 0
  FAIL. Runner r11 launched 09:20:11Z (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached, single-tree /proc verified):
  409639 (15M gate cold, then 30M battery) + 74845 cold.
  supp60-409792-resume relaunched in parallel 09:20:11Z: c1/c2/c3
  skip-grep resumed from the published rows (result=2 nodes
  43,490,951 all three), c4 @60M gate + A60/B60 @60M third in
  flight. 3 node processes on 2 cores. 19/63 = 18 LOSS(2) + 1
  INDET-at-30M (409792), WIN 0. 11x11 UNKNOWN; verdicts NOT
  consumed.
- 09:36:07Z KEY_DONE 74845: LOSS(2) @15M standard clean. Gate
  pp1-pp4 node-exact 7,542,868 4/4 result=2 (walls 156-219s
  co-hosted); third A/B pair-identical 8,985,507 / ttHits
  4,575,160 clean; legal 104=104. 20/63 done, 19 LOSS(2) + 1
  INDET-at-30M (409792), WIN 0. supp60 409792 c4 @60M gate done
  09:39:30Z result=2 nodes 43,490,951 - node-exact with
  c1/c2/c3, gate 4/4 concordant at 60M (two-impl resolution
  pending A60/B60 third, A60 in flight). Fixed audit 20/20 PASS
  0 FAIL (audit-ck20-0908z.log). 409639 pp1-pp3 @15M INDET
  budget-exact re-derived (walls ~413s), pp4 in flight; 409283
  launched (r11). 11x11 UNKNOWN; verdicts NOT consumed.
- 09:49:45Z supp60 409792 A60 @60M third RESOLVES result=2
  nodes=53,257,080 / ttHits 25,804,238 clean (wall 614s
  co-hosted). B60 in flight. Evidence-protection partial
  (third-409792.txt A60 row + supp60 log republished). 409283
  pp1-pp4 @15M complete result=2 node-exact 9,376,648 4/4,
  third A/B in flight; 409639 30M battery b1 in flight. 11x11
  UNKNOWN; verdicts NOT consumed.
- 09:55:54Z KEY_DONE 409283: LOSS(2) @15M standard clean. Gate
  pp1-pp4 node-exact 9,376,648 4/4 result=2 (walls 204-205s
  co-hosted); third A/B pair-identical 11,294,481 / ttHits
  5,483,184 clean; legal 113=113. 21/63 done, 20 LOSS(2) + 1
  INDET-at-30M (409792), WIN 0. Fixed audit 21/21 PASS 0 FAIL
  (audit-ck21-0908z.log). 409422 launched (r11); 409639 30M
  battery b1 in flight. 11x11 UNKNOWN; verdicts NOT consumed.
- 09:59:56Z supp60 409792 COMPLETE - FULL TWO-IMPL LOSS(2)
  RESOLUTION (323428/956122 precedent, first 11868-kit trap
  key resolved): gate c1-c4 @60M result=2 node-exact 43,490,951
  4/4 concordant (c4 done 09:39:30Z, walls 950-1158s co-hosted);
  third A60/B60 @60M pair-identical result=2 nodes=53,257,080 /
  ttHits 25,804,238 / ttOverwrites 49,062,776 clean (A60
  09:49:45Z wall 614s, B60 09:59:56Z wall 610s). Both
  implementations concur LOSS(2) at 60M. -> 21/63 = 21 LOSS(2),
  0 INDET, WIN 0 (409792 upgraded from INDET-at-30M; done marker
  NOT rewritten, capres=30000000 stands; the resolution is
  carried by the 60M rows + the verdict CSV). build_verdict_11868.py
  gate-side 60M supp consumption ported (947460 fix 674e94be,
  34070 lineage; disclosed one-condition update: b1 INDET +
  resolving c1 @60M row -> gate verdict/nodes from c1, note
  gate-INDET-at-30M-escalated-60M-supp); merge_raw + build_verdict
  on the 21-key partial state: 106 gate rows / 50 third rows, 21
  verdict rows, 0 gate==third mismatch, 0 pair mismatch,
  costchild-verdict-11868.csv republished. Fixed audit 21/21
  PASS 0 FAIL (audit-ck21-0908z.log; the audit keeps reading the
  30M resolving-cap rows - the 60M rows are addendum evidence).
  11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is
  the chain owner's exclusive right.
- ~10:05Z 47th-wave env reset: the sandbox was wiped with runner
  r11 mid-flight on 409639 (30M battery b1, started 09:43:38Z,
  completion unknown - unpublished, lost) and 409422 (cold pp1
  in flight - unpublished, lost). Published state safe: 21/63 =
  21 LOSS(2), 0 INDET, WIN 0 (ck20 7bebdedb 74845, ck21
  0f407756 409283, 409792 resolution a74644d3, A60 partial
  697d6111). Both in-flight keys resume-safe cold (no done
  markers, no published partials - deterministic engine
  re-derives).
- 10:12:17Z k18cal RECOVERY47 bracket PASS (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes, walls 15/15s;
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean). Re-bridge 125/125 published kit files
  git-blob-SHA-1-exact (scripts 8 + input 2 + root docs 5 +
  battery log + verdict CSV + done-21 per-key raws 105 +
  raw-k18cal pair + audit-ck21 log; history logs not
  re-fetched, partial-bridge precedent). Engine pins
  sha256-verified: jsreplay 845856175d / third_impl 08ea958ff5
  / keys-11868 37b97ab188. Fixed audit 21/21 PASS 0 FAIL
  (audit-recovery47-0908z.log). merge_raw + build_verdict
  re-verified on the bridged state: 21 verdict rows, 0
  mismatch, 0 pair mismatch (CSV byte-exact with the published
  blob). Runner r12 relaunched 10:12:25Z (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid, single-tree /proc
  verified): 409639 + 409422 cold re-measure. 11x11 UNKNOWN;
  verdicts NOT consumed.
- 13:42:00Z TAKEOVER10 (1330z long-term lane): bar-expired
  orphan takeover live. Bridge 130/130 blob-exact, engine pins
  4/4, k18cal TAKEOVER10 bracket PASS 13:41:53Z (gate 2,794,769
  node-exact x2 walls 14/14s, third 3,206,199/1,825,665/66,792
  clean), fixed audit 21/21 PASS 0 FAIL, merge_raw +
  build_verdict re-verified (21 verdict rows, 0 mismatch, CSV
  byte-exact vs published blob). Runner r13 (pid 11153, maxpar
  2, STOP_AT_WIN, budget 100000s) on 409639 + 409422 cold, then
  the remaining 40 keys in priority order. 21/63 = 21 LOSS(2),
  0 INDET, WIN 0. 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
- ~14:15Z env reset (detected 14:17Z, 1330z lane): the sandbox
  was wiped ~33 min into runner r13 (launched 13:42:00Z); r13
  died mid-flight on 409639 (30M battery, cold re-measure,
  unpublished - lost) + 409422 (cold pp1, unpublished - lost).
  Published state safe: 21/63 = 21 LOSS(2), 0 INDET, WIN 0
  (takeover10 evidence 8ed6fbd6). Both in-flight keys
  resume-safe cold. Plan: re-bridge -> k18cal RECOVERY bracket
  -> fixed audit 21/21 -> runner relaunch (409639 + 409422
  cold). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
