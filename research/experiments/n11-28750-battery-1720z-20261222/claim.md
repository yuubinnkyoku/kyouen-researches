# claim (1720z): class-28750 battery from-scratch (u61 band rank 133, next unclaimed after the 23763 stake)

- Session context: 1720z long-lane session. This session closed the
  17044 battery (STOP_AT_WIN 2/61, WIN child 556350, ck0 3cb1e90f /
  ck1 4e5ddba0 / ck2 da606dc6), published the 1720z registry addendum-3
  (f4d7ab6710), reconciled the dual addendum-3 publication with the
  1650z session (merged baseline 2,064 pairs / 2,019 unique kids / 94
  WIN rows adoption-pending; next addendum = addendum-4; log/claim
  f558c7fbfa), yielded the 17180 stake to the 1650z session (their ck0
  84d1956f2f at 17:43:26Z; this session's 17180 kit was never pushed),
  and published an independent xcheck of the 1750z 23763 stake
  (6/6 PASS, 6fc40edb29). Env reset #10 wiped local work mid-session;
  all staging below was rebuilt from published sources only. The u61
  band queue head: ranks 110-124 as published (8825/6503 closed,
  13547/3610/3822/4596/6860/6961/9176/9378/9710/9809/12200 staked in
  flight, 7486/9435 skipped as citation-closable), rank 125 = 14568
  closed (STOP_AT_WIN 2/61, WIN child 392668 adoption-pending), rank
  126 = 16246 closed (STOP_AT_WIN 4/61, WIN children
  547560/528105/547566), rank 127 = 16831 staked by the 1550z session
  (in flight, 4 keys all LOSS(2)), rank 128 = 17004 closed (1650z,
  STOP_AT_WIN 2/61, WIN child 561903), rank 129 = 17044 closed
  (1720z, STOP_AT_WIN 2/61, WIN child 556350, dual-service 17044 +
  26776), rank 130 = 17180 staked by the 1650z session (in flight),
  rank 131 = 23763 staked by the 1750z session (in flight, xchecked
  6/6 PASS by this session), rank 132 = 26782 citation-closable
  (adjudication pending, skipped by the queue). **This session stakes
  viable_rank 133 = 28750@61 (groups_served 3)**, the next unclaimed
  class needing a battery, as a from-scratch STOP_AT_WIN battery.
  Stake race disclosure: commit search and claims path search re-run
  immediately before this push (0 matches for 28750); if a parallel
  stake lands within the push window, earlier ck0 timestamp wins per
  the 9809 precedent and the later session yields.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV (blob-sha-verified bd0c99a16a01...); the
  extraction filter reproduces the published keys-23763.txt
  byte-exact (re-verified this session in the 1750z stake xcheck and
  by local awk; the streak was counted 23rd/24th by the 17180 stake).
  legal mean 102.0984 (min 82, max 111), priorities 24..7810, 0 dup
  s5_index, 0 dup key, 0 winchild. Full-registry cross-check
  (combined registry union, 2,019 unique kids = 0900z 1,927 + 1450z
  66 + 1500z 57 + 12213/16246/14568/17004/17044 closure CSVs +
  1650z/1720z addendum-3 outputs incl. 16831 in-flight raws): **1
  pre-measured key** -- 855096 (LOSS(2) two-impl @15M, gate 2,526,106
  / third 2,881,227, from the 28003 battery kit
  n11-28003-battery-1035z-20261221); the other 60 keys are first
  cold-starts. Dual-service 4 keys (priorities 24/25/32/44): 561715
  (+16982, cold), 855096 (+28003, pre-measured LOSS(2)), 873840
  (+29231, cold), 873751 (+29046, cold); partners are earlier-band
  classes (viable_rank 81/84/108/14 per the published per-class
  summary) with no WIN row on these dual keys, so 28750 is not
  citation-closable. Per the 9809 precedent the pre-measured key is
  re-measured fresh first (cross-host node-exact reproduction
  expected), then the battery continues down the priority order.
- Kit staged from the published 23763 kit (1750z) by machine sed
  (23763 -> 28750); the staging source pins were re-verified 12/12
  against its published MANIFEST this session (stake xcheck) before
  sed; the sed roundtrip reproduces all 6 derived scripts byte-exact
  (6/6), and two independent staging runs are byte-exact identical
  (10/10 files). Engines sha-pinned byte-exact (jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv
  ece228430fce...). Protocol unchanged: gate 4 fresh-cold @15M,
  4/4 INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 18:01:14Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792, per the 1450z lesson)
  ttOverwrites=66792, clean.
- Kit: research/experiments/n11-28750-battery-1720z-20261222/
  (MANIFEST-sha256 13 lines, self-line empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's. 28750 is a projection input class under ifadopted_r6, not
  an adjudicated verdict.
- **11x11 empty board: UNKNOWN (unchanged).**

## Closure (appended 1720z, same session)

- **CLOSED: STOP_AT_WIN terminal 3/61, WIN child 873840**
  (dual-service 28750 + 29231; gate 5,852,387 4/4 fresh-cold
  node-exact @15M, third A/B pair-identical 6,727,698, clean;
  STOP_FIRST_WIN 18:11:59Z). Post-stop in-flight completions
  disclosed: 873751 WIN(1) (dual-service 28750 + 29046; gate
  12,109,804, third pair-identical 14,368,816) and 395857 LOSS(2)
  (gate 3,242,664, third pair-identical 3,740,496). 855096 fresh
  re-measurement reproduced the published 28003 battery row
  node-exact (gate 2,526,106 / third 2,881,227). Battery totals:
  5 measured, 2 WIN(1) + 3 LOSS(2), 0 mismatches, 0 escalations.
  k18cal END PASS 18:21:29Z. Closure audit 9/9 PASS (WIN-aware
  16246-lineage variant). Verdict CSV published (5 rows, CRLF).
  REMAINING 56 keys unmeasured; completeness NOT claimed.
- Under ifadopted_r6, 28750 is WIN-child-bearing (projection input,
  adoption-pending scratch; adjudication is the chain owner's).
  Dual-service read-only disclosure: 873840's WIN also serves 29231
  (in-flight with another session), 873751's WIN also serves 29046.
- **11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed.**
