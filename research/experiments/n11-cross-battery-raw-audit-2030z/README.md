# n11 cross-battery raw audit (2030z, 2026-12-24)

Independent re-verification of all published n11 battery raws on main,
run by the 2030z long-lane session. No new measurements; audit only.

## What was verified

- All 8 n11 batteries' done keys (276 total at audit time):
  6126=11, 7118=27, 9496=26, 9498=32, 11038=19, 12146=61, 12255=56,
  7626=44.
- Per key: done/gate/third/legal/slice fetched from
  raw.githubusercontent.com (main), byte-verified against git blob sha1
  from a fresh GitHub directory listing (pure-JS SHA-1 implementation,
  self-tested; open_url 2000-byte boundary artifacts auto-corrected
  with sha confirmation).
- Invariants: gate pp1-pp4 (and b1-b4 for capres=30M keys) node-exact
  with pinned flags (stones=5, is_or=0, budget=cap); third A/B
  pair-identical, clean, result==finalRes, or A30/B30 @30M escalation
  clean, or runlimit:cap INDET (274934); legal count and key_lo/hi
  consistent across gate/third/legal/slice; slice LEGAL
  derived==expected; slice KEY_DONE line == done marker.
- k18cal brackets: 8/8 kits, 156 gate + 75 third rows, all pin-exact.

## Results

- 275/276 resolved LOSS(2), 0 FAIL. 274934 (7626) INDET-at-30M
  (battery-exhausted marker, 60M lane candidate, NOT a resolution).
- Findings: gate-323395.txt pp4 budget typo (1500000); slice logs
  absent for 5 keys; legal-file 7th field is probe status not verdict.
- 11x11 empty board remains UNKNOWN. Nothing here consumes verdicts.

## Files

- audit-results.json: per-key compact records (gate/third node counts,
  cap, result, legal, flags) per kit, plus method and findings.
- Log entry: research/log/2026-12-24-n11-cross-battery-raw-audit-2030z.md

## Addendum (21:05Z)

- 9498 ck22+ck23 keys (316446, 87514, 307069, 296838) audited 4/4 PASS
  (all LOSS(2) @15M). Cumulative: 280 done keys, 0 FAIL.
- audit-results.json updated: 9498 kit now carries 36 audited keys with
  per-key addendum flags.

## Addendum-2 (21:2xZ)

- 9498 ck24/ck25 keys (283617, 264457, 239555, 324031) and 7626 ck29
  key (274599) audited 5/5 PASS (all LOSS(2) @15M). Cumulative:
  285 done keys, 0 FAIL.
- audit-results.json updated: 9498 kit 40 audited keys, 7626 kit 45.

## Addendum-3 (21:3xZ)

- 9498 ck26 keys (323823, 322957, 320971) audited 3/3 PASS
  (all LOSS(2) @15M). Cumulative: 288 done keys, 0 FAIL.
- audit-results.json updated: 9498 kit 43 audited keys.

## Addendum-4 (21:5xZ)

- 9498 ck27/ck28/ck29 keys (317394, 302393, 308722, 299132, 286666,
  268335) audited 6/6 PASS (all LOSS(2) @15M). 7626 terminal keys
  audited 2/2 PASS: 56097 WIN(1) (first audited WIN child; gate 4/4
  WIN node-exact 5007531, third A/B pair-identical WIN 5814136 clean,
  legal 78, STOP_FIRST_WIN marker consistent) and 274524 LOSS(2)
  (third-escalation: 15M A/B runlimit:cap INDET -> A30/B30 @30M
  pair-identical 15209022 clean). Cumulative: 296 done keys,
  294 LOSS(2) + 1 WIN(1) + 1 INDET-at-30M, 0 FAIL.
- audit-results.json updated: 9498 kit 49 audited keys, 7626 kit 47
  (battery CLOSED, STOP_AT_WIN terminal 47/62).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-5 (22:1xZ)

- 9498 ck30/ck31 keys (244631, 323902, 323207, 321486, 318268)
  audited 5/5 PASS (all LOSS(2) @15M, values match the ck30/ck31
  commit messages). Cumulative: 301 done keys, 0 FAIL
  (299 LOSS(2) + 1 WIN(1) + 1 INDET-at-30M).
- audit-results.json updated: 9498 kit 54 audited keys.
- Note: 2140z published a 274934 60M supplement (A60/B60
  pair-identical INDET runlimit:cap at 60M) - the key remains
  unresolved; see the 7626 closure xcheck addendum commit d7cfe6c40.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-6 (0040z, 2026-12-25 01:1xZ)

- New keys published after addendum-5 audited 12/12 PASS across
  three kits: 10583 ck14-20 (372506, 372479, 166839 30M-battery
  b30n=15669849, 372503, 372504, 372507, 372508, 372505 30M-battery
  b30n=17280292) - all LOSS(2); 10502 ck13-15 (369375, 369379
  LOSS(2) @15M; 369389 INDET-at-30M battery-exhausted); 12146
  ck-final (368339 INDET-at-30M battery-exhausted, gate pp1-4 +
  b1-b4 all INDET node-exact, third A/B + A30/B30 all
  runlimit:cap 30000001).
- All values match the publishing sessions' commit messages
  (cross-host determinism; independent re-parse on a third host).
- Cumulative: 313 done keys, 0 FAIL (309 LOSS(2) + 1 WIN(1) +
  3 INDET-at-30M: 274934, 369389, 368339 - all 60M lane
  candidates, NOT resolutions).
- audit-results.json updated: 10583 and 10502 kits added (8 + 3
  keys, per-key addendum-6 flags), 12146 kit 61 -> 62.
- Backlog note: the 10583 (13 pre-takeover keys) and 10502 (12
  pre-takeover keys) done sets predate this addendum and remain
  unaudited by this series (owner-session fixed audits cover
  them); left for a future addendum.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-7 (0040z, 2026-12-25 01:2xZ)

- Backlog cleared: 10583 pre-takeover 13 keys (222332, 272644,
  322347, 348583, 372475, 372476, 372477, 372480, 372486, 372487,
  372490, 372501, 372502) and 10502 pre-takeover 12 keys (166805,
  272612, 321947, 348522, 369374, 369378, 369380, 369386, 369387,
  369388, 369390, 369391) audited 25/25 PASS, 0 FAIL. All LOSS(2)
  @15M except 369386: resolved LOSS(2) via 30M battery
  (b30n=16302693, third A/B pair-identical 19065173 clean).
- 4 slice logs absent on main (10583: 272644, 322347; 10502:
  166805, 272612) - known slice-missing publication pattern;
  gate/third/legal invariants unaffected, flagged slice-missing
  in audit-results.json.
- Cumulative: 338 done keys across 10 kits, 0 FAIL (334 LOSS(2) +
  1 WIN(1) + 3 INDET-at-30M: 274934, 369389, 368339 - 60M lane
  candidates, NOT resolutions).
- audit-results.json updated: 10583 kit 21 audited keys, 10502 kit
  15.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-8 (0040z, 2026-12-25 01:3xZ)

- 9498 recovery keys 249468 and 23494 audited 2/2 PASS (all LOSS(2)
  @15M). These are the cross-reset determinism reproductions
  published by the recovered 2355z lineage: gate pp1-pp4 node-exact
  9,196,018 (249468) and 2,944,712 (23494), matching both the
  publishing session's commit messages and the pre-reset
  observations recorded before the sandbox loss; third A/B
  pair-identical clean 10,819,999 / 3,361,297; legal 109 / 100
  consistent across gate/third/legal/slice; slice LEGAL
  derived==expected and KEY_DONE lines == done markers.
- Independent re-parse on a third host: the cross-reset node-exact
  claims in the 2355z recovery commits are confirmed from published
  raws alone.
- Cumulative: 340 done keys across 10 kits, 0 FAIL (336 LOSS(2) +
  1 WIN(1) + 3 INDET-at-30M: 274934, 369389, 368339 - 60M lane
  candidates, NOT resolutions).
- audit-results.json updated: 9498 kit 56 audited keys (per-key
  addendum-8 flags).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-9 (0040z, 2026-12-25 02:0xZ)

- 9498 closure keys 86833 and 301307 audited 2/2 PASS, 0 FAIL.
  These are the final two keys of the 9498 battery (62/62 CLOSED
  by the 2355z lineage; closure docs commit 33304f2b).
- 86833: LOSS(2) @15M. Gate pp1-pp4 node-exact 12,457,685 with
  pinned flags (stones=5, is_or=0, budget=15M); third A/B
  pair-identical 14,813,346 clean (ttOv 10,619,042); legal 108
  consistent across gate/third/legal/slice; slice LEGAL
  derived==expected; KEY_DONE capres=15000000 res15=2 == done
  marker; quads 95,670.
- 301307: resolved LOSS(2) via escalation, consistent with the
  addendum-1 60M supplement (commit e025e4ea). Gate pp1-pp4 INDET
  node-exact 15,000,000 @15M; battery b1-b4 LOSS(2) node-exact
  28,524,058 @30M; third A/B + A30/B30 pair-identical INDET
  runlimit:cap 30,000,001 @30M; 60M supplement A60/B60
  pair-identical LOSS(2) 33,820,974 clean (ttOv 29,626,670);
  legal 101; done marker capres=30000000 res15=0 == slice
  KEY_DONE. The fixed audit's A30-vs-gate flag is expected
  (escalation rule reads only the 30M pair; script sha-pinned).
- All 12 per-key files byte-verified against git blob sha1 from
  the fetch status line before parsing.
- Cumulative: 342 done keys across 10 kits, 0 FAIL (338 LOSS(2) +
  1 WIN(1) + 3 INDET-at-30M: 274934, 369389, 368339 - 60M lane
  candidates, NOT resolutions).
- audit-results.json updated: 9498 kit 58 audited keys (per-key
  addendum-9 flags; 301307 recorded res=2 with b30n + 60m-supp
  flags, tn/ta carry the resolving 60M lane).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-10 (0040z, 2026-12-25 02:1xZ)

- 11309 battery (1819z) added: the 0115z takeover lineage's ck1-ck9
  keys audited 11/11 PASS, 0 FAIL. All gate-resolved LOSS(2) @15M
  (gate pp1-pp4 node-exact with pinned flags); 396885 and 396883
  are third-escalation records (third A/B INDET runlimit:cap
  @15M -> A30/B30 @30M pair-identical clean 15,124,790 /
  16,221,661); legal counts 98-112 consistent across
  gate/third/legal/slice; slice LEGAL derived==expected and
  KEY_DONE == done markers for all 11.
- All 57 per-key files byte-verified against git blob sha1 from
  fresh directory listings before parsing (47 pinned at the
  4c8c1639 listing + 10 for the ck9 keys against a fresh
  listing).
- k18cal START pins re-verified on the published raw files:
  gate pp1/pp2 node-exact 2,794,769 result=2 across both
  lineage runs (1819z original + 0115z takeover), third
  3,206,199 ttHits 1,825,665 ttOv 66,792 clean - identical to
  the cross-kit pins. k18calKitsPass 8 -> 9 (gate rows +4,
  third rows +2).
- All values match the publishing session's commit messages
  (cross-host determinism; independent re-parse on a third
  host).
- Cumulative: 353 done keys across 11 kits, 0 FAIL (349 LOSS(2)
  + 1 WIN(1) + 3 INDET-at-30M: 274934, 369389, 368339 - 60M
  lane candidates, NOT resolutions).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-11 (0040z, 2026-12-25 02:2xZ)

- Backlog cleared: every done key currently on main is now
  audited. 9496 post-takeover 19 keys (ck27-ck31 era) + 10502
  3 keys (ck16/ck17) audited 22/22 PASS, 0 FAIL.
- All LOSS(2): 21 resolved @15M (gate pp1-pp4 node-exact,
  third A/B pair-identical clean); 291803 (9496) resolved
  LOSS(2) via 30M battery (gate pp1-pp4 INDET node-exact
  15,000,000 @15M, battery b1-b4 LOSS node-exact 18,774,084,
  third A/B pair-identical 22,474,067 clean @30M) - the same
  escalation pattern as 301307, recorded with b30n flag.
- 291004 and 308567 are the ~01:44Z-reset cold re-measures;
  369402 likewise. All values match the publishing commits
  (ck29/ck16/ck30/ck31/ck17).
- All 110 per-key files byte-verified against git blob sha1
  from fresh directory listings before parsing.
- Cumulative: 375 done keys across 11 kits, 0 FAIL (371 LOSS(2)
  + 1 WIN(1) + 3 INDET-at-30M: 274934, 369389, 368339 - 60M
  lane candidates, NOT resolutions).
- audit-results.json updated: 9496 kit 45 audited keys,
  10502 kit 18.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-12 (0040z, 2026-12-25 02:38Z)

- New published keys audited 4/4 PASS, 0 FAIL: 396903
  (11309 ck10), 372509 (10583 ck21), 369403 + 369409
  (10502 ck18). All LOSS(2).
- 369403 resolved via third-escalation (gate pp1-pp4
  node-exact 14,119,802 LOSS @15M; third A/B INDET
  runlimit:cap @15M 15,000,001 -> A30/B30 @30M
  pair-identical 16,624,799 clean) - the same escalation
  pattern as 301307/291803.
- All 20 per-key files fetched from main and byte-verified
  against git blob sha1 from fresh directory listings
  before parsing; all values match the publishing commits.
- Cumulative: 379 done keys across 11 kits, 0 FAIL (375
  LOSS(2) + 1 WIN(1) + 3 INDET-at-30M: 274934, 369389,
  368339 - 60M lane candidates, NOT resolutions).
- audit-results.json updated: 11309 kit 12, 10583 kit 22,
  10502 kit 20 audited keys.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-13 (0040z, 2026-12-25 02:42Z)

- 11309 ck11/ck12 keys audited 3/3 PASS, 0 FAIL: 396881
  (ck11, ~02:12Z-reset cold re-start), 396898 + 396899
  (ck12). All LOSS(2) @15M (gate pp1-pp4 node-exact,
  third A/B pair-identical clean).
- All 15 per-key files fetched from main and byte-verified
  against git blob sha1 from a fresh directory listing;
  values match the publishing commits (ck11/ck12).
- Cumulative: 382 done keys across 11 kits, 0 FAIL (378
  LOSS(2) + 1 WIN(1) + 3 INDET-at-30M).
- audit-results.json updated: 11309 kit 15 audited keys.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.
## Addendum-14 (0405z, 2026-12-25 04:2xZ)

- New published keys audited 21/21 PASS, 0 FAIL: 10583
  ck22-ck31 (113636, 372511, 325863, 330830, 335674,
  372510, 340337, 351043, 344886, 354858, 358723,
  362263, 365455, 368803, 372063) and 11309 ck13-ck15
  (396900, 396901, 396893, 396904, 396905, 396906).
- 396906 (11309) is the second audited WIN(1) child and
  the 11309 battery's STOP_FIRST_WIN terminal: gate 4/4
  WIN node-exact 4,181,300, third A/B pair-identical WIN
  4,794,080 clean, legal 78; stop-first-win.txt marker
  (STOP_FIRST_WIN 396906 02:52:33Z) consistent. The
  battery is CLOSED 21/62 by the 0115z lineage (41 keys
  unmeasured, completeness not claimed).
- 113636 resolved LOSS(2) via third-escalation (gate
  pp1-pp4 node-exact 14,905,684 @15M; third A/B INDET
  runlimit:cap 15,000,001 -> A30/B30 @30M pair-identical
  17,562,982 clean). 372510 resolved via the 30M battery
  pattern (gate pp1-pp4 INDET node-exact 15,000,000
  @15M, b1-b4 LOSS node-exact 22,664,866 @30M, third
  A/B @30M pair-identical 26,840,446 clean) - the same
  escalation class as 301307/291803/166839.
- All 105 per-key files fetched from main and
  blob-sha1-verified against fresh directory listings
  before parsing (third-host independent re-parse); all
  values match the publishing commits (ck22-ck31,
  ck13-ck15, closure).
- Cumulative: 403 done keys across 11 kits, 0 FAIL (398
  LOSS(2) + 2 WIN(1) + 3 INDET-at-30M: 274934, 369389,
  368339 - 60M lane candidates, NOT resolutions).
- audit-results.json updated: 10583 kit 37, 11309 kit 21
  audited keys.
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.
## Addendum-15 (0405z, 2026-12-25 04:4xZ)

- New published keys audited 4/4 PASS, 0 FAIL: 10583
  ck32-ck33 (372136, 372491, 372492, 372493).
- All four resolved LOSS(2) @15M with the standard
  clean pattern: gate pp1-pp4 node-exact (372136:
  3,520,839; 372491: 5,437,895; 372492: 3,655,981;
  372493: 1,991,158), third A/B pair-identical clean
  (4085722/2193574, 6380598/3325202, 4208505/2335657,
  2260702/1333758 nodes/ttHits), legal counts
  99/112/106/110 consistent across gate, third, legal
  probe and slice log; done markers and slice KEY_DONE
  lines byte-identical.
- All 20 per-key files fetched from main and
  blob-sha1-verified against a fresh directory listing
  before parsing (third-host independent re-parse); all
  values match the publishing commits 4102f27c (ck32)
  and 18957135 (ck33).
- Cumulative: 407 done keys across 11 kits, 0 FAIL (402
  LOSS(2) + 2 WIN(1) + 3 INDET-at-30M: 274934, 369389,
  368339 - 60M/200M lane candidates, NOT resolutions).
- audit-results.json updated: 10583 kit 41 audited keys.
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-16 (0658z, 2026-12-25 07:3xZ)

- New published keys audited 14/14 PASS, 0 FAIL: 10502
  ck19-ck22 (369377, 369404, 369405, 369406, 369407,
  369408, 113233, 369410, 369381) and 12255 ck36-ck39
  (382958, 394344, 368389, 347620, 23502).
- All fourteen resolved LOSS(2) @15M with the standard
  clean pattern: gate pp1-pp4 node-exact (369377:
  7,025,389; 369404: 7,999,551; 369405: 8,864,071;
  369406: 7,329,798; 369407: 9,772,893; 369408:
  3,746,415; 113233: 8,017,449; 369410: 7,687,176;
  369381: 6,864,419; 382958: 5,961,578; 394344:
  10,315,717; 368389: 7,157,047; 347620: 6,931,530;
  23502: 5,104,191), third A/B pair-identical clean,
  legal counts consistent across gate, third and legal
  probe; done markers parse (capres=15000000 res15=2).
- 60M third-lane supplements re-verified: 369389
  (10502 addendum-1, bfa990da) A60/B60 @60M
  pair-identical LOSS(2) clean 54,943,827 nodes /
  ttHits 26,569,252 / ttOverwrites 50,749,523, legal
  104; 368339 (12146 addendum-1, cf16d514) A60/B60
  @60M pair-identical LOSS(2) clean 42,922,436 /
  21,893,025 / 38,728,132, legal 102. Both third lanes
  now resolve LOSS(2) at 60M; the gate lanes remain
  INDET@30M battery-exhausted, so both keys stay
  unresolved (NOT resolutions; flags updated in
  audit-results.json).
- All 56 per-key files fetched from main and
  blob-sha1-verified against a fresh directory listing
  before parsing (fourth-host independent re-parse); all
  values match the publishing commits (ck19-ck22,
  ck36-ck39, both addendum-1s).
- Cumulative: 421 done keys across 11 kits, 0 FAIL (416
  LOSS(2) + 2 WIN(1) + 3 INDET-at-30M: 274934, 369389,
  368339 - 60M/200M lane candidates, NOT resolutions).
- audit-results.json updated: 10502 kit 29, 12255 kit
  61 audited keys; supp60 flags on 369389/368339.
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-17 (0720z, 2026-12-25 07:5xZ)

- New published keys audited 2/2 PASS, 0 FAIL: 10583 ck34
  (372494, 0658z publish 525d19aa) and the 12255 final key
  54925 (0600z publish 24ef3627 - the 62/62 closure key).
- Both resolved LOSS(2) @15M with the standard clean pattern:
  gate pp1-pp4 node-exact (372494: 5,543,302; 54925:
  4,828,144), third A/B pair-identical clean (6,572,241 /
  ttHits 3,550,586; 5,646,644 / 3,012,619), legal counts
  111/108 consistent across gate, third, legal probe and
  slice log; done markers and slice KEY_DONE lines
  byte-identical (capres=15000000 res15=2).
- All 10 per-key files fetched from main and blob-sha1-verified
  against a fresh directory listing before parsing
  (independent-host re-parse, audit17.py following the 2030z
  template invariants); all values match the publishing
  commits.
- Cumulative: 423 done keys across 11 kits, 0 FAIL (418
  LOSS(2) + 2 WIN(1) + 3 INDET-at-30M: 274934, 369389, 368339 -
  60M/200M lane candidates, NOT resolutions).
- audit-results.json updated: 10583 kit 42, 12255 kit 62
  audited keys - the 12255 battery is now fully audited 62/62
  (all LOSS(2), no WIN rows, matching the 0600z closure).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-18 (0720z, 2026-12-25 ~08:0xZ)

- New published keys audited 4/4 PASS, 0 FAIL: 10583 ck35
  (372495 + 372210, 0658z publish 5a5e10d0) and ck36 (372496 +
  372497, 0658z publish a15700e1).
- 372495 / 372497: standard LOSS(2) @15M clean pattern - gate
  pp1-pp4 node-exact (6,373,565 / 3,014,875), third A/B
  pair-identical clean (7,314,130 / 3,450,884), legal 105/101
  consistent across gate, third, legal probe and slice log.
- 372496: third-escalation (2nd 113636-pattern in this kit) -
  gate LOSS(2) @15M node-exact 14,466,530; third A/B INDET
  runlimit:cap @15M (nodes==cap+1) -> A30/B30 @30M LOSS(2)
  pair-identical 17,134,542 clean; legal 108.
- 372210: 30M battery key - gate pp1-pp4 INDET @15M (all four
  nodes==cap), battery b1-b4 @30M LOSS(2) node-exact 15,527,501,
  third A/B @30M pair-identical 18,255,671 clean, legal 94; done
  marker capres=30000000 res15=0 (first audited 30M-battery key
  with the b-row battery format in this kit's 10583 lane).
- All 20 per-key files fetched from main and blob-sha1-verified
  before parsing (independent-host re-parse, audit18.py
  following the 2030z template invariants, extended for the
  battery/escalation variants); all values match the publishing
  commits.
- Cumulative: 427 done keys across 11 kits, 0 FAIL (422 LOSS(2) +
  2 WIN(1) + 3 INDET-at-30M: 274934, 369389, 368339 - 60M/200M
  lane candidates, NOT resolutions).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-19 (0950z, 2026-12-25 ~11:2xZ)

- New published keys audited 23/23 PASS, 0 FAIL:
  - 12741 kit (0830z battery, ck1-ck5, 13 keys): 142892, 223349,
    249898, 348089, 436467, 436468, 436473, 436474, 436478,
    436484, 436490, 436500, 436505.
  - 10583 kit ck37 (372498, 372499, 372500) + ck38/ck39 (372489,
    372488, 372482, 360541), 7 keys.
  - 10502 kit ck27 (335513, 340228, 344674), 3 keys.
- All 23 resolved LOSS(2) @15M with the standard clean pattern:
  gate pp1-pp4 node-exact, third A/B pair-identical clean with
  result==done res15=2, legal counts (86-113) consistent across
  gate, third, legal probe and slice log; slice LEGAL
  derived==expected; slice KEY_DONE lines byte-identical to the
  done markers (capres=15000000 res15=2).
- All 115 per-key files fetched from main via the GitHub app
  contents API and blob-sha1-verified against a fresh directory
  listing before parsing (independent-host re-parse, audit19.py
  following the 2030z template invariants; the 10 done markers
  for 10583/10502 keys were re-verified from the blob-sha1
  verified local bridge copies).
- audit-results.json updated (round-trip-stable re-serialization,
  indent=1 no-trailing-newline): new 12741 kit entry (13 audited
  keys), 10583 kit 53, 10502 kit 32. Cumulative: 450 done keys
  across 12 kits, 0 FAIL (445 LOSS(2) + 2 WIN(1) + 3 INDET-at-30M:
  274934, 369389, 368339 - 60M/200M lane candidates, NOT
  resolutions).
- 12741 k18cal bracket rows were not re-verified in this
  addendum (owner-side START PASS at battery launch; the two
  raw-k18cal files exist in the kit raw dir).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.


## Addendum-20 (1030z, 2026-12-25 12:0xZ)

- New keys published after addendum-19 audited 9/9 PASS across
  four kits: 6126 ck12/ck13 (198720 LOSS(2) via 30M battery
  b30n=20826417, third A/B pair-identical 24840135 clean;
  218318 LOSS(2) @15M); 10583 ck40-ck42 (372478, 372483, 372484
  all LOSS(2) @15M); 10502 ck28/ck29 (350890, 358579 all LOSS(2)
  @15M); 13170 ck1 (new kit entry: 453633 LOSS(2) @15M and
  321936 WIN(1) @15M - first WIN witness for class 13170,
  STOP_FIRST_WIN terminal, gate 4/4 WIN node-exact 8108252,
  third A/B pair-identical WIN 9633110 clean, legal 86,
  stop-first-win.txt present, dual-service 9274+13170).
- Method this round: per-key done/gate/third/legal/slice fetched
  via github get_file_contents, byte-verified against git blob
  sha1 from fresh directory listings (45/45 blob-sha1 exact);
  invariants per the 2030z template (gate node-exact at the
  resolving cap with pinned flags, third A/B pair-identical
  clean, legal/key-range consistent across all five files,
  slice LEGAL and KEY_DONE lines consistent). All values match
  the publishing sessions' commit messages (cross-host
  determinism).
- Two new k18cal START brackets counted (6126, 9496 post-reset
  re-bridge takeovers fdf3184d/74d8771b): gate rows 164, third
  rows 79, all pin-exact (2,794,769 / 3,206,199 / ttOv 66,792).
- Finding: k18cal third append-merge in both kits (repo
  raw-k18cal-third.txt lacked a trailing newline; repaired at
  publish time, 1 line split each) - same class as the 0950z
  incident; future k18cal publishers should ensure a trailing
  newline before append.
- Cumulative: 459 done keys across 13 kits, 0 FAIL (453
  LOSS(2) + 3 WIN(1) + 3 INDET-at-30M: 274934, 369389, 368339 -
  60M/200M lane candidates, NOT resolutions).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-21 (1410z, 2026-12-25 ~14:55Z)

- New keys published after addendum-20 audited 16/16 PASS, 0
  FAIL across four kits:
  - 14204 kit (new entry, 1125z battery closure keys, 4 keys):
    199727 WIN(1) @15M - STOP_FIRST_WIN witness, gate 4/4 WIN
    node-exact 5800791, third A/B pair-identical WIN 6797666
    clean, legal 88, stop-first-win consistent; 484178, 484379,
    484570 all LOSS(2) @15M standard clean.
  - 13170 kit completion (5 keys): 143353, 250354, 348522,
    453632 LOSS(2) @15M; 453644 30M battery LOSS(2) (gate pp1-pp4
    INDET @15M, b1-b4 @30M node-exact 15035903, third A/B @30M
    pair-identical 18146176 clean, legal 108, done marker
    capres=30000000 res15=0). 13170 now fully audited 7/7.
  - 10583 kit completion (6 keys): 372481, 372485, 43102,
    263381, 156891, 53194 all LOSS(2) @15M standard clean.
    10583 now fully audited 62/62 (closed battery).
  - 6126 kit: 218451 third-escalation LOSS(2) - gate 4/4 LOSS
    node-exact 14825163 @15M, third A/B INDET runlimit:cap @15M
    -> A30/B30 @30M LOSS(2) pair-identical 17916798 clean,
    legal 108. 6126 now 14/14 audited.
- Method: per-key files fetched from main via the GitHub contents
  API and blob-sha1-verified against fresh directory listings
  before parsing; verify_addendum21.py re-run on the independent
  audit host (16/16 PASS, WIN stop-first-win consistency
  confirmed); all values match the publishing commits.
- Finding: k18cal third append-merge recurred on 6126 at the
  1410z re-bridge takeover (the repo raw-k18cal-third.txt was
  left without a trailing newline by the 1030z repair); 1
  merged line split, trailing newline added as root-cause fix,
  both k18cal raws republished (77235a34).
- Cumulative: 475 done keys across 14 kits, 0 FAIL (469 LOSS(2) +
  4 WIN(1) + 3 INDET-at-30M: 274934, 369389, 368339 - 60M/200M
  lane candidates, NOT resolutions).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-22 (1410z, 2026-12-25 ~15:10Z)

- New keys published by the parallel battery sessions audited
  25/25 PASS, 0 FAIL across two kits:
  - 10502 kit (16 new keys, snapshot at 50/62 done): 354703
    30M battery LOSS(2) (b1-b4 @30M node-exact 15075351,
    third A/B @30M pair-identical 17914855 clean, legal 100);
    325747, 330649, 362123, 365299, 368804, 368927, 369006,
    369082, 369382, 369383, 369384, 369385, 369392, 369393,
    369394 all LOSS(2) @15M standard clean (legal 95-113).
  - 9496 kit (9 new keys, snapshot at 54/62 done): 298991
    60M-supplement - gate pp1-pp4 INDET @15M, b1-b4 @30M
    LOSS(2) node-exact 26155326, third A/B + A30/B30 INDET
    runlimit:cap @30M -> A60/B60 @60M LOSS(2) pair-identical
    30611852 clean, done marker THIRD60_SUPPLEMENT line
    consistent (first audited 60m-supp key in 9496); 244486,
    268195, 286523, 318183, 321431, 323180, 323895, 324033
    all LOSS(2) @15M standard clean.
- Method: all 125 per-key files fetched via the GitHub contents
  API and blob-sha1-verified (pure-JS SHA-1, self-tested)
  against fresh directory listings before the invariant
  re-parse (gate node-exact at the resolving cap with pinned
  flags, third A/B pair-identical clean incl. the 60m-supp
  escalation variant, legal/key-range consistent, slice
  LEGAL/KEY_DONE lines consistent where the slice log exists).
- Findings: slice logs absent for 10 of the 16 new 10502 keys
  (post-reset recovery keys; measurement files complete and
  verified, slice cross-checks skipped); third-362123.txt
  republished on main mid-audit with identical measurement
  values, re-verified against the fresh listing.
- Cumulative: 500 done keys across 14 kits, 0 FAIL (494
  LOSS(2) + 4 WIN(1) + 3 INDET-at-30M: 274934, 369389, 368339
  - 60M/200M lane candidates, NOT resolutions).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-23 (1410z, 2026-12-25 ~15:55Z)

- New keys published by the parallel closure / this session's
  runners audited 7/7 PASS, 0 FAIL across two kits:
  - 10502 kit (5 new keys from the 1330z closure b329ab7e,
    snapshot at 55/62 done): 53162 WIN(1) @30M battery - the
    5th WIN(1) witness (gate pp1-pp4 @15M cap-exact INDET
    15000000, b1-b4 @30M node-exact 18069983 result=1,
    third A/B @30M pair-identical clean 21670264 ttHits
    11648128, legal 82, done capres=30000000 res15=0,
    stop-first-win 15:09:56Z consistent); 369396, 369397,
    369398, 369399 all LOSS(2) @15M standard clean (gate
    node-exact 4406881/4763724/6440978/8531326, third
    pair-identical 5143000/5552745/7542628/10119321, legal
    110/110/102/109).
  - 6126 kit (2 new keys): 218583 LOSS(2) @30M battery
    (b1-b4 @30M node-exact 16329306, third A/B @30M
    pair-identical clean 19482379, legal 110); 218700
    LOSS(2) @15M standard clean (gate node-exact 9616445,
    third pair-identical 11246329, legal 105; ck16 281f6dfa).
- Method: per-key files fetched via the GitHub contents API
  and byte-compared against the local bridge before the
  invariant re-parse (blob-sha1 listing cross-check skipped:
  directory listings returned stale results earlier in the
  session); gate node-exact at the resolving cap with pinned
  flags, third A/B pair-identical clean, legal/key-range
  consistent, slice LEGAL/KEY_DONE consistent where the
  slice log exists (218583/218700; the 5 new 10502 keys lack
  slice logs - post-reset recovery pattern, measurement
  files complete and verified).
- Findings: resolvedLoss2 totals drift corrected (494 ->
  recounted 493 at addendum-22; 499 after this addendum);
  10502 closure 55-vs-56 resolved - the 56th merged-raws kid
  is 369395, fully measured LOSS(2) @15M (gate node-exact
  11950412, third pair-identical clean 14098964, legal 110)
  but published without a done marker or per-key files
  (left to the 1330z closure owner); 6126
  raw-k18cal-gate.txt carried 2 mid-file merged comment
  rows (same append-merge class as 77235a34; all 22 replay
  rows intact pin-exact; split as repair in 1ad283ff, data
  invariant); 12741 k18cal raws verified for the first time
  (12 gate + 6 third rows pin-exact).
- Cumulative: 507 done keys across 14 kits, 0 FAIL (499
  LOSS(2) + 5 WIN(1) + 3 INDET-at-30M: 274934, 369389,
  368339 - 60M/200M lane candidates, NOT resolutions).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-24 (1905z, 2026-12-25 ~19:25Z)

- 9496 closure tail audited 8/8 PASS, 0 FAIL - the kit is now
  fully audited 62/62 (closure published 17:33Z by the 1643z
  lineage): 186806 (gate node-exact 4,970,278, third A/B
  pair-identical 5,787,263, legal 112), 310111 (5,448,092 /
  6,429,385 / 115), 301162 (5,081,985 / 5,940,342 / 112),
  289229 (9,683,556 / 11,564,520 / 110), 272038 (9,948,874 /
  11,912,661 / 114), 18148 (4,283,103 / 4,924,612 / 100),
  249354 (10,283,504 / 12,314,513 / 114), 86769 (7,565,871 /
  9,199,905 / 108) - all LOSS(2) @15M standard clean; all
  values match the ck39-42 publishing commits.
- Closure-level invariants re-verified from the published
  closure files: costchild-verdict-9496.csv 62 rows all
  verdict==third_verdict==2 with third_pair identical; the 3
  non-15M rows are the documented battery keys (274282
  third-escalation @30M, 291803 30M battery, 298991 60m-supp
  A60/B60 @60M pair-identical 30,611,852) consistent with
  addenda 20/22; merged raw-gate-passes.txt (256 replay rows)
  and raw-third.txt (130 rows) contain each audited key
  exactly once, key sets equal to the verdict key set.
- 9496 k18cal END bracket pin-exact (kit now 6 gate + 3
  third rows).
- Fresh k18cal census across all 15 kits with k18cal raws on
  main: 238 gate + 119 third rows, every row pin-exact
  (2,794,769 / 3,206,199 / ttOv 66,792); totals recounted to
  the census (k18calKitsPass 15; replaces the addendum-23
  counts, which predated the 12741 post-reset recovery, the
  9496 END, the 14497 START brackets and the 7118 / 11309 /
  13170 / 14204 kits).
- Method: the 40 per-key files fetched via the GitHub
  contents API and blob-sha1-verified against fresh directory
  listings before the invariant re-parse on an independent
  host; closure and census files fetched and verified the
  same way; audit-results.json regenerated in-sandbox from
  the fetched original (JSON round-trip exact, no read_file
  bridge in the path - the 4e8a671a truncation class cannot
  recur) and fetch-back byte-compared after push.
- Cumulative: 515 done keys across 14 kits, 0 FAIL (507
  LOSS(2) + 5 WIN(1) + 3 INDET-at-30M: 274934, 369389,
  368339 - 60M/200M lane candidates, NOT resolutions). The 21
  pre-takeover keys of the 14497 kit are bridge-verified but
  not yet incorporated (addendum-25 candidate).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-25 (1905z, 2026-12-25 ~19:30Z)

- 14497 kit incorporated: all 23 done keys audited 23/23
  PASS, 0 FAIL (21 pre-takeover keys published ck1-ck9 by
  the 1522z lineage + 438923 and 431321, the first two
  keys completed by the 1905z takeover runner r2,
  ck10/ck11): all LOSS(2) @15M. 490288 is a
  third-escalation key (gate 4/4 node-exact 13,776,312
  @15M, third A/B INDET runlimit:cap @15M pair-identical
  7,977,209 -> A30/B30 @30M LOSS(2) pair-identical
  16,062,282, the 274282 pattern); 431321 (the
  ck9-disclosed heavy key) gate node-exact 11,091,797 -
  identical to the ck9 in-flight pp1 count, a cross-host
  determinism witness; the other 22 keys standard clean
  (gate node-exact 3,346,292-11,091,797, third A/B
  pair-identical 3,868,044-12,910,014, legal 88-114).
- Method: the 107 pre-ck10 raws (21 keys x 5 files + 2
  k18cal) blob-sha1-verified against a fresh main
  directory listing (107/107 exact; the listing was
  written tool-side - a hand-transcribed copy of the same
  listing produced 9 spurious 1-char sha mismatches, all
  ruled out by the tool-written listing; lesson: never
  hand-transcribe sha listings); the 10 ck10/ck11 files
  blob-sha1-verified against fresh listings after push;
  invariants re-parsed with audit_14497.py (same
  convention as the series, 23/23 PASS) plus slice LEGAL
  derived==expected and slice KEY_DONE == done marker
  (23/23, no sliceMissing).
- The kit k18cal raws (START bracket, 6 gate + 3 third
  rows) were already pin-exact in the addendum-24 census;
  k18cal totals unchanged.
- Cumulative: 538 done keys across 15 kits, 0 FAIL (530
  LOSS(2) + 5 WIN(1) + 3 INDET-at-30M: 274934, 369389,
  368339 - 60M/200M lane candidates, NOT resolutions).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-26 (2115z, 2026-12-25 ~21:30Z)

- New keys published by the parallel battery sessions audited
  12/12 PASS, 0 FAIL across two kits:
  - 14497 kit (7 new keys, snapshot at 30/62 done; the 1905z
    takeover runner keys ck12-ck16): 445939 (gate node-exact
    3,639,662, third A/B pair-identical 4,205,407, legal 110),
    442434 (7,017,778 / 8,251,554 / 109), 449166 (7,486,639 /
    8,669,680 / 113), 452320 (4,342,916 / 5,068,677 / 109),
    455298 (7,092,537 / 8,327,948 / 109), 460724 (6,104,617 /
    7,113,909 / 104) all LOSS(2) @15M standard clean; 458154
    third-escalation (gate 4/4 node-exact 13,127,494 @15M,
    A/B INDET runlimit:cap 15,000,001 pair-identical ->
    A30/B30 @30M LOSS(2) 15,572,393 pair-identical clean,
    legal 114, the 490288 pattern).
  - 6126 kit (5 new keys, snapshot at 21/62 done; the
    1410z/1945z lineage keys ck17-ck20): 218801 (7,465,791 /
    8,985,491 / 113), 218291 (7,111,203 / 8,509,047 / 105),
    218432 (12,013,056 / 14,146,748 / 107), 218564
    (11,903,625 / 14,084,261 / 106) all LOSS(2) @15M standard
    clean; 207215 INDET-at-30M (gate pp1-pp4 @15M INDET
    node-exact 15,000,000, b1-b4 @30M INDET node-exact
    30,000,000, third A/B + A30/B30 @30M INDET runlimit:cap
    30,000,001 pair-identical, legal 108, done capres=30000000
    res15=0) - the 4th INDET-at-30M cross-battery (after
    274934/369389/368339), 60M/200M lane candidate, NOT a
    resolution.
- Method: all 60 per-key files fetched via the GitHub
  contents API and git-blob-sha1-verified (pure-JS SHA-1,
  self-tested) against fresh main directory listings (60/60
  exact) before the invariant re-parse (gate node-exact at
  the resolving cap with pinned flags stones=5 is_or=0
  budget=cap, third A/B pair-identical clean or the
  documented escalation/INDET variants, legal consistent
  across gate/third/legal/slice, slice LEGAL
  derived==expected, slice KEY_DONE == done marker; no
  sliceMissing).
- Fresh 15-kit k18cal census: 246 gate + 123 third rows,
  every row pin-exact (2,794,769 / 3,206,199 / ttOv 66,792);
  totals recounted to the census (replaces the addendum-24
  counts 238/119; new brackets: 6126 post-reset re-PASS
  20:54Z - identical pins on a recreated host, 12741
  takeover #4 START 20:19Z, 11038 2010z takeover START
  20:32Z).
- Cumulative: 550 done keys across 15 kits, 0 FAIL (541
  LOSS(2) + 5 WIN(1) + 4 INDET-at-30M: 274934, 369389,
  368339, 207215 - 60M/200M lane candidates, NOT
  resolutions).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-27 (2200z, 2026-12-25 ~22:20Z)

- New keys published by the parallel battery sessions audited
  12/12 PASS, 0 FAIL across three kits:
  - 14497 kit (4 new keys, snapshot at 34/62 done; the 2125z
    takeover #2 keys ck1-ck3): 490068 (gate node-exact
    6,271,698, third A/B pair-identical 7,465,298, legal 115),
    463287 (3,461,929 / 4,001,879 / 97), 490179 (7,155,464 /
    8,407,692 / 112) all LOSS(2) @15M standard clean; 490079
    third-escalation (gate 4/4 node-exact 12,625,118 @15M,
    A/B INDET runlimit:cap 15,000,001 pair-identical ->
    A30/B30 @30M LOSS(2) 15,043,871 pair-identical clean,
    legal 113, the 458154/490288 pattern).
  - 6126 kit (4 new keys, snapshot at 25/62 done; the 1945z
    takeover keys ck21-ck23): 218781 (8,307,971 / 9,687,817 /
    111), 218676 (9,845,200 / 11,855,065 / 112; cold
    re-measure of the 20:46Z reset-lost in-flight key, done
    21:05:16Z), 218846 (8,478,799 / 10,184,475 / 104) all
    LOSS(2) @15M standard clean; 218234 LOSS(2) @30M battery
    (gate pp1-pp4 @15M INDET node-exact at cap, b1-b4 @30M
    node-exact 17,348,859, third A/B @30M pair-identical
    21,079,183 clean, legal 111).
  - 12741 kit (4 new keys, snapshot at 17/62 done; the 2010z
    takeover #4 keys ck6-ck7): 436506 LOSS(2) via 30M gate
    battery + 60M third escalation (gate pp1-pp4 @15M INDET
    node-exact at cap, b1-b4 @30M node-exact 25,319,661,
    third A/B + A30/B30 @30M INDET runlimit:cap 30,000,001
    pair-identical -> A60/B60 @60M LOSS(2) 30,335,534
    pair-identical clean, legal 113) - the first battery-key
    third resolution at 60M inside a kit's own raw file
    (301307 was a separate 60M supplement publication); 323428
    INDET-at-30M battery-exhausted (gate pp1-pp4 @15M +
    b1-b4 @30M all INDET node-exact at caps, third A/B +
    A30/B30 @30M INDET runlimit:cap 30,000,001
    pair-identical, legal 104, done capres=30000000 res15=0)
    - the 5th INDET-at-30M cross-battery (after 274934,
    369389, 368339, 207215), 60M/200M lane candidate, NOT a
    resolution; 436477 (7,414,955 / 8,907,391 / 111) and
    436479 (8,399,945 / 10,081,537 / 113) LOSS(2) @15M
    standard clean.
- Method: all 60 per-key files fetched via the GitHub
  contents API and git-blob-sha1-verified (pure-JS SHA-1,
  self-tested) against fresh main directory listings (60/60
  exact) before the invariant re-parse (gate node-exact at
  the resolving cap with pinned flags stones=5 is_or=0
  budget=cap, third A/B pair-identical clean or the
  documented escalation/battery/INDET variants, legal
  consistent across gate/third/legal/slice, slice LEGAL
  derived==expected, slice KEY_DONE == done marker; no
  sliceMissing). All values match the publishing sessions'
  commit messages (cross-host determinism; independent
  re-parse on a fourth host).
- Fresh 15-kit k18cal census: 252 gate + 126 third rows,
  every row pin-exact (2,794,769 / 3,206,199 / ttOv 66,792);
  totals recounted to the census (replaces addendum-26's
  246/123; new brackets: 12741 post-reset re-PASS 21:09:51Z,
  11038 post-reset re-PASS 21:12:20Z, 14497 takeover #2
  START 21:31:51Z).
- Cumulative: 562 done keys across 15 kits, 0 FAIL (552
  LOSS(2) + 5 WIN(1) + 5 INDET-at-30M: 274934, 369389,
  368339, 207215, 323428 - 60M/200M lane candidates, NOT
  resolutions).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-27 note (2200z, 2026-12-25 ~22:30Z)

- Independent cross-check of the 12741 kit's rebuilt verdict
  CSV (the 2010z takeover #4 addendum-1 publication, commit
  48a8513b): all 17 rows of
  output/costchild-verdict-12741.csv re-parsed (CRLF) and
  compared field-by-field against the audited raws - the 4
  addendum-27 keys directly against their gate/third/legal
  raws (including key_lo:key_hi from the legal files:
  436506 1152921504608946208:65536, 323428 :262144,
  436477 :16777216, 436479 :33554432) and the other 13 keys
  against this audit series' per-key records. 17/17 rows
  0 mismatches (key, key_lo:hi, legal, cap, verdict, gate
  nodes at the resolving cap, third_verdict, third_nodes,
  third_cap, third_pair=identical), and the CSV key set
  exactly equals the 17 done keys on main. Confirms the
  owner's "verdict CSV rebuilt 17 rows 0 mismatches" claim
  by independent re-parse.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-27 note 2 (2200z, 2026-12-25 ~22:45Z)

- Ledger self-consistency audit of the published
  audit-results.json (fresh main): 15 kits, sum(done) =
  sum(pass) = sum(per-key records) = 562 =
  totals.doneKeysAudited PASS; verdict classification by
  res/flag fields: 552 res=2, 5 res=1, 5 indet30 - all
  match totals PASS; sliceMissing 14 records (known
  pattern); no gn>cap anomalies on non-battery keys.
- Cross-kit duplicate detection over all 562 records: 6
  keys are each recorded in two different kits - 272612
  (10502+7626), 348522 (10502+13170), 388535
  (11038+14497), 274316 (12255+9498, already flagged
  cross-battery-dup), 249898 (12741+7118), 250354
  (13170+7626). All 18 done/gate/third file pairs are
  byte-identical (equal git blob sha in both kits' raw
  listings) - the same measurement listed twice, 0 WIN/
  LOSS conflicts. slice-388535.log is byte-identical
  between 11038 and 14497 including run timestamps and
  pid (ONE_START 17:24:07Z, KEY_DONE 17:31:25Z): a single
  run whose raws were carried into the later 14497 kit,
  not an independent re-run. 10502's side of 272612 is
  slice-missing (consistent with its sliceMissing list).
- Accounting correction: unique done keys = 556 (546
  LOSS(2) + 5 WIN(1) + 5 INDET-at-30M), not 562;
  totals now also record uniqueDoneKeys=556 and
  dupKeyPairs=6. Per-record verdict totals are unchanged.
  Future addenda check new done keys against the global
  unique key set before counting.
- No WIN/LOSS conflict found anywhere in the ledger;
  verdicts unaffected. 11x11 empty board remains UNKNOWN.
  Verdicts NOT consumed.

## Addendum-28 (2200z, 2026-12-25 ~23:00Z)

- Trigger: 15-kit global recount (ledger per-kit done
  counts vs actual done-* files in each kit's raw dir on
  fresh main) - 14/15 kits exact;
  n11-9498-battery-1400z-20261223 showed 62 done files vs
  58 ledger records. The 4 unaudited keys: 199966, 272151,
  289342, 310250.
- All 4 audited from raws: LOSS(2) @15M standard clean -
  done markers capres=15000000 res15=2; gate pp1-4 4/4
  node-exact (gn 4,236,842 / 5,384,023 / 4,255,820 /
  9,584,526); third A/B pair-identical (tn 4,957,387 /
  6,283,606 / 4,980,404 / 11,354,259, ta 15M); legal
  counts 106/107/103/104 and key_lo:key_hi match the 9498
  worklist lines exactly; all 4 in keys-9498.txt.
- 16/16 files (done/gate/third/legal x 4) git-blob-sha1
  verified against a fresh main listing (pure-JS SHA-1,
  self-test vectors pass).
- Worklist-overlap check of the 4 active batteries
  (14497/6126/12741/11038): 62-key worklists pairwise
  disjoint except 11038-cap-14497 = {388535} (done on
  both sides, byte-identical, see note 2); zero overlap
  among remaining keys - no active double-compute risk;
  no done key outside its own worklist in any of the 4.
- audit-results.json updated: 9498 kit 58->62 (done/pass/
  keys), totals doneKeysAudited 562->566, resolvedLoss2
  552->556, uniqueDoneKeys 556->560, dupKeyPairs 6
  unchanged. Cumulative 566 done-key records, 560 unique,
  0 FAIL (556 LOSS(2) + 5 WIN(1) + 5 INDET-at-30M).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-29 (2200z, 2026-12-25 ~23:15Z)

- 14497 ck4 (699a29a4, 22:29:27Z) new key audited:
  490150 LOSS(2) @15M standard clean - done marker
  capres=15000000 res15=2 (22:25:17Z); gate pp1-4 4/4
  node-exact gn=9,231,873; third A/B pair-identical
  tn=10,940,106 ta=15M clean; legal 112 and
  key_lo:key_hi 1152921504640405504:134217730 match the
  worklist line. 4/4 files (done/gate/third/legal)
  git-blob-sha1 verified vs fresh listing.
- Provenance note: this is runner r3's cold re-measurement
  after the ~22:07Z env reset (the original 490150 run
  completed LOSS(2) 22:00:22Z but was lost unpublished;
  ck4 republished the re-measured raws - no contradiction
  on main, the reset loss was disclosed by the owner in
  c1e5f23a).
- Other batteries re-polled at ~23:12Z: 6126 25, 12741 17,
  11038 19 done files - no change vs ledger.
- audit-results.json updated: 14497 kit 34->35, totals
  567 records / 561 unique / 557 LOSS(2) + 5 WIN(1) + 5
  INDET-at-30M, 0 FAIL.
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-30 (2200z, 2026-12-25 ~22:55Z)

- Independent cross-check of the 9 owner verdict CSVs not
  previously re-parsed by this audit (12741: addendum-27
  note; 9496: addendum-24; 6126/7118/14497/11038 have no
  CSV yet - unclosed). Method: CSV re-parsed (CRLF) and
  compared row-by-row against the ledger per-key records
  under the battery (b30n) / third-esc / indet30 / supp60
  flag conventions.
- Results: 10583 62/62, 12255 62/62, 9498 62/62 (includes
  the 4 addendum-28 keys), 11309 21/21, 13170 7/7, 7626
  46/47 exact - all owner CSV claims confirmed. The
  non-exact rows: 10502 56 rows = 54 exact + 369389
  (supp60-third consistent: tv=2 @60M tn=54,943,827 ==
  flag) + 369395 (the documented raw-less key of
  addendum-23; row values match that documentation);
  12146 62 rows = 61 exact + 392250 (ledger typo, below);
  14204 4 rows = 3 exact + 484570 (ledger convention gap,
  below); 7626's 1 non-exact row 274960 (missing battery
  flag, below).
- 3 ledger metadata corrections (each re-verified against
  the raws; verdicts unaffected, all LOSS(2) already
  counted):
  - 392250 (12146): gn 3,584,444 -> 3,580,444 (gate raw
    pp1-4 4/4 node-exact 3,580,444; the CSV was correct,
    the ledger had the typo).
  - 274960 (7626): f -> b30n=16,233,844 (cap/ta already
    30M on main; done capres=30000000 res15=0; gate pp1-4
    @15M INDET cap-exact, b1-b4 @30M node-exact
    16,233,844, third A/B @30M pair-identical 19,584,594
    clean; battery convention as 218234/218583/53162).
  - 484570 (14204): ta 15M -> 30M, f -> third-esc (third
    A/B @15M INDET 15,000,001 runlimit:cap -> A30/B30
    @30M pair-identical 15,236,869 clean; gate @15M
    resolved 12,844,705; convention as 458154/490079).
- Stale-read note: one intermediate JSON fetch during this
  cross-check served a stale copy (274960 appeared with
  cap/ta 15M; fresh fetches confirm 30M, matching the
  7626 CSV and raws) - same class as the stale directory
  listings noted in addendum-23. All published
  corrections above were applied against a fresh fetch
  with round-trip and anchor checks.
- audit-results.json updated with the 3 corrected records
  (flagged gn-fix-addendum-30 / addendum-30-fix). Verdict
  totals unchanged: 567 records / 561 unique / 557 LOSS(2)
  + 5 WIN(1) + 5 INDET-at-30M, 0 FAIL.
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-31 (2200z, 2026-12-25 ~23:05Z)

- 14497 ck5 (92a96345, 22:37:26Z) new keys audited 2/2
  PASS - both are runner r3 cold re-measurements of the
  keys lost unpublished in the ~22:07Z env reset:
  - 490228 LOSS(2) @15M standard clean - gate pp1-4 4/4
    node-exact gn=7,206,460; third A/B pair-identical
    tn=8,585,345 @15M clean; legal 111, key range
    1152921504648790016:134217730 matches worklist; done
    capres=15000000 res15=2 (22:33:06Z).
  - 490256 LOSS(2) @15M third-escalation - gate pp1-4 4/4
    node-exact gn=14,710,919 result=2; third A/B @15M
    INDET 15,000,001 runlimit:cap -> A30/B30 @30M
    pair-identical 17,441,873 clean; legal 115, key range
    1152921504644595712:134217730 matches worklist; done
    capres=15000000 res15=2 (22:34:41Z). 4th third-esc key
    of this kit (458154/490079/490288 precedent).
- 8/8 files (done/gate/third/legal x 2) git-blob-sha1
  verified vs fresh listing.
- 14497 k18cal post-reset START (22:14:03Z, 4th host)
  also verified in this session: all gate rows node-exact
  2,794,769, all third rows 3,206,199 / ttOv 66,792
  pin-exact (9 START brackets total in the raw).
- audit-results.json updated: 14497 kit 35->37, totals
  569 records / 563 unique / 559 LOSS(2) + 5 WIN(1) + 5
  INDET-at-30M, 0 FAIL.
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-32 (2200z, 2026-12-25 ~23:35Z)

- Global recount (fresh 15-kit output/raw listings vs ledger):
  14/15 exact; only 14497 drifted 37 -> 46 done keys on main
  (ck6-ck9 of the 2125z takeover #2 lineage). 9496 and 9498
  re-confirmed 62/62 exact.
- 14497 ck6-ck9 keys audited 9/9 PASS, 0 FAIL - all LOSS(2)
  @15M standard clean: 30500 (gate 4/4 node-exact 4,375,145,
  third A/B pair-identical 5,076,886, legal 106), 465645
  (4,621,731 / 5,389,719 / 110), 467904 (4,386,540 / 5,104,391 /
  109), 470125 (5,559,543 / 6,572,764 / 114), 472133 (3,513,305 /
  4,038,441 / 103), 474105 (2,828,950 / 3,231,108 / 108), 490306
  (8,759,263 / 10,386,763 / 105), 490328 (6,724,348 / 7,920,334 /
  115), 490351 (4,859,302 / 5,658,735 / 115). All done
  capres=15000000 res15=2.
- All values match the ck6-ck9 commit messages exactly
  (cross-host determinism; independent re-parse on this host).
- 45/45 per-key files (done/gate/third/legal/slice x 9)
  git-blob-sha1 verified vs the fresh directory listing; slice
  LEGAL derived==expected and slice KEY_DONE == done marker for
  all 9; legal counts and key_lo/key_hi consistent across
  gate/third/legal/slice.
- audit-results.json updated: 14497 kit 37 -> 46, totals 578
  records / 572 unique / 568 LOSS(2) + 5 WIN(1) + 5 INDET-at-30M,
  0 FAIL.
- Battery status at audit time (observation only): 14497 runner
  r3 active (ck9 23:03:16Z, 46/62, 475891/477492 in flight); 6126
  silent since ck23 21:43:38Z (218390 30M-battery + 218526 in
  flight per runner-r14.log, last entry 21:37:37Z); 12741 silent
  since ck7 22:04:36Z; 11038 388543 in flight since 21:12:26Z.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.
## Addendum-33 (0010z, 2026-12-26 ~00:20Z)

- Global recount (fresh 15-kit output/raw listings vs ledger):
  14/15 exact; only 6126 drifted 25 -> 29 done keys on main
  (takeover #5 ck24-ck26 of the 2315z lineage). 14497/12741/
  11038 re-confirmed 46/17/19 exact.
- 6126 takeover #5 ck24-ck26 keys audited 4/4 PASS, 0 FAIL:
  - 218526 LOSS(2) @15M third-escalation - gate pp1-4 4/4
    node-exact gn=14,795,555 result=2; third A/B @15M INDET
    15,000,001 runlimit:cap -> A30/B30 @30M pair-identical
    17,512,707 clean; legal 107, key range
    1152930309306580992:128 matches worklist; done
    capres=15000000 res15=2 (23:51:43Z). Cold re-measure of
    the reset-lost r14 in-flight key (launch 21:37:37Z,
    never published).
  - 218647 LOSS(2) @15M standard clean - gate 4/4 node-exact
    7,513,761; third A/B pair-identical 8,851,516 clean;
    legal 112; done 23:59:56Z.
  - 218390 LOSS(2) @30M battery - gate pp1-4 @15M INDET
    node-exact at cap 15,000,000; b1-b4 @30M node-exact
    17,232,988 result=2; third A/B @30M pair-identical
    20,377,911 clean; legal 102; done capres=30000000
    res15=0 (00:03:43Z). Cold re-measure of the reset-lost
    r14 in-flight key (original launch 21:12:51Z, never
    published).
  - 218756 LOSS(2) @15M standard clean - gate 4/4 node-exact
    7,001,765; third A/B pair-identical 8,336,176 clean;
    legal 106; done 00:07:42Z.
- All values match the ck24-ck26 commit messages exactly
  (cross-host determinism; independent re-parse on this host).
- 20/20 per-key files (done/gate/third/legal/slice x 4)
  git-blob-sha1 verified vs the fresh directory listing; slice
  LEGAL derived==expected and slice KEY_DONE == done marker for
  all 4; legal counts and key_lo/key_hi consistent across
  gate/third/legal/slice; the 4 keys are disjoint from every
  other kit's ledger (no cross-kit duplication).
- Fresh 15-kit k18cal census: 256 gate + 128 third rows all
  pin-exact (2,794,769 / 3,206,199 / ttOv 66,792), 0
  violations; new brackets since the addendum-27 census:
  14497 4th-host START 22:14:03Z, 6126 takeover #5 START.
- audit-results.json updated: 6126 kit 25 -> 29, totals 582
  records / 576 unique / 572 LOSS(2) + 5 WIN(1) + 5
  INDET-at-30M, 0 FAIL; k18cal census totals 252/126 ->
  256/128.
- Battery status at audit time (observation only): 6126
  takeover #5 runner r15 active (ck26 00:09:43Z, 29/62, 74775 +
  218358 in flight); 14497 silent since ck9 23:03:16Z (~70 min,
  approaching the 75-110 min takeover window); 12741 silent
  since ck7 22:04:36Z; 11038 388543 still in flight since
  21:12:26Z.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-34 (0100z, 2026-12-26 ~01:20Z)

- Global recount (fresh 15-kit output/raw listings vs
  ledger): 13/15 exact; drift: 14497 46 -> 52 done keys on
  main (0010z takeover #3 ck10-ck14), 6126 29 -> 31 (2315z
  takeover #5 ck27). All other 13 kits re-confirmed exact.
- 14497 ck10-ck14 keys audited 6/6 PASS, 0 FAIL - all
  LOSS(2) @15M standard clean: 477492 (gate 4/4 node-exact
  9,813,070, third A/B pair-identical 11,485,297, legal
  109), 475891 (12,333,967 / 14,484,851 / 104), 479028
  (4,653,660 / 5,395,492 / 109), 490431 (8,922,604 /
  10,771,964 / 110), 490414 (5,200,323 / 6,059,559 / 110),
  480502 (3,791,049 / 4,328,147 / 112). 477492 and 475891
  are runner r4 cold re-measures of the reset-lost r3
  in-flight keys (owner-disclosed in the ck10/ck11
  messages).
- 6126 ck27 keys audited 2/2 PASS, 0 FAIL - both LOSS(2)
  @15M standard clean: 218358 (5,631,716 / 6,668,144 /
  103), 218495 (5,901,184 / 6,906,469 / 97).
- All values match the ck10-ck14 / ck27 commit messages
  exactly (cross-host determinism; independent re-parse on
  this host). 40/40 per-key files (done/gate/third/legal/
  slice x 8) git-blob-sha1 verified vs the fresh directory
  listings; slice LEGAL derived==expected and slice
  KEY_DONE == done marker for all 8; legal counts and
  key_lo/key_hi consistent across gate/third/legal/slice
  and matching the u62 worklist rows (serves 14497 / 6126);
  the 8 keys are disjoint from every other kit's ledger
  (no cross-kit duplication).
- Fresh 15-kit k18cal census: 262 gate + 131 third rows
  all pin-exact (2,794,769 / 3,206,199 / ttOv 66,792),
  0 violations; new brackets since addendum-33: 14497
  next lineage START (0010z takeover #3), 6126 r16 START
  (2315z reset recovery), 12741 11th-host START (0035z
  takeover #5).
- audit-results.json updated: 14497 kit 46 -> 52, 6126 kit
  29 -> 31, totals 590 records / 584 unique / 580 LOSS(2)
  + 5 WIN(1) + 5 INDET-at-30M, 0 FAIL; k18cal census
  totals 256/128 -> 262/131.
- Battery status at audit time (observation only): 14497
  runner r4 active (ck14 01:01:06Z, 52/62, 490393 + 481835
  in flight); 6126 runner r16 active (ck27 00:42:38Z,
  31/62, 74775 30M-battery + 218620 in flight); 12741
  runner r14 active (takeover #5 evidence 00:47:49Z,
  17/62, 436481 cold re-measure in flight); 11038 388543
  still in flight since 21:12:26Z.
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-35 (0155z, 2026-12-26 ~02:45Z)

- Global recount first: fresh 17-kit output/raw listings vs
  ledger. 14497 drifted 52 -> 59 (0010z takeover #3 ck15-ck18
  + STOP_AT_WIN closure 6fd26551: 58 LOSS + 471057 WIN(1),
  terminal 59/62, 3 keys never launched); 14693 NEW kit
  (0100z lineage, STOP_AT_WIN closure 8e32689c: 8 LOSS +
  287074 WIN(1), terminal 9/62, dual-service 7948+14693, 53
  keys remain unmeasured); 14767 NEW kit (0200z lineage,
  active at audit time, ck3 6/62). All other 14 kits
  re-confirmed exact against the ledger.
- 22 new keys audited 22/22 PASS, 0 FAIL - 20 LOSS(2) @15M
  standard clean + 2 WIN(1) @15M WIN-flags-only
  (8910/14204/10502 convention). 14497 (7): 490393
  (7,110,299/8,426,104/113), 483105 (6,407,350/7,567,393/
  109), 481835 (7,187,412/8,393,394/113), 462761
  (6,486,585/7,702,748/99), 471057 WIN (7,792,260/
  9,148,614/92), 67604 (2,158,804/2,449,323/102), 379364
  (4,515,761/5,241,406/113). 14693 (9): 464022 (6,821,112/
  8,024,068/96), 380765 (8,180,047/9,500,025/88), 492719
  (3,970,681/4,617,211/99), 287074 WIN (8,435,964/
  9,913,510/92), 491714 (6,360,580/7,427,898/106), 492701
  (11,958,536/14,364,558/115), 145123 (6,755,988/
  7,979,451/104), 252060 (4,116,413/4,751,503/106), 350161
  (3,315,554/3,818,297/108). 14767 (6): 268808 (5,925,163/
  6,987,688/106), 449908 (8,743,771/10,489,421/96), 162781
  (4,013,658/4,601,300/104), 145128 (5,675,245/6,662,663/
  106), 252065 (7,264,044/8,550,450/108), 350166
  (7,333,712/8,589,692/108).
- 471057 is the first WIN witness for class 14497; 287074
  is the first WIN witness for class 14693 (dual-service
  7948+14693). The 0157z-lineage WIN xcheck of 471057 was
  published separately (931719fa). Both batteries closed
  STOP_AT_WIN terminal; their unmeasured keys are NOT
  resolved (no verdict claim).
- 88/88 done/gate/third/legal files git-blob-sha1 verified
  vs the fresh listings; all 22 slice logs confirmed
  present in the listings (350161's slice fetched and
  verified against the 12146 kit); all 22 values match the
  ck15-ck18 / 0100z ck1+closure / 0200z ck1-ck3 commit
  messages exactly (cross-host determinism, independent
  re-parse on this host). Dup key pair #7: 350161 (14693
  reuse of the 12146 kit raws) byte-identical across
  done/gate/third/legal.
- Fresh 17-kit k18cal census: 276 gate + 138 third rows
  all pin-exact (2,794,769 / 3,206,199 / ttOv 66,792), 0
  violations; replaces the addendum-34 counts (262/131);
  new brackets since: 14693 stake START 01:14:48Z + END
  01:49:00Z, 14497 7th-host reset-recovery START 01:21:46Z
  + END 01:42:29Z, 14767 stake START 01:51:56Z, 11038
  takeover #2 START 02:06:30Z.
- Ledger: 14497 52 -> 59, + 14693 (9), + 14767 (6), totals
  590 -> 612 records / 584 -> 605 unique / 580 -> 600
  LOSS(2) + 5 -> 7 WIN(1) + 5 INDET-at-30M, 0 FAIL;
  dupKeyPairs 6 -> 7; k18cal census 262/131 -> 276/138.
- Battery status at audit time (observation only): 14767
  runner r1 active (ck3 02:05:38Z, 6/62, 493322/492988 in
  flight); 11038 takeover #2 runner r13 up 02:06:40Z (19/62
  done, 388543 resumed from the published snapshot + 336599
  cold, maxpar 2); 6126 last publish ck27 00:42Z; 12741 r14
  up 00:47Z (both silent ~2h at audit time, takeover
  candidates for the next session).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-35 note (0210z, 2026-12-26 ~02:55Z)

- Independent re-audit cross-check of the published addendum-35: the same
  22 keys were re-fetched on this host, git-blob-sha1 verified (88/88
  done/gate/third/legal files) and re-parsed with the 2030z template
  invariants - 22/22 PASS with values identical to the published ledger
  records and README prose (14497: 490393 7,110,299/8,426,104/113,
  483105 6,407,350/7,567,393/109, 481835 7,187,412/8,393,394/113,
  462761 6,486,585/7,702,748/99, 471057 WIN 7,792,260/9,148,614/92,
  67604 2,158,804/2,449,323/102, 379364 4,515,761/5,241,406/113;
  14693 and 14767 keys all matching). The parallel addendum-35
  publication is confirmed by an independent re-parse; ledger totals
  re-verified from the published JSON (612 records / 605 unique / 600
  LOSS(2) + 7 WIN(1) + 5 INDET-at-30M, 0 FAIL, 17 kits).
- One prose correction to the publishing commits: ck17 (f50187b1,
  14497 kit) quotes 462761 as "gate 4/4 node-exact 7187412... see
  raws, legal 113" - those are 481835's values (the adjacent key in
  the same message); the raws and the ledger carry the correct 462761
  values (gate 6,486,585, third A/B pair-identical 7,702,748, legal 99,
  done 01:36:09Z). The message itself hedges with "see raws"; no data
  impact - ledger, README and verdicts unaffected. All other ck15-ck18 /
  0100z / 0200z message values match the raws exactly.
- 14693/14767 k18cal brackets spot-verified pin-exact on this host
  (14693: 4 gate + 2 third rows; 14767: 2 gate + 1 third; every row
  2,794,769 / 3,206,199 / ttOv 66,792), consistent with the published
  17-kit census 276/138.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-36 (0300z, 2026-12-26 ~03:15Z)

- 7 new keys audited 7/7 PASS, 0 FAIL, published after the
  addendum-35 census cutoff (02:35Z): 11038 ck20/ck21
  (6fb72715/773b797c), 6126 ck28 (08ed192c), 12741 ck8
  (9b073877 + FIX 6b7c6e70).
- 11038 (5): 336599 (5,494,032/6,462,441/112), 341277
  (10,372,643/12,083,076/114), 345653 (4,534,409/
  5,293,174/107), 348996 (4,789,902/5,554,764/94) all
  LOSS(2) @15M standard clean; 388543 INDET-at-30M
  battery-exhausted terminal (cross-host resumed key: gate
  pp1-4 @15M + b1-b4 @30M all INDET node-exact
  15,000,000/30,000,000, third A/B/A30/B30 @30M
  pair-identical INDET runlimit:cap 30,000,001 ttOv
  25,805,687, legal 98, done capres=30000000 res15=0
  02:44:04Z) - NOT a resolution, 6th cross-battery
  INDET-at-30M (274934 pattern), 60M lane candidate.
- 6126 (1): 218620 LOSS(2) @15M third-escalation (gate
  4/4 node-exact 12,822,682, third A/B @15M INDET
  runlimit:cap 15,000,001 pair-identical -> A30/B30 @30M
  pair-identical 15,176,002 clean, legal 95, done
  02:44:32Z; the 218526/218451 pattern).
- 12741 (1): 436481 LOSS(2) @15M standard clean (gate
  4/4 node-exact 8,694,835, third A/B pair-identical
  10,396,384 clean, legal 113, done 02:50:05Z; cold
  re-measure of the reset-lost r14 in-flight key).
  Audited on the post-FIX blobs (6b7c6e70): the original
  ck8 push corrupted gate-436481/slice-436481 in transit
  (budget 15000000->1500000, comment garbling, one merged
  newline); repushed byte-exact by the 0225z session, same
  in-transit corruption class as the 2030z-audited
  gate-323395 pp4 budget typo. Measurement values were
  never wrong in the message.
- All 35 per-key files git-blob-sha1 verified vs fresh
  listings; all 7 values match the ck20/ck21/ck28/ck8
  commit messages exactly (cross-host determinism,
  independent re-parse on this host); slice LEGAL
  derived==expected and slice KEY_DONE == done marker on
  all 7.
- k18cal spot-census of the 4 kits with post-addendum-35
  brackets (11038/6126/12741/14788): 86 gate + 43 third
  rows all pin-exact (2,794,769 / 3,206,199 / ttOv
  66,792), 0 violations. New brackets since the
  addendum-35 census: 6126 takeover #6 START, 12741
  takeover #6 START, 14788 stake START -> 18 kits pass,
  counts 276 -> 282 gate / 138 -> 141 third.
- Ledger: 11038 19 -> 24, 6126 31 -> 32, 12741 17 -> 18;
  totals 612 -> 619 records / 605 -> 612 unique /
  600 -> 606 LOSS(2) + 7 WIN(1) + 5 -> 6 INDET-at-30M,
  0 FAIL; dupKeyPairs 7 unchanged (all 7 keys new to the
  ledger, no cross-kit duplicates).
- Battery status at audit time (observation only): 14767
  silent since ck3 02:05:38Z (~70 min, 493322/492988 were
  in flight at last publication - heavy-key possibility
  vs host death, takeover decision is the next session's
  call at the 85-95 min convention); 11038 r13 active
  (24/62, 351961+355625 in flight); 6126 r17 active
  (32/62, 74775 30M battery + 218731 in flight); 12741
  r15 active (18/62, 436485 in flight); 14788 staked
  02:59Z by the 0210z session (evidence 01f406bd, no keys
  yet).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-37 (0300z, 2026-12-26 ~03:28Z)

- 274934 (7626, closed battery) 60M third supplement
  published: A60/B60 @60M pair-identical INDET
  runlimit:cap 60,000,001 nodes, inner 29,155,412, ttOv
  55,805,686, legal 106, wall 410.08/406.42s
  (03:11-03:17:55Z). 274934 is the first cross-battery
  INDET-at-30M key to survive the 60M third lane
  (369389/368339 both resolved LOSS(2) at 60M); it stays
  INDET - NOT a resolution - and becomes a 200M lane
  candidate. Experiment dir n11-274934-supp60-0300z-20261226
  (README/run60.sh/A60/B60 raws/run60.log/MANIFEST-sha256);
  2 rows appended to the 7626 kit third-274934.txt
  (original 4 rows byte-identical, blob cbfe35eb verified
  before append). Ledger flag indet30 ->
  indet30,supp60-third-INDET-60000001; no totals change for
  this item.
- 14791 kit first census (stake 468ef9f2, bridge 1dd6945,
  ck1 4eb261ae, ck2 5f5873dd): 4 done keys audited 4/4
  PASS 0 FAIL; all 22 raw-dir files git-blob-sha1
  verified vs a fresh listing.
- 339267 LOSS(2) @15M standard clean: gate 4/4
  node-exact 3,432,935, third A/B pair-identical
  3,938,507 clean, legal 96, done 03:17:08Z; dual
  9809+14791 (9809 kit had no raws); matches ck1
  exactly.
- 427888 LOSS(2) @15M standard clean: gate 4/4
  node-exact 6,017,528, third A/B pair-identical
  7,012,962 clean, legal 92, done 03:19:58Z; dual
  12549+14791 (12549 kit had legal probe only);
  matches ck2 exactly.
- 350133 LOSS(2) @15M standard clean (pre-measured
  reuse): gate 4/4 node-exact 5,120,219, third A/B
  pair-identical 6,029,228 clean, legal 108, done
  22:12:51Z; new to the ledger.
- 252032 LOSS(2) @15M (pre-measured reuse) is a
  cross-kit duplicate of the 9496 record: gate 4/4
  node-exact 5,008,420, third A/B pair-identical
  5,884,296 clean, legal 108, done 14:45:34Z; every
  value identical to the 9496 raws (cross-host
  determinism, independent cold re-measure) ->
  dupKeyPairs 7 -> 8.
- k18cal census: 14791 stake START bracket 2 gate rows
  (pp1/pp2 nodes 2,794,769, legal 88) + 1 third row
  (3,206,199, ttOv 66,792, clean) all pin-exact ->
  19 kits pass, counts 282 -> 284 gate / 141 -> 142
  third.
- Ledger: new kit 14791 (done 4 / pass 4); totals
  619 -> 623 records / 612 -> 615 unique /
  606 -> 609 LOSS(2) + 7 WIN(1) + 6 INDET-at-30M,
  0 FAIL.
- Battery status at audit time (observation only):
  14767 silent since ck3 02:05:38Z (~85 min, 493322/
  492988 in flight at last publication); 14791 active
  (4/62, ck2 03:22:00Z); 11038/6126/12741 active per
  addendum-36; 14788 staked 02:59Z, no keys yet.
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-38 (0300z, 2026-12-26 ~03:52Z)

- 6 new keys audited 6/6 PASS, 0 FAIL, published after
  the addendum-37 cutoff (03:27Z): 14791 ck3/ck4/ck5
  (5e4a6b79/d7215ae8/85c46f7a), 14788 ck1 (ff55700d),
  14767 ck4/ck5 (619349c7/ece8fd86).
- 14791 (3): 132553 LOSS(2) @15M standard clean (gate
  4/4 node-exact 10,090,411, third A/B pair-identical
  11,911,988 clean, legal 104, dual 3717+14791, done
  03:31:11Z); 145097 LOSS(2) @15M cold re-measure
  (gate 5,008,119, third 5,874,899, legal 108, dual
  6536+14791, done 03:36:40Z) = the 6536-kit registry
  pin node-exact (cross-host consistency record,
  380765/10814 precedent); 493384 LOSS(2) @15M first
  cold-start (gate 5,058,859, third 5,902,313, legal
  88, done 03:42:07Z).
- 14788 (1, new kit): 350057 LOSS(2) @15M standard
  clean (gate 4/4 node-exact 4,901,876, third A/B
  pair-identical 5,763,608 ttOv 1,598,787, legal 98,
  done 03:38:46Z) - cross-host consistency vs the
  12249 kit prior marker (verdict + legal
  node-consistent); first 14788 measurement, the
  reset-lost r1 in-flight key cold re-measured by the
  recovery runner r2.
- 14767 (2): 492988 LOSS(2) @15M (gate 7,255,299,
  third 8,505,488, legal 106, done 03:41:23Z) and
  493322 LOSS(2) @15M (gate 10,557,833, third
  12,487,830, legal 113, done 03:45:13Z) - the 0200z
  host-death in-flight keys, cold re-measured by the
  0300z takeover #1 runner r2; fixed audit 8/8 PASS on
  the measuring host; both match the ck4/ck5 messages
  exactly.
- All 17 fetched per-key files git-blob-sha1 verified
  vs fresh listings; values match the ck commit
  messages exactly (cross-host determinism).
- k18cal census: 4 new brackets since addendum-37, all
  pin-exact (6126/12741/14788 env-reset recovery
  START 0147f223 + 14767 takeover #1 START 40621ccc;
  gate pp1/pp2 2,794,769, third 3,206,199, ttOv
  66,792) -> counts 284 -> 292 gate / 142 -> 146
  third; 19 kits pass unchanged.
- Ledger: 14791 4 -> 7, 14767 6 -> 8, new kit 14788
  (done 1 / pass 1); totals 623 -> 629 records /
  615 -> 621 unique / 609 -> 615 LOSS(2) + 7 WIN(1) +
  6 INDET-at-30M, 0 FAIL; dupKeyPairs 8 unchanged
  (all 6 keys new to the ledger).
- Battery status at audit time (observation only):
  14767 r2 active (8/62, 491725+489176 in flight,
  0300z takeover #1); 14791 active (7/62, 240247 in
  30M battery at b3); 14788 r2 active (1/62, 334590
  in flight); 6126 r18 active (32/62, 74775 30M
  battery + 218731 cold re-measures); 12741 r16
  active (18/62, 436485); 11038 r13 last seen 24/62
  (addendum-36).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-39 (0300z, 2026-12-26 ~04:20Z)

- 11 new keys audited 11/11 PASS, 0 FAIL, published
  after the addendum-38 cutoff (~03:52Z): 14791
  ck6/ck7/ck8 (63f2b64f/f831a612/81c49cdb), 14788
  ck2/ck3 (0d3ac46b/1854a6f0), 6126 ck29 (2820827d),
  12741 ck9 (d4241063), 14767 ck6/ck7
  (4dcdeef4/0d780538).
- 14791 (4): 492979 LOSS(2) @15M (gate 6,200,201,
  third 7,278,950, legal 114, done 03:48:58Z);
  240247 LOSS(2) @30M battery - the kit's first
  battery-type key (dual 6860+14791; gate pp1-4 @15M
  INDET node-exact 15,000,000, b1-b4 @30M
  node-exact 19,261,132, third A/B @30M
  pair-identical 22,893,232 clean, legal 106, done
  03:51:50Z); 491687 LOSS(2) @15M (gate 6,264,063,
  third 7,387,412, legal 115, done 03:56:03Z);
  489102 LOSS(2) @15M (gate 4,465,265, third
  5,221,478, legal 107, done 03:56:39Z). All 7
  dual-service keys of the kit now measured: 7
  LOSS(2), 0 WIN.
- 14788 (2): 334590 LOSS(2) @15M (gate 4,874,183,
  third 5,747,231, legal 106, done 03:49:59Z, dual
  9710+14788) and 127165 LOSS(2) @15M (gate
  6,520,968, third 7,748,700, legal 106, done
  04:05:03Z, dual 3610+14788), both first
  cold-starts.
- 6126 (1): 218731 LOSS(2) @15M (gate 11,150,740,
  third 13,121,177, legal 99, done 03:53:30Z) -
  cold re-measure of the 03:07Z reset-lost r17
  in-flight key.
- 12741 (1): 436485 LOSS(2) @15M (gate 12,146,745,
  third 14,548,905, legal 109, done 03:57:38Z) -
  cold re-measure of the 03:07Z reset-lost r15
  in-flight key.
- 14767 (3, own session keys): 491725 LOSS(2) @15M
  (gate 5,174,921, third 6,012,798, legal 110,
  done 03:47:09Z), 489176 LOSS(2) @15M (gate
  6,660,274, third 7,854,315, legal 115, done
  03:57:44Z), 484792 LOSS(2) @15M (gate 6,124,859,
  third 7,175,414, legal 113, done 03:59:36Z) -
  fixed audit 11/11 PASS on the measuring host;
  all 57 kit raws re-verified blob-sha1 vs main
  after the 04:02Z env reset (recovery 2bcd26cb).
- All 40 fetched per-key files git-blob-sha1 verified
  vs fresh listings; all values match the ck commit
  messages exactly (cross-host determinism).
- k18cal census: 1 new bracket since addendum-38
  (14767 env-reset recovery START 2bcd26cb)
  pin-exact -> counts 292 -> 294 gate / 146 -> 147
  third; 19 kits pass unchanged.
- Ledger: 14791 7 -> 11, 14788 1 -> 3, 6126 32 -> 33,
  12741 18 -> 19, 14767 8 -> 11; totals 629 -> 640
  records / 621 -> 632 unique / 615 -> 626 LOSS(2) +
  7 WIN(1) + 6 INDET-at-30M, 0 FAIL; dupKeyPairs 8
  unchanged (all 11 keys new to the ledger).
- Battery status at audit time (observation only):
  14767 r3 active post-reset (11/62, 478788+477893
  cold re-measures in flight; the 274934 200M third
  pair relaunched 04:09Z on this host); 14791
  active (11/62); 14788 r2 active (3/62, 145020 in
  flight); 6126 r18 active (33/62, 74775 30M
  battery + 218867); 12741 r16 active (19/62,
  436480); 11038 r13 last seen 24/62 (addendum-36).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-40 (0300z, 2026-12-26 ~04:55Z)

- 12 new keys audited 12/12 PASS, 0 FAIL, published
  after the addendum-39 cutoff (~04:12Z): 14791
  ck9-ck12 (1a5e0a26/5a374d9f/1eff55fa/0a248730),
  11038 ck22/ck23 (b1e08352/aeb0c4a0, 0415z takeover
  #3), 14767 ck8/ck9 (2ec80c24/1ab85f09, 0300z
  takeover #1).
- 274934 (7626) supp200 RESOLVED: the first
  cross-battery INDET-at-30M key to survive the 60M
  third lane (addendum-37 INDET 60,000,001) falls at
  200M - third A200/B200 @200M pair-identical
  LOSS(2) clean, nodes 89,673,482, inner 42,985,314,
  ttOverwrites 85,479,178, wall 1263.71/1260.80s
  (04:09-04:30:17Z, run200.sh engine sha-pinned).
  Published as n11-274934-supp200-0300z-20261226
  (MANIFEST-sha256 verified); third-274934.txt 6 ->
  8 rows. Ledger flag appended; res=0 battery
  measurement unchanged (369389/368339 precedent);
  indetAt30M=6 unchanged.
- 14791 (5): 484673 LOSS(2) @15M (gate 6,018,003,
  third 7,087,497, legal 115, done 04:15:56Z, cold
  re-measure of the reset-lost r1 in-flight key);
  467444 LOSS(2) @15M (gate 5,727,689, third
  6,693,117, legal 107, done 04:15:18Z); 477765
  LOSS(2) @15M (gate 4,658,200, third 5,416,138,
  legal 111, done 04:20:12Z); 455608 LOSS(2) @15M
  (gate 4,863,371, third 5,746,958, legal 114, done
  04:25:28Z); 439188 LOSS(2) @15M (gate 6,285,474,
  third 7,458,472, legal 107, done 04:32:27Z).
- 11038 (3, 0415z takeover #3): 355625 LOSS(2) @15M
  (gate 2,900,845, third 3,333,943, legal 110, done
  04:31:14Z, ck22); 351961 LOSS(2) @15M (gate
  6,962,380, third 8,202,990, legal 111, done
  04:36:05Z, ck23, 0155z host-death in-flight cold
  re-measure); 359541 LOSS(2) @15M (gate 2,639,924,
  third 2,974,186, legal 104, done 04:34:15Z, ck23,
  first cold-start).
- 14767 (4, own session keys): 478788 LOSS(2) @15M
  (gate 5,895,321, third 6,892,259, legal 97, done
  04:21:18Z), 477893 LOSS(2) @15M (gate 7,021,177,
  third 8,344,566, legal 109, done 04:24:29Z),
  468293 LOSS(2) @15M (gate 4,851,170, third
  5,588,834, legal 110, done 04:31:11Z), 455725
  LOSS(2) @15M (gate 3,483,936, third 4,048,857,
  legal 112, done 04:31:09Z) - fixed audit 15/15
  PASS on the measuring host; all 20 repo raws
  blob-sha1 identical to the local measuring-host
  copies.
- All 40 fetched per-key files git-blob-sha1
  verified vs fresh listings; all values match the
  ck commit messages exactly (cross-host
  determinism).
- k18cal census: 1 new bracket since addendum-39
  (11038 takeover #3 START 49ec19e7) pin-exact
  (gate 30 rows all 2,794,769 / legal 88; third 15
  rows all 3,206,199 / ttOv 66,792) -> counts 294 ->
  296 gate / 147 -> 148 third; 19 kits pass
  unchanged.
- Ledger: 14791 11 -> 16, 11038 24 -> 27, 14767 11 ->
  15; totals 640 -> 652 records / 632 -> 644 unique /
  626 -> 638 LOSS(2) + 7 WIN(1) + 6 INDET-at-30M, 0
  FAIL; dupKeyPairs 8 unchanged (all 12 keys new to
  the ledger).
- Battery status at audit time (observation only):
  14767 r3 active (15/62, 439301+493330 in flight);
  14791 active (16/62, 468183 30M battery in
  flight); 11038 r14 active (27/62, 363019+366322
  in flight); 14788 r2 active (3/62); 6126 r18
  active (33/62); 12741 r16 active (19/62).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-41 (0300z, 2026-12-26 ~05:05Z)

- 10 new keys audited 10/10 PASS, 0 FAIL, published
  after the addendum-40 cutoff (~04:48Z): 14791 ck13
  (caeda780), 11038 ck24/ck25 (13be7f49/22c93221,
  0415z takeover #3), 14767 ck10/ck11
  (73335a0f/241a2ad0, 0300z takeover #1).
- 14791 (2): 418324 LOSS(2) @15M (gate 5,000,801,
  third 5,858,738, legal 109, done 04:37:58Z, first
  cold-start); 493409 LOSS(2) @15M (gate 4,371,741,
  third 5,096,039, legal 106, done 04:42:34Z, first
  cold-start). 468183 30M battery at b3 at audit
  time.
- 11038 (5, 0415z takeover #3): 363019 LOSS(2) @15M
  (gate 3,908,022, third 4,535,543, legal 108,
  done 04:38:34Z); 366322 LOSS(2) @15M (gate
  5,389,834, third 6,196,944, legal 99, done
  04:42:05Z); 369754 LOSS(2) @15M (gate 6,287,251,
  third 7,343,897, legal 108, done 04:45:38Z);
  372857 LOSS(2) @15M (gate 1,879,486, third
  2,127,103, legal 111, done 04:44:14Z); 375695
  LOSS(2) @15M (gate 2,477,251, third 2,818,920,
  legal 104, done 04:46:53Z) - all standard clean;
  fixed audit 32/32 PASS on the measuring host.
- 14767 (3, own session keys): 418439 LOSS(2) @15M
  (gate 6,102,301, third 7,205,774, legal 108,
  done 04:37:47Z), 493330 LOSS(2) @15M (gate
  5,651,314, third 6,526,432, legal 115, done
  04:44:00Z), 493122 LOSS(2) @15M (gate 3,602,128,
  third 4,170,456, legal 96, done 04:47:53Z) -
  fixed audit 18/18 PASS on the measuring host; all
  15 repo raws blob-sha1 identical to the local
  measuring-host copies.
- All 35 fetched per-key files git-blob-sha1
  verified vs fresh listings; all values match the
  ck commit messages exactly (cross-host
  determinism).
- k18cal census: no new brackets since addendum-40;
  counts unchanged at 296 gate / 148 third, 19 kits
  pass.
- Ledger: 14791 16 -> 18, 11038 27 -> 32, 14767 15
  -> 18; totals 652 -> 662 records / 644 -> 654
  unique / 638 -> 648 LOSS(2) + 7 WIN(1) + 6
  INDET-at-30M, 0 FAIL; dupKeyPairs 8 unchanged
  (all 10 keys new to the ledger).
- Battery status at audit time (observation only):
  14767 r3 active (18/62, 439301 30M battery +
  492068 in flight); 14791 active (18/62, 468183
  30M battery at b3); 11038 r14 active (32/62,
  378365+381071 in flight); 14788 r2 (3/62, last
  ck 04:08Z); 6126 r18 (33/62, last ck 03:57Z);
  12741 r16 (19/62, last ck 04:02Z).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-42 (0640z, 2026-12-26)

- 29 new keys audited 29/29 PASS 0 FAIL: 14791 ck14-ck16 (384560,
  468183 @30M battery, 485743, 489758, 492042, 493113), 14767 ck12
  (492068), 11038 ck26-ck35 (167295, 378365, 381071, 383475, 385995,
  388300, 388384, 388534, 388541, 388548, 388549, 388550, 388551,
  388552, 388553, 388554, 53612), 12741 ck10/ck11 (114644, 436480,
  436482, 436487), and 6126 ck30 (218867 WIN(1), the battery's
  STOP_AT_WIN terminal child: gate 4/4 node-exact WIN 10,865,745 @15M,
  third A/B pair-identical WIN 12,920,547 clean, legal 86,
  stop-first-win marker consistent - adoption-pending projection
  input only, verdict NOT consumed).
- All 29 keys new to the ledger (dup check vs 662 records: 0 hits);
  dupKeyPairs unchanged at 8.
- k18cal census fresh recount at addendum-42: 19 kits, 304 gate rows /
  152 third rows, all pin-exact (gate `replay,0,5,88,0,15000000,2,
  2794769`, third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean). The
  +8/+4 delta vs addendum-41's 296/148 is exactly the 4 new START
  brackets since that census: 14767 post-reset recovery (04:08:38Z),
  14788 takeover #1 (05:56:26Z), 12741 takeover #7 (05:49:46Z), 6126
  takeover #7 (06:51:35Z).
- Ledger: 14791 18 -> 24, 14767 18 -> 19, 11038 32 -> 49, 12741
  19 -> 23, 6126 33 -> 34; totals 662 -> 691 records / 654 -> 683
  unique / 648 -> 676 LOSS(2) + 8 WIN(1) + 6 INDET-at-30M, 0 FAIL.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-43 (0640z, 2026-12-26)

- 2 new keys audited 2/2 PASS 0 FAIL (6126 ck31, the STOP_AT_WIN
  terminal battery's in-flight completions): 74775 LOSS(2) @30M
  battery (15M pp1-pp4 INDET cap-exact 15,000,000 -> b1-b4 4/4
  node-exact 21,369,858 -> third A/B pair-identical 27,463,107
  clean, legal 102); 212998 LOSS(2) third-escalation (gate 4/4
  node-exact 13,869,530 @15M, third A/B runlimit:cap 15,000,001
  pair -> A30/B30 @30M pair-identical 16,394,050 clean, legal 110).
- 6126 battery CLOSED (STOP_AT_WIN terminal 36/62): 34 LOSS(2) +
  1 WIN(1) (218867, terminal child, adoption-pending projection
  input under ifadopted_r6 ONLY, verdict NOT consumed) + 1
  INDET-at-30M (207215). Kit note added to the ledger.
- k18cal census: 306 gate / 153 third rows (the 6126 END bracket
  07:31:07Z added 2 gate + 1 third, pin-exact).
- Ledger: 6126 34 -> 36; totals 691 -> 693 records / 683 -> 685
  unique / 676 -> 678 LOSS(2) + 8 WIN(1) + 6 INDET-at-30M, 0 FAIL;
  dupKeyPairs 8 unchanged.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-44 (0640z, 2026-12-26)

- 2 new keys audited 2/2 PASS 0 FAIL (14791 ck17, 0640z takeover #1):
  479298 LOSS(2) @15M standard (gate 4/4 node-exact 5,654,213 @15M,
  third A/B pair-identical 6,655,306 clean, legal 95); 470411 LOSS(2)
  @15M standard (gate 4/4 node-exact 6,007,750 @15M, third A/B
  pair-identical 7,059,793 clean, legal 113). Method: kit fixed audit
  (audit_14791.py) 26/26 PASS on the takeover-bridged kit whose 135
  files are git-blob-sha1 verified against main, plus fetch-back
  blob verification of the newly published ck17 raws (11/11 exact).
- Both keys new to the ledger (dup check vs 693 records: 0 hits);
  dupKeyPairs unchanged at 8.
- k18cal census: 308 gate / 154 third rows (the 14791 takeover #1
  START bracket 07:44:11Z added 2 gate + 1 third, pin-exact: gate
  `replay,0,5,88,0,15000000,2,2794769`, third 3,206,199/ttHits
  1,825,665/ttOv 66,792 clean).
- Ledger: 14791 24 -> 26; totals 693 -> 695 records / 685 -> 687
  unique / 678 -> 680 LOSS(2) + 8 WIN(1) + 6 INDET-at-30M, 0 FAIL.
- 14791 battery status at audit time (observation only): 26/62
  measured, runner r01 active (0640z takeover #1, 458438 + 442687
  in flight), 0 WIN, 0 INDET rows so far.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-45 (0640z, 2026-12-26)

- 2 new keys audited 2/2 PASS 0 FAIL (14791 ck18, 0640z takeover #1):
  458438 LOSS(2) @15M standard (gate 4/4 node-exact 5,248,389 @15M,
  third A/B pair-identical 6,177,518 clean, legal 112); 442687 LOSS(2)
  @15M standard (gate 4/4 node-exact 4,053,801 @15M, third A/B
  pair-identical 4,697,479 clean, legal 110). Method: kit fixed audit
  (audit_14791.py) 28/28 PASS on the blob-verified bridged kit, ck18
  raws push-verified by construction (read-file blob sha1 checked
  before push).
- Both keys new to the ledger (dup check vs 695 records: 0 hits);
  dupKeyPairs unchanged at 8.
- k18cal census: unchanged at 308 gate / 154 third rows (no new
  brackets since addendum-44).
- Ledger: 14791 26 -> 28; totals 695 -> 697 records / 687 -> 689
  unique / 680 -> 682 LOSS(2) + 8 WIN(1) + 6 INDET-at-30M, 0 FAIL.
- 14791 battery status at audit time (observation only): 28/62
  measured, runner r01 active (423065 + 493420 in flight), 0 WIN,
  0 INDET rows so far.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-46 (0640z, 2026-12-26)

- 2 new keys audited 2/2 PASS 0 FAIL (14791 ck19, 0640z takeover #1):
  423065 LOSS(2) @15M standard (gate 4/4 node-exact 6,235,573 @15M,
  third A/B pair-identical 7,391,857 clean, legal 114); 493420 LOSS(2)
  @15M standard (gate 4/4 node-exact 5,003,251 @15M, third A/B
  pair-identical 5,833,009 clean, legal 104). Method: kit fixed audit
  (audit_14791.py) 30/30 PASS on the blob-verified bridged kit, ck19
  raws push-verified by construction (read-file blob sha1 checked
  before push).
- Both keys new to the ledger (dup check vs 697 records: 0 hits);
  dupKeyPairs unchanged at 8.
- k18cal census: unchanged at 308 gate / 154 third rows.
- Ledger: 14791 28 -> 30; totals 697 -> 699 records / 689 -> 691
  unique / 682 -> 684 LOSS(2) + 8 WIN(1) + 6 INDET-at-30M, 0 FAIL.
- 14791 battery status at audit time (observation only): 30/62
  measured, runner r01 active (493200 + 492331 in flight), 0 WIN,
  0 INDET rows so far.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-47 (0640z, 2026-12-26)

- 2 new keys audited 2/2 PASS 0 FAIL (14791 ck20, 0640z takeover #1):
  493200 LOSS(2) @15M standard (gate 4/4 node-exact 3,341,580 @15M,
  third A/B pair-identical 3,830,841 clean, legal 101); 492331 LOSS(2)
  @15M standard (gate 4/4 node-exact 4,719,868 @15M, third A/B
  pair-identical 5,544,382 clean, legal 114). Method: kit fixed audit
  (audit_14791.py) 32/32 PASS on the blob-verified bridged kit, ck20
  raws push-verified by construction (read-file blob sha1 checked
  before push).
- Both keys new to the ledger (dup check vs 699 records: 0 hits);
  dupKeyPairs unchanged at 8.
- k18cal census: unchanged at 308 gate / 154 third rows.
- Ledger: 14791 30 -> 32; totals 699 -> 701 records / 691 -> 693
  unique / 684 -> 686 LOSS(2) + 8 WIN(1) + 6 INDET-at-30M, 0 FAIL.
- 14791 battery status at audit time (observation only): 32/62
  measured, runner r01 active (490350 + 486667 in flight), 0 WIN,
  0 INDET rows so far.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-48 (0640z, 2026-12-26)

- 2 new keys audited 2/2 PASS 0 FAIL (14791 ck21, 0640z takeover #1):
  490350 LOSS(2) @15M standard (gate 4/4 node-exact 5,549,359 @15M,
  third A/B pair-identical 6,524,224 clean, legal 115); 486667 LOSS(2)
  @15M standard (gate 4/4 node-exact 4,929,161 @15M, third A/B
  pair-identical 5,767,144 clean, legal 109). Method: kit fixed audit
  (audit_14791.py) 34/34 PASS on the blob-verified bridged kit, ck21
  raws push-verified by construction (read-file blob sha1 checked
  before push).
- Both keys new to the ledger (dup check vs 701 records: 0 hits);
  dupKeyPairs unchanged at 8.
- k18cal census: unchanged at 308 gate / 154 third rows.
- Ledger: 14791 32 -> 34; totals 701 -> 703 records / 693 -> 695
  unique / 686 -> 688 LOSS(2) + 8 WIN(1) + 6 INDET-at-30M, 0 FAIL.
- 14791 battery status at audit time (observation only): 34/62
  measured, runner r01 active (480773 + 472417 in flight), 0 WIN,
  0 INDET rows so far.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-49 (0640z, 2026-12-26)

- 2 new keys audited 2/2 PASS 0 FAIL (14791 ck22, 0640z takeover #1):
  480773 LOSS(2) @15M standard (gate 4/4 node-exact 5,071,833 @15M,
  third A/B pair-identical 5,892,738 clean, legal 114); 472417 LOSS(2)
  @15M standard (gate 4/4 node-exact 4,061,895 @15M, third A/B
  pair-identical 4,725,229 clean, legal 110). Method: kit fixed audit
  (audit_14791.py) 36/36 PASS on the blob-verified bridged kit, ck22
  raws push-verified by construction (read-file blob sha1 checked
  before push).
- Both keys new to the ledger (dup check vs 703 records: 0 hits);
  dupKeyPairs unchanged at 8.
- k18cal census: unchanged at 308 gate / 154 third rows.
- Ledger: 14791 34 -> 36; totals 703 -> 705 records / 695 -> 697
  unique / 688 -> 690 LOSS(2) + 8 WIN(1) + 6 INDET-at-30M, 0 FAIL.
- 14791 battery status at audit time (observation only): 36/62
  measured, runner r01 active (461012 + 446200 in flight), 0 WIN,
  0 INDET rows so far.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-50 (0640z, 2026-12-26)

- 1 new key audited 1/1 PASS 0 FAIL (14791 ck23, 0640z takeover #1):
  446200 LOSS(2) @15M standard (gate 4/4 node-exact 4,823,184 @15M,
  third A/B pair-identical 5,686,307 clean, legal 113). Method: kit
  fixed audit (audit_14791.py) 37/37 PASS on the blob-verified
  bridged kit, ck23 raws push-verified by construction (read-file
  blob sha1 checked before push).
- Key new to the ledger (dup check vs 705 records: 0 hits);
  dupKeyPairs unchanged at 8.
- k18cal census: unchanged at 308 gate / 154 third rows.
- Ledger: 14791 36 -> 37; totals 705 -> 706 records / 697 -> 698
  unique / 690 -> 691 LOSS(2) + 8 WIN(1) + 6 INDET-at-30M, 0 FAIL.
- 14791 battery status at audit time (observation only): 37/62
  measured, runner r01 active (461012 + 427221 in flight; 461012 is
  a heavier key at 13,294,673 gate nodes/pass), 0 WIN, 0 INDET rows
  so far.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-51 (0640z, 2026-12-26)

- 3 new keys audited 3/3 PASS 0 FAIL (14791 ck24, 0640z takeover #1):
  427221 LOSS(2) @15M standard (gate 4/4 node-exact 4,919,299 @15M,
  third A/B pair-identical 5,761,210 clean, legal 102); 461012
  LOSS(2) @15M third-escalation (gate 4/4 node-exact 13,294,673
  @15M, third A/B runlimit:cap 15,000,001 pair -> A30/B30 @30M
  pair-identical 15,509,078 clean, legal 103; the 14791 kit's first
  third-escalation key, 212998 precedent, ledger ta=30000000
  f=third-esc); 493284 LOSS(2) @15M standard (gate 4/4 node-exact
  5,341,126 @15M, third A/B pair-identical 6,313,121 clean, legal
  115). Method: kit fixed audit (audit_14791.py) 40/40 PASS on the
  blob-verified bridged kit, ck24 raws push-verified by construction
  (read-file blob sha1 checked before push).
- All 3 keys new to the ledger (dup check vs 706 records: 0 hits);
  dupKeyPairs unchanged at 8.
- k18cal census: unchanged at 308 gate / 154 third rows.
- Ledger: 14791 37 -> 40; totals 706 -> 709 records / 698 -> 701
  unique / 691 -> 694 LOSS(2) + 8 WIN(1) + 6 INDET-at-30M, 0 FAIL.
- 14791 battery status at audit time (observation only): 40/62
  measured, runner r01 active (492586 + 490868 in flight), 0 WIN,
  0 INDET rows so far.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-52 (1030z, 2026-12-26)

- 48 new keys audited 48/48 PASS 0 FAIL from 3 kits:
  - 14767 (0850z takeover #2, ck13-ck25): 25 keys - 24 LOSS(2)
    @15M standard + 439301 LOSS(2) @30M battery (reset-lost
    in-flight cold re-measure; pp @15M budget-exact INDET, b1-b4
    @30M node-exact 17,372,154, third A/B @30M pair-identical
    20,785,117 clean, legal 112).
  - 14788 (0915z takeover #2, ck4-ck10): 10 keys - 9 LOSS(2)
    @15M standard (251956, 454895, 468023, 477621, 484521, 489006,
    491634, 492959, 493381) + 145020 INDET @30M battery-exhausted
    (dual-service 6532+14788; gate 15M+30M budget-exact INDET,
    third A/B/A30/B30 runlimit:cap 30,000,001) carrying the 60M
    third-lane supplement published by the 0915z session
    (addendum-1, 10:01:49Z): A60/B60 @60M pair-identical WIN(1)
    clean 46,936,329. WIN-signaled row, NOT adjudicated here; the
    0915z session launched a gate 60M two-impl 4-pass confirmation
    at 10:01:35Z. Ledger records it as indet30 with
    supp60-third-WIN-46936329; verdicts NOT consumed.
  - 11038 (0735z takeover #4, ck36-ck43 + TERMINAL CLOSURE
    b56821ed): 13 keys - 12 LOSS(2) @15M standard + 388546 LOSS(2)
    @30M battery (b1-b4 @30M node-exact 15,989,402, third A/B @30M
    pair-identical 18,954,266 clean, legal 114). 11038 is now
    fully audited 62/62 (TERMINAL CLOSURE 62/62 all LOSS(2),
    WIN witness 0).
- Method: every done key's done/gate/third/legal/slice file
  fetched from main and byte-verified against git blob sha1 from
  fresh GitHub directory listings (bash sha1sum), invariants per
  the ledger method. One stale-listing artifact during the audit:
  the first 14788 listing predated the 0915z session's
  third-145020.txt update (628 -> 932 bytes); re-fetched and
  re-verified byte-exact against the fresh listing (443fa10d...).
  All 48 keys verified against fresh listings at push time.
- All 48 keys new to the ledger (dup check vs 709 records:
  0 hits); dupKeyPairs unchanged at 8; cross-kit WIN/LOSS
  conflict check 0.
- k18cal census: 308 -> 328 gate rows / 154 -> 164 third rows
  (+10 brackets: 14767 post-reset recovery, 14788 takeover #2 +
  post-reset recovery, 14791 takeover #2 START (this session),
  11038 closure END, 12741 takeover #8 START, and others as
  published), all pin-exact (gate 2,794,769 result=2, third
  3,206,199 / 1,825,665 / ttOv 66,792 clean), 19/19 kits pass,
  0 merged rows.
- Ledger totals machine recount (addendum-23 drift class): the
  pre-addendum-52 totals held resolvedLoss2=694 while the records
  held 695 res=2 rows (+1 drift); all totals are now recounted
  from records: 757 records / 749 unique / 742 LOSS(2) + 8 WIN(1)
  + 7 INDET-at-30M, 0 FAIL.
- Ledger: 14767 19 -> 44; 14788 3 -> 13; 11038 49 -> 62.
- Battery status at audit time (observation only): 14767 44/62
  (0850z r5 active, ck25 10:46Z), 14788 13/62 (0915z active, ck10
  10:42Z), 12741 23/62 (0735z takeover #8 evidence 09:20Z, no ck
  since), 14791 40/62 (1030z takeover #2 = this session, runner
  r02 active 492586 + 490868 in flight).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-53 (1230z, 2026-12-26)

- 14 new keys audited 14/14 PASS 0 FAIL from 2 kits:
  - 14767 (1230z takeover #3, ck26-ck33): 13 keys, all LOSS(2) @15M
    standard clean - 304185, 482219, 474488, 463661, 449548, 493356,
    431687, 492822, 491321, 488444, 201708 (ck26-ck32) + 483488,
    476238 (ck33, cold re-measures of the ~13:26Z reset-lost r1
    in-flight keys). Gate 4/4 node-exact, third A/B pair-identical
    clean, legal derived==expected on every key.
  - 14846 (1230z takeover #2 kit, first ledger entry): 1 key -
    493434 LOSS(2) @15M standard clean (gate 4/4 node-exact
    4,559,319, third A/B pair-identical 5,339,399 clean, legal 90).
- Method: same as addendum-52. The 1230z r2 recovery re-bridged the
  full 14767 kit from main (13 kit + 281 raw files, all byte-verified
  against git blob sha1 from a fresh GitHub directory listing,
  294/294 exact, 0 mismatch) and the 14846 kit (21/21 blob-exact);
  the 14 records are extracted from those byte-verified files.
- All 14 keys new to the ledger (dup check vs 757 records: 0 hits);
  dupKeyPairs unchanged at 8; cross-kit WIN/LOSS conflict check 0.
- k18cal census: 328 -> 334 gate rows / 164 -> 167 third rows
  (+3 brackets: 14767 post-reset recovery START 13:40:18Z, 14846
  takeover #2 START 13:02Z, 12741 env-reset recovery 12:32Z), all
  pin-exact (gate 2,794,769 result=2, third 3,206,199 / 1,825,665 /
  ttOv 66,792 clean), kits 19 -> 20/20 pass, 0 merged rows.
- Ledger totals machine recount from records: 771 records / 763
  unique / 756 LOSS(2) + 8 WIN(1) + 7 INDET-at-30M, 0 FAIL.
- Ledger: 14767 44 -> 57; 14846 0 -> 1 (new kit).
- Battery status at audit time (observation only): 14767 57/62
  (1230z takeover #3 r2 active, ck33 + recovery evidence 13:4xZ),
  14846 1/62 (kit published 13:02Z, runner pending), 12741 39/62
  (1120z takeover #9 r20 active, ck24 13:22Z), 14791 47/62 (1030z
  takeover #3 r03, ck28 12:19Z, ~90 min silent at audit time).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-54 (1650z, 2026-12-26)

- 85 new keys audited 85/85 PASS 0 FAIL from 11 kits (3 existing + 8
  first ledger entries):
  - 12741 (1705z recovery r22, ck25-ck36): 35 keys - 34 LOSS(2) @15M
    standard clean incl. third-esc 435967 (gate 12,852,926 @15M,
    third 15,116,557 @30M) and 436475 (gate 14,442,524 @15M, third
    17,538,899 @30M), plus 436472 LOSS(2) @30M battery30 (15M gate
    4/4 budget-exact INDET -> 30M b1-b4 node-exact 21,661,758,
    third A/B pair-identical 26,042,171 @30M).
  - 14791 (1650z takeover #5 r05, ck29-ck31 + gap fills): 10 keys,
    all LOSS(2) - 474374 third-esc (gate 12,945,407 @15M, third
    15,250,491 @30M), 493346 (gate 6,687,129, third 7,963,660,
    legal 114), 493427 (gate 6,774,498, third 7,951,317), and
    431578, 449426, 463547, 482102, 290805, 490868, 492586
    standard clean.
  - 14846 (1110z takeover #3): 4 keys, all LOSS(2) @15M standard
    clean (496068, 496085, 495367, 495500).
  - 8 new kits, first ledger entries: 14950 x4 (500383 WIN(1)),
    15052 x7 (505766 WIN(1)), 15246 x3 (514033 WIN(1)), 15666 x6
    (529355, 529373 WIN(1)), 15750 x6 (532041, 532507 WIN(1)),
    16562 x3 (546740, 554782 WIN(1)), 17081 x3 (556418 WIN(1)
    third-esc gate 14,310,761 @15M third 17,319,139 @30M, 562542,
    562551 WIN(1)), 17093 x4 (562616 WIN(1)).
- 13 WIN(1) (all terminal-win stop-first-win) + 72 LOSS(2); every key
  gate node-exact 4/4, third A/B pair-identical clean, legal
  derived==expected.
- Method: same as addendum-52/53. All raws fetched from main and
  byte-verified against git blob sha1 from fresh GitHub directory
  listings (14791/14846 kit re-bridges 258+42 files blob-exact this
  session; 12741 and the 8 new kits fetched per-key with done/gate/
  third/legal/slice all present, sliceMissing 0).
- Dup check vs 771 existing records: 0 hits; cross-kit WIN/LOSS
  conflict check: 0; dupKeyPairs unchanged at 8.
- k18cal census: 334 -> 402 gate rows / 167 -> 201 third rows,
  kits 20 -> 30/30 pin-exact (17025/17113 bracket-only, 0 keys,
  left unregistered).
- Ledger totals machine recount from records: 771 -> 856 records /
  763 -> 848 unique / 756 -> 828 LOSS(2) + 8 -> 21 WIN(1) +
  7 INDET-at-30M, 0 FAIL.
- Ledger: 12741 23 -> 58; 14791 40 -> 50; 14846 1 -> 5; +8 new kits.
- Battery status at audit time (observation only): 12741 58/62
  (1705z recovery r22 active, ck36 17:40Z), 14791 50/62 (1650z
  takeover #5 r05 active, ck31 17:44Z), 14846 5/62 (1650z takeover
  #3, runner r2 pending 14791 drain), 14767 62/62 CLOSED.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.
