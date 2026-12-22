# claim (1450z): class-12200 battery from-scratch (u61 band rank 124, next unclaimed after 9809 stake; ranks 118/121 skipped as citation-closable)

- The u61 band queue head is consumed in published viable_rank order:
  rank 110 = 8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954,
  closure claim 055351bd), rank 111 = 13547 staked by 1050z (1310z
  takeover; env reset #7 restage 1425z), rank 112 = 3610 staked by 0900z,
  rank 113 = 3822 staked by 1150z, rank 114 = 4596 staked by 1200z, rank
  115 = 6503 closed by 1230z (STOP_AT_WIN 3/61, WIN child 162806, closure
  claim 201c2d71), rank 116 = 6860 staked by 1300z (in flight), rank 117 =
  6961 staked by 1320z (in flight), rank 118 = 7486 skipped as
  citation-closable (published WIN child 162791, 0900z registry), rank 119
  = 9176 staked by 1230z (in flight), rank 120 = 9378 staked by 1400z (in
  flight, ck8 15:29Z), rank 121 = 9435 skipped as citation-closable
  (published WIN child 323727, 12914 kit, 0900z audit), rank 122 = 9710
  staked by 1430z (in flight, ck8 15:15Z), rank 123 = 9809 staked by 1450z
  (parallel session, in flight, 14/61 at 15:29Z). **This session stakes
  viable_rank 124 = 12200@61 (groups_served 3)**, the next unclaimed class
  needing a battery, as a from-scratch STOP_AT_WIN battery.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the published
  u61 children CSV; extraction filter reproduces the published
  keys-8825.txt byte-exact (contains-semantics, 16th consecutive, verified
  this session against the published CSV fetched fresh at 15:34Z). legal
  mean 108.9508 (min 96, max 115), priorities 154..7809, 0 dup s5_index,
  0 dup key, 0 winchild. Full-registry cross-check (1,993-row combined
  registry: 1,927-row 0900z published-verdict-rows.csv + 66-row 1450z
  addendum): 0 pre-measured keys among the 61; all 61 are first
  cold-starts under this lineage. Dual-service 3 keys: 414175 (12200 +
  12914, priority 154), 168442 (6475 + 12200, priority 169), 274188 (9435 +
  12200, priority 184), all first cold-starts (0 registry rows); partner
  status at staging: 12914 closed 2026-12-19 (414175 not among its
  measured keys), 6475 in flight (168442 not in its published raws),
  9435 citation-closable skip (no battery).
- Kit staged from the published 9809 kit (1450z, same-day lineage) by
  machine sed (9809 -> 12200); before sed, the 10 non-README/claim files
  were verified byte-exact against the published 9809 MANIFEST pins, the
  sed roundtrip diff is 0 other changed lines on all 6 derived scripts,
  and two independent staging runs are byte-exact identical. Engines
  sha-pinned byte-exact (jsreplay 845856175d3c..., third_impl
  08ea958ff59c..., k18.csv ece228430fce...). Protocol unchanged: gate 4
  fresh-cold @15M, 4/4 INDET -> 30M battery, third A/B at resolving cap,
  A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 15:37:02Z: gate pp1/pp2 both node-exact
  `88,0,15000000,2,2794769`, third nodes 3,206,199 ttHits 1,825,665
  (host value; environment-sensitive field -- pin judgment is nodes
  3,206,199 + ttOverwrites=66,792) ttOverwrites=66792, clean.
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: OPEN (measurement in flight; checkpoints published as keys
  complete; takeover by a later session per convention if this session
  goes silent past the takeover threshold)
