claim (1455z): class-34812 battery - u62-band viable_rank 208 =
34812@62 from-scratch battery.

- Queue state at stake: rank 208 = 34812@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {30541 34138 34812 34848 34849},
  dual_service_keys 4, dual_with_claimed 1). Rank 190 = 24707
  CLOSED (0215z, terminal 7/62, WIN child 773819); 191 = 26226
  CLOSED (0305z, 8f4b65a3, WIN child 561426); 192 = 26881
  CLOSED (0305z, 2e458c48, WIN child 556254); 194 = 26781 in
  flight by the 1130z lane (ck16 32/62 at 13:17:04Z); 196 =
  29204 CLOSED (0305z, 971f4b93, WIN child 495269); 197 =
  29762 in flight by the 1345z takeover lineage (16/62,
  takeover3 stake, runner in flight); 198 = 29951 CLOSED
  (0600z, closure 1fbccee6 + supp-60 addendum 2f879817,
  STOP_AT_WIN terminal 3/62, WIN child 892850); 200 = 30316
  CLOSED (0600z, closure b25f841f, STOP_AT_WIN terminal 3/62,
  WIN children 900125/896783); 201 = 30541 in flight by the
  1130z recovery lane (16/62 at 13:12:01Z); 204 = 32518 in
  flight by the 1245z takeover lane (4/62); 205 = 33069 in
  flight by the 1345z takeover lineage (18/62, takeover3
  stake, runner in flight); 206 = 33779 in flight by the 1245z
  lane (10/62); 207 = 34070 in flight by the 1345z lineage
  (ck5 10/62 at 15:15:50Z, runner r2); ranks 193/195/199/202/
  203 NOT staked - citation-closable (26779 via 816226,
  29201 via 547154, 30158 via 529373, 30613 via 556418, 31765
  via 901588+923944, left for chain-owner citation adjudication
  per the 2045z consume-the-registry recommendation); ranks
  209-211 (34848/34839/34849) unclaimed. No 34812 claim,
  experiment directory or battery commit existed at the
  pre-push re-check (code search "34812" - only prestage keys
  file, queue CSV, other kits' claims and log mentions; commit
  search 0 stake hits).
- Keys: 62 keys from the 2045z prestage keys-34812.txt (sha256
  ab5e7c19d00d21687542f0ac4e6ea0eee765189be903f52de225e86c05b
  42e1d, the prestage pin, verified on fetch byte-exact),
  legal mean 107.387 (min 86 max 115), 0 dup s5_index, 0 dup
  key, 0 winchild (registry cross-check: 0 hits vs the 0900z
  published-winchild-registry.csv 80 unique WIN kids, vs the
  post-registry closure WIN kids 532507/562542/556418/562551/
  529355/556378/556254/561426/495269/773819/892850/900125/
  896783/529373/546740/554782, and vs the children-u62.csv
  is_1500z_winchild_key flag: 0 flagged; queue row certifies
  0 winchild).
- Serves-closure {30541 34138 34812 34848 34849}:
  dual_service_keys 4 per the queue row. Dual key identities
  CONFIRMED at stake via children-u62.csv (the 0900z
  measure-order-validation kit input, git blob
  102d34da47e23eb3fdfb9a5799f7139e14914aef fetched byte-exact;
  exactly 4 rows serve 34812, matching dual_service_keys 4):
  902977 serves {30541, 34812} (keyset priority 1), 962220
  serves {34812, 34848} (priority 2), 962222 serves {34812,
  34849} (priority 3), 956917 serves {34138, 34812} (priority
  4) - the first four keys of this keyset, so the runner's
  first waves measure all four dual keys.
- Prior-measurement disclosure (cross-kit sweep, all four
  partner kits checked): 902977 LOSS(2) @15M standard clean
  in the 30541 kit raws on main (gate pp1-pp4 node-exact
  5,815,924 4/4 result=2, third A/B pair-identical 6,907,270 /
  ttHits 3,664,370 clean, legal 108, done marker 07:51:24Z;
  30541 battery 0600z in flight by the 1130z recovery lane);
  962220 / 962222 partners 34848/34849 unclaimed, no kits -
  cold start; 956917 present in the 34138 kit keyset (1915z
  2026-12-22) but absent from its published raws (10 done
  keys, none is 956917) - cold start. All prior rows are
  LOSS; no prior WIN row exists on this keyset. The cold
  re-measurement of 902977 creates a same-engine cross-kit
  reproducibility record (562112/562139 same-engine
  precedent; 820235/532507 cross-kit node-exact precedent;
  937848 cross-kit node-exact precedent).
- Kit: sed 34070 -> 34812 from the published 34070 kit state
  at main fbb535e8 (kit lineage 26226 -> 26781 -> 29951 ->
  30316 -> 30541 -> 33779 -> 34070 -> 34812; inverse
  roundtrip 6/6 byte-exact; 0 natural 34812 tokens in the
  source scripts; engine pins unchanged: jsreplay sha256
  845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- k18cal START PASS 15:22:06Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_34812.sh r1, maxpar 2 (this host
  runs no other battery), STOP_AT_WIN, budget 100000s,
  done-marker skip, setsid detached; 902977 + 962220 cold
  first.
- 34812 measurement ownership: 1455z lane; a foreign publish
  on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## Recovery (1455z lane, 2026-12-27)

- ~15:57Z sandbox env-reset (4th documented occurrence in the
  12:06Z/12:18Z/13:45Z wave series): work tree wiped, runner
  r1 died mid-flight. Lost unpublished: 371126 (gate pp1-pp3
  local) + 455201 (gate pp1-pp4 local) - no done markers on
  main, resume-safe cold re-measure (474374 precedent). Zero
  published loss (stake 150cb811 + ck1 2eace661 on main).
- Re-bridge: 38 files fetched from main, static shas exact vs
  MANIFEST-sha256 (only the 4 expected post-stake updates
  differ: battery-log + the 2 k18cal raws + runner log);
  fixed audit 4/4 PASS 0 FAIL matching the ck1 published
  state exactly; engine pins unchanged (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce).
- k18cal RECOVERY bracket PASS 16:02:38Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner r2 relaunch 16:03:10Z (parallel_slice_34812.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached);
  371126 + 455201 cold re-measured first.
- 34812 measurement ownership stays with the 1455z lane; a
  foreign publish on this battery triggers yield. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

Takeover addendum (1907z, 2026-12-27): orphan takeover of this
battery - the 1455z lane's runner r2 died with its session
sandbox after ck4 (16:50Z, 8/62); ~2h35m publish silence vs the
~120 min orphan bar (12741/23766/20117/26781/29762/33069/30541/
33779/32518 takeover precedents), pre-push re-check clean
(commit search "34812" 0 hits since 16:51Z). Kit re-bridged
60/60 git-blob-SHA-1-exact from main (15 kit files + 40
per-key/k18cal raws + battery-log + runner logs), engine pins
unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce / keys-34812 ab5e7c19), k18cal TAKEOVER
bracket PASS 19:25:50Z (gate pp1/pp2 node-exact 2,794,769
result=2, third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean;
wall x3-6 vs solo disclosed - the 32518 runner r4 shares this
2-core host, 4 node processes total within the ~4-parallel
guideline, node counts deterministic), fixed audit 8/8 PASS
0 FAIL. In-flight 555813 (30M-battery pattern, partial gate
rows unpublished, no done marker) + 822618 resume-safe cold.
Runner r3 relaunches on the same protocol (maxpar 2,
STOP_AT_WIN, budget 100000s, setsid detached) from 8/62 (8
LOSS(2), WIN 0); measurement ownership moves to the 1907z
sandbox lineage, foreign publish triggers yield per the
first-claim precedent. 11x11 empty board UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

CLOSURE (2157z lane, 2026-12-27 23:24:28Z): STOP_AT_WIN
terminal. 958297 WIN(1) @15M standard clean - gate pp1-pp4
node-exact 6,106,456 4/4 result=1, third A/B pair-identical
3,917,223 clean result=1 (two-impl WIN, gate+third agree),
legal 86=86, single-service key (absent from children-u62.csv,
no dual, no cross-class witness implication). STOP_FIRST_WIN
marker 23:24:28Z; runner r6 broke at the next loop iteration
(962223 launched 23:24:28Z pre-marker runs to completion
within the call). Terminal state: 17/62 done, 16 LOSS(2) + 1
WIN(1), 45 unmeasured - terminal partial sweep, NOT a
full-LOSS sweep. Two pre-marker launches completed within
the runner call after the WIN (the launch loop checks the
stop marker per-line at read time, not at launch time):
961118 read ~23:13Z / launched 23:22:55Z / completed
23:43:40Z LOSS(2) @15M standard clean (gate 8,134,471 4/4,
third 4,965,118 pair-identical, legal 105) and 962223 read
23:22:55Z / launched 23:24:28Z / completed 23:47:16Z LOSS(2)
@15M standard clean (gate 9,500,325 4/4, third 5,762,544
pair-identical, legal 106); both raws are included in this
closure. Runner r6 SLICE_END 23:47:17Z done=17/62
elapsed=2399.
k18cal END PASS 23:29:59Z (gate pp1/pp2 node-exact 2,794,769
result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
ttOverwrites 66,792 clean). Fixed audit at closure: 16 PASS +
1 known-limit WIN FAIL (958297 - the audit's 0-WIN-row
invariant is fail-closed by design; manually verified
two-impl: gate 4/4 node-exact result=1 + third A/B
pair-identical result=1 clean, the 30316 closure precedent
"1 PASS + 2 known-limit WIN FAILs"). merge_raw full rebuild
(76 gate rows / 38 third rows at the 17-key state),
build_verdict 17 rows 0 flagged, gate==third on every row,
costchild-verdict-34812.csv published. Verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication is
the chain owner's exclusive right. 11x11 empty board UNKNOWN.
