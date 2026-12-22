# claim (1400z): class-9378 battery from-scratch (u61 band rank 120, next unclaimed after 9176 stake; rank 118 = 7486 and rank 121 = 9435 projected citation-closable)

- The u61 band queue head is consumed in published viable_rank order:
  rank 110 = 8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954,
  closure claim 055351bd), rank 111 = 13547 staked by 1050z (1310z
  takeover), rank 112 = 3610 staked by 0900z, rank 113 = 3822 staked by
  1150z, rank 114 = 4596 staked by 1200z, rank 115 = 6503 closed by 1230z
  (STOP_AT_WIN 3/61, WIN child 162806, closure claim 201c2d71), rank 116 =
  6860 staked by 1300z, rank 117 = 6961 staked by 1320z, rank 118 = 7486
  skipped as citation-closable (published WIN child 162791, 0900z
  registry), rank 119 = 9176 staked by 1230z (in flight, ck5 14/61 at
  14:04Z). **This session stakes viable_rank 120 = 9378@61
  (groups_served 3)**, the next unclaimed class needing a battery, as a
  from-scratch STOP_AT_WIN battery. Rank 121 = 9435 is projected
  citation-closable (published WIN child 323727, 12914 kit, 0900z audit)
  and is skipped pending chain-owner adjudication, same semantics as
  7486.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV; extraction filter reproduces the published
  keys-8825.txt byte-exact (contains-semantics, 13th consecutive,
  LF line endings confirmed by git blob SHA match this session). legal
  mean 103.8852 (min 86, max 113), 0 dup s5_index, 0 dup key, 0 winchild.
  Full-registry cross-check: 0 of the 61 s5_indices appear in the
  published 1,927-row published-verdict-rows.csv -- all 61 keys are
  first cold-starts under this lineage. Dual-service 4 keys: 323220
  (serves 9378 + 13469, priority 187), 323230 (serves 9378 + 10814,
  priority 188), 287045 (serves 7948 + 9378, priority 190), 199260
  (serves 6419 + 9378, priority 193); this battery provides all four
  first cold-starts (287045 = the 0900z citation-audit substring false
  positive, UNMEASURED there, consistent).
- Kit staged from the published 9176 kit (1230z, same-day lineage) by
  machine sed (9176 -> 9378); before sed, all 6 derived scripts were
  verified byte-exact against the published 9176 MANIFEST pins. Engines sha-pinned byte-exact (jsreplay
  845856175d3c..., third_impl 08ea958ff59c..., k18.csv ece228430fce...).
  Protocol unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery,
  third A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 14:19:34Z (gate pp1/pp2 both node-exact
  88,0,15000000,2,2794769; third third,k18cal,5,88,88,2,3206199,1825665
  ttOverwrites=66792; all pins match the published lineage).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: OPEN (measurement in flight; checkpoints published as keys
  complete; takeover by a later session per convention if this session
  goes silent past the takeover threshold)
