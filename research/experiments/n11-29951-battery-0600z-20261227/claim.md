claim (0600z): class-29951 battery - u62-band viable_rank 198 =
29951@62 from-scratch battery.

- Queue state at stake: rank 198 = 29951@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {29951 30599 33511}, dual_service_keys
  2, dual_with_claimed 2). Rank 190 = 24707 CLOSED (0215z,
  8d88039c, WIN child 773819); rank 191 = 26226 CLOSED (0305z,
  8f4b65a3, WIN child 561426); rank 192 = 26881 CLOSED (0305z,
  2e456c48, WIN child 556254); rank 194 = 26781 in flight by the
  0405z lane (20/62 at 05:57Z, ck10 9b58d095); rank 196 = 29204
  CLOSED (0305z, 971f4b93, WIN child 495269); rank 197 = 29762 in
  flight by the 0305z lane (3/62, ck2 d976be5f); ranks 193/195/
  199 NOT staked - citation-closable (26779 via 816226, 29201
  via 547154, 30158 via 529373, left for chain-owner citation
  adjudication per the 2045z consume-the-registry
  recommendation). No 29951 claim, experiment directory or
  battery commit existed at the pre-push re-check (commit search
  "29951" 0 hits; 30599/33511 also 0 hits - no partner kits).
- Keys: 62 keys from the 2045z prestage keys-29951.txt (sha256
  3e9f5c1af25670f9d1732b513c3bbcde6ac1351e9bfa86b5f2c3872166234f98,
  verified on fetch), legal mean 105.016 (min 82 max 113),
  0 dup s5_index, 0 dup key, 0 winchild (registry cross-check:
  0 hits vs the known WIN kids of the post-addendum-8 closure
  set 556600/655219/561426/507434/773819/556254/495269/556378/
  505766/514033/529373/529355/532041/532507/546740/554782/
  500383/816226/547154/556418/901588/923944/145020 and the
  queue row's 0-winchild certification).
- Serves-closure {29951 30599 33511}: dual_service_keys 2 per
  the queue row; no partner-class battery kits exist for
  30599/33511 (commit search 0 hits at the pre-stake re-check),
  so both dual keys are cold-starts here and a WIN on either
  would be a fresh WIN witness for the partner class. Specific
  dual key identities pending the worklist serves_classes
  lookup (children-u62.csv convention, 26226 claim precedent).
- Kit: sed 26781 -> 29951 from the published 26781 kit state
  (HEAD 9b58d095; 0 natural 29951 tokens in the 26781 originals,
  inverse roundtrip 6/6 byte-exact, engine pins unchanged:
  jsreplay 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...; the 26781 kit is itself a verified sed
  descendant of the CLOSED 26226 kit closure 8f4b65a3).
- k18cal START PASS on this sandbox host (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean); fixed audit 0/0 PASS
  0 FAIL; runner per parallel_slice_29951.sh (maxpar 2,
  done-marker skip, STOP_AT_WIN, budget 100000s, setsid
  detached).
- 29951 measurement owned by this sandbox lane (0600z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
