# claim (1720z): class-17044 battery from-scratch (u61 band rank 129, next unclaimed after the 17004 stake)

- Session context: 1720z long-lane session. This session began immediately
  after the 1620z session's restore of the second stale-tree clobber
  lineage (bb302028c3, detected by the 1630z session; bf1854c933 removed
  the e37 kit PROOF.md and 16246 closure evidence, restored by 1620z
  ck1-ck3 at 17:19:30-17:20:17Z). Tip checked at session start
  (71efd5f568, 17:20:17Z) with the first list_commits sweep: no new
  stale-tree push detected. The u61 band queue head: ranks 110-124 as
  published (8825/6503 closed, 13547/3610/3822/4596/6860/6961/9176/
  9378/9710/9809/12200 staked in flight, 7486/9435 skipped as
  citation-closable), rank 125 = 14568 closed (STOP_AT_WIN 2/61, WIN
  child 392668 adoption-pending), rank 126 = 16246 closed (STOP_AT_WIN
  4/61, WIN children 547560/528105/547566), rank 127 = 16831 staked by
  the 1550z session (in flight), rank 128 = 17004 staked by the 1650z
  session (in flight). **This session stakes viable_rank 129 = 17044@61
  (groups_served 3)**, the next unclaimed class needing a battery, as a
  from-scratch STOP_AT_WIN battery. Stake race disclosure: claims listing
  re-fetched immediately before this push (0 matches for 17044); if a
  parallel stake lands within the push window, earlier ck0 timestamp wins
  per the 9809 precedent and the later session yields.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV; extraction filter reproduces the published
  keys-8825.txt, keys-16831.txt and keys-17004.txt byte-exact
  (contains-semantics, 22nd consecutive). legal mean 105.6393 (min 90,
  max 113), priorities 130..7230, 0 dup s5_index, 0 dup key, 0 winchild.
  Full-registry cross-check (2,113-row combined registry = 1,927-row
  0900z published-verdict-rows.csv + 66-row 1450z addendum + 57-row
  1500z addendum2 + 57-row 12213 closure verdict CSV + 4-row 16246
  closure verdict CSV + 2-row 14568 closure verdict CSV, 2,011 unique
  kids): 0 pre-measured keys among the 61; all 61 are first cold-starts
  under this lineage. Dual-service 6 keys: 1154047404513690624:549755813896
  (17044 + 26782, priority 130), 1161928703861719040:65600 (17044 +
  26776, priority 141), 1161928703862767616:64 (17044 + 25487, priority
  142), 1161928704935460864:64 (17044 + 26060, priority 144),
  1161929803373346816:64 (17044 + 26516, priority 145),
  1163054603768561664:64 (15831 + 17044, priority 147), all first
  cold-starts (0 registry rows, verified this session); 26782 is a
  u61-band citation-closable class (viable_rank 132, adjudication
  pending), 26776/25487/26060/26516/15831 are earlier-band classes
  (viable_rank 20/19/45/107/41 per the published per-class summary).
- Kit staged from the published 17004 kit (1650z) by machine sed
  (17004 -> 17044); the staging source was sha256-verified 12/12 against
  its published MANIFEST pins before sed; the sed roundtrip reproduces
  all 6 derived scripts byte-exact (6/6), and two independent staging
  runs are byte-exact identical (10/10 files). Engines sha-pinned
  byte-exact (jsreplay 845856175d3c..., third_impl 08ea958ff59c...,
  k18.csv ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M,
  4/4 INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 17:25:42Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792, per the 1450z lesson)
  ttOverwrites=66792, clean.
- Kit: research/experiments/n11-17044-battery-1720z-20261222/
  (MANIFEST-sha256 13 lines, self-line empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
  17044 is a projection input class under ifadopted_r6, not an
  adjudicated verdict.
- **11x11 empty board: UNKNOWN (unchanged).**
- Closure (1720z, same session): **CLOSED -- STOP_AT_WIN terminal
  2/61, WIN child 556350** (1161928703861719040:65600, dual-service
  17044 + 26776; gate 4/4 node-exact 5,021,573 @15M, third A/B
  pair-identical 5,834,486 @15M, two-impl; adoption-pending scratch,
  projection input under ifadopted_r6, NOT an adjudicated verdict).
  1 LOSS(2) (495295 = 1154047404513690624:549755813896, dual-service
  17044 + 26782; gate 9,513,026 / third 11,622,139 @15M, two-impl;
  post-stop in-flight completion, launched 17:28:16Z before the
  STOP_FIRST_WIN marker 17:33:44Z, disclosed in the completion console).
  k18cal END PASS 17:38:03Z. Closure audit 34/34 PASS (2-run
  byte-exact). Verdict CSV 2 rows, 0 mismatches. 59 keys unmeasured,
  completeness NOT claimed. **11x11 empty board: UNKNOWN (unchanged);
  verdicts NOT consumed.**
