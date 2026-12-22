# claim (1430z): class-9710 battery from-scratch (u61 band rank 122, next unclaimed after 9378 stake; rank 118 = 7486 and rank 121 = 9435 projected citation-closable)

- The u61 band queue head is consumed in published viable_rank order:
  rank 110 = 8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954,
  closure claim 055351bd), rank 111 = 13547 staked by 1050z (1310z
  takeover; env reset #7 restage 1425z, 9/61), rank 112 = 3610 staked by
  0900z, rank 113 = 3822 staked by 1150z, rank 114 = 4596 staked by 1200z,
  rank 115 = 6503 closed by 1230z (STOP_AT_WIN 3/61, WIN child 162806,
  closure claim 201c2d71), rank 116 = 6860 staked by 1300z (16/61 at
  14:32Z), rank 117 = 6961 staked by 1320z, rank 118 = 7486 skipped as
  citation-closable (published WIN child 162791, 0900z registry), rank 119
  = 9176 staked by 1230z (in flight, ck5 14/61 at 14:04Z), rank 120 = 9378
  staked by 1400z (2/61 at 14:27Z), rank 121 = 9435 skipped as
  citation-closable (published WIN child 323727, 12914 kit, 0900z audit).
  **This session stakes viable_rank 122 = 9710@61 (groups_served 3)**, the
  next unclaimed class needing a battery, as a from-scratch STOP_AT_WIN
  battery.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the published
  u61 children CSV; extraction filter reproduces the published
  keys-8825.txt byte-exact (contains-semantics, 14th consecutive, verified
  this session against the published CSV and keys-8825.txt). legal mean
  105.1311 (min 88, max 113), 0 dup s5_index, 0 dup key, 0 winchild.
  Full-registry cross-check: 1 pre-measured key among the 61 -- 334586
  (serves 9710 + 12249, priority 157) was measured LOSS(2) two-impl @15M in
  the closed 12249 battery kit (published-verdict-rows.csv row); this
  battery provides the fresh re-measurement. The other 60 keys are first
  cold-starts under this lineage. Dual-service 3 keys: 223873 (serves 6532 +
  9710, priority 17), 127130 (serves 3610 + 9710, priority 116), 334586
  (serves 9710 + 12249, priority 157); this battery provides all three
  first cold-starts (334586 = fresh re-measurement).
- Kit staged from the published 9176 kit (1230z, same-day lineage) by
  machine sed (9176 -> 9710); before sed, all 6 derived scripts were
  verified byte-exact against the published 9176 MANIFEST pins. Engines
  sha-pinned byte-exact (jsreplay 845856175d3c..., third_impl
  08ea958ff59c..., k18.csv ece228430fce...). Protocol unchanged: gate 4
  fresh-cold @15M, 4/4 INDET -> 30M battery, third A/B at resolving cap,
  A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 14:39:11Z (gate pp1/pp2 both node-exact
  88,0,15000000,2,2794769; third third,k18cal,5,88,88,2,3206199,1825665
  ttOverwrites=66792; all pins match the published lineage).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: OPEN (measurement in flight; checkpoints published as keys
  complete; takeover by a later session per convention if this session
  goes silent past the takeover threshold)
