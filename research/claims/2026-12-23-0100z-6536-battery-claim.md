# claim (0100z): class-6536 battery from-scratch stake (u62 band rank 143, the fifth u62-band queue item) — STAKED

- Session context: 0100z long-lane session. Self-label 0100z. This
  session first published the 4933 stake xcheck (33/33 PASS, c269fbcacd
  / af5dad5ba) and the 6126 stake xcheck with the stake-race yield
  record (25/25 PASS, 864f28f5b1 / a95906565), then re-fetched the tip
  and staked the next unclaimed u62-band queue item. Pre-stake work for
  6536: u62 children CSV git blob 121584c039ce... verified byte-exact
  (twice this session); the extraction filter re-reproduced
  keys-4933/3984/4508/6126 byte-exact; the addendum-7 post-state
  (2,182 / 2,132 / 101 / 110) rebuilt and stage2-verified on this host.
- Queue check immediately before push: u62 band: rank 139 = 3984 closed
  (2105z lineage). 140 = 4508 in flight (2115z, 8 done). 141 = 4933 in
  flight (2350z, 1 done; xchecked this session 33/33). 142 = 6126
  staked (0057z; xchecked this session 25/25). **rank 143 = 6536 is
  the next unclaimed queue item.** The 4 citation-closable u62 classes
  (12253/26779/29201/31765, ranks 166/193/195/203) sit behind 6536 and
  remain adjudication-pending. **6536 (viable_rank 143) unclaimed**
  (claims listing re-fetched immediately before this push; stake race
  protocol honored — if a parallel stake lands within the push window,
  earlier ck0 timestamp wins and the later session yields).
- Keys: 62 (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV; keys-6536.txt is the 19th consecutive
  extraction (third NEW keys file from the u62 CSV this session). legal
  mean 106.0645 (min 88, max 114), 0 dup s5_index, 0 dup key, 0
  winchild keys. **Serves-classes closure: {6536, 12253, 12549, 14791,
  3717, 6860, 9496, 9809}** (serves-driven pre-stake sweep, per the
  0100z part-2 lesson).
- Registry cross-check (addendum-7 post-state): **1 registry
  pre-measured key — 223961 (dual 6536+12549, LOSS, published verdict
  row).** 0 WIN rows among the 62 -> not citation-closable;
  from-scratch battery required.
- In-flight raws-derived pre-measured keys (serves-driven sweep: 3717
  legacy kit 35 done / 6860 battery 16 done / 9809 battery 16 done; no
  batteries for 12253/14791/9496; the 12549 battery's only relevant key
  is the registry-covered 223961): **3 keys — 132578 (dual 3717+6536),
  221599 (dual 6536+6860), 223875 (dual 6536+9809), all LOSS(2) @15M
  two-impl with gate 4/4 node-exact and third A/B pair-identical**
  (source kits: n11-3717-battery-2250z-20261221, n11-6860-battery-1300z
  and n11-9809-battery-1450z-20261222). Their per-key raws are copied
  into this kit byte-exact (verified this session). Cache-reuse
  convention: the 4 pre-measured keys are NOT re-measured; **58 first
  cold-starts.**
- Dual-service 7 keys (223961/223875/221599/132578/168531/145097/
  199231; partners 12549/9809/6860/3717/12253/14791/9496). All 4
  pre-measured dual keys are LOSS(2) (adoption-pending), so no
  dual-closure WIN opportunity remains via them; a WIN on 168531 /
  145097 / 199231 would close a second class (12253 is one of the 4
  citation-closable u62 classes, adjudication-pending).
- Kit staged from the published 4933 kit (2350z) by machine sed
  (4933 -> 6536) with 0 non-sed tokens (the done counter already reads
  /62); inverse roundtrip byte-exact 6/6; 0 residual tokens. Engines
  sha-pinned byte-exact (jsreplay 845856175d3c..., third_impl
  08ea958ff59c..., k18.csv ece228430fce...). Protocol unchanged: gate
  4 fresh-cold @15M, 4/4 INDET -> 30M battery, third A/B at resolving
  cap, A30/B30 escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 01:19:02Z: gate pp1/pp2 both node-exact
  `replay,0,5,88,0,15000000,2,2794769`; third nodes 3,206,199 ttHits
  1,825,665 ttOverwrites=66792, clean, quads=95670, memoPower=22.
- Kit: research/experiments/n11-6536-battery-0100z-20261223/
  (MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's
  alone. 11x11 empty board UNKNOWN (unchanged).
