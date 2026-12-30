claim (0245z long-term lane, 2026-12-30): class-14425 battery - u63-band
viable_rank 223 = 14425@63 from-scratch battery.

- Queue state at stake: rank 223 = 14425@63 per the 1450z u63 band scan
  (n11-next-bracket-r6-u63-bandscan-1450z-20261228; 63 unknown,
  groups_served 3; per-class summary row
  223,14425,63,63,unknown,unknown,0,3). Ranks 212-221 are all resolved
  (6526/8459/9399/9486-citation-skip/10897/11868/12016/12124/12166/
  12243). Rank 222 = 14251 is NOT staked by this lane: the co-published
  0245z citation re-xcheck (n11-u63-citation-rexcheck-0245z-20261230)
  found 14251 citation-closable via 304116 (the 8459 STOP_AT_WIN
  terminal closure's WIN child, dual-service {8459,14251}, children CSV
  priority 28 - 14251's first key), left for chain-owner citation
  adjudication per the 1625z fleet xcheck X6.8 convention. 14425 is not
  citation-closable: no post-1515z WIN key serves it (5-key sweep,
  re-xcheck kit) and the 1515z 132-key universe found no witness for it.
- Fleet at 02:50Z 2026-12-30 (pre-push re-check at main 501623f52,
  02:37:36Z): 11868 in flight by the 0104z lane (ck19 018d62e0 02:35:09Z,
  19/63), 12243 in flight by the 0030z lane (ck11 0939bd41 02:12:30Z,
  15/63), 12166 in flight by the 0030z lane (ck8 5689fc83 02:12:18Z,
  9/63), 34848 in flight by the 0104z lane (takeover16 0c2b4611 +
  42nd-wave recovery cdfa03af 02:03:42Z, 55/62), 6526 takeover17 by the
  0104z lane (3632e5c21 02:43:20Z, 40/63), 9399/12016/12124 in flight by
  the 2245z/2330z lanes. Closed/terminal: 8459, 10897, 34070, 29762,
  33069, 32518, 33779, 34849 and the earlier bands. Pre-push re-check:
  commit search "14425" = only dual-partner mentions in the 11868/10897
  kits' claims (349606 serves {11868, 14425}); no 14425 claim, experiment
  directory or battery commit exists.
- Keys: 63 keys extracted from the published u63 children CSV (git blob
  607a2b14, 906,468 bytes CRLF, fetched via the contents API and filtered
  in-session; exactly 63 rows serve 14425, matching unknown_r6 63;
  published priority order 30..14661). keys-14425.txt sha256
  9c5495b2861416332803c0bfe60c2ab2692492ab733e63265491f024d580045a,
  legal mean 109.1746 (min 92 max 115), 0 dup s5_index, 0 dup key,
  0 winchild (is_1500z_winchild_key=0 on all 63 rows).
- Serves-classes dual keys 5 (the first five of the keyset, so the
  runner's first wave measures all five): 185858 serves {4933, 14425}
  (priority 30), 383892 serves {10897, 14425} (35), 349606 serves
  {11868, 14425} (121), 144609 serves {6126, 14425} (611), 466810 serves
  {13547, 14425} (808). Partners: 4933 (62-unknown rank 141, kit
  2350z-20261222, closed), 10897 (rank 216, STOP_AT_WIN TERMINAL ck15
  0d30d5afda, 29/63), 11868 (rank 217, in flight by the 0104z lane),
  6126 (kit 0057z-20261223, STOP_AT_WIN terminal 36/62, WIN child
  218867), 13547 (61-unknown rank 111, kit 1050z-20261222).
- Prior-measurement disclosure (per-key raw checks of the 5 partner
  kits): 3 dual keys have published prior measurements - 185858 LOSS(2)
  in the 4933 kit (gate pp1-pp4 @15M node-exact 14,695,056 result=2 4/4;
  third A/B @15M INDET runlimit:cap pair-identical 15,000,001 -> A30/B30
  @30M pair-identical 17,540,664 result=2 clean), 383892 LOSS(2) @15M in
  the 10897 kit (gate pp1-pp4 node-exact 11,483,962 result=2 4/4, third
  A/B pair-identical 13,769,018 clean), 349606 LOSS(2) @15M in the
  11868 kit (gate pp1-pp4 node-exact 10,155,310 result=2 4/4, third A/B
  pair-identical 12,157,146 clean; published ck1). The cold re-measures
  here create same-engine cross-kit reproducibility records. 144609 and
  466810 are cold (0 raw hits: the 6126 kit is STOP_AT_WIN terminal so
  unmeasured keys stay cold; the 13547 kit raws contain no 466810 file).
  The 58 single-service keys are cold by construction (14425 first
  appears in the u63 band). All prior rows are LOSS; no prior WIN row
  exists on this keyset.
- Kit: sed 12243 -> 14425 from the published 12243 kit state at main
  (kit lineage 26226 -> ... -> 34848 -> 34839 -> 6526 -> 12166 -> 12243
  -> 14425; 0 natural 14425 tokens in the source scripts before the
  rename, 0 residual 12243 tokens after; NO content change beyond the
  class rename - the slice_end denominator stays 63; engine pins
  sha256-verified byte-exact against the lane pins: jsreplay
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df /
  third_impl 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc
  4a1998; k18.csv rewritten identically by the START bracket, sha256
  ece228430fce678e0e33cfd90fc827026ac6b64cb9b3ea85a506b76b5c8c8cac =
  the published 12243 MANIFEST pin).
- k18cal START PASS 02:51:44Z (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes, walls 14s/15s; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; k18cal-start-0245z.log).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean cold-start
  state; audit-start-0245z.log).
- Runner: parallel_slice_14425.sh r1, maxpar 2 (this host has 2 cores;
  no other battery runner on this sandbox), STOP_AT_WIN, budget 100000s,
  done-marker skip, setsid detached; launched 02:51:51Z, 185858 + 383892
  cold first (dual keys priority 30 and 35); single process tree verified
  via /proc scan (1 slice + 2 measure_one + 2 node).
- 14425 measurement ownership: 0245z lane; a foreign publish on this
  battery triggers yield per the first-claim precedent; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck1 addendum (0245z lane, 2026-12-30 03:15Z)

- 2/63 done, 2 LOSS(2), WIN 0. 185858 LOSS(2) @15M via third
  escalation (gate 14,695,056 4/4 res=2; third A/B @15M INDET
  runlimit:cap 15,000,001; A30/B30 @30M pair-identical 17,540,664
  res=2 clean; legal 106) and 383892 LOSS(2) @15M standard clean
  (gate 11,483,962 4/4 res=2; third A/B pair-identical 13,769,018
  clean; legal 106). Both are NODE-EXACT cross-kit reproductions of
  the disclosed prior measurements (4933 kit / 10897 kit), gate AND
  third. Fixed audit 2/2 PASS 0 FAIL. In flight: 349606, 144609.
  11x11 UNKNOWN; verdicts NOT consumed; adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## ck2 addendum (0245z lane, 2026-12-30 03:23Z)

- 4/63 done, 4 LOSS(2), WIN 0. 349606 LOSS(2) @15M standard clean
  (gate 10,155,310 4/4 res=2; third A/B pair-identical 12,157,146
  clean; legal 108) - NODE-EXACT cross-kit reproduction of the 11868
  kit raws, gate AND third. 144609 LOSS(2) @15M standard clean, first
  cold measurement (gate 6,179,106 4/4 res=2; third A/B
  pair-identical 7,368,998 clean; legal 106). Fixed audit 4/4 PASS 0
  FAIL. All 3 prior-disclosed dual keys now cross-kit node-exact on
  both engines. In flight: 466810 (cold dual), 483987. 11x11 UNKNOWN;
  verdicts NOT consumed; adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## ck3 addendum (0245z lane, 2026-12-30 03:34Z)

- 6/63 done, 6 LOSS(2), WIN 0. 466810 LOSS(2) @15M standard clean
  cold (gate 9,674,585 4/4 res=2; third A/B pair-identical
  11,604,586 clean; legal 104) - dual-key wave complete: 5/5 dual
  keys measured, all LOSS(2) (3 cross-kit node-exact + 2 first
  cold). 483987 LOSS(2) @15M standard clean cold, first
  single-service key (gate 9,476,024 4/4 res=2; third A/B
  pair-identical 11,378,100 clean; legal 114). Fixed audit 6/6 PASS
  0 FAIL. In flight: 485143, 486158. 11x11 UNKNOWN; verdicts NOT
  consumed; adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## 43rd-wave recovery addendum (0245z lane, 2026-12-30 03:48Z)

- Env reset killed runner r1 mid-flight on 485143/486158 (no done
  markers lost; 6/63 published state intact). Re-bridge 45/45
  sha256-exact vs the published MANIFEST (14 small files needed
  proper resource.text extraction - the longest-string extractor
  picks the 172-char resource.uri on files smaller than that;
  lesson recorded). k18cal RECOVERY-0350Z PASS (gate 2,794,769
  node-exact both passes, third 3,206,199/ttOv 66,792 clean). Fixed
  audit 6/6 PASS on the bridged state. Runner r2 live 03:47:16Z
  (maxpar 2, STOP_AT_WIN, budget 100000s), 485143+486158 cold,
  done-marker skip verified. 11x11 UNKNOWN; verdicts NOT consumed;
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck4 addendum (0245z lane, 2026-12-30 04:04Z)

- 9/63 done, 9 LOSS(2), WIN 0. 485143 LOSS(2) @15M clean cold (gate
  5,589,488 4/4 res=2; third A/B pair-identical 6,553,205; legal
  115), 486158 LOSS(2) @15M clean cold (gate 10,202,472 4/4 res=2;
  third A/B pair-identical; legal 110), 487051 LOSS(2) @15M clean
  cold (gate 7,108,594 4/4 res=2; third A/B pair-identical
  8,489,290; legal 110). Fixed audit 9/9 PASS 0 FAIL. In flight:
  487924, 488804. 11x11 UNKNOWN; verdicts NOT consumed;
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck5 addendum (0245z lane, 2026-12-30 04:25Z)

- 12/63 done, 12 LOSS(2), WIN 0. 487924 LOSS(2) @15M via third
  escalation (gate 13,806,755 4/4 res=2; third A/B @15M INDET
  runlimit:cap 15,000,001; A30/B30 @30M pair-identical 16,644,931
  res=2 clean; legal 111). 488804 LOSS(2) @15M standard clean cold
  (gate 5,848,110 4/4 res=2; third A/B pair-identical 6,901,812;
  legal 106). 488913 LOSS(2) @15M standard clean cold (gate
  6,751,103 4/4 res=2; third A/B pair-identical 8,014,182; legal
  106). Fixed audit 12/12 PASS 0 FAIL. In flight: 489047, 489145.
  11x11 UNKNOWN; verdicts NOT consumed; adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## takeover1 stake (0816z long-term lane, 2026-12-30 ~08:18Z)

- Orphan takeover: 0245z owner silent since ck5 8486a7ad 04:25:11Z
  (last publish), 120-min ownership bar expired 06:25Z, ~3.9h silent
  at this stake. Runner r2 died with the lane (489047 + 489145 were
  in flight at ck5 publish); both keys are unpublished resume-safe
  cold (no done markers; partial gate rows were local-only and lost).
- State at stake: 12/63 done, 12 LOSS(2), WIN 0.
- Pre-push re-check at latest main 9b5c9a10 (08:07:19Z): commit
  search "14425" shows no foreign stake/takeover publish after ck5;
  no 14425 directory change outside this kit.
- Plan: re-bridge (74 published kit files, sha256 vs the published
  MANIFEST), k18cal TAKEOVER1 bracket, fixed audit (12/12 expected),
  runner r3 relaunch (maxpar 2, STOP_AT_WIN, budget 100000s,
  done-marker skip, setsid detached), 489047 + 489145 cold first.
- 14425 measurement ownership: 0816z lane; a foreign publish on this
  battery triggers yield per the first-claim precedent;
  RELEASED-on-death if no next publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## takeover1 evidence (0816z long-term lane, 2026-12-30 ~08:30Z)

- Re-bridge: all 74 published kit files fetched from main and
  sha256-verified against the published MANIFEST 73/73 OK (the
  MANIFEST excludes itself), 0 mismatch. Base64-through-bash
  byte-exact bridge (resource.text extraction per the 43rd-wave
  lesson).
- k18cal TAKEOVER1 bracket PASS 08:13:18Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes (walls 14s/14s), third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean; k18.csv rewritten
  identically by the bracket (sha256 ece228430fce = published pin);
  engine pins sha256-verified in-script
  (k18cal-takeover-0816z.log, raw-k18cal pair republished
  append-only).
- Fixed audit on the bridged state: 12/12 PASS 0 FAIL, identical
  PASS lines to the ck5 audit (audit-takeover-0816z.log). REMAINING
  51 keys, head 489047/489145.
- Runner r3 launched 08:14:47Z (pid 3065, maxpar 2, STOP_AT_WIN,
  budget 100000s, done-marker skip, setsid detached): 12 published
  done markers honored, 489047 + 489145 cold first; legal probes
  101==101 / 104==104 PASS. Single process tree verified via
  /proc scan (1 slice + 2 measure_one + 2 node on 2 cores).
- Launch-incident disclosure: the first launch attempt's `&` also
  backgrounded the `cd`, so the follow-up `cat` ran in the wrong cwd
  and mis-read as a failed launch; the retry spawned a second runner
  tree (duplicate measure_one on the same two keys). The older tree
  (pid 2890) was SIGKILLed before any gate row landed (gate files
  0 bytes, no duplicate rows, no done markers touched); the
  surviving tree is the published r3 (pid 3065). Lesson: in
  `cd X && cmd > log &`, the whole chain including cd is
  backgrounded - verify via /proc scan, not via a foreground cat in
  the same call.
- In-flight files (gate/legal/slice for 489047/489145,
  input/gate-*.csv) are NOT in this publish or its MANIFEST; they
  publish at the keys' ck per the standard per-key pattern.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck6 addendum (0816z lane, 2026-12-30 08:31Z)

- 13/63 done, 13 LOSS(2), WIN 0. 489145 LOSS(2) @15M standard clean
  cold: gate pp1-pp4 node-exact 10,725,871 result=2 4/4 (walls
  228/135/133/135s), third A/B pair-identical 12,805,730 clean,
  legal 104==104. KEY_DONE 08:28:16Z. Fixed audit 13/13 PASS 0 FAIL
  (audit-ck6-0830z.log). In flight: 489047 (pp1-pp3 INDET @15M
  budget-exact -> 30M battery candidate, first ladder key of this
  battery), 292020 (launched 08:28:16Z). 11x11 UNKNOWN; verdicts
  NOT consumed; adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## ck7 addendum - FIRST WIN KEY (0816z lane, 2026-12-30 08:41Z)

- 14/63 done, 13 LOSS(2) + 1 WIN(1), STOP_AT_WIN triggered.
  **292020 WIN(1) @15M two-impl concordance** (the 304116
  pattern, no escalation needed): gate pp1-pp4 node-exact
  9,808,744 result=1 4/4 (walls 119/118/117/x s), third A/B
  pair-identical result=1 nodes=11,613,517 clean (ttHits 6,054,494),
  legal 92==92. KEY_DONE 08:38:50Z, STOP_FIRST_WIN 08:38:51Z.
  292020 is single-service (serves 14425 only) - the FIRST WIN
  witness for class 14425.
- Fixed audit: 13 PASS + 1 expected FAIL (292020: WIN-gate-row;
  WIN-third-row - the known LOSS-phase 0-WIN invariants, manual
  two-impl verification per the 33779/34839/8459/29762 convention;
  audit-ck7-0840z.log). All 13 LOSS rows PASS.
- Runner r3: P14425_STOP_AT_WIN_PRESENT 08:38:51Z - no further
  launches. 488689 was launched in the same second by the
  pre-stop race (stop marker written concurrently); it runs to
  completion within the call per the runner design. 489047 in
  flight: 15M INDET 4/4 budget-exact -> 30M battery, b1 @30M
  RESOLVES LOSS result=2 nodes=28,228,569 (b2-b4 + third to
  follow). After both in-flight keys complete the runner exits:
  STOP_AT_WIN terminal state 16/63.
- All rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right; verdicts NOT consumed; 11x11
  empty board UNKNOWN - nothing in this kit changes that.

## ck8 addendum (0816z lane, 2026-12-30 08:48Z)

- 15/63 done, 14 LOSS(2) + 1 WIN(1). 488689 LOSS(2) @15M standard
  clean cold: gate pp1-pp4 node-exact 6,570,662 result=2 4/4,
  third A/B pair-identical 7,863,835 clean, legal 114==114.
  KEY_DONE 08:45:59Z. Fixed audit: 14 PASS + 1 expected FAIL
  (292020 WIN-flags only; audit-ck8-0848z.log). In flight: 489047
  (30M battery b1-b3 result=2 node-exact 28,228,569, b4 + third
  @30M to follow - the battery's first 30M-battery LOSS
  resolution). 11x11 UNKNOWN; verdicts NOT consumed;
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## 46th-wave recovery (0816z lane, 2026-12-30 ~09:10Z)

- Env reset (46th wave, ~08:59Z) wiped the local kit right after the
  489047 supp60 concordance completed (08:59:04Z) and before any of
  it could be published. Published state stands at ck8: 15/63 =
  14 LOSS(2) + 1 WIN(1) + STOP_AT_WIN marker. LOST unpublished,
  resume-safe cold: 489047 complete measurement (gate pp1-pp4 @15M
  INDET budget-exact 4/4, b1-b4 @30M result=2 node-exact 28,228,569
  4/4, third A/B + A30/B30 @30M INDET runlimit:cap pair-identical,
  supp60 A60/B60 @60M pair-identical result=2 nodes=33,948,115
  clean - two-impl concordance observed locally 08:57-08:59Z, all
  rows lost), runner-r3 SLICE_END line (08:54:52Z done=16/63),
  supp60 script. Deterministic engines: cold re-measure expected
  bit-exact (938947/685231 precedent).
- Re-bridge: all 95 published kit files fetched and sha256-verified
  against the published MANIFEST 95/95 OK, 0 mismatch.
- k18cal RECOVERY2 bracket PASS 09:07:38Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes (walls 14s/14s), third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-recovery2-0908z.log; raw-k18cal pair republished
  append-only).
- Fixed audit on the bridged state: 14 PASS + 1 expected FAIL
  (292020 WIN-flags; audit-recovery2-0908z.log).
- Next: 489047 cold re-measure via measure_one directly (the
  published stop-first-win.txt makes the slice runner a no-op),
  per-pass partial publishing to de-risk the wave cadence, then
  supp60 A60/B60 and the STOP_AT_WIN terminal closure pipeline.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## takeover2 stake (1245z long-term lane, 2026-12-30 ~13:42Z)

- Bar-expired orphan takeover: 0816z owner silent since the
  46th-wave recovery evidence 0594cdc8 09:07:56Z (~4.6h, bar
  11:07:56Z expired, RELEASED-on-death; no 489047 re-measure, no
  ck9, no terminal closure published since). Pre-push re-check at
  latest main bcf8dee3 (13:33:03Z): no foreign 14425 publish after
  the 46th-wave recovery evidence.
- State at stake: 15/63 done = 14 LOSS(2) + 1 WIN(1) (292020
  FIRST WIN witness for class 14425, ck7 31b8d787; ck8 02036fb3)
  + published STOP_AT_WIN marker (stop-first-win.txt on main).
- Lost unpublished, resume-safe cold: 489047 complete measurement
  (gate pp1-pp4 @15M INDET budget-exact 4/4; b1-b4 @30M result=2
  node-exact 28,228,569 4/4; third A/B + A30/B30 @30M INDET
  runlimit:cap pair-identical; supp60 A60/B60 @60M pair-identical
  result=2 nodes=33,948,115 clean - observed locally 08:57-08:59Z,
  all rows lost to the 46th wave).
- Plan: functional bridge -> engine pins -> k18cal TAKEOVER2
  bracket -> fixed audit (14 PASS + 1 expected FAIL, 292020
  WIN-flags only) -> 489047 cold re-measure via measure_one
  directly (the published stop-first-win.txt makes the slice
  runner a no-op), per-pass partial publishing to de-risk the
  wave cadence, then supp60 A60/B60 @60M -> ck9 + the STOP_AT_WIN
  terminal closure pipeline.
- 14425 measurement ownership: 1245z lane; a foreign publish on
  this battery triggers yield per the first-claim precedent;
  RELEASED-on-death if no next publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## takeover2 evidence (1245z long-term lane, 2026-12-30 ~13:40Z)

- Wave disclosure: a sandbox env reset (~13:36Z, 50th-wave
  cadence) wiped the first bridge attempt mid-session (the
  6526 kit of the same lane was already fully published at
  bcf8dee3 - no loss; here scripts/input/claim were lost while
  all 48 bridged raw files survived on disk). Functional
  re-bridge completed from main f25deedf: scripts 8 +
  input 2 + root 3 + raws 48 (done/gate/third 15x3 +
  stop-first-win.txt + raw-k18cal pair) - every bridged file
  git-blob-SHA-1-exact vs the main listings (audit/k18cal/
  runner/slice/legal history logs not fetched, partial-bridge
  per takeover2-20 precedent). Engine pins re-verified
  (jsreplay 845856175d, third_impl 08ea958ff59c, k18.csv
  ece228430f - same engine set as the 6526 kit).
- k18cal TAKEOVER2-1245Z bracket PASS 13:38:43Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 14/14s
  solo); third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean (k18cal-takeover2-1245z.log; raw-k18cal pair
  republished append-only).
- Fixed audit on the bridged state: 14 PASS + 1 expected FAIL
  (292020: WIN-gate-row; WIN-third-row - the known LOSS-phase
  0-WIN invariants, manual two-impl verification per the
  33779/34839/8459/29762 convention; audit-takeover2-1245z.log)
  - identical FAIL lines to the published ck8/recovery2
  audits.
- 489047 cold re-measure launched 13:38:49Z via measure_one
  directly (pid 4720, the published stop-first-win.txt makes
  the slice runner a no-op): legal probe 101==101 PASS, gate
  pp1 @15M in flight. Expected deterministic replay of the
  wave-lost measurement: gate pp1-pp4 @15M INDET budget-exact,
  b1-b4 @30M result=2 node-exact 28,228,569, third A/B +
  A30/B30 @30M INDET runlimit:cap pair-identical, then supp60
  A60/B60 @60M (manual, measure_one has no supp60 stage) -
  per-pass partial publishing to de-risk the wave cadence.
- 14425 measurement ownership: 1245z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## takeover3 stake (1543z long-term lane, 2026-12-30 ~15:48Z)

- Bar-expired orphan takeover: 1245z owner silent since the
  takeover2 evidence 6dd13acf 13:39:16Z (~124 min, 120-min bar
  expired 15:39:16Z, RELEASED-on-death declared in its own
  stake); the 489047 cold re-measure (pid 4720, launched
  13:38:49Z) died with the 1245z sandbox - no partial row of it
  was ever published; no foreign 14425 publish since.
- Pre-push re-check at latest main 6cb2839c (15:47:44Z, this
  lane's 11868 stake on top): no competing claim on 14425.
- State at stake: 15/63 done = 14 LOSS(2) + 1 WIN(1) (292020
  FIRST WIN witness for class 14425, ck7 31b8d787; ck8 02036fb3)
  + published STOP_AT_WIN marker (stop-first-win.txt on main).
- Lost unpublished, resume-safe cold: 489047 (gate pp1 @15M in
  flight at owner death; expected deterministic replay per the
  46th-wave disclosure: gate pp1-pp4 @15M INDET budget-exact
  4/4, b1-b4 @30M result=2 node-exact 28,228,569 4/4, third
  A/B + A30/B30 @30M INDET runlimit:cap pair-identical, supp60
  A60/B60 @60M pair-identical result=2 nodes=33,948,115 clean).
- Plan: functional bridge -> engine pins -> k18cal TAKEOVER3
  bracket -> fixed audit (14 PASS + 1 expected FAIL, 292020
  WIN-flags only) -> 489047 cold re-measure via measure_one
  directly (the published stop-first-win.txt makes the slice
  runner a no-op), per-pass partial publishing to de-risk the
  wave cadence -> supp60 A60/B60 @60M -> ck9 + the STOP_AT_WIN
  terminal closure pipeline.
- 14425 measurement ownership: 1543z lane; a foreign publish on
  this battery triggers yield per the first-claim precedent;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.


## takeover3 execution (1543z long-term lane, 2026-12-30 ~16:12Z)

- Takeover3 plan executed: functional bridge (15 done keys
  done/gate/third 45 per-key raws + root docs + inputs +
  published stop-first-win.txt + raw-k18cal pair + slice logs;
  58/61 MANIFEST rows sha256-exact, claim.md newer than its
  stale pin, the local raw-k18cal pair carries the new bracket
  rows), engine pins sha256-verified, k18.csv pin ece228430f
  re-verified before the bracket.
- k18cal TAKEOVER3 bracket PASS 16:11:22Z: gate pp1/pp2
  node-exact 2,794,769 result=2 x2, third 3,206,199 ttHits
  1,825,665 ttOverwrites 66,792 clean (rows appended to the
  raw-k18cal pair; k18cal-takeover3-1611z.log).
- Fixed audit 14 PASS + 1 expected FAIL (292020 WIN-gate-row;
  WIN-third-row only - the FIRST WIN witness; exit 1 by
  design; audit-takeover3-1612z.log). 15/63 = 14 LOSS(2) + 1
  WIN(1).
- 489047 cold re-measure live 16:11:49Z (measure_one direct -
  the published stop-first-win.txt makes the slice runner a
  no-op; STOP_AT_WIN honored; slice-489047-t3.log): LEGAL
  derived=101 expected=101 PASS, gate pp1 @15M in flight.
  Per-pass partial publishing follows; expected deterministic
  replay per the 46th-wave disclosure (gate pp1-pp4 @15M INDET
  budget-exact 4/4, b1-b4 @30M result=2 node-exact 28,228,569,
  third A/B + A30/B30 @30M INDET runlimit:cap pair-identical,
  supp60 A60/B60 @60M pair-identical result=2 nodes=33,948,115
  clean) -> supp60 -> ck9 + the STOP_AT_WIN terminal closure
  pipeline.
- 14425 measurement ownership: 1543z lane; a foreign publish
  on this battery triggers yield per the first-claim
  precedent; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.
