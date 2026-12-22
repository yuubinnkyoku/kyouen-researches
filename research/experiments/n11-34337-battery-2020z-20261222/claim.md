# claim (2020z): class-34337 battery STAKED -- u61-band viable_rank 138 (the last unclaimed queue item), 61 keys, 2 pre-measured LOSS(2) dual-service, 59 first cold-starts, not citation-closable

- Session context: 2020z long-lane session (same session as the
  32892/34138 kit xchecks 04b089fd27, the registry addendum-6
  publication c29bb89ec8..ef375df96d, and the 29828-closure cross-host
  xcheck 15b579f0/3a5a1fc2, 67/67 checks PASS).
- Scope: from-scratch class-34337 battery (viable_rank 138,
  groups_served 3), the last unclaimed class of the 138-item u61
  queue. 61 keys machine-extracted from the published children CSV
  (blob-sha-verified bd0c99a16a01...; 14th consecutive extraction,
  filter re-verified byte-exact against keys-34138.txt immediately
  before). legal mean 103.3279 (min 90, max 113), 0 dup s5_index,
  0 dup key, 0 winchild.
- Full-registry cross-check (addendum-6 post-state, 2,063 unique
  kids / 98 WIN rows reconstructed from the published files): 2
  pre-measured keys, both dual-service and both LOSS(2) -- 958493
  (34513 kit, 1500z; serves 34337+34513, priority 23) and 955911
  (34217 kit, 0040z; serves 34217+34337, priority 28). 34337 is
  therefore NOT citation-closable; the other 59 keys are first
  cold-starts and are the battery's measurement set (pre-measured
  keys excluded per the cache-reuse convention).
- Kit staged from the published 34138 kit (1915z) by machine sed
  (34138 -> 34337), sed roundtrip verified byte-exact 6/6; engines
  sha-pinned (jsreplay 845856175d3c..., third_impl 08ea958ff59c...,
  k18.csv ece228430fce...). k18cal START bracket PASS at 20:57:32Z
  (gate 2x node-exact 2794769, third 3206199 / ttOverwrites 66792 /
  quads 95670 / memoPower 22).
- Protocol unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M
  battery, third A/B at resolving cap, A30/B30 escalation,
  STOP_AT_WIN. Measurements are adoption-pending scratch; verdicts
  NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).
