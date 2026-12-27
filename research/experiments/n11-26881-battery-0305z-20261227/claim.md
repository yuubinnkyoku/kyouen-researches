claim (0305z): class-26881 battery - u62-band viable_rank 192 =
26881@62 from-scratch battery.

- Queue state at stake: rank 192 = 26881@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {16957, 26226, 26881},
  dual_service_keys 2, dual_with_claimed 1). Rank 188 = 20117
  CLOSED this session (0305z orphan takeover + STOP_AT_WIN
  terminal 3/62, closure 7c519663); rank 189 = 23766 CLOSED by
  the 0215z host lane (FULL 62/62 all-LOSS sweep, closure
  6aeb78b3); rank 190 = 24707 staked by the 0215z host lane
  (61e963e1 + evidence 12968660); rank 191 = 26226 CLOSED this
  session (0305z from-scratch, STOP_AT_WIN terminal 3/62,
  closure 8f4b65a3). No 26881 claim, experiment directory or
  battery commit existed at the pre-push re-check.
- Keys: 62 keys from the 2045z prestage keys-26881.txt (sha256
  14520eb0473dd5f6a35c4a738cd4325795ef0ee115dc7e8d5a6f0e8a695d2ba9,
  verified on fetch), legal mean 107.645 (min 88 max 115),
  0 dup s5_index, 0 dup key, 0 winchild (registry cross-check:
  0 hits vs the 86-row published-winchild-registry.csv AND the
  29-row addendum-9 draft WIN kids AND the new WINs
  556600/655219/561426 (20117/26226 closures this session) AND
  507434 (16957 battery, 1905z)).
- Serves-closure {16957, 26226, 26881}: 2 dual-service keys
  (556254/16957, 820235/26226, identities confirmed by key-set
  intersection against the published 16957 battery keys
  (n11-16957-battery-1905z-20261218, 51 keys) and the 26226
  battery keys). 820235 is already measured LOSS(2) @15M in the
  26226 battery (ck2 014644ba, gate 7,874,508 4/4 node-exact,
  third A/B pair-identical 9,183,330); it is re-measured here as
  a cross-kit node-exact reproduction (20111-in-20117 kit
  precedent). Partner-class state: 16957 has a measured WIN
  child 507434 (1905z battery, halted 2/51); 26226 has a
  measured WIN child 561426 (this session, closure 8f4b65a3).
- Kit: sed 20117 -> 26881 from the 20117 kit closure state
  (7c519663; 0 natural 26881 tokens in the 20117 originals,
  inverse roundtrip 8/8 byte-exact, engine pins unchanged:
  jsreplay 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- k18cal START PASS on this sandbox host (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean); runner per
  parallel_slice_26881.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 26881 measurement owned by this sandbox lane (0305z lineage,
  long-term lane, same lineage as the 20117 takeover closure and
  the 26226 closure); parallel instances should not duplicate;
  a foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure (0305z, 2026-12-27): STOP_AT_WIN terminal 3/62

- 556254 WIN(1) @15M two-impl (dual-service {16957, 26881},
  STOP_FIRST_WIN 04:09:05Z, node-exact cold reproduction of the
  r0 observation lost in the ~04:02Z env reset), 820235 LOSS(2)
  @15M standard clean (dual-service {26226, 26881}, cross-kit
  node-exact reproduction of the 26226 battery ck2 014644ba),
  832203 LOSS(2) @15M standard clean (launch-race window
  in-flight completion).
- merge_raw 12 gate / 6 third rows, build_verdict 3 rows 0
  mismatch (CSV CRLF md5 4b12d538cbf417cbbe762e1e08fe3140),
  fixed audit 2 PASS + 1 known-limit FAIL (556254 WIN rows,
  manually verified and disclosed per the 145020/436506/529355
  precedent), k18cal END PASS 04:18:17Z. 59 keys unmeasured
  (STOP_AT_WIN terminal partial sweep, not a full-LOSS closure).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
