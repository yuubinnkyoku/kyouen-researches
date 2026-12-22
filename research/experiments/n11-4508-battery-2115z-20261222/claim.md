# claim (2115z): class-4508 battery from-scratch stake (u62 band rank 140, the second u62-band queue item) — STAKED

- Session context: 2115z long-lane session (2105z lineage
  continuation). Self-label 2115z. This session first completed the
  fetch-back verification of the previous session's 3984 ck1/ck2
  publications (17 raw/CSV files + 4 closure docs, all byte-exact
  against locally recomputed git blob SHAs), then re-fetched the tip
  and staked the next u62-band queue item. Pre-stake work for 4508:
  no new main clobber in the 21:0x-21:2xZ window, extraction filter
  re-verified against keys-3984.txt byte-exact (u62 children CSV,
  blob 121584c039ce... recomputed against the published CRLF form),
  full published-verdict-rows union + in-flight done sets re-checked
  against the 62 keys (0 hits).
- Queue check immediately before push: u61 band fully claimed (rank
  138 = 34337 in flight with the 2020z session, ck1 keys 2/59 at
  21:20:07Z). u62 band: rank 139 = 3984 closed by the 2105z lineage
  (STOP_AT_WIN terminal 1/62, WIN child 145989, adoption-pending
  projection, ck2 21:12:43Z). **rank 140 = 4508 is the next
  unclaimed queue item.** The 4 citation-closable u62 classes
  (12253/26779/29201/31765, ranks 166/193/195/203) sit behind 4508 in
  the published viable_rank order and remain adjudication-pending;
  battery-era WIN children (including 145989) create no new u62
  citation closures (verified against the addendum-6 post-state
  union). **4508 (viable_rank 140) unclaimed** (search_code 0 matches
  for 4508-battery immediately before this push; stake race protocol
  honored — if a parallel stake lands within the push window, earlier
  ck0 timestamp wins and the later session yields).
- Keys: 62 (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (blob-sha-verified 121584c039ce...,
  recomputed this session); the extraction filter reproduces
  keys-3984.txt byte-exact against the same CSV (re-verified this
  session; 15th published keys file reproduced by the filter) and
  keys-4508.txt is the 16th consecutive extraction, the second from
  the u62 children CSV. legal mean 106.2419 (min 86, max 113), 0 dup
  s5_index, 0 dup key, 0 winchild keys.
- Full-registry cross-check (the 0900z baseline 1,927 rows +
  addendum-1450z 66 + addendum2 57 + addendum3-1650z 8 + addendum3-1720z
  2 + addendum4 10 + addendum5 18 + addendum6 31 + the 29828 closure
  CSV 3 + the 16246 costchild CSV 4 + the 45072 upgrade row + the 3984
  costchild verdict CSV (145989) + the 34337 ck1 rows (958349/958373);
  union 2,066 unique kids, plus in-flight done sets at 21:2xZ: 34337 2
  / 3984 1 (closed) / 29004 25 / 34138 7 / 16831 4 / 32892 0 /
  17180 0): **0 pre-measured keys — all 62 keys are first
  cold-starts**. Dual-service 4 keys (169244/143353/166805/169215,
  partners 9274/13170/10502/7626); none has a published WIN row, so
  4508 is not citation-closable; a from-scratch battery is required.
  A WIN on 143353 (13170), 166805 (10502) or 169215 (7626) would close
  a second new@62 class (dual-closure WIN pattern).
- Kit staged from the published 3984 kit (2105z) by machine sed
  (3984 -> 4508) with **0 non-sed tokens** (the done counter already
  reads /62, so no count fix is needed this time); the
  inverse-transform roundtrip (4508 -> 3984) was verified byte-exact
  6/6 on the staged scripts. Engines sha-pinned byte-exact (jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M, 4/4
  INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 21:18:35Z: gate pp1/pp2 both
  node-exact `replay,0,5,88,0,15000000,2,2794769`, third nodes
  3,206,199 ttHits 1,825,665 (host value; pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- Kit: research/experiments/n11-4508-battery-2115z-20261222/
  (MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's alone. 11x11 empty board UNKNOWN (unchanged).
