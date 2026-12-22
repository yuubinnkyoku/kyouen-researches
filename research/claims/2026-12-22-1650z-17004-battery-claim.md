# claim (1650z): class-17004 battery from-scratch (u61 band rank 128, next unclaimed after the 16831 stake)

- Session context: 1650z long-lane session. This session first verified the
  restore of the second stale-tree clobber (bb302028c3, XCC lane, 16:35:22Z,
  third stale-tree push incident on main): the parallel 1630z session's
  restore ck1-ck7/ckA1-ckA2 re-added the 1610z e37 kit (49 files), the
  16246/16831 kit dirs, claims, K2835/K2836 items and session logs, all
  blob-SHA or name+size byte-exact vs pre-clobber 0e2578329f per this
  session's independent re-fetch (the single 16831-claim diff vs
  pre-clobber is the managing session's legitimate env-reset-#9 addendum).
  The u61 band queue head: ranks 110-124 as published (8825/6503 closed,
  13547/3610/3822/4596/6860/6961/9176/9378/9710/9809/12200 staked in
  flight, 7486/9435 skipped as citation-closable), rank 125 = 14568 closed
  (parallel session, STOP_AT_WIN 2/61, WIN child 392668
  adoption-pending), rank 126 = 16246 closed (STOP_AT_WIN 4/61, WIN
  children 547560/528105/547566), rank 127 = 16831 staked by the 1550z
  session (in flight). **This session stakes viable_rank 128 = 17004@61
  (groups_served 3)**, the next unclaimed class needing a battery, as a
  from-scratch STOP_AT_WIN battery. Stake race disclosure: claims listing
  re-fetched immediately before this push (0 matches for 17004); if a
  parallel stake lands within the push window, earlier ck0 timestamp wins
  per the 9809 precedent and the later session yields.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV; extraction filter reproduces the published
  keys-8825.txt and keys-16831.txt byte-exact (contains-semantics, 21st
  consecutive). legal mean 100.7049 (min 84, max 111), priorities
  131..7208, 0 dup s5_index, 0 dup key, 0 winchild. Full-registry
  cross-check (2,113-row combined registry = 1,927-row 0900z
  published-verdict-rows.csv + 66-row 1450z addendum + 57-row 1500z
  addendum2 + 57-row 12213 closure verdict CSV + 4-row 16246 closure
  verdict CSV + 2-row 14568 closure verdict CSV, 2,011 unique kids): 0
  pre-measured keys among the 61; all 61 are first cold-starts under this
  lineage. Dual-service 5 keys: 561868 (17004 + 17180, priority 131),
  561903 (17004 + 18134, priority 132), 561938 (17004 + 18958, priority
  133), 561960 (17004 + 19659, priority 134), 556599 (16635 + 17004,
  priority 135), all first cold-starts (0 registry rows); 17180 is a
  u61-band new@61 class (viable_rank 130, never staked), 18134 closed
  0650z with 561903 among its 58 unmeasured remaining keys, 18958/19659/
  16635 earlier-band kits with these dual keys UNMEASURED in the 0900z
  citation audit.
- Kit staged from the published 16831 kit (1550z, restored post-clobber,
  MANIFEST-verified 12/12 this session) by machine sed (16831 -> 17004);
  the sed roundtrip reproduces all 6 derived scripts byte-exact (6/6),
  and two independent staging runs are byte-exact identical (10/10
  files). Engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...). Protocol
  unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery, third A/B
  at resolving cap, A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 17:02:50Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792, per the 1450z lesson)
  ttOverwrites=66792, clean.
- Kit: research/experiments/n11-17004-battery-1650z-20261222/
  (MANIFEST-sha256 13 lines, self-line empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
  17004 is a projection input class under ifadopted_r6, not an adjudicated
  verdict.
- **11x11 empty board: UNKNOWN (unchanged).**
- Closure addendum (1650z, measurement by this session): STOP_AT_WIN
  terminal 2/61. WIN child 561903 (17004 + 18134, priority 132): gate
  4/4 fresh-cold node-exact WIN(1) @15M (6,401,251, legal 98), third
  A/B pair-identical WIN(1) @15M (7,532,681) - adoption-pending
  scratch, verdict NOT consumed, adjudication is the chain owner's;
  under the STOP_AT_WIN convention a published WIN child closes every
  class it serves, so 17004 is closable and 18134 (closed 0650z) gains
  a second independent WIN witness; both are ifadopted_r6 projection
  inputs. In-flight completion 561868 (17004 + 17180, priority 131):
  gate pp1-pp4 INDET(0) @15M full budget node-exact (15,000,000), 30M
  battery b1-b4 LOSS(2) node-exact (16,117,821), third A/B
  pair-identical LOSS(2) @30M (19,492,933), legal 96. k18cal END
  bracket PASS 17:28:01Z (manual per the stop-at-win END-bypass
  lesson): gate 2794769 2x node-exact, third 3206199 ttOv=66792
  clean. Determinism: verdict CSV (md5 27202be45005473b555ffd8aa3e3c0a9),
  merged raws, and audit output all 2-run byte-exact. Closure
  published ck1 3c7a100a (raws) / ck2 0cf43079 (verdict CSV + audit).
- status: CLOSED (STOP_AT_WIN terminal 2/61 at 17:12:54Z; WIN child 561903
  adoption-pending, in-flight completion 561868 LOSS(2) @30M battery disclosed; 59 keys
  unmeasured, completeness not claimed; verdicts NOT consumed)
