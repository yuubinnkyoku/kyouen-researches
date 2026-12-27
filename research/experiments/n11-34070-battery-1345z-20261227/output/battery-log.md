# 34070 battery log (1345z session, 2026-12-27)

- 13:5xZ stake prep: rank 207 = 34070@62 per
  queue-prestage-r190-211.csv. keys-34070.txt fetched from the
  2045z prestage (sha256 aec2d424... pin verified on fetch
  byte-exact), legal mean 105.484 (min 94 max 113), 0 dup
  s5_index, 0 dup key, 0 winchild (cross-check vs the 0900z
  published-winchild-registry 80 unique WIN kids, the
  post-registry closure WIN kids, and the 15666/16562 closure
  verdict CSVs: 0 hits). Serves-closure {14846 29762 34070
  34885 34922}, dual_service_keys 4 per the queue row; dual
  identities confirmed via children-u62.csv (blob 102d34da):
  955799/{34070, 34922} (priority 1), 956119/{34070, 34885}
  (priority 2), 887633/{29762, 34070} (priority 3),
  496085/{14846, 34070} (priority 4) - the first four keys of
  this keyset. Prior-measurement sweep of all four partner
  kits: 955799 LOSS(2) in costchild-verdict-34922.csv (gate
  3,011,380 / third 3,507,777), 887633 LOSS(2) in the 29762
  kit raws on main (gate 9,929,574 / third 11,895,197), 496085
  LOSS(2) in the 14846 kit raws on main (gate 4,059,173 /
  third 4,759,850), 956119 in the 34885 kit keyset but absent
  from its published raws (kit stalled, cold). Kit sed 33779 ->
  34070 (inverse roundtrip 9/9, engine pins unchanged: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce).
- 13:52:55Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL
  (audit_34070.py run from the kit root; the published script
  resolves ROOT from its own location, so the invocation is a
  root-level copy - disclosed here).
