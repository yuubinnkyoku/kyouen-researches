# claim (1750z): class-23763 battery from-scratch (u61 band rank 131, next unclaimed after the 17180 stake)

- Session context: 1750z long-lane session. First list_commits sweep at
  session start (tip 8b4f76bd66, 17:32:02Z): no new stale-tree push
  detected (no clobber #4; the bf1854c933 lineage remains restored and
  audited per the 1620z/1700z sessions). Disclosure: two parallel
  sessions both published a "registry addendum-3" (1650z 17:39:12Z and
  1720z 17:44:16Z; distinct kit directories, read-only incorporations,
  no file conflict). The u61 band queue head: ranks 110-124 as
  published (8825/6503 closed, 13547/3610/3822/4596/6860/6961/9176/
  9378/9710/9809/12200 staked in flight, 7486/9435 skipped as
  citation-closable), rank 125 = 14568 closed (STOP_AT_WIN 2/61, WIN
  child 392668 adoption-pending), rank 126 = 16246 closed (STOP_AT_WIN
  4/61, WIN children 547560/528105/547566), rank 127 = 16831 staked by
  the 1550z session (in flight, 4 keys all LOSS(2)), rank 128 = 17004
  closed (1650z, STOP_AT_WIN 2/61, WIN child 561903), rank 129 =
  17044 closed (1720z, STOP_AT_WIN 2/61, WIN child 556350, dual-service
  17044 + 26776), rank 130 = 17180 staked by the 1650z session (in
  flight), rank 132 = 26782 citation-closable (adjudication pending,
  skipped by the queue). **This session stakes viable_rank 131 =
  23763@61 (groups_served 3)**, the next unclaimed class needing a
  battery, as a from-scratch STOP_AT_WIN battery. Stake race
  disclosure: claims listing re-fetched immediately before this push
  (0 matches for 23763); if a parallel stake lands within the push
  window, earlier ck0 timestamp wins per the 9809 precedent and the
  later session yields.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV (sha256-pinned 4168d09a0672...); the
  extraction filter reproduces the published keys-17004.txt and
  keys-17044.txt byte-exact (re-verified this session; the streak was
  counted 23rd/24th by the 17180 stake). legal mean 101.8361 (min 82,
  max 111), priorities 136..7216, 0 dup s5_index, 0 dup
  key, 0 winchild. Full-registry cross-check (combined registry union,
  2,019 unique kids = 0900z 1,927 + 1450z 66 + 1500z 57 +
  12213/16246/14568/17004/17044 closure CSVs + 1650z/1720z addendum-3
  outputs incl. 16831 in-flight raws): **2 pre-measured keys** --
  716705 (LOSS(2) two-impl @15M, gate 5,261,667 / third 6,086,268,
  from the 22150 battery) and 739699 (LOSS(2) two-impl @15M, gate
  2,830,771 / third 3,187,004, from the 22886 battery); the other 59
  keys are first cold-starts. Dual-service 5 keys (priorities 136-140):
  684015 (+21286, cold), 716705 (+22150, pre-measured LOSS(2)),
  739699 (+22886, pre-measured LOSS(2)), 753380 (+23426, cold),
  549345 (+16310, cold); partners are earlier-band classes (viable_rank
  82/65/44/13/42 per the published per-class summary) with no WIN row
  on these dual keys, so 23763 is not citation-closable. Per the 9809
  precedent the 2 pre-measured keys are re-measured fresh first
  (cross-host node-exact reproduction expected), then the battery
  continues down the priority order.
- Kit staged from the published 17004 kit (1650z) by machine sed
  (17004 -> 23763); the staging source was sha256-verified 12/12 against
  its published MANIFEST pins before sed; the sed roundtrip reproduces
  all 6 derived scripts byte-exact (6/6), and two independent staging
  runs are byte-exact identical (10/10 files). Engines sha-pinned
  byte-exact (jsreplay 845856175d3c..., third_impl 08ea958ff59c...,
  k18.csv ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M,
  4/4 INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 17:46:23Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792, per the 1450z lesson)
  ttOverwrites=66792, clean.
- Kit: research/experiments/n11-23763-battery-1750z-20261222/
  (MANIFEST-sha256 13 lines, self-line empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
  23763 is a projection input class under ifadopted_r6, not an
  adjudicated verdict.
- **11x11 empty board: UNKNOWN (unchanged).**

- Closure (1750z, same session): **CLOSED -- STOP_AT_WIN terminal
  9/61, WIN child 753380** (1157426204014280704:65536, dual-service
  23426 + 23763; gate 4/4 node-exact 11,628,652 @15M, third A/B
  pair-identical 13,711,509 @15M, two-impl; adoption-pending scratch,
  projection input under ifadopted_r6, NOT an adjudicated verdict).
  8 LOSS(2) two-impl @15M (684015/716705/739699/549345/760060/760112/
  760113/760114, 0 gate-vs-third mismatches); 716705 and 739699
  reproduce the published 22150/22886 battery rows node-exact
  (cross-host, fresh cold-start). Post-stop in-flight completions
  disclosed: 760113 (18:24:35Z) and 760060 (18:25:56Z, dedicated
  completion run in output/completion-console-1750z.txt), both
  launched before the STOP_FIRST_WIN marker 18:22:04Z. k18cal END
  PASS 18:26:38Z. Closure audit 118/118 PASS (2-run byte-exact).
  Verdict CSV 9 rows, 0 mismatches. 52 keys unmeasured, completeness
  NOT claimed. **11x11 empty board: UNKNOWN (unchanged); verdicts NOT
  consumed.**
