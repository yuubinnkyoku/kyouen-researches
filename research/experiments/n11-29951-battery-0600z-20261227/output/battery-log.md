# 29951 battery log (0600z session, 2026-12-27)

- 06:0xZ stake prep: rank 198 = 29951@62 per
  queue-prestage-r190-211.csv. keys-29951.txt fetched from the
  2045z prestage (sha256 3e9f5c1a... verified on fetch; git blob
  5eb74f467ac84aa8e124524f6e731a53313b87a9), legal mean 105.016
  (min 82 max 113), 0 dup s5_index, 0 dup key, 0 winchild
  (cross-check vs the post-addendum-8 WIN kids list: 0 hits).
  Serves-closure {29951 30599 33511}, dual_service_keys 2 per
  the queue row; 30599/33511 partner kits absent (commit search
  0 hits). Kit sed 26781 -> 29951 (inverse roundtrip 6/6,
  engine pins unchanged: jsreplay 845856175d / third_impl
  08ea958ff59c / k18.csv ece228430fce).
- 06:01:38Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- 06:07:15Z runner r1 up (pid 1694, maxpar 2, STOP_AT_WIN,
  budget 100000s, first keys 892850 + 886726, legal probes
  82/82 and 94/94 PASS both).
- 06:10:12Z 892850 KEY_DONE WIN(1) @15M two-impl (gate pp1-pp4
  node-exact 2,823,381 4/4 result=1, third A/B pair-identical
  3,230,572 / ttHits 1,806,557 / ttOv 76,724 clean, legal
  82). STOP_FIRST_WIN 06:10:12Z - the battery's first WIN
  child, 1st key measured, cold-start. Dual-service identity
  pending the worklist serves_classes lookup (partners
  30599/33511 per the queue row). 385319 launched the same
  second (launch race, 512719/532516/566234 precedent -
  in-flight completion, will be published); 886726 in flight
  from the first wave.
- 06:21:48Z 385319 KEY_DONE LOSS(2) @15M standard clean (gate
  pp1-pp4 node-exact 10,187,591 4/4 result=2, third A/B
  pair-identical 12,145,396 / ttHits 6,178,380 / ttOv 7,951,092
  clean, legal 111). Launch-race in-flight completion
  (512719/532516/566234 precedent). 886726 30M battery in
  progress (15M pp1-pp4 budget-exact INDET, b1 started
  06:20:56Z).
- 06:39:28Z 886726 KEY_DONE LOSS(2) @30M battery, third-esc
  INDET-at-30M (gate pp1-pp4 @15M budget-exact INDET, b1-b4
  @30M node-exact 29,563,052 4/4 result=2, third A/B @30M
  runlimit:cap INDET 30,000,001, escalation A30/B30 @30M
  pair-identical runlimit:cap INDET - third side unresolved at
  the 30M cap; gate-side LOSS(2) record stands; 60M third-only
  lane candidate, 323428/461012 precedent). Legal 94=94.
  P29951_SLICE_END 06:39:28Z done=3/62 elapsed=1933 (runner
  exit after in-flight completions; 59 keys unmeasured -
  STOP_AT_WIN terminal partial sweep, not a full-LOSS closure).
- 06:40Z closure pipeline: merge_raw 16 gate / 8 third rows;
  build_verdict 3 rows, 1 flagged (886726 third-INDET note,
  gate-vs-third verdict mismatch by design of the record);
  fixed audit 3 done keys = 1 PASS + 2 known-limit FAILs
  (892850 WIN-gate-row/WIN-third-row - manually verified: gate
  4/4 node-exact result=1, third A/B pair-identical result=1,
  two-impl WIN; 886726 A30-result-vs-gate(0 vs 2) - third-esc
  INDET-at-30M, manually verified above). k18cal END PASS
  06:41:40Z (2 brackets; gate 2,794,769 node-exact, third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean).
- 06:5xZ dual-service identity addendum: children-u62.csv
  (0900z measure-order-validation kit input, git blob
  102d34da47e23eb3fdfb9a5799f7139e14914aef, fetched byte-exact)
  lookup confirms 892850 serves {29951, 30599} and 886726
  serves {29951, 33511}. Worklist consistency re-verified
  against the 26226 claim precedent (561426/{16957,26226},
  820235/{26226,26881}) and this queue row's dual_service_keys
  2 (exactly 2 rows serve 29951). Consequence: the closure's
  WIN child 892850 is a fresh WIN witness for class 30599
  (adoption-pending; 30599 citation-closable via 892850 per
  the 2045z consume-the-registry recommendation); 886726 LOSS
  gives no witness for 33511. 11x11 UNKNOWN; verdicts NOT
  consumed; WIN/LOSS adjudication is the chain owner's
  exclusive right.
- 07:26-07:31Z supp-60 addendum (436506 precedent; 323428
  contrast case): third A60/B60 @60M for 886726 (key
  1152921573326323841:8192, legal 94, engine third_impl.js pin
  08ea958ff59c same as the kit), A60 done 07:27Z / B60 done
  07:30Z. Result: A60/B60 pair-identical (all fields except
  wall_s), result=2 (LOSS), nodes 36,745,733, ttHits
  18,970,106, ttOverwrites 32,551,429, clean. A60 wall_s
  256.42s inflated by a parallel-launch write race (disclosed;
  B60 re-run sequential wall_s 111.67s; pair-identity ignores
  wall_s per the build_verdict convention). The gate side had
  already resolved LOSS(2) at its 30M battery (b1-b4 node-exact
  29,563,052 4/4), so this completes a TWO-IMPL LOSS(2) for
  886726: the closure's single flagged row is resolved.
  Rebuild: merge_raw 16 gate / 10 third rows; build_verdict 3
  rows, 0 gate==third mismatches (was 1), 886726 note
  third-INDET-at-30M-escalated-60M-supp, third_verdict=2
  third_cap=60000000; fixed audit 1 PASS (385319) + 2
  known-limit FAILs (892850 WIN rows - manually verified
  two-impl WIN; 886726 A30-result-vs-gate - the audit's fixed
  check reads the A30 row which remains INDET by record; the
  A60 supp resolves the third side, manually verified
  concordant). costchild-verdict-29951.csv (CRLF, 344B)
  republished. Dual-service {29951, 33511}: LOSS, no witness
  for 33511 (unchanged). 11x11 UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.
