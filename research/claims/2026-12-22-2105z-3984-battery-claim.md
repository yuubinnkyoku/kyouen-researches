# claim (2105z): class-3984 battery from-scratch stake (u62 band rank 139, the first u62-band queue item after u61 exhaustion) — CLOSED (STOP_AT_WIN terminal 1/62, WIN child 145989)

- Session context: 2105z long-lane session. Self-label 2105z. This
  session first prepared a 34337 stake (extraction + kit staging +
  k18cal START PASS 21:00:38Z local), then detected the parallel
  2020z session's 34337 ck0 (20:59:14Z) on the re-fetched tip and
  **yielded the 34337 race without pushing** (earlier ck0 timestamp
  wins per the 9809 precedent). Pre-stake work for 3984: no new main
  clobber in the 20:51-21:0xZ window, extraction filter re-verified
  against keys-34138.txt byte-exact (u61 children CSV), full
  published-verdict-rows union + in-flight done sets re-checked
  against the 62 keys (0 hits), and the u62 cross-band citation audit
  re-run against the addendum-6 post-state registry (see README).
- Queue check immediately before push: u61 band fully claimed (rank
  138 = 34337 staked by 2020z, in flight). u62 band queue head =
  viable_rank 139 = 3984@62. The 4 citation-closable u62 classes
  (12253/26779/29201/31765, ranks 166/193/195/203) sit behind 3984 in
  the published viable_rank order and remain adjudication-pending;
  battery-era WIN children create no new u62 citation closures
  (verified this session against the addendum-6 post-state).
  **3984 (viable_rank 139) unclaimed** (search_code 0 matches for
  3984-battery immediately before this push; stake race protocol
  honored — if a parallel stake lands within the push window, earlier
  ck0 timestamp wins and the later session yields).
- Keys: 62 (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV (blob-sha-verified 121584c039ce...,
  recomputed this session); the extraction filter reproduces
  keys-34138.txt byte-exact against the u61 children CSV (re-verified
  this session; 13th published keys file reproduced) and keys-3984.txt
  is the 15th consecutive extraction, the first from the u62 children
  CSV. legal mean 106.4194 (min 86, max 113), 0 dup s5_index, 0 dup
  key, 0 winchild keys.
- Full-registry cross-check (the 0900z baseline 1,927 rows +
  addendum-1450z 66 + addendum2 57 + addendum3-1650z 8 +
  addendum3-1720z 2 + addendum4 10 + addendum5 18 + addendum6 31 +
  the 29828 closure CSV 3 + the 16246 costchild CSV 4 + the 45072
  upgrade row, plus in-flight done sets at 21:0xZ: 29004 25 / 34138 7
  / 16831 4 / 32892 0 / 17180 0): **0 pre-measured keys — all 62 keys
  are first cold-starts**. Dual-service 4 keys (145989/142892/145579/
  145974, partners 6439/12741/10056/7118); none has a published WIN
  row, so 3984 is not citation-closable; a from-scratch battery is
  required. A WIN on 145974 (7118) or 142892 (12741) would close a
  second new@62 class (dual-closure WIN pattern).
- Kit staged from the published 34138 kit (1915z) by machine sed
  (34138 -> 3984) plus one disclosed count fix (parallel_slice_3984.sh
  done counter /61 -> /62; the only non-sed token); the
  inverse-transform roundtrip (3984 -> 34138 and /62 -> /61) was
  verified byte-exact 6/6 on the staged scripts. Engines sha-pinned
  byte-exact (jsreplay 845856175d3c..., third_impl 08ea958ff59c...,
  k18.csv ece228430fce...). Protocol unchanged: gate 4 fresh-cold
  @15M, 4/4 INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 21:03:09Z: gate pp1/pp2 both
  node-exact `replay,0,5,88,0,15000000,2,2794769`, third nodes
  3,206,199 ttHits 1,825,665 (host value; pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- Kit: research/experiments/n11-3984-battery-2105z-20261222/
  (MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's alone. 11x11 empty board UNKNOWN (unchanged).

## Closure addendum (2105z, 21:10:07Z terminal)

- STOP_AT_WIN terminal 1/62: **WIN child 145989** (dual-service
  3984 + 6439), first key in published priority order. Gate 4/4
  fresh-cold WIN node-exact @15M (nodes 4,251,242), third A/B
  pair-identical WIN @15M (nodes 4,962,344), legal 90 == expected,
  verdict CSV row identical-pair, 0 mismatches.
- k18cal END bracket PASS at 21:11:30Z (manual run; STOP_AT_WIN
  bypasses the END block): gate 2x node-exact 2794769, third
  3,206,199 ttOverwrites=66,792. START bracket PASS at 21:03:09Z.
- 61 keys unmeasured, completeness not claimed. In-flight partials
  disclosed (142892: legal + gate pp1/pp2 LOSS-result
  10,179,644 node-identical, incomplete; 145579: legal probe only).
- 145989 is adoption-pending scratch; adjudication is the chain
  owner's alone. Cross-host xcheck pending per the 1500z convention.
  6439 already holds WIN 223358 (its own 0600z battery): 145989 is a
  second independent cross-battery WIN witness for 6439 and the
  first for 3984 (adoption-pending projections).
- audit_3984.py latent path bug recorded, unfixed (pinned
  stake-time scripts; disclosure only). Closure audit per the 29828
  convention. 11x11 empty board UNKNOWN (unchanged); verdicts NOT
  consumed.
