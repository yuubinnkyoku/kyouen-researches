# 30316 battery log (0600z session, 2026-12-27)

- 06:4xZ stake prep: rank 200 = 30316@62 per
  queue-prestage-r190-211.csv. keys-30316.txt fetched from the
  2045z prestage (git blob
  67c977a07db8397c683c0d4cae89245a93c25773 byte-exact on fetch;
  sha256
  3449008e6e7add1a49d37d5d8e88319b8122f3cf39bcd7ca5899b9b6e885
  93fd), legal mean 105.371 (min 86 max 113), 0 dup s5_index,
  0 dup key, 0 winchild (cross-check vs the post-addendum-8 WIN
  kids list incl. this session's 892850: 0 hits).
  PIN ERRATUM: the 2045z prestage pin 05d7b9513bf9c798d2b97c5db
  b9ab515cda38ad06be88859993c5a47bb090391 (MANIFEST-sha256 and
  queue CSV sha256_keys) does NOT match the committed file;
  22-file prestage pin audit 21/22 byte-exact, keys-30316.txt
  the sole mismatch; committed file matches the queue row's
  certified stats (62 keys, mean 105.371, min 86, max 113), so
  the file is the certified keyset and the pin is a stale
  pre-publication snapshot (CRLF variant checked, no match).
  Serves-closure {16562 30316 34297 34545}, dual_service_keys 3
  per the queue row; 16562 CLOSED (1445z WINs 546740/554782);
  34297/34545 partner kits absent (commit search 0 hits). Kit
  sed 29951 -> 30316 (inverse roundtrip 6/6, engine pins
  unchanged: jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce).
- 06:46:47Z k18cal START PASS (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean). Fixed audit 0/0 PASS 0 FAIL.
- 06:5xZ dual-service identity confirmation (pre-first-harvest):
  children-u62.csv lookup (0900z measure-order-validation kit
  input, git blob 102d34da47e23eb3fdfb9a5799f7139e14914aef,
  fetched byte-exact) confirms the 3 dual keys: 554893 serves
  {16562, 30316} (priority 1), 900125 serves {30316, 34297}
  (priority 2), 896783 serves {30316, 34545} (priority 3) -
  the first three keys of this keyset; the runner's first
  wave (554893, 900125) is in flight. A WIN on 554893 would be
  a second witness for already-CLOSED 16562; a WIN on 900125
  or 896783 would be a fresh WIN witness for 34297 or 34545
  (adoption-pending; chain-owner adjudication).
