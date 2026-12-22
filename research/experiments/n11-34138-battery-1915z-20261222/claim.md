# claim (1915z): class-34138 battery from-scratch stake (u61 band rank 137, next unclaimed after the 32892 stake) — STAKED

- Session context: 1915z long-lane session. Self-label 1915z. Pre-stake
  work this session: no new main clobber in the 17:30-19:18Z window
  (last XCC-lane stale-tree clobber remains bf1854c933, 17:04Z,
  restored by 1620z), extraction filter re-verified against
  keys-32892.txt byte-exact, full published-verdict-rows union
  re-checked against the 61 keys (0 hits).
- Queue check immediately before push: rank 134 = 29004 in flight
  (1750z-b, 14/61 done markers at 19:2xZ), rank 135 = 29828 closed
  (1830z, STOP_AT_WIN 3/61, WIN child 889273 dual-service 29828+34796),
  rank 136 = 32892 staked (1830z, 19:13:38Z, in flight, measurement
  running). **34138 (viable_rank 137) unclaimed** (search_code 0
  matches for 34138-battery immediately before this push; stake race
  protocol honored -- if a parallel stake lands within the push
  window, earlier ck0 timestamp wins per the 9809 precedent and the
  later session yields). Rank 138 = 34337 remains the last u61-band
  queue item after this one.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV (blob-sha-verified bd0c99a16a01...,
  recomputed this session); the extraction filter reproduces
  keys-32892.txt byte-exact (re-verified immediately before the new
  extraction; the 12th published keys file reproduced by the filter)
  and keys-34138.txt is the 13th consecutive extraction. legal mean
  104.0984 (min 88, max 113), 0 dup s5_index, 0 dup key, 0 winchild.
- Full-registry cross-check (all published verdict-row files: the
  0900z baseline published-verdict-rows.csv 1,927 rows + addendum-1450z
  66 + addendum2 57 + addendum3-1650z 8 + addendum3-1720z 2 + addendum4
  10 + addendum5 18 + the 29828 closure CSV 3 + the 16246 costchild CSV
  4, plus the 29004 in-flight measured kids at 19:2xZ): **0
  pre-measured keys -- all 61 keys are first cold-starts; 0
  dual-service keys** (every class-34138 child has serves_count = 1,
  serves class 34138 only), so no cross-class WIN witness can exist
  and 34138 is not citation-closable; a from-scratch battery is
  required.
- Kit staged from the published 32892 kit (1830z) by machine sed
  (32892 -> 34138); the sed roundtrip (34138 -> 32892) was verified
  byte-exact 6/6 on the staged scripts. Engines sha-pinned byte-exact
  (jsreplay 845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M, 4/4
  INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 19:27:13Z: gate pp1/pp2 both
  node-exact `replay,0,5,88,0,15000000,2,2794769`, third nodes
  3,206,199 ttHits 1,825,665 (host value; pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- Kit: research/experiments/n11-34138-battery-1915z-20261222/
  (MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's alone. 11x11 empty board UNKNOWN (unchanged).
