# claim (0057z): class-6126 battery from-scratch stake (u62 band rank 142, the fourth u62-band queue item) — STAKED

- Session context: 0057z long-lane session (2350z lineage
  continuation). Self-label 0057z. The 2350z session completed the
  addendum-7 registry publication (ck1 685d624f, ck2 ce6e493c,
  fetch-back 162/162 blob-exact) and the 29004 closure cross-host
  xcheck (62/62 PASS), staked 4933 (kit bbe60810), and measured 185847
  = LOSS(2) @15M first cold-start (ck2 bf718058). An environment reset
  (~00:54Z) destroyed the local 4933 workspace (unpublished partials
  only: 143718 pp1-pp4 INDET full-budget, 185861 pp1-pp3 LOSS); this
  session rebuilt the 4933 kit byte-exact from the published repo
  (sha256sum -c MANIFEST 13/13 OK, the MANIFEST self-line is the
  true-empty-hash placeholder), restarted the detached runner
  (parallel_slice_4933.sh 100000 2; 143718 and 185861 auto-resumed,
  legal 102/109 match, pp1 gate rows node-exact vs the pre-reset
  observations), then re-fetched the tip and staked the next u62-band
  queue item. Pre-stake work for 6126: extraction filter re-verified
  against keys-3984.txt AND keys-4508.txt AND keys-4933.txt byte-exact
  (u62 children CSV, blob 121584c039ce...; all three sha256
  cross-checked), full published-verdict-rows union (the addendum-7
  post-state, machine-rebuilt from the published addendum-7 kit
  inputs) + in-flight done sets re-checked against the 62 keys.
- Queue check immediately before push: u62 band: rank 139 = 3984 closed
  by the 2105z lineage (STOP_AT_WIN terminal 1/62, WIN child 145989,
  adoption-pending projection). rank 140 = 4508 staked by the 2115z
  session, in flight (8 done at the 01:0xZ re-check). rank 141 = 4933
  staked by the 2350z lineage, in flight (1 done at the 01:0xZ
  re-check, this lane). **rank 142 = 6126 is the next unclaimed queue
  item.** The 4 citation-closable u62 classes (12253/26779/29201/31765,
  ranks 166/193/195/203) sit behind 6126 in the published viable_rank
  order and remain adjudication-pending. **6126 (viable_rank 142)
  unclaimed** (search_code 0 matches for 6126 in research/claims and
  for 6126-battery anywhere, immediately before this push; stake race
  protocol honored — if a parallel stake lands within the push window,
  earlier ck0 timestamp wins and the later session yields).
- Keys: 62 (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (blob-sha-verified 121584c039ce...); the
  extraction filter reproduces keys-3984.txt, keys-4508.txt and
  keys-4933.txt byte-exact against the same CSV (18th consecutive
  extraction, the fourth from the u62 children CSV). legal mean
  106.1290 (min 86, max 113), 0 dup s5_index, 0 dup key, 0 winchild
  keys.
- Full-registry cross-check (the addendum-7 post-state union: 8 chain
  CSVs + the 16246 closure CSV + the addendum-7 delta 69, machine-rebuilt
  from the published addendum-7 kit inputs and the saved chain bundle;
  in-flight done sets at 01:0xZ: 32892 23 / 34138 10 / 34337 16 /
  4508 8 / 4933 1): **0 registry hits.** The 62 keys serve only classes
  4933, 6126 and 13547 (serves_classes tokens), so only those three
  batteries can have measured any of them: **2 pre-measured keys, both
  LOSS(2), both with published raws** — 185847 (4933 battery ck2
  bf718058, gate 4/4 node-exact 5,370,801 result=2 @15M, third A/B
  pair-identical 6,299,088) and 218829 (13547 battery 1050z kit, gate
  4/4 node-exact 14,001,874 result=2 @15M, third A/B at 15M
  runlimit:cap -> A30/B30 @30M resolved result=2 pair-identical,
  expansion 16,736,318 (ttHits 8,405,431), the 660015-type
  third-escalation record). Both
  pre-measured per-key raws (done/gate/legal/third) are copied into
  this kit's output/raw byte-exact so the runner's skip-grep resumes
  past them and the merge includes them in published priority order.
  **60 keys are first cold-starts.** Dual-service 2 keys (185847
  partner 4933, 218829 partner 13547); neither has a published WIN row
  (both LOSS(2)), so 6126 is not citation-closable; a from-scratch
  battery is required. No dual-closure WIN opportunity remains for
  6126 via 185847/218829 (both resolved LOSS(2), adoption-pending).
- Kit staged from the published 4933 kit (2350z) by machine sed
  (4933 -> 6126) with 0 non-sed tokens (the done counter already reads
  /62); the inverse-transform roundtrip (6126 -> 4933) was verified
  byte-exact 6/6 on the staged scripts. Engines sha-pinned byte-exact
  (jsreplay 845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M, 4/4
  INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 01:07:26Z: gate pp1/pp2 both node-exact
  `replay,0,5,88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits
  1,825,665 (host value; pin judgment is nodes 3,206,199 +
  ttOverwrites=66,792) ttOverwrites=66792, clean.
- Kit: research/experiments/n11-6126-battery-0057z-20261223/
  (MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's
  alone. 11x11 empty board UNKNOWN (unchanged).
