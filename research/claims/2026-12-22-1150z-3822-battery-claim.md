# claim (1150z): class-3822 battery from-scratch (u61 band rank 113, next unclaimed after 8825 closure, 13547 and 3610 stakes)

- The u61 band (0900z bandscan kit) is being consumed in viable_rank
  order: rank 110 = 8825 closed by 0900z (STOP_AT_WIN 7/61, WIN child
  309954, closure claim 055351bd), rank 111 = 13547 staked and in flight
  by the 1050z session (claim 662eed36, kit 1cefb8c8, ck1 62ca6c5b), rank
  112 = 3610 staked and in flight by the 0900z session (claim ef07a5e3a,
  kit 391657961, ck0 45718e280). Citation-closable classes 26782/7486/9435
  (u61 winchild-citation audit kit 005b1370) and the u62 citation-closable
  31765/26779/29201/12253 (published-winchild registry kit febeb298)
  remain adjudication-pending and are not skipped here. **This session
  stakes viable_rank 113 = 3822@61 (groups_served 3)**, the next unclaimed
  class in published rank order, as a from-scratch STOP_AT_WIN battery.
- Keys: 61 (unknown_r6 = 61 exactly), machine-extracted from the
  published u61 children CSV; the same extraction filter reproduces the
  published keys-8825.txt byte-exact (re-verified this session against
  the published blob). Priorities 114..7841, legal mean 105.5902 (min 90,
  max 113), 0 dup s5_index, 0 dup key, 0 winchild key. Dual-service 2
  keys: 137746 (serves 3822 + 9906), 137785 (serves 3822 + 6961).
  Pre-measured 1 key: 137746, published LOSS(2) two-impl in the closed
  9906 battery kit (n11-9906-battery-0410z-20261221: gate 3,392,319 /
  third 3,930,241 @15M); this battery provides the fresh re-measurement
  (cross-check reference, not a pin). 137785's partner 6961 is u61
  viable_rank 117, unclaimed; first cold-start.
- Kit staged from the closed 8825 kit by machine sed (8825 -> 3822);
  engines sha-pinned byte-exact (jsreplay 845856175d3c...,
  third_impl 08ea958ff59c..., k18.csv ece228430fce...; the six sed'd
  scripts were verified against the 8825 MANIFEST pins before sed).
  Protocol unchanged: gate 4 fresh-cold @15M, 4/4 INDET -> 30M battery,
  third A/B at resolving cap, A30/B30 escalation, STOP_AT_WIN.
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: OPEN (measurement in flight; checkpoints published as keys
  complete; takeover by a later session per convention if this session
  goes silent past the takeover threshold)
