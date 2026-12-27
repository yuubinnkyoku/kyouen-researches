# 30541 battery log (0600z session, 2026-12-27)

- 07:3xZ stake prep: rank 201 = 30541@62 per
  queue-prestage-r190-211.csv. keys-30541.txt fetched from the
  2045z prestage (sha256 83e1b2aa... pin verified on fetch; git
  blob f1160b3ae2bb04da3790e37cb8660d36e0f24a49 byte-exact),
  legal mean 107.419 (min 92 max 115), 0 dup s5_index, 0 dup
  key, 0 winchild (cross-check vs the post-addendum-8 WIN kids
  list incl. this session's 892850/900125/896783: 0 hits).
  Serves-closure {30541 34138 34812 34848 34849},
  dual_service_keys 4 per the queue row; dual identities
  confirmed via children-u62.csv (blob 102d34da, 26226
  precedent re-verified): 896978/{30541, 34848} (priority 1),
  887174/{30541, 34849} (priority 2), 902977/{30541, 34812}
  (priority 3), 902997/{30541, 34138} (priority 4) - the first
  four keys of this keyset. 34138 has a published battery kit
  (1915z, 2026-12-22); 34812/34848/34849 partner kits absent
  (remaining-queue ranks 208/209/211, commit search 0 hits).
  Kit sed 30316 -> 30541 (inverse roundtrip 6/6, engine pins
  unchanged: jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce).
- 07:35:00Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
