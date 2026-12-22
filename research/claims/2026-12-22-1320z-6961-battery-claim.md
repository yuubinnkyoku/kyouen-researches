# claim (1320z): class-6961 battery from-scratch (u61 band rank 117, next unclaimed after 8825 closure and 13547/3610/3822/4596/6503/6860 stakes)

- The u61 band queue head is consumed in published viable_rank order:
  rank 110 = 8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954,
  closure claim 055351bd), rank 111 = 13547 staked by 1050z (in flight),
  rank 112 = 3610 staked by 0900z (in flight), rank 113 = 3822 staked by
  1150z (in flight), rank 114 = 4596 staked by 1200z (in flight), rank 115
  = 6503 staked by 1230z (in flight), rank 116 = 6860 staked by 1300z
  (in flight, ck0 published). **This session stakes viable_rank
  117 = 6961@61 (groups_served 3)**, the next unclaimed class, as a
  from-scratch STOP_AT_WIN battery.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV; extraction filter reproduces the
  published keys-8825.txt byte-exact (contains-semantics, 12th
  consecutive). legal mean 105.6230 (min 90, max 113), 0 dup s5_index,
  0 dup key, 0 winchild. Full-registry cross-check: exactly 1 published
  verdict row among the 61 keys in the 1,927-row
  published-verdict-rows.csv -- 245113 (closed 9906 battery, LOSS(2)
  @15M two-impl, gate 3892955, third 4538923), re-measured here
  fresh-cold as a cross-battery reproduction check; the other 60 are
  first cold-starts. In-flight cross-check: 137785 (serves 3822 + 6961)
  has a session-recorded row in the in-flight 3822 battery (LOSS(2)
  @15M, gate 4x node-exact 4398703, third runlimit:cap) -- re-measured
  here fresh-cold, node-exact agreement would be a cross-battery
  witness. Dual-service 2 keys: 245113 (6961 + 9906, prio 55), 137785
  (3822 + 6961, prio 122).
- Kit staged from the closed 8825 kit by machine sed (8825 -> 6961);
  engines sha-pinned byte-exact (jsreplay 845856175d3c..., third_impl
  08ea958ff59c..., k18.csv ece228430fce...). Protocol unchanged: gate 4
  fresh-cold @15M, 4/4 INDET -> 30M battery, third A/B at resolving cap,
  A30/B30 escalation, STOP_AT_WIN.
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: OPEN (measurement in flight; checkpoints published as keys
  complete; takeover by a later session per convention if this session
  goes silent past the takeover threshold)
