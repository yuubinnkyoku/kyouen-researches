# claim (1230z): class-6503 battery from-scratch (u61 band rank 115, next unclaimed after 8825 closure and 13547/3610/3822/4596 stakes)

- The u61 band queue head is consumed in published viable_rank order:
  rank 110 = 8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954,
  closure claim 055351bd), rank 111 = 13547 staked by 1050z (ck2 in
  flight), rank 112 = 3610 staked by 0900z (ck0), rank 113 = 3822 staked
  by 1150z (ck8 in flight), rank 114 = 4596 staked by 1200z (ck0).
  **This session stakes viable_rank 115 = 6503@61 (groups_served 3)**,
  the next unclaimed class, as a from-scratch STOP_AT_WIN battery.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV; extraction filter reproduces the
  published keys-8825.txt byte-exact (contains-semantics, 10th
  consecutive). legal mean 104.7377 (min 86, max 113), 0 dup s5_index,
  0 dup key, 0 winchild. Full-registry cross-check: 0 published verdict
  rows among the 61 keys in the 1,927-row published-verdict-rows.csv --
  all 61 are first cold-starts. Dual-service 3 keys: 223836 (serves
  6503 + 13080, priority 173), 221623 (serves 6503 + 7486, priority 179),
  162806 (serves 4364 + 6503, priority 182) -- none pre-measured; this
  battery provides all three first cold-starts.
- Kit staged from the closed 8825 kit by machine sed (8825 -> 6503);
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
