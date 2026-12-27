claim (0305z): class-26226 battery - u62-band viable_rank 191 =
26226@62 from-scratch battery.

- Queue state at stake: rank 191 = 26226@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {16957, 26226, 26881},
  dual_service_keys 2, dual_with_claimed 1). Rank 188 = 20117
  CLOSED this session (0305z orphan takeover + STOP_AT_WIN
  terminal 3/62, closure 7c519663); rank 189 = 23766 in flight
  by the 0215z host lane (59/62 at the pre-stake re-check);
  rank 190 = 24707 unclaimed at the pre-stake re-check (left
  for the 0215z lane's next stake to avoid a same-window stake
  collision; first-claim precedent applies either way). No
  26226 claim, experiment directory or battery commit existed
  at the pre-push re-check.
- Keys: 62 keys from the 2045z prestage keys-26226.txt (sha256
  e45193b047cd72c12e7997b6619f5a2b3c425019af842a70b952e03439b75165,
  verified on fetch; the 2045z session's extraction reproduction
  4/4 byte-exact vs keys-12741/17113/20111/20117, worklist blob
  sha1 121584c0... verified), legal mean 106.774 (min 82 max
  115), 0 dup s5_index, 0 dup key, 0 winchild (registry
  cross-check: 0 hits vs the 86-row published-winchild-registry.csv
  AND the 29-row addendum-9 draft WIN kids AND the 2 new 20117
  closure WINs 556600/655219).
- Serves-closure {16957, 26226, 26881}: 2 dual-service keys
  (561426/16957, 820235/26881, identities confirmed against
  children-u62.csv). No partner-class battery kits exist for
  16957/26881 at the re-check; a WIN on either would close a
  second class.
- Kit: sed 20117 -> 26226 from the 20117 kit closure state
  (7c519663; 0 natural 26226 tokens in the 20117 originals,
  inverse roundtrip 8/8 byte-exact, engine pins unchanged:
  jsreplay 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- k18cal START PASS 03:38:26Z on this sandbox host (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean); runner per parallel_slice_26226.sh
  (maxpar 2, done-marker skip, STOP_AT_WIN, budget 100000s,
  setsid detached).
- 26226 measurement owned by this sandbox lane (0305z lineage,
  long-term lane, same lineage as the 20117 takeover closure);
  parallel instances should not duplicate; a foreign publish on
  this kit triggers yield per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure (0305z, 2026-12-27): STOP_AT_WIN terminal 3/62

- 561426 WIN(1) @15M two-impl (dual-service {16957, 26226},
  STOP_FIRST_WIN 03:41:07Z, 1st key cold-start), 820235 LOSS(2)
  @15M standard clean (dual-service {26226, 26881}, in-flight
  completion), 397575 LOSS(2) @15M standard clean (in-flight
  completion, launch-race window).
- merge_raw 12 gate / 6 third rows, build_verdict 3 rows 0
  mismatch (CSV CRLF md5 bb95a2deaf8bb62c226d851b31c79cdc),
  fixed audit 2 PASS + 1 known-limit FAIL (561426 WIN rows,
  manually verified and disclosed per the 145020/436506/529355
  precedent), k18cal END PASS 03:51:30Z. 59 keys unmeasured
  (STOP_AT_WIN terminal partial sweep, not a full-LOSS closure).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
