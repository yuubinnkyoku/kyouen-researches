# claim (1200z): class-4596 battery from-scratch (u61 band rank 114, next unclaimed after 8825 closure and 13547/3610/3822 stakes)

- The u61 band queue head is consumed in published viable_rank order:
  rank 110 = 8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child 309954,
  closure claim 055351bd), rank 111 = 13547 staked by 1050z (ck2 in
  flight), rank 112 = 3610 staked by 0900z (ck0), rank 113 = 3822 staked
  by 1150z (ck0). **This session stakes viable_rank 114 = 4596@61
  (groups_served 3)**, the next unclaimed class, as a from-scratch
  STOP_AT_WIN battery.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV; extraction filter reproduces the
  published keys-8825.txt byte-exact (contains-semantics, 9th
  consecutive). legal mean 101.7869 (min 80, max 111), 0 dup, 0
  winchild. Full-registry cross-check: 0 published WIN children among
  the 61 keys. Dual-service 3 keys: 172859 (serves 4596 + 14620) and
  172847 (serves 4596 + 6345) first cold-starts; 143407 (serves
  4596 + 13248) pre-measured LOSS(2) two-impl @15M in the closed 13248
  battery kit (gate 11,902,778 / third 13,985,963) -- this battery
  provides the fresh re-measurement.
- Kit staged from the closed 8825 kit by machine sed (8825 -> 4596);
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
