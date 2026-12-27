# 33779 battery log (1245z session, 2026-12-27)

- 12:4xZ stake prep: rank 206 = 33779@62 per
  queue-prestage-r190-211.csv. keys-33779.txt fetched from the
  2045z prestage (sha256 f094695d... pin verified on fetch
  byte-exact), legal mean 104.710 (min 86 max 113), 0 dup
  s5_index, 0 dup key, 0 winchild (cross-check vs the 0900z
  published-winchild-registry 80 unique WIN kids, the
  post-registry closure WIN kids, and the 15666/16562 closure
  verdict CSVs: 0 hits). Serves-closure {15052 17103 29892
  33301 33576 33779}, dual_service_keys 5 per the queue row;
  dual identities confirmed via children-u62.csv (blob
  102d34da): 947012/{33301, 33779} (priority 1), 951661/{33576,
  33779} (priority 2), 891144/{29892, 33779} (priority 3),
  562655/{17103, 33779} (priority 4), 505222/{15052, 33779}
  (priority 5) - the first five keys of this keyset.
  Prior-measurement sweep of all five partner kits: 947012
  LOSS(2) in the 33301 battery (ck5 bc71146d), 951661 LOSS(2)
  in costchild-verdict-33576.csv, 891144 LOSS(2) in
  costchild-verdict-29892.csv, 505222 LOSS(2) in
  costchild-verdict-15052.csv, 562655 absent from the 17103
  terminal verdict (cold). Kit sed 30541 -> 33779 (inverse
  roundtrip 6/6, engine pins unchanged: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce).
- 12:52:39Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
