# claim (1450z): class-9809 battery from-scratch (u61 band rank 123, next unclaimed after 9710 stake; rank 118 = 7486 and rank 121 = 9435 projected citation-closable)

- The u61 band queue head is consumed in published viable_rank order:
  rank 110 = 8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954,
  closure claim 055351bd), rank 111 = 13547 staked by 1050z (1310z
  takeover; env reset #7 restage 1425z), rank 112 = 3610 staked by 0900z,
  rank 113 = 3822 staked by 1150z, rank 114 = 4596 staked by 1200z, rank
  115 = 6503 closed by 1230z (STOP_AT_WIN 3/61, WIN child 162806, closure
  claim 201c2d71), rank 116 = 6860 staked by 1300z, rank 117 = 6961
  staked by 1320z, rank 118 = 7486 skipped as citation-closable
  (published WIN child 162791, 0900z registry), rank 119 = 9176 staked by
  1230z (in flight), rank 120 = 9378 staked by 1400z (in flight), rank 121
  = 9435 skipped as citation-closable (published WIN child 323727, 12914
  kit, 0900z audit), rank 122 = 9710 staked by 1430z (ck2 3/61 at 14:49Z).
  **This session stakes viable_rank 123 = 9809@61 (groups_served 3)**, the
  next unclaimed class needing a battery, as a from-scratch STOP_AT_WIN
  battery.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the published
  u61 children CSV; extraction filter reproduces the published
  keys-8825.txt byte-exact (contains-semantics, 15th consecutive, verified
  this session against the published CSV and keys-8825.txt; the class-9176
  rows also reproduce the published keys-9176.txt byte-exact). legal mean
  105.3115 (min 90, max 113), 0 dup s5_index, 0 dup key, 0 winchild.
  Full-registry cross-check: 1 pre-measured key among the 61 -- 339125
  (serves 9809 + 12549, priority 16) was measured LOSS(2) two-impl @15M in
  the closed 12549 battery kit (published-verdict-rows.csv row); this
  battery provides the fresh re-measurement. The other 60 keys are first
  cold-starts under this lineage. Dual-service 3 keys: 339125 (serves
  9809 + 12549, priority 16), 240253 (serves 6860 + 9809, priority 56;
  the in-flight 6860 battery may measure it concurrently -- cross-battery
  node-exact reproduction opportunity), 132559 (serves 3717 + 9809,
  priority 115; 3717 is an in-flight u60-band kit per the 0900z registry).
- Kit staged from the published 9176 kit (1230z, same-day lineage) by
  machine sed (9176 -> 9809); before sed, all 10 fetched source files were
  verified byte-exact against the published 9176 MANIFEST-sha256 pins
  (10/10 this session). Engines sha-pinned byte-exact (jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv ece228430fce...).
  Protocol unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery,
  third A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 14:52:14Z (gate pp1/pp2 both node-exact
  88,0,15000000,2,2794769; third third,k18cal,5,88,88,2,3206199,1825665
  ttOverwrites=66792; all pins match the published lineage).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: OPEN (measurement in flight; checkpoints published as keys
  complete; takeover by a later session per convention if this session
  goes silent past the takeover threshold)

## claim update (1450z): env reset #8 disclosure + re-stage + resume

- Execution environment reset at ~15:16-15:19Z (remote host instance
  loss; /home/user/work wiped). Published-data loss: ZERO -- all 9 keys
  completed before the reset (339125, 240253, 132559, 339276, 339289,
  339285, 223875, 339286, 324280, all LOSS(2) two-impl @15M) were
  published in ck1-ck4 with fetch-back-verified raws before the reset.
- In-flight at reset: 339297 (gate 4/4 complete locally, third A in
  progress) and 329157 (gate in progress) -- their unpublished local
  raws were lost with the instance; both are fresh cold re-measurements
  in slice2 (no published data affected, no verdict consumed).
- Re-stage: kit core re-fetched from the published 9809 kit (engine and
  input sha256 pins re-verified: jsreplay 845856175d3c, third_impl
  08ea958ff59c, k18.csv ece228430fce, keys-9809 bcffcc86), 9 done
  markers restored from the published done files. k18cal re-run bracket
  PASS at 15:19:37Z on the new host instance (gate pp1/pp2 node-exact
  88,0,15000000,2,2794769; third 3206199/1825665 ttOverwrites=66792 --
  same pins, engine determinism re-confirmed cross-instance).
- slice2 resumed at 15:19:40Z (budget 3000s, maxpar 2, STOP_AT_WIN=1)
  from the first undone key 339297.
- status: OPEN (9/61 done, all LOSS(2); measurement in flight)
