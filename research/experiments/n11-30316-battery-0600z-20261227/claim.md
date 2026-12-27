claim (0600z): class-30316 battery - u62-band viable_rank 200 =
30316@62 from-scratch battery.

- Queue state at stake: rank 200 = 30316@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {16562 30316 34297 34545},
  dual_service_keys 3, dual_with_claimed 3). Rank 190 = 24707
  CLOSED (0215z, 8d88039c, WIN child 773819); rank 191 = 26226
  CLOSED (0305z, 8f4b65a3, WIN child 561426); rank 192 = 26881
  CLOSED (0305z, 2e456c48, WIN child 556254); rank 194 = 26781 in
  flight by the 0405z lane; rank 196 = 29204 CLOSED (0305z,
  971f4b93, WIN child 495269); rank 197 = 29762 in flight by the
  0305z lane; rank 198 = 29951 CLOSED this session (0600z,
  closure 1fbccee6, STOP_AT_WIN terminal 3/62, WIN child 892850);
  ranks 193/195/199/202/203 NOT staked - citation-closable
  (26779 via 816226, 29201 via 547154, 30158 via 529373, 30613
  and 31765 per the 2045z consume-the-registry recommendation,
  left for chain-owner citation adjudication). No 30316 claim,
  experiment directory or battery commit existed at the
  pre-push re-check (commit search "30316" 0 hits).
- Keys: 62 keys from the 2045z prestage keys-30316.txt (sha256
  3449008e6e7add1a49d37d5d8e88319b8122f3cf39bcd7ca5899b9b6e88593fd,
  git blob 67c977a07db8397c683c0d4cae89245a93c25773, verified
  byte-exact on fetch), legal mean 105.371 (min 86 max 113),
  0 dup s5_index, 0 dup key, 0 winchild (registry cross-check:
  0 hits vs the known WIN kids of the post-addendum-8 closure
  set 556600/655219/561426/507434/773819/556254/495269/556378/
  505766/514033/529373/529355/532041/532507/546740/554782/
  500383/816226/547154/556418/901588/923944/145020/892850 and
  the queue row's 0-winchild certification).
- PIN ERRATUM (disclosed at stake): the 2045z prestage pin for
  keys-30316.txt (carried in both MANIFEST-sha256 and the queue
  CSV sha256_keys column) does NOT match the committed file:
  pin 05d7b9513bf9c798d2b97c5dbb9ab515cda38ad06be88859993c5a
  47bb090391 vs actual sha256
  3449008e6e7add1a49d37d5d8e88319b8122f3cf39bcd7ca5899b9b6e
  88593fd. Full 22-file prestage pin audit on this fetch: 21/22
  byte-exact (per-file git blob SHA-1 verified against the
  GitHub API blob SHA), keys-30316.txt the sole mismatch. The
  committed file matches the queue row's certified stats (62
  keys, legal mean 105.371, min 86, max 113, 0 dup), so the
  committed file is the certified keyset and the pin is a stale
  pre-publication snapshot; a CRLF-variant hypothesis was
  checked and does not match either. The 2045z kit is left
  untouched (erratum recorded here and in the battery log; the
  chain owner may re-pin at adjudication).
- Serves-closure {16562 30316 34297 34545}: dual_service_keys 3
  per the queue row; 16562 is CLOSED (1445z, WIN children
  546740/554782), and 34297/34545 are the dual partners of
  16562's WIN children; no partner-class battery kits exist for
  34297/34545 (commit search 0 hits at the pre-stake re-check),
  so all 3 dual keys are cold-starts here and a WIN on any of
  them would be a fresh WIN witness for the partner class.
  Dual key identities CONFIRMED at stake via children-u62.csv
  (the 0900z measure-order-validation kit input, git blob
  102d34da47e23eb3fdfb9a5799f7139e14914aef fetched byte-exact;
  worklist consistency re-verified against the 26226 claim
  precedent 561426/{16957,26226} and 820235/{26226,26881}, and
  against this queue row's dual_service_keys 3: exactly 3 rows
  serve 30316): 554893 serves {16562, 30316} (keyset priority
  1), 900125 serves {30316, 34297} (priority 2), 896783 serves
  {30316, 34545} (priority 3) - the first three keys of this
  keyset, so the runner's first wave measures 554893 and
  900125.
- Kit: sed 29951 -> 30316 from the published 29951 kit state
  (stake c9c3dcd9; 0 natural 30316 tokens in the 29951
  originals, inverse roundtrip 6/6 byte-exact, engine pins
  unchanged: jsreplay 845856175d... / third_impl 08ea958ff59c...
  / k18.csv ece228430fce...; the 29951 kit is itself a verified
  sed descendant of the 26781 kit at HEAD 9b58d095, which is a
  verified sed descendant of the CLOSED 26226 kit closure
  8f4b65a3).
- k18cal START PASS on this sandbox host (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean); fixed audit 0/0 PASS
  0 FAIL; runner per parallel_slice_30316.sh (maxpar 2,
  done-marker skip, STOP_AT_WIN, budget 100000s, setsid
  detached).
- 30316 measurement owned by this sandbox lane (0600z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure (0600z, 2026-12-27): STOP_AT_WIN terminal 3/62

- 900125 WIN(1) @15M two-impl (dual-service {30316, 34297}
  confirmed via children-u62.csv - fresh WIN witness for class
  34297, adoption-pending), STOP_FIRST_WIN 06:51:05Z, 2nd key
  measured, cold-start.
- In-flight completions after the stop marker (launch race,
  512719/532516/566234 precedent), bridged across an env reset
  at 06:55-06:59Z (23 published files re-fetched byte-exact,
  k18cal RECOVERY PASS 07:00:37Z, in-flight wave re-measured
  cold): 896783 WIN(1) @15M two-impl (dual-service
  {30316, 34545} - fresh WIN witness for class 34545,
  adoption-pending) - the battery's SECOND WIN child;
  554893 LOSS(2) @30M standard clean (dual-service
  {16562, 30316} - no witness; 16562 already CLOSED 1445z).
- Terminal state: 3/62 measured - 2 WIN(1) + 1 LOSS(2); 59
  keys unmeasured (STOP_AT_WIN terminal partial sweep, not a
  full-LOSS closure). ck1 eea80e37, ck2 5cdf2cc5, ck3 bc2ab633.
- k18cal END PASS 07:22:17Z (3 brackets incl. RECOVERY; gate
  2,794,769 node-exact, third 3,206,199 / ttHits 1,825,665 /
  ttOv 66,792 clean). merge_raw 16 gate / 6 third rows,
  build_verdict 3 rows, 0 flagged (all rows gate/third
  verdict-concordant, all third pairs identical); fixed audit
  3 done keys = 1 PASS + 2 known-limit FAILs (900125, 896783
  WIN rows - manually verified two-impl WIN; 892850/145020
  precedent). costchild-verdict-30316.csv (CRLF, 353B)
  published.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
