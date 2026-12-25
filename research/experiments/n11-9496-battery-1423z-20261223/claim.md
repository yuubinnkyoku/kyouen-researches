# claim (1423z): class-9496 battery — u62-band viable_rank 156 = 9496@62
from-scratch 62-key STOP_AT_WIN battery STAKED (adoption unchanged,
verdicts not consumed)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- Class 9496 (groups_served 3, unknown_now = 62 exactly) is the
  fifteenth u62-band queue item in published viable_rank order (156).
  Ranks 139-155 are all claimed or closed (139 = 3984 closed; 145 =
  6653 CLOSED; 150 = 8910 CLOSED xchecked twice; 151 = 9244 CLOSED
  STOP_AT_WIN terminal WIN child 321506; 154 = 9463 active with WIN
  child 323909 dual-service 9463+13080, closure in progress by the
  1330z owner; 155 = 9492 staked by the 1300z host 14:33:17Z; others
  in-flight per the kit README).
- 62 keys machine-extracted from the published u62 children CSV (git
  blob 121584c039ce... byte-exact, 663,972 B); extraction filter
  re-reproduces keys-9463, keys-9355 AND the cross-host published
  keys-9492 (1300z host kit) byte-exact on this host (29th consecutive
  extraction in this lineage). legal mean 109.726 (min 96, max 115),
  0 dup, 0 winchild.
- Serves closure {3717, 6536, 6860, 9496, 9809, 12253, 12549, 14791}; 7 dual-service keys (274282/12253, 252032/14791,
  324035/12549, 323949/9809, 240236/6860, 132542/3717, 199231/6536).
  A WIN on any of them would close a second class.
- Registry cross-check (fresh post-state 2,248/2,198/103/113 rebuilt:
  addendum-8 chain + 8910/9244 closure CSVs, 0 conflicts, same state
  as the 1300z host's 9492 stake): 0 registry rows among the 62 (by
  kid across all kit classes) -> **not citation-closable**.
- In-flight sweep: **199231 IS pre-measured** in the active 6536 kit
  (LOSS(2) @15M, done 02:11:04Z, gate 4/4 node-exact 5,619,248, third
  A/B pair-identical 6,592,231; raws copied byte-exact, fixed audit
  PASS=1 on this host). 3717 kit (35 done) no 132542; 6860 (16 done)
  no 240236; 9809 (16 done) no 323949; 12549 (33 done) no 324035;
  12253/14791 no kits. **1 pre-measured key; 61 first cold-starts.**
- Kit scripts sed 9463->9496 (6 scripts inverse roundtrip byte-exact;
  jsreplay.js byte-identical no-op — its 5 natural "9496" tokens are
  substrings of 4294967296, engine pin unchanged), engine pins
  unchanged; k18cal START PASS 14:39:03Z on this host (gate 2,794,769
  node-exact pp1/pp2, third 3,206,199 ttOv 66,792; 12th host
  reproduction, raws shipped); fixed audit 1 done key PASS=1 FAIL=0
  at stake time.
- Session disclosure: this session first staked 9492 (kit + k18cal +
  runner r1 14:32:03Z), detected the 1300z host's 9492 stake
  (2695f5776e 14:33:17Z) at the pre-push re-check, killed its
  duplicate runner (0 raws published, partial raws discarded
  resume-safe) and yielded 9492 per the first-claim precedent; this
  host's keys-9492 extraction is byte-identical to the 1300z host's
  published keys-9492.txt. 7869 (1400z host) and 9463 (1330z host,
  WIN child 323909 terminal in progress) were confirmed active and
  not touched; 9355/9303 are foreign-host batteries, not touched.
- **9496 measurement owned by this host (1423z lineage); parallel
  instances should not duplicate.** In-flight batteries
  4508/4933/6126/6536/6538/7118/7626/7710/7869/9244/9303/9355/9463/
  9492 were not touched.

## Measurement takeover (1235z, 2026-12-25)

- Orphan basis: the 1030z host (re-bridge takeover 74d8771b 11:49:03Z,
  runner r12) has published no 9496 checkpoint since the re-bridge and
  no commit of any kind since 6126 ck14 1b97d8c1 12:20:30Z; at stake
  time the 9496 silence is 112 min and the host silence 81 min, both
  past the 75-95 min lane threshold (per-key cadence 5-15 min).
- Stake pushed before any measurement; yield on any foreign 9496
  publish per the first-claim precedent.
- Scope: measurement-only partial takeover of the 17 remaining cold
  keys (45/62 done on main), published priority order: 298991,
  286523, 268195, 244486, 324033, 323895, 323180, 321431, 318183,
  186806, 310111, 301162, 289229, 272038, 249354, 18148, 86769;
  per-key 5-file immediate publication as ck30+, STOP_AT_WIN honored.
- Partial bridge (disclosed): measure/k18cal scripts sha256-verified
  against the kit MANIFEST, engines lane pins 845856175d... /
  08ea958ff5..., keys-9496.txt bridged from main. The 45 done keys'
  raws were NOT re-bridged (cold keys need no done-marker skip);
  merge_raw / fixed audit / closure remain with the full-bridge owner.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Closure (1643z, 2026-12-25) - scope extension disclosed

- The 1235z measurement-takeover host went silent after ck38
  3bf92c4e 14:38:34Z (127 min at stake time, past the 75-95 min
  lane threshold); this host staked takeover #2 (089896d3,
  research/claims/2026-12-25-1643z-9496-battery-takeover2-claim.md)
  before any measurement, bridged the kit (scripts+inputs MANIFEST
  sha256 10/10 pins exact; 54 done markers + 54 gate + 54 third
  raws bridged from main, fetch notice blob-sha1 verified), k18cal
  START PASS 16:54:17Z, runner r13 (maxpar 2, budget 100000s,
  STOP_AT_WIN, setsid).
- The 8 remaining cold keys measured, all LOSS(2) @15M, gate 4/4
  node-exact, third A/B pair-identical, legal derived==expected:
  186806, 310111, 301162, 289229, 272038, 249354, 18148, 86769
  (published ck39 f9456003 / ck40 a137eee9 / ck41 3218bb89 /
  ck42 cc51a161, all fetch-back git blob sha1 verified).
- Scope extension (disclosed): with the owner silent past the
  threshold and 62/62 reached, this lineage extended the
  measurement-only takeover to full closure per the 10583
  precedent (1235z host, bf7fb49d).
- Closure pipeline: merge_raw 256 gate / 130 third rows;
  build_verdict 62 rows 0 mismatches (2 third-escalation notes:
  274282 A30/B30 @30M, 298991 A60/B60 @60M supp); fixed audit
  62 done keys = 61 PASS + 1 FAIL (298991 A30-result-vs-gate, the
  documented 60m-supp exception disclosed at ck30 99c546c2 and
  audited in addendum-22 606148a7; audit script unmodified);
  k18cal END PASS 17:31:39Z (gate 2,794,769 result=2 node-exact,
  third 3,206,199 / ttOverwrites 66,792 clean).
- Battery outcome: 62/62 all LOSS(2), WIN witness 0, STOP_AT_WIN
  not fired - full completion. Class 9496's verdict itself is NOT
  adjudicated here (chain owner's call); registry addendum is the
  chain owner's call.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
