# claim (1750z-b): class-29004 battery from-scratch stake (u61 band rank 134, next unclaimed after the 28750 stake) — CLOSED (STOP_AT_WIN terminal 38/61, WIN child 140131, resumed and closed by the 2130z session)

- Session context: 1750z-b long-lane session (same session as the
  17180 kit xcheck 24290ab002, the registry addendum-4 canonical merge
  7f7b57ca8c / c016cf78cf / 03600f1c2b, and the 28750 kit xcheck
  a3a38df9c2). Self-label 1750z-b: the parallel 1750z instance staked
  23763 (rank 131) at 17:47:50Z.
- Queue check immediately before push: rank 127 = 16831 in flight
  (1550z), rank 128 = 17004 closed (1650z), rank 129 = 17044 closed
  (1720z), rank 130 = 17180 in flight (1650z), rank 131 = 23763 in
  flight (parallel 1750z), rank 132 = 26782 citation-closable
  (adjudication pending, skipped by the queue), rank 133 = 28750 in
  flight (1720z, staked 18:02:59Z). **29004 (viable_rank 134)
  unclaimed** (search_code 0 matches for 29004-battery immediately
  before this push; stake race protocol honored -- if a parallel stake
  lands within the push window, earlier ck0 timestamp wins per the
  9809 precedent and the later session yields).
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV (blob-sha-verified bd0c99a16a01...); the
  extraction filter reproduces keys-17180.txt and keys-28750.txt
  byte-exact (7th/8th consecutive repros this session) and
  keys-29004.txt is the 9th consecutive byte-exact extraction. legal
  mean 101.0328 (min 78, max 111), 0 dup s5_index, 0 dup key,
  0 winchild.
- Full-registry cross-check (addendum-4 post-state union, 2,064
  pair-unique rows / 2,019 unique kids): 2 pre-measured keys -- 840450
  (LOSS(2) via the 27514 battery kit) and 858742 (LOSS(2) via the
  28120 battery kit); 59 first cold-starts. Dual-service 5 keys
  (840450+27514, 858742+28120, 870734+28604, 509715+15151,
  562437+17061); no WIN row on any dual key, so 29004 is not
  citation-closable. Per the 9809 precedent the pre-measured keys are
  re-measured fresh first, then the battery continues down the
  priority order.
- Kit staged from the published 28750 kit (1720z) by machine sed
  (28750 -> 29004); the staging source pins were re-verified 12/12
  against its published MANIFEST this session (the 28750 xcheck)
  before sed. Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third
  A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 18:12:47Z: gate pp1/pp2 both
  node-exact `replay,0,5,88,0,15000000,2,2794769`, third nodes
  3,206,199 ttHits 1,825,665 (host value; pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- Kit: research/experiments/n11-29004-battery-1750z-b-20261222/
  (MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's alone. 11x11 empty board UNKNOWN (unchanged).

## Closure addendum (2130z)

- STOP_AT_WIN terminal 38/61 at 22:40:36Z: **WIN child 140131**
  (gate 4/4 node-exact 11,321,357 @15M, third A/B pair-identical
  13,440,605 ttOv 9,246,301 clean, legal 89==89), the first WIN
  witness for the class 29004 (140131 is not dual-service). Verdict
  CSV 38 rows 0 mismatches (1 WIN + 37 LOSS(2)), merged raws 152/76
  rows, k18cal START/RESUME-2130z/RESUME-2130z-B/END brackets all
  pin-matched. 23 keys unmeasured, completeness not claimed.
- Resume disclosure: 1750z-b last commit ck8 20:01:49Z (25/61); the
  2130z session measured keys 26-38 per-slice (ck9-ck16), one
  environment reset disclosed (workspace rebuilt from published
  sources, post-reset calibration bracket PASS), six killed-slice
  resume events all skip-grep with zero data loss.
- Cross-host xcheck of the terminal key pending per the 1500z
  convention. Verdicts NOT consumed; the WIN row is adoption-pending
  scratch; adjudication is the chain owner's alone.
- 11x11 empty board UNKNOWN (unchanged).
