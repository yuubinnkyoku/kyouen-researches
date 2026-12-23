# claim (2350z): class-4933 battery from-scratch stake (u62 band rank 141, the third u62-band queue item) — STAKED

- Session context: 2350z long-lane session. Self-label 2350z. This
  session first completed the addendum-7 registry publication (kit ck1
  685d624f, log+claim ck2 ce6e493c, fetch-back 162/162 blob-exact) and
  the 29004 closure cross-host xcheck (62/62 PASS, ck1 910b8581 / ck2
  1cd89c51), then re-fetched the tip and staked the next u62-band queue
  item. Pre-stake work for 4933: extraction filter re-verified against
  keys-3984.txt AND keys-4508.txt byte-exact (u62 children CSV, blob
  121584c039ce...; both sha256 cross-checked against the published
  MANIFEST values), full published-verdict-rows union (the addendum-7
  post-state 2,182 rows / 2,132 kids, machine-rebuilt from the
  published addendum-7 kit inputs) + in-flight done sets re-checked
  against the 62 keys (0 hits).
- Queue check immediately before push: u62 band: rank 139 = 3984 closed
  by the 2105z lineage (STOP_AT_WIN terminal 1/62, WIN child 145989,
  adoption-pending projection). rank 140 = 4508 staked by the 2115z
  session, in flight (8 done at the 00:5xZ re-check). **rank 141 = 4933
  is the next unclaimed queue item.** The 4 citation-closable u62
  classes (12253/26779/29201/31765, ranks 166/193/195/203) sit behind
  4933 in the published viable_rank order and remain
  adjudication-pending; the battery-era WIN children (145989/494939/
  140131) create no new citation closures among u62-band queue items
  at viable_rank >= 139 (served classes: 3984/17180/29004 parents
  closed, 6439 rank 56 and 16635 rank 43 u61-range; re-verified
  against the u62 children CSV + per-class summary this session).
  **4933 (viable_rank 141) unclaimed** (claims listing + experiments
  listing re-checked immediately before this push; stake race protocol
  honored — if a parallel stake lands within the push window, earlier
  ck0 timestamp wins and the later session yields).
- Keys: 62 (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (blob-sha-verified 121584c039ce...); the
  extraction filter reproduces keys-3984.txt and keys-4508.txt
  byte-exact against the same CSV (17th consecutive extraction, third
  from the u62 children CSV). legal mean 105.7258 (min 86, max 113), 0
  dup s5_index, 0 dup key, 0 winchild keys.
- Full-registry cross-check (the addendum-7 post-state: 8 chain CSVs +
  16246 closure + addendum-7 delta 69 = 2,182 pair-unique rows / 2,132
  unique kids; in-flight done sets at 00:5xZ: 32892 23 / 34138 10 /
  34337 16 / 4508 8): **0 pre-measured keys — all 62 keys are first
  cold-starts**. Dual-service 2 keys (185847 partner 6126, 143718
  partner 13547); neither has a published WIN row, so 4933 is not
  citation-closable; a from-scratch battery is required. A WIN on
  185847 or 143718 would close a second class (dual-closure WIN
  pattern).
- Kit staged from the published 4508 kit (2115z) by machine sed
  (4508 -> 4933) with 0 non-sed tokens (the done counter already reads
  /62); the inverse-transform roundtrip (4933 -> 4508) was verified
  byte-exact 6/6 on the staged scripts. Engines sha-pinned byte-exact
  (jsreplay 845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M, 4/4
  INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 00:30:51Z: gate pp1/pp2 both node-exact
  `replay,0,5,88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits
  1,825,665 (host value; pin judgment is nodes 3,206,199 +
  ttOverwrites=66,792) ttOverwrites=66792, clean.
- Kit: research/experiments/n11-4933-battery-2350z-20261222/
  (MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's
  alone. 11x11 empty board UNKNOWN (unchanged).
