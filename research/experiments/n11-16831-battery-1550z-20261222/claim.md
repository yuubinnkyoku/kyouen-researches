# claim (1550z): class-16831 battery from-scratch (u61 band rank 127, next unclaimed after the 16246 closure)

- Session context: 1550z long-lane session (same session that yielded the
  14568 stake to the parallel 1550z session per the 9809 precedent with a
  two-host byte-exact staging verification, then closed rank 126 = 16246
  as a STOP_AT_WIN terminal 4/61 battery with 3 WIN children -- closure
  ck1-ck3 45a9f7d5/4c4b448a/d782a269, env reset ~16:20Z disclosed with
  byte-exact deterministic recovery from the published ck1 raws). The u61
  band queue head is consumed in published viable_rank order: ranks
  110-124 as published (8825/6503 closed, 13547/3610/3822/4596/6860/6961/
  9176/9378/9710/9809/12200 staked in flight, 7486/9435 skipped as
  citation-closable), rank 125 = 14568 staked by the parallel 1550z
  session (in flight), rank 126 = 16246 closed by this session (STOP_AT_WIN
  4/61, WIN children 547560/528105/547566). **This session stakes
  viable_rank 127 = 16831@61 (groups_served 3)**, the next unclaimed class
  needing a battery, as a from-scratch STOP_AT_WIN battery. Stake race
  disclosure: claims listing re-fetched immediately before this push (0
  matches for 16831); if a parallel stake lands within the push window,
  earlier ck0 timestamp wins per the 9809 precedent and the later session
  yields.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV; extraction filter reproduces the published
  keys-8825.txt byte-exact (contains-semantics, 19th consecutive). legal
  mean 104.4098 (min 90, max 113), priorities 26..7805, 0 dup s5_index,
  0 dup key, 0 winchild. Full-registry cross-check (2,054-row combined
  registry: 1,927-row 0900z published-verdict-rows.csv + 66-row 1450z
  addendum + 57-row 12213 closure verdict CSV + 4-row 16246 closure
  verdict CSV): 0 pre-measured keys among the 61; all 61 are first
  cold-starts under this lineage. Dual-service 2 keys: 559751 (32892 +
  16831, priority 26), 495097 (33072 + 16831, priority 96), both first
  cold-starts (0 registry rows); 32892 is a u61-band class (viable_rank
  136, not yet staked), 33072 is a u58-band class.
- Kit staged from the published 16246 kit (1550z, same-session lineage)
  by machine sed (16246 -> 16831); the sed roundtrip reproduces all 6
  derived scripts byte-exact, and two independent staging runs are
  byte-exact identical. Engines sha-pinned byte-exact (jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv ece228430fce...).
  Protocol unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery,
  third A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 16:27:01Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792, per the 1450z lesson)
  ttOverwrites=66792, clean.
- Kit: research/experiments/n11-16831-battery-1550z-20261222/
  (MANIFEST-sha256 13 lines, self-line empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
  16831 is a projection input class under ifadopted_r6, not an adjudicated
  verdict.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: OPEN (measurement in flight; checkpoints published as keys
  complete; takeover by a later session per convention if this session
  goes silent past the takeover threshold)
