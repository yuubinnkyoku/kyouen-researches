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
- 06:51:05Z 900125 KEY_DONE WIN(1) @15M two-impl (gate pp1-pp4
  node-exact 2,568,054 4/4 result=1, third A/B pair-identical
  2,964,365 / ttHits 1,614,899 / ttOv 31,093 clean, legal 86=86
  PASS). STOP_FIRST_WIN 06:51:05Z - the battery's first WIN
  child, 2nd key measured, cold-start. Dual-service
  {30316, 34297} (confirmed pre-stake via children-u62.csv):
  fresh WIN witness for class 34297 (adoption-pending;
  chain-owner adjudication). 554893 (priority 1, dual
  {16562, 30316}) in flight from the first wave; 896783
  (priority 3, dual {30316, 34545}) launched the same second
  the stop marker appeared (launch race, 512719/532516/566234
  precedent - in-flight completions, will be published).
- 06:55-06:59Z env reset killed runner r1 mid-flight (554893
  gate pp1, 896783 gate pp1-pp3 partial, both unpublished at
  that point - zero published-evidence loss; 29762 recovery
  precedent cddb3667, 26781 recovery precedent 4187e1c8).
  Recovery bridge: all 23 published kit files re-fetched
  byte-exact (git blob SHA-1 verified per file), engine pins
  unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce), scripts/input + scripts/output
  symlinks recreated. k18cal RECOVERY PASS 07:00:37Z (gate
  pp1/pp2 node-exact 2,794,769 result=2, third 3,206,199 /
  ttHits 1,825,665 / ttOv 66,792 clean).
- 07:00-07:15Z in-flight wave re-measured to completion
  (resume-safe skip-grep per-key files; both keys re-measured
  from cold on the reset host, per-key raw files restarted
  fresh): 896783 KEY_DONE WIN(1) @15M two-impl (gate pp1-pp4
  node-exact 6,767,273 4/4 result=1, third A/B pair-identical
  7,984,678 / ttHits 4,139,607 / ttOv 3,790,517 clean, legal
  94=94 PASS) at 07:09:02Z - the battery's SECOND WIN child,
  in-flight completion after STOP_FIRST_WIN (launch race
  512719/532516/566234 precedent). Dual-service
  {30316, 34545}: fresh WIN witness for class 34545
  (adoption-pending; chain-owner adjudication). 554893
  (dual {16562, 30316}) 15M gate 4/4 INDET -> 30M battery
  escalation in flight.
- 07:20:00Z 554893 KEY_DONE LOSS(2) @30M standard clean (gate
  pp1-pp4 @15M budget-exact INDET, b1-b4 @30M node-exact
  16,175,003 4/4 result=2, third A/B @30M pair-identical
  18,970,155 / ttHits 9,554,185 / ttOv 14,775,851 clean
  result=2 - gate/third verdict concordant, standard clean
  record; legal 104=104 PASS). Dual-service {16562, 30316}:
  LOSS, no witness for 16562 (already CLOSED 1445z WINs
  546740/554782). In-flight wave complete: 3/62 measured
  (2 WIN + 1 LOSS), 59 keys unmeasured - STOP_AT_WIN
  terminal partial sweep, not a full-LOSS closure.
- 07:21-07:22Z closure pipeline: merge_raw 16 gate / 6 third
  rows; build_verdict 3 rows, 0 flagged (all rows gate/third
  verdict-concordant, all third pairs identical - cleaner than
  the 29951 closure's 1-flagged record); fixed audit 3 done
  keys = 1 PASS (554893) + 2 known-limit FAILs (900125, 896783
  WIN rows - manually verified two-impl WIN: gate 4/4
  node-exact result=1, third A/B pair-identical result=1;
  892850/145020 precedent). k18cal END PASS 07:22:17Z (3
  brackets incl. RECOVERY; gate 2,794,769 node-exact, third
  3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean).
  costchild-verdict-30316.csv (CRLF, 353B) published.
  TERMINAL: 3/62 measured - 2 WIN(1) + 1 LOSS(2); 59 keys
  unmeasured (STOP_AT_WIN terminal partial sweep, not a
  full-LOSS closure). 11x11 UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.
