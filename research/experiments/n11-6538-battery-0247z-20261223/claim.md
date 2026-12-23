# claim (0247z): class-6538 battery from-scratch stake (u62 band rank 144, the sixth u62-band queue item) — STAKED

- Session context: 0247z long-lane session. Self-label 0247z. This
  session first rebuilt the 4933 kit from the published repo after the
  02:33Z reset (bridge route; 13/13 MANIFEST sha + 42/42 output/raw
  git blob SHA byte-exact), restarted the 4933 runner (02:53:03Z,
  maxpar 2, 185863/185870 in flight), and verified the fixed-audit
  pattern (audit_6126.py sed lineage) against the 8 published 4933
  done keys (8/8 PASS), then re-fetched the tip and staked the next
  unclaimed u62-band queue item. Pre-stake work for 6538: u62 children
  CSV git blob 121584c039ce... verified byte-exact on this host
  (CRLF-restored, 663,972 B); the extraction filter re-reproduced
  keys-3984/4508/4933/6126/6536 byte-exact (20th consecutive
  extraction); the addendum-7 post-state (2,132 kids) rebuilt from
  the published 9 chain CSVs + addendum-7 delta on this host.
- Queue check immediately before push: u62 band: rank 139 = 3984
  closed (2105z lineage). 140 = 4508 in flight (2115z, 8 done).
  141 = 4933 in flight (2350z, 8 done; this lane). 142 = 6126 staked
  (0057z, measurement queued behind 4933). 143 = 6536 in flight
  (0100z, 11 done at the 03:0xZ re-check). **rank 144 = 6538 is the
  next unclaimed queue item.** The 4 citation-closable u62 classes
  (12253/26779/29201/31765, ranks 166/193/195/203) sit behind 6538
  and remain adjudication-pending. **6538 (viable_rank 144)
  unclaimed** (claims listing + experiments listing re-checked
  immediately before this push; stake race protocol honored — if a
  parallel stake lands within the push window, earlier ck0 timestamp
  wins and the later session yields).
- Keys: 62 (unknown_now = 62 exactly), machine-extracted from the
  published u62 children CSV; keys-6538.txt is the 20th consecutive
  extraction. legal mean 108.0645 (min 99, max 114), 0 dup s5_index,
  0 dup key, 0 winchild keys. **Serves-classes closure: {6538, 12255,
  9906, 6961, 3822, 9498}** (serves-driven pre-stake sweep, per the
  0100z part-2 lesson).
- Registry cross-check (addendum-7 post-state, 2,132 kids rebuilt on
  this host): **1 registry pre-measured key — 223877 (dual 6538+9906,
  LOSS(2), published verdict row; source kit n11-9906-battery-0410z-
  20261221, gate 4/4 node-exact 3,437,555 @15M result=2, third A/B
  pair-identical 3,994,391).** 0 WIN rows among the 62 -> not
  citation-closable; from-scratch battery required.
- In-flight raws-derived pre-measured keys (serves-driven sweep: 9906
  battery 59 done incl. 223877 / 3822 battery 22 done / 6961 battery
  19 done; no batteries for 12255/9498; active-band done sets 4508 8 /
  34337 16 / 32892 23 / 34138 10 / 4933 8 / 6126 2 / 6536 11 at the
  03:0xZ re-check): **0 additional keys.** The pre-measured key's
  per-key raws (done/gate/legal/third, extracted from the 9906 kit's
  merged raw files) are copied into this kit byte-exact.
  Cache-reuse convention: 223877 is NOT re-measured; **61 first
  cold-starts.**
- Dual-service 5 keys (168564/223877/221618/137756/199266; partners
  12255/9906/6961/3822/9498). The pre-measured dual key 223877 is
  LOSS(2) (adoption-pending), so no dual-closure WIN opportunity
  remains via it; a WIN on 168564/221618/137756/199266 would close a
  second class (dual-closure WIN pattern).
- Kit staged from the published 4933 kit (2350z) by machine sed
  (4933 -> 6538) with 0 non-sed tokens; inverse roundtrip byte-exact
  7/7; 0 residual tokens. **audit_6538.py staged from the published
  FIXED audit_6126.py (sha256 8b0c9d856274..., the 0057z closure-side
  third-escalation fix) by sed 6126 -> 6538, inverse roundtrip
  byte-exact** — the first u62-band stake to carry the fixed audit
  from stake time; disclosed in the kit README. Engines sha-pinned
  byte-exact (jsreplay 845856175d3c..., third_impl 08ea958ff59c...,
  k18.csv ece228430fce...). Protocol unchanged: gate 4 fresh-cold
  @15M, 4/4 INDET -> 30M battery, third A/B at resolving cap, A30/B30
  escalation, STOP_AT_WIN.
- k18cal START bracket PASS at 03:02:58Z: gate pp1/pp2 both node-exact
  `replay,0,5,88,0,15000000,2,2794769`; third nodes 3,206,199 ttHits
  1,825,665 ttOverwrites=66792, clean, quads=95670, memoPower=22.
- Kit: research/experiments/n11-6538-battery-0247z-20261223/
  (MANIFEST-sha256 13 lines, self-line true-empty-hash convention).
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain
  owner's alone. 11x11 empty board UNKNOWN (unchanged).
