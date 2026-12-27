claim (0305z): class-29762 battery - u62-band viable_rank 197 =
29762@62 from-scratch battery.

- Queue state at stake: rank 197 = 29762@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {14846 29762 34070 34885 34922},
  dual_service_keys 4, dual_with_claimed 3). Rank 188 = 20117
  CLOSED this session (closure 7c519663); rank 189 = 23766
  CLOSED by the 0215z host lane (6aeb78b3); rank 190 = 24707
  CLOSED by the 0215z host lane (8d88039c, WIN child 773819);
  rank 191 = 26226 CLOSED this session (8f4b65a3); rank 192 =
  26881 CLOSED this session (2e456c48); rank 194 = 26781 staked
  by the 0405z lane (434bc1d7, in flight); rank 196 = 29204
  CLOSED this session (971f4b93, WIN child 495269); ranks
  193/195 NOT staked - citation-closable (26779 via 816226,
  29201 via 547154, left for chain-owner citation adjudication
  per the 2045z consume-the-registry recommendation). No 29762
  claim, experiment directory or battery commit existed at the
  pre-push re-check (commit search 0 hits).
- Keys: 62 keys from the 2045z prestage keys-29762.txt (sha256
  beede47c1127137631b88ab8a092df8f88aedff3e4cb4f6c8816a6aa9b545540,
  verified on fetch), legal mean 106.032 (min 94 max 113),
  0 dup s5_index, 0 dup key, 0 winchild (registry cross-check:
  0 hits vs the 86-row published-winchild-registry.csv AND the
  29-row addendum-9 draft WIN kids AND the new WINs
  556600/655219/561426/556254/773819/495269 AND 507434 AND the
  citation kids 816226/547154/529373/556418).
- Serves-closure {14846 29762 34070 34885 34922}:
  dual_service_keys 4 per the queue row; 887633/34070 identified
  by direct prestage key-set intersection (keys-29762.txt x
  keys-34070.txt); the remaining duals (14846/34885/34922
  partners) per the queue row (14846 has prior battery history,
  s01 lane; no partner prestage files exist for 34885/34922).
  A WIN on any dual key would be a fresh WIN witness for the
  partner class.
- Kit: sed 29204 -> 29762 from the 29204 kit closure state
  (971f4b93; 0 natural 29762 tokens in the 29204 originals,
  inverse roundtrip 8/8 byte-exact, engine pins unchanged:
  jsreplay 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- k18cal START PASS on this sandbox host (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean); runner per
  parallel_slice_29762.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 29762 measurement owned by this sandbox lane (0305z lineage,
  long-term lane, same lineage as the 20117/26226/26881/29204
  closures); parallel instances should not duplicate; a foreign
  publish on this kit triggers yield per the first-claim
  precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

takeover (0926z lane): orphan takeover of the stalled 29762
battery - last battery commit ck7 3dd65ab2 08:12:39Z, 110+ min
silence at stake push vs the 75-95 min orphan bar (12741/23766/
20117/26781 takeover precedents), runner r3 dead with its
session sandbox (in-flight 887625 and the 496101 30M battery
lost mid-flight, resume-safe cold re-measurement); published
ground truth 12/62 done, 12 LOSS(2), WIN 0; bridge kit 64/64
blob-sha1-exact (50 critical raw files + 14 kit files; the 21
historical slice/runner/recovery logs already on main were not
re-bridged - unmodified by the takeover, not needed for
audit/merge/runner), engine pins unchanged (jsreplay
845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce);
k18cal START takeover brackets PASS 10:02:51Z and 10:05:26Z
(gate 2,794,769 node-exact pp1/pp2, third 3,206,199 / ttHits
1,825,665 / ttOv 66,792 clean - both brackets pin-exact, the
second run's console captured in
k18cal-start-takeover-0926z.log); fixed audit 12/12 PASS 0
FAIL; runner relaunch parallel_slice_29762.sh r4 (maxpar 2,
done-marker skip, STOP_AT_WIN, budget 100000s, setsid
detached). Measurement ownership moves to the 0926z sandbox
lineage, foreign publish triggers yield. 11x11 empty board
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.
