# claim (1830z): class-32892 battery from-scratch stake (u61 band rank 136, next unclaimed after the 29828 closure) — STAKED

- Session context: 1830z long-lane session (same session as the 29004
  kit xcheck c6693617a6, the 29828 battery stake + same-session
  closure a51fa0193/2ff855bc0/524446495, and the winchildren xcheck
  c31e68ae4). Self-label 1830z.
- Queue check immediately before push: rank 127 = 16831 in flight
  (1550z), rank 128 = 17004 closed (1650z), rank 129 = 17044 closed
  (1720z), rank 130 = 17180 in flight (1650z), rank 131 = 23763 closed
  (1750z, STOP_AT_WIN 9/61, WIN child 753380), rank 132 = 26782
  citation-closable (adjudication pending, skipped by the queue),
  rank 133 = 28750 closed (1720z, STOP_AT_WIN 3/61, WIN child 873840),
  rank 134 = 29004 in flight (1750z-b, 11/61 keys at 18:54Z; xchecked
  by this session), rank 135 = 29828 closed (1830z, this session,
  STOP_AT_WIN 3/61, WIN child 889273 dual-service 29828+34796).
  **32892 (viable_rank 136) unclaimed** (search_code 0 matches for
  32892-battery immediately before this push; stake race protocol
  honored -- if a parallel stake lands within the push window, earlier
  ck0 timestamp wins per the 9809 precedent and the later session
  yields).
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV (blob-sha-verified bd0c99a16a01...,
  recomputed this session); the extraction filter reproduces
  keys-29828.txt byte-exact (11th consecutive repro) and
  keys-32892.txt is the 12th consecutive extraction (independent awk
  re-extraction byte-identical). legal mean 104.4426 (min 84, max 113),
  0 dup s5_index, 0 dup key, 0 winchild.
- Full-registry cross-check (addendum-5 post-state union, 2,082
  pair-unique rows / 2,032 unique kids / 97 WIN / 0 verdict conflicts,
  reconstructed from the published files this session): **1
  pre-measured key -- 559751 = LOSS(2) (16831 kit, 1550z)**; the other
  60 keys are first cold-starts. Dual-service 2 keys (559751+16831
  priority 26, 943591+33072 priority 69); 559751's registry row is
  LOSS(2) (not WIN) and 943591 is not in the registry at all, so 32892
  is not citation-closable.
- Kit staged from the published 29828 kit (1830z) by machine sed
  (29828 -> 32892); the sed roundtrip (32892 -> 29828) was verified
  byte-exact 6/6 on the staged scripts. Engines sha-pinned byte-exact
  (jsreplay 845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M, 4/4
  INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 19:10:50Z: gate pp1/pp2 both
  node-exact `replay,0,5,88,0,15000000,2,2794769`, third nodes
  3,206,199 ttHits 1,825,665 (host value; pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- Kit: research/experiments/n11-32892-battery-1830z-20261222/
  (MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's alone. 11x11 empty board UNKNOWN (unchanged).
