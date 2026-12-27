claim (0305z): class-29204 battery - u62-band viable_rank 196 =
29204@62 from-scratch battery.

- Queue state at stake: rank 196 = 29204@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {15151 17061 27514 28120 28604 29004
  29201 29204}, dual_service_keys 7, dual_with_claimed 6).
  Rank 188 = 20117 CLOSED this session (closure 7c519663);
  rank 189 = 23766 CLOSED by the 0215z host lane (6aeb78b3);
  rank 190 = 24707 CLOSED by the 0215z host lane (8d88039c, WIN
  child 773819); rank 191 = 26226 CLOSED this session
  (8f4b65a3); rank 192 = 26881 CLOSED this session (2e456c48);
  rank 193 = 26779 NOT staked - citation-closable via 816226
  (0900z baseline registry, 26060 kit) per the 2045z kit's
  consume-the-registry recommendation, left for chain-owner
  citation adjudication; rank 194 = 26781 staked by the 0405z
  lane (434bc1d7, in flight); rank 195 = 29201 NOT staked -
  citation-closable via 547154 (17061 kit). No 29204 claim,
  experiment directory or battery commit existed at the
  pre-push re-check (commit search 0 hits).
- Keys: 62 keys from the 2045z prestage keys-29204.txt (sha256
  cac2664d85b893f65a2d4f76346267f66bf59fa321e759d90a5e675b51366ba6,
  verified on fetch), legal mean 105.468 (min 88 max 113),
  0 dup s5_index, 0 dup key, 0 winchild (registry cross-check:
  0 hits vs the 86-row published-winchild-registry.csv AND the
  29-row addendum-9 draft WIN kids AND the new WINs
  556600/655219/561426/556254 (20117/26226/26881 closures) AND
  773819 (24707 closure) AND 507434 (16957 battery) AND the
  citation kids 816226/547154/529373/556418).
- Serves-closure {15151 17061 27514 28120 28604 29004 29201
  29204}: 7 dual-service keys (495269/17061, 881502/29201,
  840513/27514, 858816/28120, 870744/28604, 878542/29004,
  510082/15151; identities confirmed against children-u62.csv,
  all 7 present in the key set, none measured in the registry
  chain). A WIN on any dual key would be a fresh WIN witness
  for the partner class; 29201's citation kid 547154 is NOT in
  this key set (881502 is a different key).
- Kit: sed 26881 -> 29204 from the 26881 kit closure state
  (2e456c48; 0 natural 29204 tokens in the 26881 originals,
  inverse roundtrip 8/8 byte-exact, engine pins unchanged:
  jsreplay 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- k18cal START PASS on this sandbox host (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean); runner per
  parallel_slice_29204.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 29204 measurement owned by this sandbox lane (0305z lineage,
  long-term lane, same lineage as the 20117/26226/26881
  closures); parallel instances should not duplicate; a foreign
  publish on this kit triggers yield per the first-claim
  precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure (0305z, 2026-12-27): STOP_AT_WIN terminal 3/62

- 495269 WIN(1) @15M two-impl (dual-service {17061, 29204},
  STOP_FIRST_WIN 04:33:16Z, 1st key cold-start, fresh WIN
  witness for 17061), 881502 LOSS(2) @15M with third
  INDET-at-15M escalation to A30/B30 @30M pair-identical
  result=2 == gate (dual-service {29201, 29204}), 840513 LOSS(2)
  @15M standard clean (dual-service {27514, 29204}, launch-race
  window in-flight completion).
- merge_raw 12 gate / 8 third rows, build_verdict 3 rows 0
  mismatch (CSV CRLF md5 c25538d0a939c1ac864b6177501c263b), fixed
  audit 2 PASS + 1 known-limit FAIL (495269 WIN rows, manually
  verified and disclosed per the 145020/436506/529355
  precedent), k18cal END PASS 04:41:25Z. 59 keys unmeasured
  (STOP_AT_WIN terminal partial sweep, not a full-LOSS closure).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
