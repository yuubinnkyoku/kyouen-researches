claim (0510z lane, 0510z stake): class-12016 battery - u63-band
viable_rank 218 = 12016@63 from-scratch battery (sixth u63-band
battery).

- Queue state at stake: rank 218 = 12016@63 per the 1450z u63 band
  scan (n11-next-bracket-r6-u63-bandscan-1450z-20261228; 63
  unknown, groups_served 3; per-class summary row
  218,12016,63,63,unknown,unknown,0,3). Rank 215 = 9486 is one
  of the 7 citation-closable new classes
  (9486/16211/16865/20114/23768/33006/33879, 1515z xcheck + 1530z
  third-party confirmation) and is NOT staked, left for
  chain-owner citation adjudication; 12016 is not
  citation-closable (it is absent from citation-closable-u63.csv
  and 0 of the 133-key WIN universe serves 12016 - the 1515z
  complete cross-reference found 8 key-class hits covering 7
  classes, none of them 12016).
- Fleet at 05:10Z 2026-12-29 (pre-push re-check at latest main):
  34848 in flight by the 0314z lane (ck43 97d2fb7b 04:54:37Z,
  30/62), 34070 in flight by the 0314z lane (ck19 7b4f6759
  04:49:23Z, 29/62), 9399 in flight by the 0205z lane (ck8
  f6438f41 04:03:08Z), 10897 in flight by the 0158z lane (ck9
  dd91b5ee 03:56:23Z), 34849 in flight by the 0158z lane (ck34
  c3f554b5 03:34:01Z), 6526 in flight by the 0205z lane (wave
  recovery resume db3bd402 03:15:22Z), 11868 staked by the 0500z
  lane (e4176db6 05:04:19Z, r1). Closed / not touched: 26781
  (closure + third-party xcheck 9cdfc34a), 29762, 33069, 32518,
  33779, 8459, 6126, 9496, 14767, 10502, 13170, 14204, 10583,
  12741, 14788, 14497, 14846. Pre-push re-check: commit search
  "12016" on battery paths = 0 battery hits; no 12016 claim,
  experiment directory or battery commit exists. 12016 is the
  lowest-rank unclaimed u63-band class (rank 217 = 11868 staked
  by the 0500z lane one commit earlier; rank 215
  citation-closable skip).
- Keys: 63 keys extracted from the published u63 children CSV
  (research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-
  20261228/output/band-scan-u63/next-bracket-children-r6-u63.csv,
  git blob 607a2b14, 906,468 bytes CRLF; fetched via the contents
  API, 16,029 data rows re-verified, exactly 63 rows serve 12016,
  matching unknown_r6 63; published priority order 545..15977).
  keys-12016.txt sha256
  0417ff4f99f14f4a610259e0b522e6c0265404814b9b4533462a4a1f5a7d593e,
  legal mean 107.222 (min 92 max 115), 0 dup s5_index, 0 dup
  key, 0 winchild (is_1500z_winchild_key=0 on all 63 rows; the
  whole CSV carries exactly 1 winchild row and it does not
  serve 12016; independently cross-checked against the 133-key
  WIN universe via the 1515z citation xcheck - 0 intersection).
- Serves-classes dual keys 8 (the first eight of the keyset, so
  the runner's first four waves measure all eight): 350158
  serves {12016, 14568} (priority 545), 412106 serves
  {12016, 13811} (822), 392683 serves {11172, 12016} (840),
  83446 serves {1924, 12016} (842), 299522 serves {8316, 12016}
  (857), 195996 serves {5231, 12016} (873), 168552 serves
  {6271, 12016} (891), 274304 serves {9244, 12016} (923).
  Partners 14568 (61-unknown rank 125), 13811 (58-unknown rank
  61), 11172 (60-unknown rank 103), 1924 (56-unknown rank 21),
  8316 (58-unknown rank 57), 5231 (57-unknown rank 35), 6271
  (58-unknown rank 54), 9244 (62-unknown rank 151).
- Prior-measurement disclosure (1650z dual-partner coverage
  sweep, n11-u63-dual-partner-coverage-sweep-1650z-20261228
  output/dual-partner-coverage-sweep-u63.csv, all 8 dual kids
  cross-referenced): 0 dual keys have published prior
  measurements. 350158/412106/392683/83446/299522/195996/168552
  are "no-battery-kit-found (pre-window; not in 12-18 ledger)";
  274304's partner kit n11-9244-battery-1219z-20261223 closed
  post-A8-inventory without measuring it ("not-measured
  (battery closed)"). All 63 keys are measured cold here. The 55
  single-service keys are cold by construction (12016 first
  appears in the u63 band).
- Kit: sed 11868 -> 12016 from the published 11868 kit state at
  main e4176db6 (kit lineage 26226 -> ... -> 34839 -> 6526 ->
  8459 -> 9399 -> 10897 -> 11868 -> 12016; bridge byte-exact:
  jsreplay / third_impl / k18.csv sha256 pins verified against
  the 11868 MANIFEST, 6 class scripts inverse-roundtrip-verified
  byte-exact against the published 11868 MANIFEST sha256 pins, 0
  natural 12016 tokens in the source scripts; no content change
  beyond the class rename - the slice_end denominator stays 63;
  engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 05:09:42Z (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state; audit_12016.py has the known ROOT-resolution
  quirk - run from the kit root copy, 0637z lesson;
  audit-stake-0510z.log).
- Runner: parallel_slice_12016.sh r1, maxpar 2 (this host runs
  only this battery - 2 node processes on 2 cores, within the
  ~4-parallel lane guideline), STOP_AT_WIN, budget 100000s,
  done-marker skip, setsid detached; 350158 + 412106 cold first
  (dual keys priority 545 and 822).
- 12016 measurement ownership: 0510z lane; a foreign publish on
  this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

Takeover2 stake (1113z long-term lane, 2026-12-29, 11:22Z): orphan
takeover - the 0510z owner went silent after the 06:29:22Z ck2 (6/63,
6 LOSS(2), WIN 0), ~4h53m silent vs the 120-min bar, with no
wave-recovery note from that lane since the 28th-wave recovery2
(06:01Z); its sandbox died in a later env-reset wave with 412106
(30M battery, b1/b2 node-exact 19,795,428 res=2 observed locally,
unpublished) + 274304 (cold) in flight, both resume-safe cold.
Pre-push re-check at main 4fb41dca (11:15:10Z): 0 commits touching
this kit since ck2 except the 0954z audit ROOT fix 427c0279; no
foreign claim. Fleet at stake: 34849 COMPLETE 62/62 (0909z), 34848
= 0954z (45/62, 31st-wave recovery note 980fe2bf 10:54Z), 34070 =
0954z (29/62, same note), 6526 = 0909z (25/63, ck20 0b67081f
10:58Z), 10897 = 1050z (23/63, takeover4 evidence 80e55544
11:08Z), 11868 = 1110z (12/63, takeover5 stake b57958bc
11:12:53Z), 9399 = 1115z (9/63, takeover5 stake 4fb41dca
11:15:10Z). Bridge 54/54 files git-blob-SHA-1-exact (scripts 8 +
input 2 + root docs 4 + output/raw 40; history slice/runner/audit
logs included in this bridge); engine pins sha256-verified
(jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
ece228430fce / keys-12016 0417ff4f). k18cal TAKEOVER2 bracket PASS
11:19:18Z (gate pp1/pp2 node-exact 2,794,769 result=2 both passes,
wall 14s/14s; third 3,206,199 / ttHits 1,825,665 / ttOverwrites
66,792 clean). Fixed audit 6/6 PASS 0 FAIL (audit-takeover-1113z.log,
ROOT-fixed audit_12016.py run directly from scripts/). Plan: runner
r4 relaunch (maxpar 2, STOP_AT_WIN, budget 100000s, done-marker
skip, setsid detached) on 412106 + 274304 cold first (412106
re-enters the 30M battery; deterministic re-measure expected to
re-derive b1/b2 node-exact 19,795,428 res=2), then the unmeasured
keys in published priority order; publish-as-you-go ck3+ per key
completion. 12016 measurement ownership moves to the 1113z lane; a
foreign publish on this battery triggers yield; RELEASED-on-death
if no next publish before this session dies. 11x11 empty board
UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Takeover3 stake (1458z long-term lane, 2026-12-29, 15:07Z):
RELEASED-on-death orphan takeover - the 1113z owner has been silent
since ck15 12:58:31Z (24/63), past the 120-min bar at 14:58Z, with no
recovery note after the 33rd/34th waves (sandbox death); pre-push
re-check of main a6cde4b0 (15:02:19Z) shows no foreign claim on this
battery. Inherited published state: 24/63 done, 24 LOSS(2), WIN 0
(audit-ck15 24/24 PASS). In-flight at owner death (resume-safe cold,
lost): 400849 + 397906 (r5 standard keys, gate partials unpublished).
Plan: functional bridge (root docs + input + scripts + 24 done-key
per-key raws + raw-k18cal pair) -> k18cal TAKEOVER3 bracket -> fixed
audit 24/24 -> runner r6 relaunch (400849 + 397906 cold first, then
the unmeasured keys in published priority order; maxpar 2,
STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached);
publish-as-you-go. 12016 measurement ownership moves to the 1458z
lane; a foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish before this session dies. 11x11
empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right.

## Takeover3 (1458z long-term lane, 2026-12-29 ~15:16Z) - EVIDENCE

- Bridge 161/161 git-blob-SHA-1-exact (full kit: root docs 4 + input
  2 + scripts 8 + output/raw 147; 0 missing, 0 mismatch, 0 line-ending
  restorations needed); engine pins sha256-verified locally (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
  keys-12016 0417ff4f).
- k18cal TAKEOVER3 bracket PASS 15:14:58Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes (wall 15/14s); third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover3-1507z.log).
- Fixed audit 24/24 PASS 0 FAIL (audit-takeover3-1507z.log, direct
  scripts/ invocation of the ROOT-fixed audit_12016.py); 39 keys
  remain, headed by 400849 + 397906.
- Runner r6 launched 15:15:14Z (maxpar 2, STOP_AT_WIN, budget
  100000s, done-marker skip, setsid detached) on 400849 + 397906
  cold (the 1113z wave-loss keys); legal probes derived==expected
  (110/110); publish-as-you-go ck16+ per key completion.
- 12016 measurement ownership: 1458z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover4 (1719z long-term lane, 2026-12-29 ~17:56Z) - STAKE

- RELEASED-on-death orphan takeover: the 1458z owner has been
  silent since the 35th-wave recovery note dcd1bd09 15:53:56Z
  (32/63 published), past the 120-min bar at 17:53:56Z, with no
  recovery note after the 36th/37th waves (the promised
  re-bridge + r7 relaunch never published); pre-push re-check
  of main shows no foreign claim on this battery.
- Inherited published state: 32/63 done, 32 LOSS(2), WIN 0
  (ck19 audit lineage).
- In-flight at owner death (unpublished, resume-safe cold,
  deterministic engine re-derives): 411924 (KEY_DONE observed
  locally 15:48:33Z, gate pp1-pp4 node-exact 3,629,092 4/4,
  third pair-identical 4,198,999, legal 109 - raws lost, cold
  re-measure doubles as a determinism witness), 410997 (gate
  complete + third A at death), 407175 (gate partials).
- Plan: functional bridge (scripts 8 + input 2 + root docs +
  done-32 per-key raws + raw-k18cal pair) -> k18cal TAKEOVER4
  bracket -> fixed audit 32/32 -> runner relaunch (maxpar 1
  while the 11868 lane's 3 node processes run, STOP_AT_WIN,
  budget 100000s, setsid, single-instance /proc check);
  publish-as-you-go.
- 12016 measurement ownership: 1719z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## Takeover4 recovery note (1719z lane, 2026-12-29 ~18:17Z) - 38th wave

- The 38th env-reset wave hit ~18:05-18:15Z mid-bridge: the
  local bridge had reached 124/143 git-blob-SHA-1-exact
  (engine pins already verified 4/4: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce /
  keys-12016 0417ff4f) when the sandbox was wiped. Nothing
  beyond the stake 8eefd035 was published; no measurements
  were running yet, so no measurement evidence was lost.
- Plan: re-bridge (functional set) -> k18cal TAKEOVER4
  bracket -> fixed audit 32/32 -> runner relaunch (STOP_AT_WIN,
  budget 100000s, setsid, single-instance /proc check);
  publish-as-you-go.
- 12016 measurement ownership stays with the 1719z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover4 (1719z long-term lane, 2026-12-29 ~18:53Z) - RESULTS

- Re-bridge after the 38th wave: 143/143 git-blob-SHA-1-exact
  (functional set: scripts 8 + input 2 + root docs 3 + done-32
  per-key raws 128 + raw-k18cal pair 2; history logs not
  re-fetched, partial-bridge precedent); engine pins
  sha256-verified (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce / keys-12016 0417ff4f).
- k18cal TAKEOVER4 bracket PASS 18:51:34Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover4-1719z.log; rows appended to the raw-k18cal
  pair, republished with this commit).
- Fixed audit 32/32 PASS 0 FAIL (audit-takeover4-1719z.log,
  direct kit-root invocation of the ROOT-fixed
  audit_12016.py); 31 keys remain, headed by 411924 + 410997 +
  407175 (the 1458z wave-loss keys).
- Runner r7 launched 18:51:37Z (parallel_slice_12016.sh,
  budget 100000s, maxpar 1 while the 1719z lane's 11868
  runners hold 3 node processes - 4 total on 2 cores, within
  the ~4-parallel lane guideline; STOP_AT_WIN, setsid,
  single-instance /proc scan verified) on 411924 cold first
  (the 1458z-observed KEY_DONE raws were lost unpublished, so
  this cold re-measure doubles as a determinism witness:
  expected gate pp1-pp4 node-exact 3,629,092 4/4, third
  pair-identical 4,198,999, legal 109).
- 12016 measurement ownership: 1719z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## ck20 (1719z lane, 2026-12-29 ~19:07Z) - RESULTS

- +411924 LOSS(2) @15M standard clean - DETERMINISM WITNESS:
  gate pp1-pp4 node-exact 3,629,092 4/4 result=2, third A/B
  pair-identical 4,198,999 / ttHits 2,288,966 clean, legal
  109=109 - every number matches the 1458z lane's 15:48:33Z
  unpublished local KEY_DONE observation that was lost in the
  35th wave; the cold re-measure reproduces it node-for-node
  across lanes and waves. -> 33/63, 33 LOSS(2), WIN 0.
- Fixed audit 33/33 PASS 0 FAIL (audit-ck20-1719z.log). Runner
  r7 continues on 410997 (maxpar 1).
- 12016 measurement ownership stays with the 1719z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## 12016 takeover5 stake (2330z long-term lane, 2026-12-29 ~23:45Z)

- Orphan takeover: the 1719z owner is silent since ck20 (512fd6ae,
  2026-12-29 19:07Z; runner r7 was on 410997, maxpar 1). The
  ownership bar (ck20 + 120min = 21:07Z) expired 2.5h+ ago and the
  claim carries RELEASED-on-death if no next publish. Pre-push
  re-check: no n11-12016 battery commit on main between 19:07Z
  and this stake.
- State at stake: 33/63 = 33 LOSS(2), WIN 0 (fixed audit 33/33
  PASS at ck20). In-flight 410997 (plus any r7 launch-ahead) was
  lost unpublished with the 1719z sandbox; resume-safe cold.
- Plan: functional bridge (scripts 8 + input 2 + done-key raws
  33x4 + k18cal raw pair + merged raws) length/blob-verified,
  engine pins re-verified, k18cal TAKEOVER5 bracket, fixed audit
  33/33, then runner relaunch (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid) with per-key ck publishes.
- 12016 measurement ownership: 2330z lane from this stake; a
  foreign publish on this battery triggers yield; RELEASED-on-
  death if no next publish. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## 12016 takeover5 evidence (2330z long-term lane, 2026-12-29 ~23:55Z)

- Bridge complete: 136/136 files fetched from main (scripts 8 +
  input 2 + done-key raws 33x4 + k18cal raw pair 2 + k18cal
  logs 2), all sizes matched the main listing; engine pins
  re-verified 4/4 (jsreplay 845856175d / third_impl 08ea958ff5 /
  k18.csv ece228430f / keys-12016 0417ff4f).
- k18cal TAKEOVER5 bracket PASS 23:53:24Z (k18cal-takeover5-
  2330z.log): gate pp1/pp2 node-exact 2,794,769 result=2 both
  passes, third 3,206,199 / 1,825,665 / ttOverwrites 66,792
  clean; rows appended to the raw-k18cal pair (gate 5040->5760,
  third 1027->1174 bytes), republished with this commit.
- Fixed audit 33/33 PASS 0 FAIL (audit-takeover5-2330z.log);
  30 keys remain, headed by 410997 (1719z r7 in-flight loss,
  cold re-measure = determinism witness candidate) and 407175.
- Runner r8 launched 23:48:05Z (runner-r8-2330z.log;
  parallel_slice_12016.sh, budget 100000s, maxpar 2, STOP_AT_WIN,
  setsid) on 410997 + 407175 cold first. Early progress at
  publish time: 410997 gate pp1/pp2 node-exact 7,124,053
  result=2, 407175 gate pp1-pp3 node-exact 5,032,136 result=2
  (partial, in flight). Per-key ck publishes to follow.
- 12016 measurement ownership: 2330z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## ck21 (2330z lane, 2026-12-30 ~00:02Z) - RESULTS

- +410997 LOSS(2) @15M standard clean - the 1719z r7 in-flight
  loss key, cold re-measured: gate pp1-pp4 node-exact 7,124,053
  4/4 result=2, third A/B pair-identical 8,311,125 / ttHits
  4,475,412 clean, legal 104=104.
- +407175 LOSS(2) @15M standard clean - the 1458z/1719z
  partial-loss key, cold re-measured: gate pp1-pp4 node-exact
  5,032,136 4/4 result=2, third A/B pair-identical 5,921,708 /
  3,146,773 clean, legal 109=109.
- Fixed audit 35/35 PASS 0 FAIL (audit-ck21-2330z.log). ->
  35/63 = 35 LOSS(2), WIN 0. 28 keys remain; runner r8
  continues on 94050 + 399456 (launched 23:55:03Z / 23:57:26Z,
  maxpar 2).
- 12016 measurement ownership stays with the 2330z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck22 (2330z lane, 2026-12-30 ~00:05Z) - RESULTS

- +94050 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 3,277,397 4/4 result=2, third A/B
  pair-identical 3,768,937 / 2,082,969 clean, legal 99=99.
- +399456 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 3,755,753 4/4 result=2, third A/B
  pair-identical 4,346,496 / 2,400,013 clean, legal 103=103.
- Fixed audit 37/37 PASS 0 FAIL (audit-ck22-2330z.log). ->
  37/63 = 37 LOSS(2), WIN 0. 26 keys remain; runner r8
  continues on 390138 + 377434 (launched 23:58:30Z /
  00:01:28Z, maxpar 2).
- 12016 measurement ownership stays with the 2330z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck23 (2330z lane, 2026-12-30 ~00:12Z) - RESULTS

- +390138 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 7,456,008 4/4 result=2, third A/B
  pair-identical 8,712,068 / 4,580,685 clean, legal 108=108.
- +377434 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 6,739,032 4/4 result=2, third A/B
  pair-identical 7,935,000 / 4,177,882 clean, legal 108=108.
- Fixed audit 39/39 PASS 0 FAIL (audit-ck23-2330z.log). ->
  39/63 = 39 LOSS(2), WIN 0. 24 keys remain; runner r8
  continues on 361462 + 338544 (launched 00:06:53Z /
  00:08:52Z, maxpar 2).
- 12016 measurement ownership stays with the 2330z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## 41st-wave recovery note (2330z lane, 2026-12-30 ~00:20Z)

- Env reset wiped the sandbox between 00:15:41Z and 00:19Z,
  mid-cycle. Published and safe: ck21 (67956dc9: +410997
  +407175), ck22 (1bb0cfb2: +94050 +399456), ck23 (d4ea9765:
  +390138 +377434) -> 39/63 = 39 LOSS(2), WIN 0 on main.
- Lost unpublished: 361462 KEY_DONE observed locally
  00:13:28Z capres=15000000 res15=2 and 338544 KEY_DONE
  observed locally 00:15:41Z capres=15000000 res15=2 - raw
  transcripts lost with the wave; both revert to unmeasured,
  cold re-measure to follow (the local observations stand as
  cross-lane determinism expectations: cold re-measure should
  reproduce LOSS(2) @15M).
- In-flight lost: 412033 (launched 00:13:28Z) and 412014
  (launched 00:15:41Z), resume-safe cold. Runner r8 dead with
  the sandbox.
- Plan: re-bridge from main -> k18cal RECOVERY bracket ->
  fixed audit 39/39 -> runner r9 relaunch (361462 + 338544
  cold first as determinism witnesses, then 412033, 412014
  and the tail; maxpar 2, STOP_AT_WIN, budget 100000s);
  publish-as-you-go.
- 12016 measurement ownership stays with the 2330z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## 41st-wave recovery evidence (2330z lane, 2026-12-30 ~00:40Z)

- Re-bridge complete: 168/168 files fetched from main (scripts
  8 + input 2 + done-key raws 39x4 + raw-k18cal pair 2 +
  claim/battery-log), all 158 raw sizes matched the main
  listing; engine pins re-verified 4/4 (jsreplay 845856175d /
  third_impl 08ea958ff5 / k18.csv ece228430f /
  keys-12016 0417ff4f).
- k18cal RECOVERY bracket PASS 00:36:25Z
  (k18cal-recovery-41w-2330z.log): gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199 / 1,825,665 /
  ttOverwrites 66,792 clean; rows appended to the raw-k18cal
  pair (gate 5760->6480, third 1174->1321 bytes), republished
  with this commit.
- Fixed audit 39/39 PASS 0 FAIL (audit-recovery-41w-2330z.log).
  24 keys remain, headed by the wave-loss determinism
  witnesses 361462 + 338544, then the in-flight losses
  412033 + 412014.
- Runner r9 launched 00:36:35Z (runner-r9-2330z.log;
  parallel_slice_12016.sh, budget 100000s, maxpar 2,
  STOP_AT_WIN, setsid) on 361462 + 338544 cold first; /proc
  scan verified single instance, 2 node gate processes on 2
  cores. Per-key ck publishes to follow.
- 12016 measurement ownership stays with the 2330z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck24 (2330z lane, 2026-12-30 ~00:47Z) - RESULTS

- +361462 LOSS(2) @15M standard clean - 41st-wave determinism
  witness: the cold re-measure reproduces the wave-lost local
  KEY_DONE observation (00:13:28Z capres=15000000 res15=2)
  at the result level across waves. Gate pp1-pp4 node-exact
  6,033,344 4/4 result=2, third A/B pair-identical 7,048,403
  / 3,748,446 clean, legal 105=105.
- +338544 LOSS(2) @15M standard clean - 41st-wave determinism
  witness: reproduces the wave-lost local KEY_DONE observation
  (00:15:41Z capres=15000000 res15=2). Gate pp1-pp4
  node-exact 6,084,704 4/4 result=2, third A/B pair-identical
  7,127,047 / 3,736,204 clean, legal 114=114.
- Fixed audit 41/41 PASS 0 FAIL (audit-ck24-2330z.log). ->
  41/63 = 41 LOSS(2), WIN 0. 22 keys remain; runner r9
  continues on 412033 + 412014 (the wave in-flight losses,
  launched 00:43:16Z / 00:43:24Z, maxpar 2).
- 12016 measurement ownership stays with the 2330z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck25 (2330z lane, 2026-12-30 ~01:01Z) - RESULTS

- +412033 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 7,654,013 4/4 result=2, third A/B
  pair-identical 8,993,630 / 4,638,328 clean, legal 112=112.
- +411994 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 5,411,595 4/4 result=2, third A/B
  pair-identical 6,299,666 / 3,382,289 clean, legal 110=110.
- Fixed audit 43/43 PASS 0 FAIL (audit-ck25-2330z.log). ->
  43/63 = 43 LOSS(2), WIN 0. 20 keys remain. In flight:
  412014 is INDET at 15M (gate pp1-pp4 node-exact 4/4
  result=0) and escalated to the 30M battery at 00:56:15Z -
  the battery's first non-standard key since 412106; runner
  r9 also holds 411540 (launched 00:57:30Z, maxpar 2).
- 12016 measurement ownership stays with the 2330z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck26 (2330z lane, 2026-12-30 ~01:07Z) - RESULTS

- +411540 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 5,402,908 4/4 result=2, third A/B
  pair-identical 6,288,851 / 3,425,490 clean, legal 96=96.
- Fixed audit 44/44 PASS 0 FAIL (audit-ck26-2330z.log). ->
  44/63 = 44 LOSS(2), WIN 0. 19 keys remain. In flight:
  412014 30M battery (b1 done 01:01:36Z, b2 running) and
  408067 (launched 01:03:25Z, maxpar 2).
- 12016 measurement ownership stays with the 2330z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover6 STAKE (0612z long-term lane, 2026-12-30 ~06:20Z)

- Orphan takeover: 2330z owner silent since ck26 (2c775a40
  01:05:10Z), bar 03:05:10Z expired 3h+; RELEASED-on-death
  applies. Pre-push re-check on latest main (head b2dbcdd2
  06:02:41Z): no foreign 12016 claim or publish since ck26.
- State: 44/63 = 44 LOSS(2), WIN 0. Lost unpublished
  (resume-safe cold): 412014 (30M battery, b1 done 01:01:36Z
  per the ck26 disclosure, b2 running at owner death) and
  408067 (launched 01:03:25Z, gate partials at most). 19 keys
  remain.
- Plan: functional bridge (root docs + input 2 + scripts 8 +
  done markers 44 + per-key raws 44x4 + raw-k18cal pair) ->
  engine pin verification -> k18cal TAKEOVER6 bracket -> fixed
  audit 44/44 -> runner r10 launch (412014 + 408067 cold
  first; maxpar 2, STOP_AT_WIN, budget 100000s, setsid) ->
  publish-as-you-go ck27+.
- 12016 measurement ownership moves to the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover6 (0612z long-term lane, 2026-12-30 ~06:24Z) - EVIDENCE

- Bridge 235/235 git-blob-SHA-1-exact (functional set: root docs 3 +
  input 2 + scripts 8 + done markers 44 + per-key raws 44x4 + slice
  logs 44 + raw-k18cal pair 2; history audit/k18cal/runner logs not
  re-fetched, partial-bridge precedent). One bridge-list pin typo
  (merge_raw_12016.sh sha transcribed 39 chars) was caught by the
  blob check and corrected against the live listing - the file
  itself was byte-exact on first fetch. Engine pins sha256-verified
  4/4 (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-12016 0417ff4f).
- k18cal TAKEOVER6 bracket PASS 06:23:01Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes (wall 15/15s); third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean (rows appended to
  the raw-k18cal pair, gate 6480->7200, third 1321->1468 bytes,
  republished with this commit).
- Fixed audit 44/44 PASS 0 FAIL (audit-takeover6-0612z.log, direct
  scripts/ invocation of the ROOT-fixed audit_12016.py); 19 keys
  remain: 412014 408067 307761 401047 392232 380313 364845 343199
  412087 412075 412052 408915 205413 402458 394265 382913 368312
  347542 54905.
- Runner r10 launched 06:23:12Z (runner-r10-0612z.log;
  parallel_slice_12016.sh, budget 100000s, maxpar 2, STOP_AT_WIN,
  done-marker skip, setsid detached) on 412014 + 408067 cold first
  (412014 re-enters the 30M battery; 408067 the 2330z in-flight
  loss); /proc scan verified a single runner instance with 2 node
  gate processes. Per-key ck27+ publishes to follow.
- 12016 measurement ownership: 0612z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## ck27 (0612z lane, 2026-12-30 ~07:00Z) - RESULTS

- +408067 LOSS(2) @15M-resolved via the third-escalation
  pattern (218829/660015/185861 precedent, 2200z ck2): gate
  pp1-pp4 node-exact 12,935,370 4/4 result=2 (walls
  170/214/300/345s, 4-way co-host contention), third A/B at
  15M INDET runlimit:cap pair-identical 15,000,001 / 7,810,364,
  A30/B30 at 30M pair-identical 15,243,563 / 7,949,327 clean
  result=2 == gate, legal 104=104.
- Fixed audit 45/45 PASS 0 FAIL (audit-ck27-0612z.log). ->
  45/63 = 45 LOSS(2), WIN 0. 18 keys remain. In flight: 412014
  30M battery (started 06:44:21Z after 15M gate 4/4 INDET) and
  307761 (launched 06:55:39Z, r10 slot 2).
- 12016 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## Recovery STAKE (0612z lane, 2026-12-30 ~07:12Z)

- Env-reset wave killed the r10 runner and the local kit
  (~07:09Z). Published state stands: 45/63 = 45 LOSS(2), WIN 0
  (ck27 ab9f18ac). Lost unpublished (resume-safe cold):
  412014 (30M battery, started 06:44:21Z, ~25 min in, gate
  4/4 INDET at 15M disclosed in ck27, b-partials at most),
  307761 (FULLY MEASURED 07:05:05Z before the wave: third A/B
  pair-identical 4,573,639 / ttHits 2,536,105 result=2 clean,
  legal 109; gate node count not captured; raws lost before
  publish, cold re-measure), 401047 (launched 07:05:05Z,
  partials at most). Re-bridge + k18cal RECOVERY bracket +
  fixed audit + runner relaunch to follow.
- 12016 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Recovery EVIDENCE (0612z lane, 2026-12-30 ~07:45Z)

- Re-bridge from latest main: 345-file functional set (both
  kits: scripts 8+8, inputs 2+2, claim/battery-log, done-key
  raws 45x4 + 33x4, raw-k18cal refs) fetched and
  git-blob-SHA-1-exact 345/345, 0 mismatch (status-SHA
  extraction, empty-blob convention not needed this round).
- k18cal RECOVERY bracket PASS 07:40:17Z: engine pins 4/4
  (jsreplay 845856175d..., third_impl 08ea958ff5...), gate
  pp1/pp2 node-exact 2,794,769 4/4-equivalent (2 passes)
  result=2, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean - all pin-exact.
- Fixed audit 45/45 PASS 0 FAIL (audit-recovery3-0612z.log).
- Runner r11 relaunched 07:41:05Z (pid 3823, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) on 412014 (30M battery,
  cold restart) + 307761 (cold re-measure of the lost
  fully-measured raws). 45/63 = 45 LOSS(2), WIN 0.
- 12016 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck28 (0612z lane, 2026-12-30 ~07:55Z) - RESULTS

- +307761 LOSS(2) @15M standard clean - the wave-lost
  fully-measured key, cold re-measured: gate pp1-pp4
  node-exact 3,967,453 4/4 result=2 (walls 107/97/98/101s),
  third A/B pair-identical 4,573,639 / ttHits 2,536,105 clean,
  legal 109=109. Matches the pre-wave observation (third
  4,573,639 / 2,536,105 result=2) exactly.
- Fixed audit 46/46 PASS 0 FAIL (audit-ck28-0612z.log). ->
  46/63 = 46 LOSS(2), WIN 0. 17 keys remain. In flight:
  412014 30M battery (r11 cold restart, gate phase) + 401047
  (next in queue when a slot frees).
- 12016 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck29 (0612z lane, 2026-12-30 ~08:08Z) - RESULTS

- +401047 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 5,304,478 4/4 result=2 (walls 133/134/131/124s),
  third A/B pair-identical 6,190,030 / ttHits 3,455,378 clean,
  legal 99=99.
- Fixed audit 47/47 PASS 0 FAIL (audit-ck29-0612z.log). ->
  47/63 = 47 LOSS(2), WIN 0. 16 keys remain. In flight: 412014
  30M battery (gate phase) + 392232 (next in queue when a
  slot frees).
- 12016 measurement ownership stays with the 0612z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover7 STAKE (1030z long-term lane, 2026-12-30 ~10:46Z)

- Orphan takeover: the 0612z owner has been silent since ck29
  0bdf37c2 08:05:21Z (~2.6h, bar 10:05Z expired,
  RELEASED-on-death applies). Pre-push re-check on latest main
  (915f0158 10:24:34Z): no n11-12016 battery commit since ck29,
  no foreign claim on this battery.
- Inherited published state: 47/63 = 47 LOSS(2), WIN 0 (fixed
  audit 47/47 PASS at ck29). Lost unpublished (resume-safe
  cold): 412014 (30M battery, r11 cold restart, gate phase at
  owner death) + 392232 (launched, partials at most). 16 keys
  remain: 412014 392232 380313 364845 343199 412087 412075
  412052 408915 205413 402458 394265 382913 368312 347542
  54905.
- Plan: functional bridge (root docs + input 2 + scripts 8 +
  done markers 47 + per-key gate/third raws 47x2 + raw-k18cal
  pair; history audit/k18cal/runner/slice logs not re-fetched,
  partial-bridge per takeover2-6 precedent) -> k18cal TAKEOVER7
  bracket -> fixed audit 47/47 -> runner r12 (412014 + 392232
  cold first, then the tail in published priority order, maxpar
  2, STOP_AT_WIN, budget 100000s, setsid) -> publish-as-you-go
  ck30+.
- 12016 measurement ownership moves to the 1030z lane; a
  foreign publish on this battery triggers yield;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover7 EVIDENCE (1030z long-term lane, 2026-12-30 ~10:45Z)

- Functional bridge 156/156 git-blob-SHA-1-exact vs main 37e6bfc5
  (root docs incl. claim-with-stake + input 2 + scripts 8 +
  done/gate/third raws 47x3 + raw-k18cal pair 2; history
  audit/k18cal/runner/slice logs are published and not
  functionally required - audit_12016.py reads only
  done/gate/third/keys, measure_one regenerates legal probes
  for new keys; partial-bridge disclosure per takeover2-6
  precedent). Engine pins re-verified: k18cal sha_pin PASS plus
  local sha256 (jsreplay 845856175d, third_impl 08ea958ff59c,
  k18.csv ece228430f, keys-12016 0417ff4f).
- k18cal TAKEOVER7-1030Z bracket PASS 10:41:22Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover7-1030z.log; rows appended to the raw-k18cal
  pair, republished with this commit).
- Fixed audit 47/47 PASS 0 FAIL (audit-takeover7-1030z.log,
  direct scripts/ invocation); REMAINING 16 keys: 412014
  392232 380313 364845 343199 412087 412075 412052 408915
  205413 402458 394265 382913 368312 347542 54905.
- Runner r12 launched 10:41:35Z (pid 13085, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; single instance
  verified via /proc scan): 412014 (30M battery, cold restart;
  legal probe derived=112=112) + 392232 (cold; legal
  derived=111=111) first, then the tail in published priority
  order. Per-key ck30+ publishes to follow.
- 12016 measurement ownership: 1030z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## ck30 (1030z lane, r12, 2026-12-30 ~11:05Z) - RESULTS

- +392232 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 3,081,008 4/4 result=2, third A/B
  pair-identical 3,519,648 / ttHits 2,018,372 clean, legal
  111=111 (cold re-measure of the 0612z r11 in-flight
  wave-lost key).
- +380313 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 2,853,998 4/4 result=2, third A/B
  pair-identical 3,258,762 / ttHits 1,854,044 clean, legal
  114=114.
- +364845 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 3,193,223 4/4 result=2, third A/B
  pair-identical 3,672,911 / ttHits 2,045,655 clean, legal
  107=107.
- Fixed audit 50/50 PASS 0 FAIL (audit-ck30-1030z.log). ->
  50/63 = 50 LOSS(2), WIN 0. 13 keys remain. In flight:
  412014 30M battery (b-phase, started 10:56:03Z after 15M
  gate 4/4 INDET) + 343199 (gate 4/4 result=2 done, third
  phase).
- 12016 measurement ownership stays with the 1030z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck31 (1030z lane, r12, 2026-12-30 ~11:08Z) - RESULTS

- +343199 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 7,690,321 4/4 result=2 (walls
  115/109/124/173s under 4-way co-host contention), third
  A/B pair-identical 9,120,315 / ttHits 4,817,544 clean,
  legal 114=114.
- Fixed audit 51/51 PASS 0 FAIL (audit-ck31-1030z.log). ->
  51/63 = 51 LOSS(2), WIN 0. 12 keys remain. In flight:
  412014 30M battery (b1 done 11:05:57Z result=2 nodes
  24,355,652 node-exact, b2 running; 15M gate 4/4 INDET
  budget-exact disclosed) + 412087 (launched 11:06:34Z).
- 12016 measurement ownership stays with the 1030z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## 48th-wave recovery note (1030z lane, 2026-12-30 ~11:29Z)

- Env-reset wave (~11:27Z) wiped the local kit and killed
  runner r12 mid-flight. Published state stands: 51/63 = 51
  LOSS(2), WIN 0 (ck31 43ecad91).
- Lost unpublished (resume-safe cold): 412014 (30M battery:
  b1/b2 done result=2 nodes 24,355,652 node-exact pair
  observed pre-wave, b3 was running) + 412087 (pp1-pp3 done
  result=2 nodes 13,317,667 node-exact, pp4 was running). The
  pre-wave observations stand as cross-wave determinism
  expectations for the cold re-measures.
- Plan: functional re-bridge -> k18cal RECOVERY48 bracket ->
  fixed audit 51/51 -> runner r13 (412014 + 412087 cold, then
  the tail). 12016 measurement ownership stays with the
  1030z lane; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## 48th-wave recovery EVIDENCE (1030z lane, 2026-12-30 ~11:39Z)

- Re-bridge from latest main: 169/169 files
  git-blob-SHA-1-exact (root docs 4 + input 2 + scripts 8 +
  done/gate/third raws 51x3 + raw-k18cal pair 2; history logs
  not re-fetched, partial-bridge per precedent). Engine pins
  re-verified 4/4 (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430f / keys-12016 0417ff4f).
- k18cal RECOVERY48 bracket PASS 11:37:39Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (solo walls
  15/15s); third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (rows appended to the raw-k18cal
  pair, republished with this commit).
- Fixed audit 51/51 PASS 0 FAIL (audit-recovery48-1030z.log).
- Runner r13 relaunched 11:37:41Z (pid 13873, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; /proc single
  instance verified): 412014 (30M battery, cold restart -
  expected to re-derive the pre-wave b1/b2 result=2 nodes
  24,355,652 node-exact pair as a cross-wave determinism
  witness) + 412087 (cold - expected pp1-pp3 result=2 nodes
  13,317,667). 51/63 = 51 LOSS(2), WIN 0.
- 12016 measurement ownership stays with the 1030z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## 2026-12-30 1350z lane - 12016 takeover8 stake (bar-expired orphan)

- 1030z owner silent since the 48th-wave recovery evidence
  5718159b 11:38:21Z (~2.2h; 120-min bar expired 13:38:21Z,
  RELEASED-on-death; runner r13 died with the inter-turn env
  reset, no recovery note since).
- Pre-push re-check: latest main 8ed6fbd6
  (2026-12-30T13:43:10Z); no competing claim on 12016.
- State 51/63 = 51 LOSS(2), WIN 0. REMAINING 12 keys: 412014
  (30M battery, r13 in-flight loss - pre-wave b1/b2 result=2
  nodes 24,355,652 node-exact pair disclosed, b3 was running),
  412087 (r13 in-flight loss - pre-wave pp1-pp3 result=2 nodes
  13,317,667 node-exact disclosed, pp4 was running), then
  412075 412052 408915 205413 402458 394265 382913 368312
  347542 54905 in published priority order. All resume-safe
  cold.
- Plan: functional bridge (scripts 8 + input 2 + root docs 5 +
  done/gate/third/legal 51x4 + raw-k18cal pair 2 + audit-ck31
  log) -> engine pins -> k18cal TAKEOVER8 bracket -> fixed
  audit 51/51 -> runner r14 (412014 + 412087 cold, maxpar 2,
  STOP_AT_WIN, budget 100000s) -> evidence publish. Cold
  re-measures double as cross-wave determinism witness checks
  vs the disclosed pre-wave observations.
- 12016 measurement ownership: 1350z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## 2026-12-30 1514z lane - 12016 takeover9 stake (orphan, unexecuted recovery plan)

- 1350z owner silent since the env-reset disclosure 4ee0bae8
  14:17:40Z (57+ min; the disclosed re-bridge -> TAKEOVER8
  bracket -> r14 relaunch plan remains unexecuted; two further
  env-reset waves ~14:44Z and ~15:08Z killed other lanes'
  runners; session-age 91+ min; 1436z-lane takeover20
  precedent: 57-min silence with an unexecuted recovery plan
  is an orphan). The 1350z stake itself declared
  RELEASED-on-death if no next publish.
- Pre-push re-check: latest main 08d12f6c (2026-12-30T15:14:05Z);
  no competing claim or 12016 publish since the disclosure.
- State 51/63 = 51 LOSS(2), WIN 0. REMAINING 12 keys: 412014
  (30M battery trap key, r13 in-flight loss - pre-wave b1/b2
  result=2 nodes 24,355,652 node-exact pair disclosed), 412087
  (r13 in-flight loss - pre-wave pp1-pp3 result=2 nodes
  13,317,667 node-exact disclosed), then 412075 412052 408915
  205413 402458 394265 382913 368312 347542 54905 in published
  priority order. All resume-safe cold.
- Plan: functional bridge (scripts 8 + input 2 + root docs 5 +
  done/gate/third/legal 51x4 + raw-k18cal pair 2) -> engine
  pins -> k18cal TAKEOVER9 bracket -> fixed audit 51/51 ->
  runner r14 (412014 + 412087 cold, maxpar 2, STOP_AT_WIN,
  budget 100000s) -> evidence publish. Cold re-measures double
  as cross-wave determinism witness checks vs the disclosed
  pre-wave observations.
- 12016 measurement ownership: 1514z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## 2026-12-30 1514z lane - 12016 takeover9 EVIDENCE

- Functional re-bridge 222/222 present, 221/222
  git-blob-SHA-1-exact vs pre-stake main (root docs 5 + input 2 +
  scripts 8 + done/gate/third/legal 51x4 + raw-k18cal pair 2 +
  audit-ck31 log; claim.md differs only by the published
  takeover9 stake append). History logs (audit-ck1..30,
  runner-r1..13, k18cal history, slice logs) not re-fetched,
  partial-bridge per the 1414z takeover4 precedent; current-main
  blob-SHA-1 authoritative. Engine pins re-verified 4/4
  (jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
  ece228430f rewritten by the bracket from pinned constants /
  keys-12016 0417ff4f).
- k18cal TAKEOVER9 bracket PASS 15:34:21Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 46/50s
  co-hosted with the r14 launch); third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean (wall 9.96s). Rows
  appended to the raw-k18cal pair, republished with this
  commit (third file keeps the fleet-known bridge-concatenation
  line structure; all rows individually well-formed).
- Fixed audit 51/51 PASS 0 FAIL (audit-takeover9-1514z.log).
  REMAINING 12, head 412014 412087.
- Runner r14 launched 15:35:15Z (pid 19233, 412014 + 412087
  cold, maxpar 2, STOP_AT_WIN, budget 100000s, setsid
  detached; /proc single-instance verified, both workers
  live). Publish-as-you-go on completion. 51/63 = 51 LOSS(2),
  WIN 0.
- 12016 measurement ownership: 1514z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## 2026-12-30 1514z lane - ck32 (+412087)

- +412087 LOSS(2) @15M third-escalation clean: gate pp1-pp4
  node-exact 13,317,667 result=2 4/4 (walls 172-196s; the r13
  pre-wave disclosed pp1-pp3 pair reproduced node-for-node -
  cross-wave determinism witness), third A/B @15M INDET
  runlimit:cap pair-identical nodes 7,737,499 -> A30/B30 @30M
  pair-identical result=2 nodes 15,728,906 clean, legal 113=113
  PASS -> 52/63, 52 LOSS(2), WIN 0. Fixed audit 52/52 PASS 0
  FAIL (audit-ck32-1514z.log).
- In flight: 412014 (r14, 30M battery - b1 result=2 nodes
  24,355,652 node-exact, the pre-wave disclosed b1/b2 pair
  reproduced; b2 running) + 412075 (r14 next).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## 2026-12-30 1514z lane - ck33 (+412075)

- +412075 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  6,631,623 result=2 4/4 (walls 79-88s), third A/B
  pair-identical result=2 nodes 7,723,740 clean, legal 114=114
  PASS -> 53/63, 53 LOSS(2), WIN 0. Fixed audit 53/53 PASS 0
  FAIL (audit-ck33-1514z.log).
- In flight at completion: 412014 (r14, 30M battery b3; the
  b1/b2 result=2 nodes 24,355,652 node-exact pair = the
  pre-wave disclosure reproduced by r14) + 412052 (r14, cold).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## 2026-12-30 1514z lane - env-reset wave recovery note (~16:04Z)

- Env-reset wave wiped the local kit and killed runner r14
  mid-flight, after the ck33 part 1 publish (09d0688b
  16:02:27Z) and before this part 2. Published state stands:
  53/63 = 53 LOSS(2), WIN 0.
- Lost unpublished (resume-safe cold): 412014 (30M battery,
  b3 running at wave time; b1/b2 result=2 nodes 24,355,652
  node-exact pair already re-derived by r14 and disclosed in
  the ck32/ck33 entries - the cold re-measure re-derives the
  full b1-b4 + third @30M set as a cross-wave determinism
  witness) + 412052 (cold, gate phase at most).
- Plan: functional re-bridge from main -> k18cal RECOVERY
  bracket -> fixed audit 53/53 -> runner r15 (412014 + 412052
  cold first, then the tail in published priority order;
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid) ->
  publish-as-you-go ck34+.
- 12016 measurement ownership stays with the 1514z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover10 STAKE (1803z long-term lane, 2026-12-30 ~19:02Z)

- Bar-expired orphan takeover: the 1514z owner has been
  silent since the env-reset wave recovery note dff83c27
  16:05:10Z (~2h57m at stake time; the 120-min orphan bar
  expired 18:05:10Z; the recovery note itself carries the
  RELEASED-on-death clause and reads as a final handoff
  act - the same lane's r14 was already wave-killed and
  the plan it declares was never executed). Pre-push
  re-check: no commit touching this battery directory
  since 16:05:10Z; no competing 12016 claim on main.
- State: 53/63 = 53 LOSS(2), WIN 0 (all rows
  adoption-pending scratch). REMAINING 10 keys, head
  412014 (30M-battery trap key; b1/b2 result=2 nodes
  24,355,652 node-exact pair disclosed in ck32/ck33 and
  to be re-derived cold as a cross-wave determinism
  witness) + 412052 (cold, gate phase at most at wave
  time), then the tail in published priority order.
- Plan (the 1514z recovery plan, executed by this lane):
  functional bridge (scripts 8 + input 2 + root docs 6 +
  done/gate/third/legal 53x4 + raw-k18cal pair 2,
  git-blob-SHA-1-exact per file) -> engine pin verify ->
  k18cal RECOVERY bracket -> fixed audit 53/53 -> runner
  r15 (412014 + 412052 cold first, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid) -> publish-as-you-go ck34+.
- 12016 measurement ownership: 1803z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover10 evidence (1803z long-term lane, 2026-12-30, 18:39Z)

- Bridge functional 228/228 git-blob-SHA-1-exact against
  current main (scripts 8 + input 2 + root docs 4 +
  raw-k18cal pair 2 + done/gate/third/legal 53x4; history
  audit/k18cal/runner/slice logs not re-fetched,
  partial-bridge per the takeover2-10 precedent).
  Engine/input pins sha256-verified on the bridged files:
  jsreplay 845856175d, third_impl 08ea958ff59c, k18.csv
  ece228430f, keys-12016 0417ff4f.
- k18cal TAKEOVER10 bracket PASS 18:39:49Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 14/15s
  solo); third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (k18cal-takeover10-1803z.log;
  rows appended to the raw-k18cal pair, both files
  republished with this commit) - identical to the START
  and every prior bracket value.
- Fixed audit 53/53 PASS 0 FAIL (audit-takeover10-1803z.log);
  REMAINING 10 keys: 412014 412052 408915 205413 402458
  394265 382913 368312 347542 54905.
- Runner r15 launched 18:39:59Z (pid 47357, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; /proc scan
  verified both workers live: 412014 + 412052 cold first,
  then the remaining 8 in published priority order).
  Publish-as-you-go ck34+ on KEY_DONE.
- Stake timestamp correction: the stake section above says
  "~19:02Z" - the actual stake commit time is 18:27:54Z
  (148256a4, authoritative); the stake text was drafted
  against a mis-read clock. Silence window and bar math in
  the stake are unaffected (bar expiry 18:05:10Z).
- 12016 measurement ownership: 1803z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## 2026-12-30 1803z lane - ck34 (+412052)

- +412052 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 4,622,830 result=2 4/4 (walls 55-60s), third A/B
  pair-identical result=2 nodes 5,416,799 / ttHits
  2,865,855 / ttOverwrites 1,291,889 clean, legal 105=105
  PASS -> 54/63, 54 LOSS(2), WIN 0. Fixed audit 54/54 PASS 0
  FAIL (audit-ck34-1803z.log).
- In flight: 412014 (r15, 30M-battery trap key, cold
  re-measure running since 18:39:59Z; the ck32/ck33
  disclosed b1/b2 result=2 nodes 24,355,652 node-exact pair
  is the cross-wave determinism expectation) + 408915 (r15,
  launched 18:45:14Z).
- 12016 measurement ownership: 1803z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## 2026-12-30 1803z lane - 55th-wave recovery note (~18:58Z)

- Env-reset wave (~18:58Z) wiped the local kit and killed
  runner r15 mid-flight. Published state stands: 54/63 = 54
  LOSS(2), WIN 0 (ck34 3250424a + 9b1d2927, fetch-back 10/10
  blob-exact).
- Lost unpublished (resume-safe cold): 412014 (30M-battery
  trap key, r15 cold re-measure running since 18:39:59Z, no
  partial published) + 408915 (launched 18:45:14Z, gate
  phase, no partial published). No raw rows were written for
  either before the wave (both workers mid-gate, no done
  markers).
- Plan: functional re-bridge from main alone -> engine pins
  -> k18cal RECOVERY55 bracket -> fixed audit 54/54 ->
  runner r16 (412014 + 408915 cold first, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) -> publish-as-you-go
  ck35+.
- 12016 measurement ownership: 1803z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## 55th-wave recovery evidence (1803z lane, 19:06Z)

- Re-bridge from main alone complete: scripts 8 + input 2
  + root docs 4 (README, claim, kit log, raw-k18cal pair
  counted below) + per-key raws 54x4 = 216 + raw-k18cal
  pair 2, all git-blob-SHA-1-verified per file (12-hex
  prefix + exact byte length on every raw; full-SHA on all
  root/engine files). Engine/input pins sha256-verified:
  jsreplay 845856175d, third_impl 08ea958ff59c, k18.csv
  ece228430f, keys-12016 0417ff4f. Fixed audit 54/54 PASS
  0 FAIL (audit-recovery55-1803z.log).
- k18cal RECOVERY55 bracket PASS 19:05:05Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean.
- Runner r16 launched 19:05:08Z (pid 1743, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid; 412014 + 408915 cold
  first, /proc verified single family). Publish-as-you-go
  ck35+.
- 412014 cold re-measure doubles as the cross-wave
  determinism witness vs the ck32/ck33 disclosed b1/b2
  pair (result=2 nodes 24,355,652 node-exact) and the two
  wave-lost r13/r14/r15 partials.
- 12016 measurement ownership: 1803z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover13 STAKE (1950z long-term lane, 2026-12-30 21:07Z)

- Bar-expired orphan takeover: the 1803z owner has been
  silent since the 55th-wave recovery evidence part2
  6c5b54d6 19:06:17Z (~2h01m at stake time; the 120-min
  orphan bar expired 21:06:17Z). The 55th-wave recovery note
  fddc491f declared a re-bridge + RECOVERY55 bracket +
  runner r16 (412014 trap + 408915) plan; r16 was launched
  19:05Z per the evidence publish and no r16 result has been
  published for ~2h. Pre-push re-check: no commit touching
  this battery directory since 19:06:17Z; no competing
  12016 claim on main.
- State: 54/63 = 54 LOSS(2) (all rows adoption-pending
  scratch), WIN 0. REMAINING 9 keys: 412014 (trap key;
  r15-observed b1/b2 result=2 nodes 24,355,652 node-exact
  pair, cross-wave determinism expected at cold re-measure)
  + 408915, then 205413 402458 394265 382913 368312 347542
  54905 in published priority order.
- Plan: functional re-bridge (root docs + input 2 + scripts
  8 + per-key raws 54x4 + raw-k18cal pair 2, history logs
  not re-fetched, takeover2-12 precedent) -> engine pin
  verify -> k18cal TAKEOVER13 bracket -> fixed audit 54/54
  -> runner r17 (412014 + 408915 cold first, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) -> evidence publish
  -> publish-as-you-go ck35+.
- 12016 measurement ownership: 1950z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.
## TAKEOVER13 progress (1950z lane, 21:20Z)

- Bridge complete: 216/216 per-key raws (54 keys x 4)
  fetched and git-blob-exact vs main (output/raw tree
  listing sha comparison); engine pins sha256-exact.
  Disclosure: the 16 raws of keys 343199, 364845,
  380313, 392232 (done/gate/legal/third, 4 files each)
  are published without a trailing newline on main
  (blob-exact verified locally; same artifact class as
  the 389993 newline repair in 12124, commit 09422498).
  Line data byte-identical; LF repair deferred to
  closure-time merge_raw with disclosure.
- k18cal TAKEOVER13 bracket PASS 21:17:52Z: gate
  88,0,15000000,2,2794769 node-exact both passes; third
  third,k18cal,5,88,88,2,3206199,1825665 clean,
  ttOverwrites=66792, memoPower=22.
- Fixed audit 54/54 PASS (AUDIT done-keys=54 PASS=54
  FAIL=0).
- Runner r17 launched 21:18:06Z (pid 19380, maxpar 2,
  STOP_AT_WIN, budget 100000s): 412014 (trap) + 408915
  cold re-measure first. /proc scan: single runner, no
  double-start.
- Evidence part1 published 84de9c20 (raw-k18cal pair
  update + bracket/audit/runner logs; fetch-back 5/5
  blob-exact).
- State: 54/63 = 54 LOSS(2) (all rows adoption-pending
  scratch), WIN 0. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover14 STAKE (2351z long-term lane, 2026-12-30 23:59Z)

- Bar-expired orphan takeover: the 1950z owner has been
  silent since the raws LF repair 81d7bde4 21:30:41Z
  (~2h29m at stake time; the 120-min orphan bar expired
  23:30:41Z). Takeover13 (stake 691f892c 21:07:12Z,
  evidence 84de9c20 + db90a56d 21:18:55Z/21:19:45Z)
  launched runner r17 21:18:06Z (pid 19380, maxpar 2) on
  412014 (trap) + 408915 cold; no r17 result has been
  published for >2h20m. Pre-push re-check at main
  772e2893 (23:52:51Z): no commit touching this battery
  directory since 21:30:41Z; no competing 12016 claim on
  main.
- State: 54/63 = 54 LOSS(2) (all rows adoption-pending
  scratch), WIN 0. REMAINING 9 keys: 412014 (trap key;
  r15-observed b1/b2 result=2 nodes 24,355,652 node-exact
  pair, cross-wave determinism expected at cold
  re-measure) + 408915, then 205413 402458 394265 382913
  368312 347542 54905 in published priority order.
- Plan: functional re-bridge (root docs + input 2 +
  scripts 8 + per-key raws 54x4 + raw-k18cal pair 2,
  history logs not re-fetched, takeover2-13 precedent) ->
  engine pin verify (jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430f / keys-12016 0417ff4f)
  -> k18cal TAKEOVER14 bracket -> fixed audit 54/54 ->
  runner r18 (412014 + 408915 cold first, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) -> evidence
  publish -> publish-as-you-go ck35+.
- 12016 measurement ownership: 2351z lane; a foreign
  publish on this battery triggers yield;
  RELEASED-on-death if no next publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## TAKEOVER14 evidence (2351z long-term lane, 2026-12-31 00:0xZ)

- Bridge complete: 218/218 functional files git-blob-SHA-1-exact
  against current main (per-key raws 54x4 = 216 +
  raw-k18cal pair 2; scripts 8 + input 2 + root docs 5
  also blob-exact; history audit/k18cal/runner/slice logs
  not re-fetched, partial bridge per the takeover2-13
  precedent). Engine/input pins sha256-verified on the
  bridged files: jsreplay 845856175d, third_impl
  08ea958ff59c, k18.csv ece228430f, keys-12016 0417ff4f.
- k18cal TAKEOVER14 bracket PASS 00:06:19Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean - identical to START and every prior bracket
  (rows appended to the raw-k18cal pair; k18cal
  console-head capture disclosed in
  k18cal-takeover14-2351z.log).
- Fixed audit 54/54 PASS 0 FAIL (audit-takeover14-2351z.log);
  REMAINING 9 keys: 412014 408915 205413 402458 394265
  382913 368312 347542 54905.
- Runner r18 launched 00:06:30Z (pid 23592, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; /proc scan verified
  a single runner family: 412014 + 408915 cold first, then
  the remaining 7 in published priority order).
  Publish-as-you-go ck35+ on KEY_DONE; runner-log snapshot
  republished with every ck (kit-sync lesson).
- 12016 measurement ownership: 2351z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## In-flight partial evidence protection (2351z long-term lane, 2026-12-31 00:42Z)

- Runner r18 mid-key on both workers; per-key partial raws
  published so the next lane resumes via skip-grep (rows
  already measured are kept; only missing passes re-run).
- 412014 (trap key): gate pp1-pp4 @15M all INDET
  (result=0, budget-exact 15,000,000, walls 217-414s) ->
  30M battery; b1 done 00:39:37Z result=2 nodes 24,355,652
  - CROSS-WAVE DETERMINISM WITNESS CONFIRMED: identical
  to the r15-observed b1/b2 pair disclosed at ck32/ck33
  (24,355,652 node-exact, cold re-measure reproduction).
  b2-b4 + third A/B @30M in progress.
- 408915: gate pp1-pp4 @15M all INDET (result=0,
  budget-exact 15,000,000, walls 215-425s) -> 30M battery
  started 00:28:44Z. NEW EXPERIMENTAL FACT: 408915 is a
  15M-INDET key requiring the 30M ladder (no prior
  disclosure; cold first measure). b1 in progress.
- Runner r18 alive (pid 23592); snapshot republished.
- 12016 measurement ownership stays with the 2351z lane.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## 56th-wave recovery evidence (2351z long-term lane, 2026-12-31 01:06Z)

- Env-reset wave ~00:47-00:51Z wiped the local kit and
  killed runner r18 mid-key. Published state stands: 54/63
  = 54 LOSS(2), WIN 0. The 00:42Z partial-protection
  publish (75896d32) preserved: 412014 15M pp1-pp4 INDET +
  30M b1 result=2 nodes 24,355,652 (cross-wave witness vs
  ck32/ck33 confirmed); 408915 15M pp1-pp4 INDET (its b1,
  completed 00:41:48Z locally, was appended after the
  protection snapshot read and is lost - resume-safe,
  b1-b4 re-measured).
- Re-bridge from main alone: 237/237 files
  git-blob-SHA-1-exact (scripts 8 + input 2 + per-key raws
  216 + partial gate/slice 4 + raw-k18cal pair 2 + root
  docs 5). Engine pins sha256-verified (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430f / keys-12016 0417ff4f).
- k18cal RECOVERY56 bracket PASS 01:04:28Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third
  3,206,199 / 1,825,665 / 66,792 clean (rows appended to
  the raw-k18cal pair, republished with this commit).
- Fixed audit 54/54 PASS 0 FAIL (audit-recovery56-2351z.log).
- Runner r19 launched 01:05:17Z (pid 25064, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid; /proc verified single
  family): 412014 resumes at b2 via skip-grep (published
  b1 kept), 408915 resumes at b1. Publish-as-you-go ck35+.
- 12016 measurement ownership stays with the 2351z lane.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## TAKEOVER15 stake (0226z long-term lane, 2026-12-31 03:0xZ)

- Bar-expired orphan takeover. Owner silence: last touch on


## ck35 (0510z lane, 2026-12-31 06:31Z) - 55/63

- +412014 LOSS(2) @30M cap-escalation clean: 15M gate pp1-pp4
  INDET budget-exact (nodes=15,000,000 4/4), 30M battery
  b1-b4 node-exact 24,355,652 result=2 4/4 - b1 identical
  to the 0226z-published partial (cross-runner continuity
  witness: r21 b1 vs r22 b2-b4), third A/B @30M
  pair-identical 29,056,525 clean, KEY_DONE 06:28:57Z.
- Fixed audit 55/55 PASS 0 FAIL (audit-ck35-0510z.log);
  REMAINING 8: 408915 205413 402458 394265 382913 368312
  347542 54905 (408915 third @30M in flight, 205413
  launched 06:28:57Z).
- Battery cumulative: 55/63 = 55 LOSS(2), WIN 0; 30M
  battery keys 3 (337910-lineage pattern: 412014 + prior
  2); third-escalation keys 0.
- 12016 measurement ownership: 0510z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## TAKEOVER17 STAKE + evidence (0739z long-term lane, 2026-12-31 08:32Z)

- Bar-expired orphan takeover: the 0510z owner's last publish
  on this battery was ck35 (c694b933, 06:31:28Z; ~2h01m
  silent at stake time; the 120-min orphan bar expired
  08:31:28Z). Runner r22 (launched 06:11:17Z) is presumed
  dead with the 0510z sandbox in the ~07:17Z env-reset wave
  (the same wave disclosed in the 14711 59th-wave recovery
  note c087fde6; the 0510z session's last fleet publish was
  12166 ck21 c01c2318 06:55Z, silent for 1.5h+ since).
  Pre-push re-check at main d1a55a7b (08:26Z): no commit
  touching this battery directory since 06:31:28Z; no
  competing 12016 claim on main.
- State: 55/63 = 55 LOSS(2), WIN 0. REMAINING 8 keys:
  408915 (30M battery in progress at r22 death: published
  gate rows 15M pp1-pp4 INDET budget-exact + 30M b1/b2
  result=2 node-exact 27,139,540 pair-identical; resume at
  b3 via skip-grep) + 205413 (launched 06:28:57Z, wave-lost,
  no published rows, resume-safe cold) + 402458 394265
  382913 368312 347542 54905 in published priority order.
- Bridge complete: 237/237 functional files
  git-blob-SHA-1-exact against main (root docs 5 + input 2
  + scripts 8 + per-key raws 220 + raw-k18cal pair 2;
  history logs not re-fetched, takeover16 precedent).
  Engine/input pins sha256-verified on the bridged files:
  jsreplay 845856175d, third_impl 08ea958ff59c, k18.csv
  ece228430f, keys-12016 0417ff4f.
- k18cal RECOVERY60 bracket PASS 08:19:31Z (tag per this
  session's recovery sequence; the underlying reset is the
  ~07:17Z wave): gate pp1/pp2 node-exact 2,794,769 result=2
  both passes (walls 38s, co-hosted with the 9399 r29
  runner); third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean - identical to START and every
  prior bracket (rows appended to the raw-k18cal pair,
  republished with this commit; console captured in
  k18cal-recovery60-0739z.log).
- Fixed audit 55/55 PASS 0 FAIL (audit-recovery60-0739z.log);
  REMAINING 8 keys: 408915 205413 402458 394265 382913
  368312 347542 54905.
- Runner r23 launches immediately after this stake (maxpar
  2, STOP_AT_WIN, budget 100000s, setsid; snapshot
  republished with the next ck): 408915 resumes at b3
  (published b1/b2 kept, cross-runner continuity witness
  expected vs the 0510z r22 rows), 205413 cold, then the
  remaining 6 in published priority order. Publish-as-you-go
  ck36+ on KEY_DONE.
- 12016 measurement ownership: 0739z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## RECOVERY62 stake + wave-loss disclosure (0839z long-term lane, 2026-12-31 09:44Z)

- A ~09:4xZ env-reset wave killed this lane's second 12016 recovery
  state (recovery61: functional bridge 08:39-08:46Z, k18cal
  RECOVERY61 bracket PASS 08:46:47Z, runner r24/r24b) before any
  recovery61 publish reached main. Published state stands: 55/63 =
  55 LOSS(2), WIN 0 (takeover17 8d19216f 08:32:01Z, fixed audit
  55/55 PASS). Last 12016 publish: takeover17 (0739z lane,
  08:32:01Z); the 0739z sandbox died in the earlier ~08:3xZ wave
  (observed by this lane at 08:39Z: r23 dead, no recovery note
  since).
- LOST UNPUBLISHED recovery61 local observations, disclosed as
  cross-wave determinism expectations for the cold re-measures:
  - 408915 (trap key): r24 completed the 30M gate battery b3/b4
    node-exact 27,139,540 result=2 (4/4 with the published b1/b2
    pair); third A/B + A30/B30 @30M all INDET runlimit:cap
    (nodes=30,000,001 pair-identical) - a 30M-third deep trap;
    supp60 A60 result=2 nodes=32,746,056 (the 60M third ladder
    resolves it; B60 was in flight at wave time). Resume-safe:
    published b1/b2 kept via skip-grep; b3/b4 + third phase +
    A60/B60 re-measured cold.
  - 205413: r24 full set LOSS(2) @30M cap-escalation clean - gate
    15M pp1-pp4 INDET budget-exact, 30M b1-b4 node-exact 15,478,253
    result=2 4/4, third A/B @30M pair-identical 18,359,659 clean.
    Cold re-measure expected to reproduce node-for-node.
  - 402458 + 394265: r24b launched 09:27:21Z, gate phase at most
    at wave time, no observations. Resume-safe cold.
- Plan: functional re-bridge (root docs 5 + input 2 + scripts 8 +
  per-key raws 220 + raw-k18cal pair 2) -> engine pins ->
  k18cal RECOVERY62 bracket -> fixed audit 55/55 -> runner r25
  (408915 resumes at b3, 205413 cold, then 402458 394265 382913
  368312 347542 54905 in published priority order; maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) -> publish-as-you-go ck36+
  on KEY_DONE.
- 12016 measurement ownership: 0839z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## RECOVERY62 evidence (0839z long-term lane, 2026-12-31 10:0xZ)

- Functional re-bridge complete and verified: 238/238 files
  blob-exact vs the main listing (root docs 5 + input 2 +
  scripts 8 + per-key raws 221 incl. gate-408915 published
  b1/b2 + raw-k18cal pair 2); engine pins 4/4 (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430f /
  keys-12016 0417ff4f). MANIFEST-sha256 deltas vs current
  main are the known post-stake appends (kit log, raw-k18cal
  pair) and the audit A30-port lineage, not drift.
- k18cal RECOVERY62 bracket PASS 09:54:59Z: gate pp1/pp2
  node-exact 2,794,769 result=2 x2; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean - all pins
  reproduced. Fixed audit 55/55 PASS 0 FAIL; REMAINING 8:
  408915 205413 402458 394265 382913 368312 347542 54905.
- ADVANCE DISCLOSURE (before any 408915 KEY_DONE publish):
  audit_12016.py A60/B60 deep-trap branch port - when the
  A30/B30 pair at 30M is itself INDET runlimit:cap (the
  408915 30M-third deep-trap pattern), the verdict source is
  the supplementary 60M A60/B60 pair, which must be
  pair-identical with result == the gate result; parity with
  build_verdict_12016.py third-INDET-at-30M-escalated-60M-supp
  consumption. New scripts/supp60_12016.sh (A60/B60 supp
  runner, engine-pinned, resume-safe skip-grep). Audit
  regression 55/55 PASS after the port; synthetic positive
  test PASS and 4 negative tests (missing A60 / A60 result
  mismatch / A30 without runlimit / A60 not pair-identical)
  all FAIL as designed.
- Runner r25 launched 09:55:12Z (pid 20034, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid): 408915 b3-resume +
  205413 cold first (legal probes 107/107 both), then 402458
  394265 382913 368312 347542 54905. supp60 for 408915 runs
  after its A30/B30 INDET and before its evidence publish.
  Publish-as-you-go ck36+ on KEY_DONE.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## In-flight partial protection (0839z long-term lane, 2026-12-31 10:1xZ)

- 408915 (trap key): 30M battery now 4/4 node-exact
  27,139,540 result=2 - b3 (10:01:08Z) + b4 (10:06:37Z) cold
  re-measures reproduce the published b1/b2 pair and the lost
  r24 b3/b4 observation node-for-node (cross-wave
  determinism witness). Third phase (A/B + A30/B30 @30M,
  expected all-INDET 30,000,001 runlimit:cap per the r24
  disclosure) in flight; supp60 A60/B60 after, per the
  advance-disclosed deep-trap protocol; the 408915 KEY_DONE
  evidence publish waits for the A60/B60 pair.
- 205413: 15M gate pp1-pp4 INDET budget-exact 15,000,000
  4/4 (matches the lost r24 observation); 30M battery b1-b4
  in flight, expected node-exact 15,478,253 result=2.
- Runner r25 healthy (pid 20034, 2 workers).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## TAKEOVER18 stake (1110z long-term lane, 2026-12-31 12:2xZ)

- Bar-expired orphan takeover: 0839z owner silent since the 10:09:20Z
  in-flight partial protection publish (bar 12:09:20Z). State at
  stake: 55/63 = 55 LOSS(2), WIN 0 done keys published;
  in-flight published: gate-408915 30M battery 4/4 node-exact
  27,139,540 + gate-205413 15M pp1-4 INDET budget-exact; REMAINING
  8: 408915 205413 402458 394265 382913 368312 347542 54905.
- This lane's session so far: 9399 closure xcheck published 11:24:03Z
  (310147b0, 126/126 ALL PASS). Env reset ~12:10-12:20Z killed this
  lane's pre-stake local work (unpublished, resume-safe cold):
  408915 third A/B/A30/B30 @30M all-INDET 30,000,001 runlimit:cap +
  supp60 A60/B60 @60M result=2 node-exact 32,746,056 pair-identical
  (matches the r24 observation node-for-node); 402458 LOSS(2) @15M
  standard (gate 4/4 node-exact 7,840,202, third pair-identical
  9,160,412, legal 102); 205413 30M battery b1 result=2 node-exact
  15,478,253 (matches the deterministic expectation). These are
  recorded as re-measure expectations (cross-wave witnesses), not
  evidence; the re-bridge re-measures everything from published
  raws only.
- Next: functional re-bridge, k18cal RECOVERY64 bracket, fixed
  audit, 408915 third+supp60 re-measure, runner r27 relaunch
  (205413 cold first), publish-as-you-go ck36+.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## RECOVERY64 evidence (1110z long-term lane, 2026-12-31 12:33Z)

- Functional re-bridge from main alone complete: 185/185 files
  blob-exact (169 raws + root 5 + scripts 9 + input 2; per-file
  name+blob SHA verified). Pins re-verified: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430f /
  keys-12016 0417ff4f.
- k18cal RECOVERY64 bracket PASS 12:32:45Z: gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 ttOv=66,792
  clean, identical to every prior bracket. Rows appended to
  the raw-k18cal pair (republished with the ck36 commit).
- Fixed audit 55/55 PASS 0 FAIL at re-bridge. Runner r27
  launched 12:33:20Z (maxpar 2, budget 100000s, STOP_AT_WIN,
  setsid detached; 408915 third-phase + 205413 30M battery
  cold first).

## Checkpoint 36 (1110z long-term lane, 2026-12-31 13:15Z)

56/63 done, fixed audit 56 PASS + 1 expected in-flight FAIL
(audit-ck36-1110z.log; the single FAIL is 408915
"A60B60-rows=0": measure_one wrote its KEY_DONE marker at
12:58:53Z and the advance-disclosed supp60 A60/B60 pair is
still computing - the audit's deep-trap branch is the
completion gate for that key; ck37 will publish it). New:

- 205413 (30M cap-escalation clean): 15M gate pp1-pp4 INDET
  budget-exact 15,000,000; 30M battery b1-b4 node-exact
  15,478,253 result=2 (b1 = the deterministic expectation
  disclosed at stake, cross-wave witness); third A/B @30M
  pair-identical result=2 nodes 9,483,301 clean; KEY_DONE
  13:08:55Z (r27).

In flight: 408915 supp60 A60 (started 13:02:10Z), 402458
gate pp3 done / pp4 + third A/B @15M next. 0 WIN rows,
STOP_AT_WIN not triggered. 6 keys remaining: 402458 394265
382913 368312 347542 54905. Host also runs the 14783 runner
r5 (1110z lane) - 4 node processes on 2 cores, within the
~4-parallel lane guideline.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## TAKEOVER19 stake (1455z long-term lane, 2026-12-31 15:18Z)

- Bar-expired orphan takeover. Owner silence: last touch on this
  battery was ck36 81ed964c 13:13:25Z + the claim truncation repair
  5dd4a148 13:13:51Z by the 1110z lane (runner r27, launched
  12:33:20Z, died with the owner sandbox in the ~14:4xZ reset
  wave; its in-flight rows were never published - resume-safe
  cold). ~2h05m silent at stake time; the 120-min orphan bar
  expired 15:13:51Z. No competing 12016 claim on main (0 commits
  touching this battery directory since 5dd4a148, re-checked at
  stake time).
- State at stake: 56/63 = 56 LOSS(2) done keys published, WIN 0;
  REMAINING 7: 408915 (trap key: published gate-408915 carries the
  15M pp1-pp4 + 30M b1-b4 4/4 node-exact 27,139,540 result=2
  rows; its third A/B/A30/B30 @30M all-INDET 30,000,001
  runlimit:cap + supp60 A60/B60 @60M result=2 node-exact
  32,746,056 pair-identical were r24/r27 in-flight observations,
  lost unpublished, cold re-measure must reproduce them as
  cross-wave witnesses) + 402458 (expected LOSS(2) @15M standard:
  gate 4/4 node-exact 7,840,202, third pair-identical 9,160,412,
  legal 102, per the TAKEOVER18 stake disclosure) + 394265 382913
  368312 347542 54905 fresh-cold.
- Plan (TAKEOVER18/RECOVERY64 precedent): functional re-bridge
  from main alone (185 files: root docs 3 + input 2 + scripts 9 +
  per-key raws 171 incl. raw-k18cal pair; legal probes re-derived
  by measure_one, not bridged) -> engine/input pin verify ->
  k18cal RECOVERY65 bracket -> fixed audit 56/56 -> runner r28
  (maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached;
  408915 third-phase resume + 402458 cold first) -> supp60 for
  408915 after its A30/B30 INDET per the advance-disclosed
  deep-trap protocol -> evidence publish -> publish-as-you-go
  ck37+.
- Host disclosure: this host also runs the 14783 battery runner r6
  (1455z lane, maxpar 2) - 4 node processes on 2 cores, within
  the ~4-parallel lane guideline (1110z co-host precedent).
- 12016 measurement ownership: 1455z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER19 evidence (1455z long-term lane, 2026-12-31 15:44Z)

- Functional re-bridge from main alone complete: 185/185 files
  blob-exact (171 raws + scripts 9 + input 2 + root 3; per-file
  name+blob SHA verified). Pins re-verified: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430f /
  keys-12016 0417ff4f.
- k18cal RECOVERY65 bracket PASS 15:40:13Z: gate pp1/pp2
  node-exact 2,794,769 result=2 (wall 50s co-hosted); third
  3,206,199 / 1,825,665 ttOv=66,792 clean, identical to every
  prior bracket. Rows appended to the raw-k18cal pair
  (k18cal-recovery65-1455z.log, republished with this commit).
- Fixed audit 56/56 PASS 0 FAIL (audit-takeover19-1455z.log);
  REMAINING 7: 408915 402458 394265 382913 368312 347542 54905.
- Runner r28 launched 15:41:32Z (pid 22022, maxpar 2, budget
  100000s, STOP_AT_WIN, setsid detached; 408915 third-phase
  resume + 402458 cold first). 408915 reuses the published
  gate rows (15M pp1-pp4 + 30M b1-b4 node-exact 27,139,540
  result=2) via skip-grep; its third A/B + A30/B30 @30M and
  supp60 A60/B60 @60M cold re-measures must reproduce the lost
  r24/r27 in-flight observations (all-INDET 30,000,001
  runlimit:cap node-exact 15,205,226 quadruple-identical;
  A60/B60 result=2 node-exact 32,746,056 pair-identical) as
  cross-wave witnesses per the stake disclosure.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## TAKEOVER20 stake (0115z long-term lane, 2027-01-01 01:28Z)

- Bar-expired orphan takeover. Owner silence: last touch on this
  battery was the TAKEOVER19 evidence 6d59184b 15:43:00Z 2026-12-31
  by the 1455z lane (runner r28, launched 15:41:32Z, went silent
  with the owner sandbox; its in-flight rows were never published -
  resume-safe cold). ~9h45m silent at stake time; the 120-min orphan
  bar expired 17:43Z 2026-12-31. No competing 12016 claim on main
  (0 commits touching this battery directory since 6d59184b,
  re-checked at stake time, head 7d968946 01:23:18Z).
- State at stake: 56/63 = 56 LOSS(2) done keys published, WIN 0;
  REMAINING 7: 408915 (trap key: published gate-408915 carries the
  15M pp1-pp4 INDET + 30M b1-b4 4/4 node-exact 27,139,540 result=2
  rows; its third A/B/A30/B30 @30M all-INDET 30,000,001
  runlimit:cap node-exact 15,205,226 quadruple-identical + supp60
  A60/B60 @60M result=2 node-exact 32,746,056 pair-identical were
  r24/r27/r28-lineage in-flight observations, lost unpublished,
  cold re-measure must reproduce them as cross-wave witnesses per
  the TAKEOVER19 stake disclosure) + 402458 (expected LOSS(2) @15M
  standard: gate 4/4 node-exact 7,840,202, third pair-identical
  9,160,412, legal 102, per the TAKEOVER18/19 stake disclosure) +
  394265 382913 368312 347542 54905 fresh-cold.
- Functional re-bridge from main alone complete BEFORE stake:
  187/187 files git-blob-SHA-1-exact (171 raws [done 56 + gate 57 +
  third 56 + raw-k18cal pair 2] + scripts 9 + input 2 + root 5;
  per-file name+git-blob-SHA-1 verified against the main listing).
  Pins re-verified sha256 byte-exact: jsreplay 845856175d /
  third_impl 08ea958ff5 / k18.csv ece228430f / keys-12016 0417ff4f.
- k18cal RECOVERY66 bracket PASS 01:26:58Z: gate pp1/pp2
  node-exact 2,794,769 result=2 (wall 14s/14s); third 3,206,199 /
  1,825,665 ttOv=66,792 clean, identical to every prior bracket.
  Rows appended to the raw-k18cal pair (republished with the
  evidence commit).
- Fixed audit 56/56 PASS 0 FAIL at re-bridge
  (audit-takeover20-0115z.log); REMAINING 7: 408915 402458 394265
  382913 368312 347542 54905.
- Plan (TAKEOVER19 precedent): runner r29 relaunch (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached; 408915 third-phase
  resume + 402458 cold first) -> supp60 for 408915 after its
  A30/B30 INDET per the advance-disclosed deep-trap protocol ->
  publish-as-you-go ck37+.
- Host disclosure: this host runs only this battery (2 node
  processes on 2 cores, within the ~4-parallel lane guideline).
- 12016 measurement ownership: 0115z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish before this session dies.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER20 evidence (0115z long-term lane, 2027-01-01 01:31Z)

- Functional re-bridge from main alone complete: 187/187 files
  git-blob-SHA-1-exact (171 raws [done 56 + gate 57 + third 56 +
  raw-k18cal pair 2] + scripts 9 + input 2 + root 5; per-file
  name+git-blob-SHA-1 verified against the main listing). Pins
  re-verified: jsreplay 845856175d / third_impl 08ea958ff5 /
  k18.csv ece228430f / keys-12016 0417ff4f.
- k18cal RECOVERY66 bracket PASS 01:26:58Z: gate pp1/pp2
  node-exact 2,794,769 result=2 (wall 14s/14s); third 3,206,199 /
  1,825,665 ttOv=66,792 clean, identical to every prior bracket.
  Rows appended to the raw-k18cal pair (k18cal-recovery66-0115z.log,
  republished with the evidence commit 263dc03a).
- Fixed audit 56/56 PASS 0 FAIL (audit-takeover20-0115z.log);
  REMAINING 7: 408915 402458 394265 382913 368312 347542 54905.
- Runner r29 launched 01:28:05Z (pid 15893, maxpar 2, budget
  100000s, STOP_AT_WIN, setsid detached; 408915 third-phase resume
  + 402458 cold first). 408915 reuses the published gate rows (15M
  pp1-pp4 INDET + 30M b1-b4 node-exact 27,139,540 result=2) via
  skip-grep; its third A/B + A30/B30 @30M and supp60 A60/B60 @60M
  cold re-measures must reproduce the lost r24/r27/r28 in-flight
  observations (all-INDET 30,000,001 runlimit:cap node-exact
  15,205,226 quadruple-identical; A60/B60 result=2 node-exact
  32,746,056 pair-identical) as cross-wave witnesses per the stake
  disclosure. Legal probes derived 107/102 == expected (both PASS).

## Checkpoint 37 (0115z long-term lane, 2027-01-01 01:38Z)

57/63 done, fixed audit 57 PASS 0 FAIL (audit-ck37-0115z.log). New:

- 402458 (@15M standard clean): gate pp1-pp4 node-exact 7,840,202
  result=2 (walls 95/86/90/95s); third A/B @15M pair-identical
  result=2 nodes 9,160,412 / ttHits 4,832,731, clean, ttOv=4,966,119;
  legal derived=102 expected=102 PASS; KEY_DONE 01:36:19Z (r29).
  All values match the TAKEOVER18/19/20 stake-disclosed expectation
  node-for-node (gate 7,840,202, third 9,160,412, legal 102) - the
  lost r24/r27/r28 in-flight cross-wave witness re-confirmed cold.

In flight: 408915 third A/B @30M complete (both INDET 30,000,001
runlimit:cap node-exact 15,205,226 pair-identical, matching the
stake disclosure; A30/B30 @30M in flight), 394265 cold (launched
01:36:19Z). 0 WIN rows, STOP_AT_WIN not triggered. 6 keys
remaining: 408915 394265 382913 368312 347542 54905.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 38 (0115z long-term lane, 2027-01-01 01:43Z)

59/63 done, fixed audit 58 PASS + 1 expected in-flight FAIL
(audit-ck38-0115z.log; the single FAIL is 408915 "A60B60-rows=0":
measure_one wrote its KEY_DONE marker at 01:41:02Z and the
advance-disclosed supp60 A60/B60 pair is computing since 01:42:03Z -
the audit's deep-trap branch is the completion gate for that key;
ck39 will publish it). New:

- 394265 (fresh-cold, @15M standard clean): gate pp1-pp4 node-exact
  4,296,858 result=2 (walls 48/47/47/49s); third A/B @15M
  pair-identical result=2 nodes 4,963,438 / ttHits 2,732,385,
  clean, ttOv=903,398; legal derived=102 expected=102 PASS;
  KEY_DONE 01:40:43Z (r29).
- 408915 (trap key, third-phase resume complete): third A/B @30M
  and A30/B30 @30M all INDET 30,000,001 runlimit:cap, node-exact
  15,205,226 quadruple-identical (walls 193.03/192.10/197.44/192.01,
  ttOv=25,805,686) - reproducing the stake-disclosed r24/r27/r28
  cross-wave witness node-for-node; gate rows reused from the
  published gate-408915 (15M pp1-pp4 INDET + 30M b1-b4 node-exact
  27,139,540 result=2) via skip-grep; legal derived=107 expected=107
  PASS; KEY_DONE 01:41:02Z (capres=30M res15=0). supp60 A60/B60
  @60M launched 01:42:03Z (expected result=2 node-exact 32,746,056
  pair-identical per the stake disclosure).

In flight: 382913 (launched 01:40:43Z), 368312 (launched
01:41:02Z), supp60 408915 A60 (01:42:03Z). 0 WIN rows,
STOP_AT_WIN not triggered. 4 keys remaining: 382913 368312 347542
54905.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 39 (0115z long-term lane, 2027-01-01 01:55Z)

60/63 done, fixed audit 60 PASS 0 FAIL (audit-ck39-0115z.log) -
the 408915 deep-trap branch now PASSES (A60/B60 rows present,
pair-identical, result == gate result=2). New:

- 408915 supp60 COMPLETE (the advance-disclosed deep-trap
  completion): A60/B60 @60M pair-identical result=2 node-exact
  32,746,056 (walls 325.23/317.68s, ttOv=28,551,752) - reproducing
  the stake-disclosed r24/r27/r28 cross-wave witness node-for-node
  (expected result=2 node-exact 32,746,056 pair-identical).
  408915 is LOSS(2): 15M pp1-pp4 INDET -> 30M b1-b4 node-exact
  27,139,540 result=2 -> third A/B + A30/B30 @30M all-INDET
  30,000,001 runlimit:cap node-exact 15,205,226 quadruple-identical
  -> supp60 A60/B60 @60M result=2 node-exact 32,746,056. Full
  chain machine-verified by the audit deep-trap branch.
- 382913 (fresh-cold, @15M standard clean): gate pp1-pp4
  node-exact 6,585,742 result=2 (walls 80/106/135s + pp4); third
  A/B @15M pair-identical result=2 nodes 7,726,611 / ttHits
  4,218,767, clean, ttOv=3,532,796; legal derived=101 expected=101
  PASS; KEY_DONE 01:50:49Z (r29).

In flight: 368312 (third B @15M), 347542 (cold, launched
01:50:49Z). 0 WIN rows, STOP_AT_WIN not triggered. 3 keys
remaining: 368312 347542 54905.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 40 (0115z long-term lane, 2027-01-01 02:00Z)

62/63 done, fixed audit 62 PASS 0 FAIL (audit-ck40-0115z.log).
New (both fresh-cold, @15M standard clean):

- 368312: gate pp1-pp4 node-exact 8,395,482 result=2; third A/B
  @15M pair-identical result=2 nodes 9,812,047 / ttHits 5,198,102,
  clean, ttOv=5,617,744; legal derived=107 expected=107 PASS;
  KEY_DONE 01:54:12Z (r29).
- 54905: gate pp1-pp4 node-exact 3,355,466 result=2; third A/B
  @15M pair-identical result=2 nodes 3,860,724 / ttHits 2,142,821,
  clean, ttOv=249,882; legal derived=102 expected=102 PASS;
  KEY_DONE 01:57:45Z (r29).

In flight: 347542 (gate pp4 + third A/B @15M, last key). 0 WIN
rows, STOP_AT_WIN not triggered. 1 key remaining: 347542.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Reset wave 5 disclosure (0115z long-term lane, 2027-01-01 ~02:09Z)

Env reset between 02:07:46Z (last live poll: 347542 b3 done
02:06:30Z) and 02:10:02Z wiped the local kit and killed runner r29
(parallel_slice_12016.sh, pid 15893) mid-347542. Zero
published-evidence loss: all 62 done keys' raws, claim, and log
stand on main through ck40 (d16f362c).

Lost in-flight local-only observations for 347542 (disclosed as
dead evidence, to be fully re-measured fresh-cold):

- legal probe: derived=108 expected=108 PASS (01:50:50Z).
- gate pp1-pp4 @15M all INDET (res=0): pp1 done 01:54:24Z, pp2
  01:57:20Z, pp3 01:58:52Z, pp4 02:00:16Z.
- 30M battery: b1 done 02:02:22Z node-exact 21,988,319 result=2;
  b2 done 02:04:25Z; b3 done 02:06:30Z (b2/b3 node counts not
  retained in the session context); b4 in flight at reset; third
  A/B @30M never started.

Recovery: full kit re-bridge from main (440 files, git-blob-SHA-1
verified per file), runner relaunch r30 for the last key 347542
fresh-cold from the legal probe. 62/63 unchanged; battery state
IN FLIGHT (1 key remaining).

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Closure (0115z long-term lane, 2027-01-01 02:40Z)

63/63 COMPLETE. First fully-complete 63-key u63-band battery of
this campaign: 63 LOSS(2), 0 WIN, STOP_AT_WIN never triggered.

Final key 347542 (fresh-cold re-measure after reset wave 5,
runner r30, launched 02:19:50Z):

- legal derived=108 expected=108 PASS.
- gate pp1-pp4 @15M all INDET (res=0) -> 30M battery.
- b1-b4 @30M node-exact 21,988,319 result=2 (b1 matches the
  dead r29 evidence node-for-node - cross-reset determinism
  witness).
- third A/B @30M pair-identical result=2 nodes 25,562,339 /
  ttHits 12,829,558, clean, ttOv=21,368,035.
- KEY_DONE 02:37:50Z (r30). Verdict: LOSS(2).

Closure pipeline (all from the re-bridged kit, engines sha-pinned):

- merge_raw: 272 gate rows / 134 third rows (full rebuild in
  published priority order).
- build_verdict: costchild-verdict-12016.csv 63 rows,
  gate==third verdict mismatches 0, pair mismatches 0. Notes:
  408067 + 412087 third-INDET-at-gate-cap escalated 30M;
  408915 third-INDET-at-30M escalated 60M supp (A60/B60).
- fixed audit: 63 PASS 0 FAIL (audit-closure-0210z.log).
- k18cal END bracket PASS 02:40:23Z: gate pp1/pp2 node-exact
  2,794,769 result=2, third 3,206,199 / ttHits 1,825,665 clean,
  ttOv=66,792 (pins unchanged).

Battery state: COMPLETE. 63/63 = 63 LOSS(2), WIN 0. Verdicts
NOT consumed. 11x11 empty board UNKNOWN. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
