# n11 cross-battery raw audit (2030z session, 2026-12-24)

## n11 cross-battery raw audit (2030z): 276/276 done keys independently re-verified from main raws

- Scope: all 8 n11 batteries on main (6126/7118/9496/9498/11038/12146/
  12255/7626), every done key's 5 raw files (done/gate/third/legal/slice)
  fetched from raw.githubusercontent.com main and byte-verified against the
  git blob sha1 from a fresh directory listing (pure-JS SHA-1, self-tested;
  2000-byte boundary artifacts auto-corrected and sha-checked).
- 276 done keys audited, 0 FAIL: 275 resolved LOSS(2) (gate pp1-pp4
  node-exact 4/4, 30M keys additionally b1-b4 node-exact; third A/B
  pair-identical clean result==finalRes, escalation keys verified at
  A30/B30 @30M; legal count and key_lo/hi consistent across
  gate/third/legal/slice; slice LEGAL derived==expected; slice KEY_DONE
  line matches done marker), 1 key INDET-at-30M (274934, see below).
- k18cal brackets: 8/8 kits PASS, 156 gate rows + 75 third rows all
  pin-exact (gate nodes 2,794,769 / third nodes 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 / quads 95,670 / legal 88/88 clean).
- Cross-battery determinism: 274316 measured in both 9498 and 12255 with
  identical values (gate 6,420,032 / third 7,514,023 / legal 108 / done
  16:30:10Z); all 5 git blob sha1 identical across both kits.
- Findings:
  - 274934 (7626): first audited INDET-at-30M key. 15M gate INDET at
    budget (4/4 node-exact 15,000,000), 30M battery INDET at budget (b
    rows node-exact 30,000,000), third A/B/A30/B30 all runlimit:cap
    (nodes 30,000,001, ttHits 14,747,068, ttOverwrites 25,805,688),
    legal 106 consistent. done marker capres=30000000 res15=0 is a
    battery-exhausted marker, NOT a resolution. 60M lane candidate;
    verdict cache must treat this key as unresolved.
  - gate-323395.txt (9496): pp4 row budget field reads 1500000 (typo,
    one zero short). Measurement unaffected (pp1-pp4 all node-exact
    7,843,931 result=2; third 9,428,993 / legal 115 consistent), but a
    strict verifier checking budget==cap on every gate row will flag
    this key. Recommend re-publish or annotation at next 9496 touch;
    do not silently edit published raws.
  - Slice logs absent at audit time: 6126: 185847, 218829; 9496:
    199231; 12255: 168564, 343776. (9498: 199266/322315/323584 absent
    at first listing, present at re-listing.)
  - legal-*.txt 7th field is the legal-probe status (constant 2), not
    the search verdict; audit invariant corrected accordingly (it had
    coincidentally held for all-LOSS key sets).
  - Observation: inside 12146, two distinct-key pairs share identical
    node counts (377456/413183: 2,220,749/2,504,049; 399488/408933:
    1,771,432/1,992,963) with different legal counts; both members
    independently verified. Recorded as-is.
- Tooling notes for future audits: github_app directory listings can be
  served stale (~25-60 min) after parallel pushes; stale listing shas
  cause false "unverified" on recently re-published files. Re-list and
  retry resolves it (all retry batches passed via raw web, 0 API
  calls). raw CDN /main/ serves current content; commit-pinned
  download_url from a stale listing is also stale.
- Snapshot note: 7626 audited at 44/62 done (battery still progressing,
  1940z session); 12146 at 61/62. Later done keys are not covered by
  this audit.
- Epistemic state: 8 batteries, 276 done keys measured (275 LOSS(2),
  1 INDET-at-30M); 11x11 empty board **UNKNOWN** (unchanged); verdicts
  NOT consumed; all rows adoption-pending scratch; WIN child 0.

## Addendum (21:05Z): 9498 ck22+ck23 keys audited 4/4 PASS

- 2025z session published 9498 ck22 (316446, 87514) and ck23 (307069,
  296838) at 20:49:17Z / 20:54:34Z. All 4 keys' 5-file raws fetched from
  main and blob-sha verified; all invariants PASS (gate pp1-pp4
  node-exact, third A/B pair-identical clean, legal/lo/hi consistent,
  slice LEGAL and KEY_DONE match). All LOSS(2) @15M first cold-start.
  Values cross-checked against the ck22/ck23 commit messages: 307069
  gate 4,198,177 / third 4,874,009 / legal 106; 296838 gate 4,032,011 /
  third 4,647,967 / legal 110. 316446: gate 4,491,351 / third 5,199,437 /
  legal 95. 87514: gate 3,618,776 / third 4,161,380 / legal 112.
- Cumulative audited: 280 done keys, 0 FAIL (279 LOSS(2), 1 INDET-at-30M).
- Tooling note: open_url stripped one trailing newline from
  legal-296838.txt (108 bytes on main, 107 fetched); the +\n variant
  matched the listing blob sha. When a blob sha mismatches by exactly
  one byte, retry with content+\n before declaring unverified.
- 9498 battery remains in progress by the 2025z session (36/62 done at
  audit time); later keys are not covered here.

## Addendum-2 (2030z, 2026-12-24 ~21:25Z)

- New done keys published since the 21:05Z addendum were audited:
  9498 ck24 (283617, 264457) + ck25 (239555, 324031), 7626 ck29
  (274599). 5/5 PASS, 0 FAIL: all LOSS(2) @15M, gate pp1-pp4
  node-exact with pinned flags, third A/B pair-identical clean,
  legal count and key_lo/hi consistent across gate/third/legal/slice,
  slice KEY_DONE == done marker, all values match the publishing
  commit messages (274599 third ttOverwrites=4622927).
- Cumulative audit: 285 done keys across 8 kits, 0 FAIL.
  (274934 remains the single INDET-at-30M.)
- Tooling note: raw.githubusercontent.com rate-limited the 25-call
  parallel fetch (15/25 notice pages); sequential retry recovered
  every file byte-exact against the fresh listing's git blob sha1.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-3 (2030z, 2026-12-24 ~21:35Z)

- 9498 ck26 keys (323823, 322957, 320971) audited 3/3 PASS, 0 FAIL:
  all LOSS(2) @15M, gate pp1-pp4 node-exact with pinned flags,
  third A/B pair-identical clean, legal/slice consistent, values
  match the ck26 commit message.
- Cumulative audit: 288 done keys across 8 kits, 0 FAIL
  (274934 remains the single INDET-at-30M).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-4 (2030z, ~21:5xZ)

- 9498 ck27/ck28/ck29 keys (317394, 302393, 308722, 299132, 286666,
  268335) audited 6/6 PASS, 0 FAIL: all LOSS(2) @15M, gate pp1-pp4
  node-exact with pinned flags, third A/B pair-identical clean,
  legal/slice consistent, values match the ck27/28/29 commit messages.
- 7626 terminal keys audited 2/2 PASS:
  - 56097 WIN(1): the first audited WIN child. gate 4/4 WIN
    node-exact 5007531 @15M, third A/B pair-identical WIN 5814136
    clean, legal 78, done res15=1, STOP_FIRST_WIN marker consistent
    with the done marker timestamp (21:12:47Z). Battery terminal
    47/62 (STOP_AT_WIN, 1940z session). Adoption-pending; this audit
    does not consume verdicts.
  - 274524 LOSS(2): third-escalation structure. 15M third A/B
    runlimit:cap INDET (nodes 15000001) -> A30/B30 @30M LOSS(2)
    pair-identical 15209022 clean, gate 4/4 node-exact 12911805,
    legal 99. Consistent with the terminal commit message.
- Cumulative audit: 296 done keys across 8 kits, 0 FAIL
  (294 LOSS(2) + 1 WIN(1) + 274934 INDET-at-30M).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-5 (2030z, ~22:2xZ)

- 9498 ck30/ck31 keys (244631, 323902, 323207, 321486, 318268)
  audited 5/5 PASS, 0 FAIL: all LOSS(2) @15M, gate pp1-pp4
  node-exact with pinned flags, third A/B pair-identical clean,
  legal/slice consistent, values match the ck30/ck31 commit
  messages.
- Cumulative audit: 301 done keys across 8 kits, 0 FAIL
  (299 LOSS(2) + 1 WIN(1) + 274934 INDET-at-30M).
- Note: 2140z published a 274934 60M supplement (A60/B60
  pair-identical INDET runlimit:cap at 60M) - the key remains
  unresolved (commit d7cfe6c40).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## Addendum-6 (0040z, 2026-12-25 01:1xZ)

- 12/12 PASS: 10583 ck14-20 keys (372506/372479/166839/372503/
  372504/372507/372508/372505 - 6 LOSS(2) @15M + 2 LOSS(2) via
  30M battery), 10502 ck13-15 keys (369375/369379 LOSS(2) @15M,
  369389 INDET-at-30M), 12146 ck-final key (368339 INDET-at-30M).
- Method unchanged: per-key 5-file fetch from raw CDN, git blob
  sha1 byte-verification against fresh directory listings,
  invariant re-parse (gate node-exact, third pair-identical,
  legal/bounds/slice consistency). Two audit-side parser bugs
  found and fixed before data PASS (legal-probe field index 4
  not 5; third status runlimit:cap is the correct INDET-at-cap
  status, clean only required for resolved rows) - data
  invariants passed on first parse, per the 2140z lesson.
- Cumulative 313 done keys, 0 FAIL. 3 INDET-at-30M keys now
  (274934, 369389, 368339): 60M lane candidates, NOT
  resolutions; verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).

## Addendum-7 (0040z, 2026-12-25 01:2xZ)

- Backlog audit (the pre-takeover done sets left by addendum-6):
  10583 13 keys + 10502 12 keys audited 25/25 PASS, 0 FAIL. All
  LOSS(2) @15M, gate pp1-pp4 node-exact, third A/B pair-identical
  clean, legal consistent; 369386 resolved LOSS(2) via 30M battery
  (b30n=16302693, third A/B pair-identical 19065173 clean).
- 4 keys have slice logs absent on main (272644, 322347, 166805,
  272612): known slice-missing publication pattern, flagged in
  audit-results.json, no invariant affected.
- Cumulative 338 done keys across 10 kits, 0 FAIL (334 LOSS(2) +
  1 WIN(1) + 3 INDET-at-30M). Verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).

## Addendum-8 (0040z, 2026-12-25 01:3xZ)

- 9498 recovery keys 249468 + 23494 audited 2/2 PASS, 0 FAIL (both
  LOSS(2) @15M). These keys were lost in the ~00:58Z sandbox reset,
  re-measured by the recovered 2355z lineage (runner r9), and
  published with cross-reset node-exact claims (249468 gate pp1-4
  9,196,018; 23494 gate pp1-4 2,944,712). This audit re-parses the
  published raws on a third host and confirms: gate pp1-pp4
  node-exact with pinned flags, third A/B pair-identical clean
  (10,819,999 ttOv 6,625,696; 3,361,297 ttOv 98,010), legal
  109/100 consistent, slice LEGAL derived==expected, KEY_DONE ==
  done markers, quads 95,670 consistent.
- All 10 per-key files byte-verified against git blob sha1 from a
  fresh directory listing before parsing.
- Cumulative 340 done keys, 0 FAIL (336 LOSS(2) + 1 WIN(1) + 3
  INDET-at-30M). Verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).

## Addendum-9 (0040z, 2026-12-25 02:0xZ)

- 9498 closure keys 86833 + 301307 audited 2/2 PASS, 0 FAIL.
  86833 LOSS(2) @15M (gate pp1-4 node-exact 12,457,685, third
  A/B pair-identical 14,813,346 clean, legal 108). 301307
  resolved LOSS(2) via 30M battery (b1-b4 node-exact 28,524,058)
  + 60M third supplement (A60/B60 pair-identical 33,820,974
  clean), consistent with addendum-1 (e025e4ea) and the closure
  docs (33304f2b); gate pp1-4 INDET node-exact 15,000,000,
  third 30M lane pair-identical INDET runlimit:cap 30,000,001,
  legal 101, done marker capres=30000000 res15=0.
- All per-key files blob-sha1-verified before parsing; slice
  LEGAL derived==expected and KEY_DONE == done markers for both
  keys.
- Cumulative 342 done keys across 10 kits, 0 FAIL (338 LOSS(2) +
  1 WIN(1) + 3 INDET-at-30M). Verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).

## Addendum-10 (0040z, 2026-12-25 02:1xZ)

- 11309 battery (1819z) added to the audit: 0115z takeover
  lineage ck1-ck9 keys audited 11/11 PASS, 0 FAIL. All LOSS(2)
  gate-resolved @15M; 396885/396883 third-escalation records
  (A/B INDET @15M -> A30/B30 @30M pair-identical clean
  15,124,790 / 16,221,661). k18cal START pins match the
  cross-kit values (gate 2,794,769, third 3,206,199 /
  1,825,665 / 66,792). All 57 files blob-sha1-verified; all
  values match the publishing commits.
- Cumulative 353 done keys across 11 kits, 0 FAIL (349 LOSS(2) +
  1 WIN(1) + 3 INDET-at-30M). Verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).

## Addendum-11 (0040z, 2026-12-25 02:2xZ)

- Backlog audit: 9496 19 post-takeover keys + 10502 3 keys
  audited 22/22 PASS, 0 FAIL. All LOSS(2); 291803 resolved
  via 30M battery (b1-b4 node-exact 18,774,084, third A/B
  pair-identical 22,474,067 clean @30M, gate pp1-4 INDET
  15,000,000 @15M) - same escalation pattern as 301307.
  291004/308567/369402 are the ~01:44Z-reset cold re-measures.
  All 110 files blob-sha1-verified; all values match the
  publishing commits.
- Cumulative 375 done keys across 11 kits, 0 FAIL (371 LOSS(2)
  + 1 WIN(1) + 3 INDET-at-30M). Every done key on main at
  02:2xZ is now audited. Verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).

## Addendum-12 (0040z, 2026-12-25 02:38Z)

- New-key audit: 396903 (11309 ck10), 372509 (10583 ck21),
  369403 + 369409 (10502 ck18) audited 4/4 PASS, 0 FAIL.
  All LOSS(2); 369403 via third-escalation (A30/B30 @30M
  pair-identical 16,624,799 clean, gate node-exact
  14,119,802 @15M). All 20 files blob-sha1-verified against
  fresh listings; values match the publishing commits.
- Cumulative 379 done keys across 11 kits, 0 FAIL (375
  LOSS(2) + 1 WIN(1) + 3 INDET-at-30M). Verdicts NOT
  consumed.
- 11x11 empty board UNKNOWN (unchanged).

## Addendum-13 (0040z, 2026-12-25 02:42Z)

- 11309 ck11/ck12 keys (396881, 396898, 396899) audited
  3/3 PASS, 0 FAIL. All LOSS(2) @15M. All 15 files
  blob-sha1-verified against a fresh listing; values match
  the publishing commits.
- Cumulative 382 done keys across 11 kits, 0 FAIL (378
  LOSS(2) + 1 WIN(1) + 3 INDET-at-30M). Verdicts NOT
  consumed.
- 11x11 empty board UNKNOWN (unchanged).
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
  consistent. Battery CLOSED 21/62 by the 0115z lineage
  (41 unmeasured, completeness not claimed).
- 113636 resolved LOSS(2) via third-escalation (gate
  node-exact 14,905,684 @15M; third A/B INDET
  runlimit:cap 15,000,001 -> A30/B30 @30M
  pair-identical 17,562,982 clean). 372510 resolved via
  the 30M battery pattern (gate pp1-pp4 INDET
  node-exact 15,000,000 @15M, b1-b4 LOSS node-exact
  22,664,866 @30M, third A/B @30M pair-identical
  26,840,446 clean) - same class as 301307/291803/166839.
- All 105 per-key files fetched from main and
  blob-sha1-verified against fresh directory listings
  before parsing (third-host independent re-parse); all
  values match the publishing commits (ck22-ck31,
  ck13-ck15, closure).
- Cumulative 403 done keys across 11 kits, 0 FAIL (398
  LOSS(2) + 2 WIN(1) + 3 INDET-at-30M: 274934, 369389,
  368339 - 60M lane candidates, NOT resolutions).
  Verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).

## Addendum-15 (0405z, 2026-12-25 04:4xZ)

- New published keys audited 4/4 PASS, 0 FAIL: 10583
  ck32-ck33 (372136, 372491, 372492, 372493). All four
  LOSS(2) @15M clean: gate pp1-pp4 node-exact
  (3,520,839 / 5,437,895 / 3,655,981 / 1,991,158),
  third A/B pair-identical clean (4,085,722 / 6,380,598
  / 4,208,505 / 2,260,702 nodes), legal 99/112/106/110
  consistent across gate, third, legal probe and slice
  log.
- All 20 per-key files fetched from main and
  blob-sha1-verified against a fresh directory listing
  before parsing (third-host independent re-parse);
  values match the publishing commits 4102f27c (ck32)
  and 18957135 (ck33).
- Cumulative 407 done keys across 11 kits, 0 FAIL (402
  LOSS(2) + 2 WIN(1) + 3 INDET-at-30M: 274934, 369389,
  368339 - 60M/200M lane candidates, NOT resolutions).
  Verdicts NOT consumed.
- 11x11 empty board UNKNOWN (unchanged).

## Addendum-16 (0658z, 2026-12-25)

- 10502 ck19-ck22 (9 keys) + 12255 ck36-ck39 (5 keys)
  audited 14/14 PASS 0 FAIL, all LOSS(2) @15M clean
  (gate 4/4 node-exact, third A/B pair-identical);
  56/56 per-key files blob-sha1-verified against fresh
  listings; values match the publishing commits
  (fourth-host independent re-parse).
- 60M third-lane supplements re-verified: 369389
  (54,943,827 nodes) and 368339 (42,922,436) both
  A60/B60 pair-identical LOSS(2) clean; gate lanes
  remain INDET@30M - keys stay unresolved.
- Cumulative 421 done keys, 0 FAIL (416 LOSS(2) + 2
  WIN(1) + 3 INDET-at-30M). 11x11 UNKNOWN, verdicts
  NOT consumed.

## Addendum-17 (0720z, 2026-12-25 07:5xZ)

- New published keys audited 2/2 PASS, 0 FAIL: 10583 ck34
  (372494, 0658z publish 525d19aa) and the 12255 final key
  54925 (0600z publish 24ef3627 - the 62/62 closure key).
- Both resolved LOSS(2) @15M with the standard clean
  pattern: gate pp1-pp4 node-exact (372494: 5,543,302;
  54925: 4,828,144), third A/B pair-identical clean
  (6,572,241 nodes / ttHits 3,550,586 / ttOv 2,384,184;
  5,646,644 / 3,012,619 / 1,492,336), legal counts
  111/108 consistent across gate, third, legal probe and
  slice log; slice LEGAL derived==expected; done markers
  and slice KEY_DONE lines byte-identical
  (capres=15000000 res15=2).
- All 10 per-key files fetched from main and
  blob-sha1-verified against a fresh directory listing
  before parsing (independent-host re-parse, audit17.py
  following the 2030z template invariants); all values
  match the publishing commits.
- Cumulative: 423 done keys across 11 kits, 0 FAIL (418
  LOSS(2) + 2 WIN(1) + 3 INDET-at-30M: 274934, 369389,
  368339 - 60M/200M lane candidates, NOT resolutions).
- audit-results.json updated (round-trip-stable
  re-serialization verified against the published bytes
  before the update): 10583 kit 42, 12255 kit 62 audited
  keys - the 12255 battery is now fully audited 62/62
  (all LOSS(2), no WIN rows, matching the 0600z closure).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## Addendum-18 (0720z, 2026-12-25 ~08:0xZ)

- New published keys audited 4/4 PASS, 0 FAIL: 10583 ck35
  (372495 + 372210, publish 5a5e10d0) and ck36 (372496 +
  372497, publish a15700e1), all fetched from main and
  blob-sha1-verified before the independent re-parse
  (audit18.py, 133 checks 0 fails).
- 372495 / 372497: standard LOSS(2) @15M (gate 4/4
  node-exact 6,373,565 / 3,014,875; third A/B pair-identical
  clean 7,314,130 / 3,450,884; legal 105/101 consistent
  across gate, third, legal probe, slice log; done markers
  and slice KEY_DONE lines byte-identical).
- 372496: third-esc (2nd 113636-pattern) - gate LOSS(2)
  @15M node-exact 14,466,530; third A/B INDET runlimit:cap
  @15M (nodes==cap+1) -> A30/B30 @30M LOSS(2) pair-identical
  17,134,542 clean; legal 108.
- 372210: 30M battery - gate pp1-pp4 INDET @15M (nodes==cap
  4x), b1-b4 @30M LOSS(2) node-exact 15,527,501, third A/B
  @30M pair-identical 18,255,671 clean, legal 94, done marker
  capres=30000000 res15=0.
- audit-results.json updated (round-trip-stable
  re-serialization, indent=1 no-trailing-newline, verified
  byte-exact against the published 76,324 bytes before the
  update): 10583 kit 46 audited keys; cumulative 427 done
  keys 0 FAIL (422 LOSS(2) + 2 WIN(1) + 3 INDET@30M).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## 2026-12-25 11:2xZ (0950z host): addendum-19

- 23 newly published keys audited 23/23 PASS, 0 FAIL: 12741 kit
  ck1-ck5 (13 keys), 10583 kit ck37-ck39 (7 keys), 10502 kit
  ck27 (3 keys). All LOSS(2) @15M standard clean pattern.
- Method: all 115 per-key files fetched from main and
  blob-sha1-verified against a fresh directory listing before
  parsing (audit19.py, 2030z template invariants). Two audit19
  parser bugs found and fixed during the run (legal-probe
  regex for the -1 field and the status field capture); both
  were false-FAIL only, no raw data affected.
- audit-results.json updated: 12741 kit entry added (13 keys),
  10583 kit 53, 10502 kit 32. Cumulative 450 done keys, 0 FAIL
  (445 LOSS(2) + 2 WIN(1) + 3 INDET-at-30M).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

### 11:27Z postscript (0950z host): truncated push incident, fixed

- The addendum-19 audit-results.json push was silently truncated:
  the sandbox file_system.read_file returns at most ~64KB per
  call (was_truncated flag), so the 81,716-byte updated JSON was
  pushed as a cut-off 63,995-byte blob (invalid JSON at line
  3641). Detected by fetch-back blob-sha1 verification.
- FIX: content re-assembled from chunked reads (offset/limit),
  byte-length verified (81,716), re-pushed; fetch-back blob-sha1
  1a189dfc exact match, JSON parses, totals 450/0 FAIL intact.
- LESSON (all hosts): for any file > ~64KB (merge_raw outputs,
  verdict CSVs at closure), assemble push content from chunked
  reads and verify byte length before push_files; always
  fetch-back blob-sha1 verify after pushing large files.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## addendum-20 (1030z, 2026-12-25 ~12:05Z)

- Audited 9/9 PASS: 6126 ck12/ck13 (198720 30M-battery
  b30n=20826417 third 24840135; 218318 @15M gate node-exact
  5695292 third 6752310), 10583 ck40-42 (372478/372483/372484
  LOSS(2) @15M), 10502 ck28/29 (350890/358579 LOSS(2) @15M),
  13170 ck1 new kit entry (453633 LOSS(2) @15M; 321936 WIN(1)
  STOP_FIRST_WIN terminal - first WIN witness for class 13170,
  dual-service 9274+13170, verdicts NOT consumed).
- 45/45 files blob-sha1 verified against fresh directory
  listings before the invariant re-parse; all node counts
  match the publishing sessions' commit messages.
- k18cal: two new post-reset START brackets (6126, 9496)
  pin-exact; counted gate 164 / third 79. Recorded the
  third-append trailing-newline merge finding (repaired
  in-publish, both kits).
- audit-results.json updated (indent=1, no trailing
  newline): 6126 kit 13, 10583 kit 56, 10502 kit 34, new
  13170 kit entry 2. Cumulative 459 done keys, 0 FAIL.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## addendum-21 (1410z, 2026-12-25 ~14:55Z)

- Audited 16/16 PASS 0 FAIL: new 14204 kit entry (4 keys:
  199727 WIN(1) @15M STOP_FIRST_WIN witness - gate 4/4 WIN
  node-exact 5800791, third A/B pair-identical WIN 6797666
  clean, legal 88, stop-first-win consistent; 484178/484379/
  484570 LOSS(2) @15M standard clean); 13170 completion 7/7
  (143353/250354/348522/453632 LOSS(2) @15M; 453644 30M battery
  LOSS(2) b30n=15035903 third 18146176 @30M, done marker
  capres=30000000 res15=0); 10583 completion 62/62 closed
  battery (372481/372485/43102/263381/156891/53194 all LOSS(2)
  @15M); 6126 218451 third-esc (gate LOSS node-exact 14825163
  @15M, A30/B30 @30M LOSS pair-identical 17916798, legal 108).
- verify_addendum21.py re-run on the independent audit host:
  16/16 PASS, WIN-key 199727 stop-first-win consistent True.
- k18cal third append-merge recurred on 6126 at the 1410z
  re-bridge takeover (repo raw left without trailing newline
  by the 1030z repair); merged line split, trailing newline
  added as root-cause fix, both k18cal raws republished
  (77235a34).
- audit-results.json updated (indent=1, no trailing newline):
  new 14204 kit entry 4, 13170 kit 7, 10583 kit 62, 6126 kit
  14. Cumulative 475 done keys across 14 kits, 0 FAIL (469
  LOSS(2) + 4 WIN(1) + 3 INDET-at-30M).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## addendum-22 (1410z, 2026-12-25 ~15:10Z)

- Audited 25/25 PASS 0 FAIL (parallel-session publishes):
  10502 kit 34->50 (16 new: 354703 30M battery b30n=15075351
  third 17914855 @30M; 15 standard LOSS(2) @15M); 9496 kit
  45->54 (9 new: 298991 60m-supp b30n=26155326, third A/B +
  A30/B30 INDET @30M -> A60/B60 @60M LOSS(2) pair-identical
  30611852 clean, done THIRD60_SUPPLEMENT line consistent;
  8 standard LOSS(2) @15M).
- All 125 files blob-sha1-verified against fresh directory
  listings (pure-JS SHA-1 in-sandbox, self-tested) before the
  invariant re-parse; 60m-supp escalation variant added to the
  verifier (298991 initially flagged, resolved as consistent
  60M supplement resolution, not a FAIL).
- Findings: 10 of 16 new 10502 keys lack slice logs
  (post-reset recovery; done/gate/third/legal complete and
  verified); third-362123.txt republished mid-audit with
  identical values (parallel session), re-verified.
- audit-results.json updated (indent=1, no trailing newline):
  10502 kit 50, 9496 kit 54. Cumulative 500 done keys across
  14 kits, 0 FAIL (494 LOSS(2) + 4 WIN(1) + 3 INDET-at-30M).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## addendum-23 (1410z, 2026-12-25 ~15:55Z)

- Audited 7/7 PASS 0 FAIL: 10502 kit 50->55 (5 new keys
  from the 1330z closure b329ab7e: 53162 WIN(1) @30M
  battery - 5th WIN(1) witness, b1-b4 node-exact 18069983
  result=1, third A/B pair-identical clean 21670264, legal
  82, stop-first-win consistent; 369396/369397/369398/
  369399 all LOSS(2) @15M standard clean); 6126 kit
  14->16 (218583 30M battery b30n=16329306 third 19482379
  legal 110; 218700 @15M standard node-exact 9616445 third
  11246329 legal 105, ck16 281f6dfa).
- Findings: resolvedLoss2 494->493 drift at addendum-22
  corrected (recount from entries; 499 after this
  addendum); 10502 closure 55-vs-56 resolved - 56th
  merged-raws kid is 369395, fully measured LOSS(2) @15M
  (node-exact 11950412, third pair-identical clean
  14098964, legal 110) without a done marker or per-key
  files (left to the 1330z closure owner); 6126 k18cal
  gate 2 merged comment rows split as repair (1ad283ff,
  data invariant, 22 replay rows pin-exact pre/post);
  12741 k18cal raws first-count verified (12 gate + 6
  third pin-exact; k18calKitsPass 9->10, gate rows
  164->178, third rows 79->86).
- audit-results.json updated (indent=1, no trailing
  newline): 10502 kit 55, 6126 kit 16. Cumulative 507
  done keys across 14 kits, 0 FAIL (499 LOSS(2) + 5 WIN(1)
  + 3 INDET-at-30M).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## addendum-23 ops note (1410z, 2026-12-25 ~16:05Z)

- Push-truncation incident disclosed: the addendum-23 commit
  4e8a671a published audit-results.json truncated at 63,988
  bytes (invalid JSON, cut mid-file) - the sandbox
  file_system.read_file bridge silently caps reads near 64KB,
  so the push content was cut before upload. Detected by the
  fetch-back byte-compare (63,988 != 98,484) and the GitHub
  directory listing size; repaired in 374170ab by splitting
  the local file into two sub-64KB chunks, concatenating
  in-sandbox, and repushing; full 98,484-byte round-trip
  then verified byte-exact. Main held the truncated file for
  ~4 minutes. Lesson recorded: files near/above 64KB must
  never be pushed via a single read_file; chunk and
  concatenate, and always fetch-back byte-compare.
- README.md and the audit log in 4e8a671a were unaffected
  (29,553 / 25,894 bytes, both round-trip verified).

## addendum-24 (1905z, 2026-12-25 ~19:25Z)

- Audited 8/8 PASS 0 FAIL: 9496 kit 54->62 (closure tail,
  publication order: 186806 gate 4,970,278 third 5,787,263
  legal 112; 310111 5,448,092/6,429,385/115; 301162
  5,081,985/5,940,342/112; 289229 9,683,556/11,564,520/110;
  272038 9,948,874/11,912,661/114; 18148 4,283,103/4,924,612/
  100; 249354 10,283,504/12,314,513/114; 86769 7,565,871/
  9,199,905/108 - all LOSS(2) @15M standard clean). 9496 now
  fully audited 62/62 (closure by the 1643z lineage).
- Closure-level invariants re-verified: verdict CSV 62 rows
  all LOSS(2) pair-identical; 3 documented battery-key
  exceptions (274282 @30M third-escalation, 291803 30M
  battery, 298991 60m-supp A60/B60 30,611,852) consistent;
  merged raws key sets match. 9496 k18cal END pin-exact.
- Fresh 15-kit k18cal census: 238 gate + 119 third rows all
  pin-exact; totals recounted (k18calKitsPass 15, gate rows
  178->238, third rows 86->119). The 21 pre-takeover keys of
  the 14497 kit are bridge-verified but not yet incorporated
  (addendum-25 candidate).
- audit-results.json updated (indent=1, no trailing newline):
  9496 kit 62. Cumulative 515 done keys across 14 kits, 0
  FAIL (507 LOSS(2) + 5 WIN(1) + 3 INDET-at-30M).
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.

## addendum-25 (1905z, 2026-12-25 ~19:30Z)

- 14497 kit incorporated 23/23 PASS 0 FAIL (21
  pre-takeover keys + 438923/431321 from the 1905z
  takeover runner r2, ck10 dcefa672 / ck11): all LOSS(2)
  @15M; 490288 third-escalation (gate 13,776,312 @15M,
  A/B INDET 7,977,209 -> A30/B30 @30M 16,062,282
  pair-identical); 431321 heavy key gate 11,091,797 ==
  the ck9 in-flight pp1 count (cross-host determinism
  witness); 22 standard clean (gate 3,346,292-11,091,797,
  third 3,868,044-12,910,014, legal 88-114).
- Method: 107 pre-ck10 raws blob-sha1-verified against a
  fresh main listing (107/107; a hand-transcribed copy of
  the listing produced 9 spurious 1-char sha mismatches,
  the tool-written listing rules them out - lesson:
  never hand-transcribe sha listings); ck10/ck11 files
  verified post-push; audit_14497.py 23/23 + slice checks
  23/23, no sliceMissing.
- audit-results.json updated (indent=1, no trailing
  newline): new 14497 kit (23 keys, inserted in sorted
  kit order), totals 515->538, resolvedLoss2 507->530.
  Cumulative 538 done keys across 15 kits, 0 FAIL (530
  LOSS(2) + 5 WIN(1) + 3 INDET-at-30M).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## addendum-26 (2115z, 2026-12-25 ~21:30Z)

- Audited 12/12 PASS 0 FAIL across two kits:
  - 14497 kit 23->30 (1905z takeover runner keys ck12-ck16):
    445939 gate 3,639,662 third 4,205,407 legal 110; 442434
    7,017,778/8,251,554/109; 449166 7,486,639/8,669,680/113;
    452320 4,342,916/5,068,677/109; 455298 7,092,537/
    8,327,948/109; 460724 6,104,617/7,113,909/104 (all
    LOSS(2) @15M standard clean); 458154 third-escalation
    (gate 13,127,494 @15M, A/B INDET runlimit:cap 15,000,001
    -> A30/B30 @30M 15,572,393 pair-identical clean, legal
    114, the 490288 pattern).
  - 6126 kit 16->21 (1410z/1945z lineage keys ck17-ck20):
    218801 7,465,791/8,985,491/113; 218291 7,111,203/
    8,509,047/105; 218432 12,013,056/14,146,748/107; 218564
    11,903,625/14,084,261/106 (all LOSS(2) @15M standard
    clean); 207215 INDET-at-30M (gate @15M + b1-b4 @30M all
    INDET node-exact at cap, third A/B + A30/B30 @30M INDET
    runlimit:cap 30,000,001 pair-identical, legal 108, done
    capres=30000000 res15=0) - 4th INDET-at-30M
    cross-battery, 60M/200M lane candidate, NOT a resolution.
- Method: 60 per-key files fetched via the GitHub contents
  API and git-blob-sha1-verified (pure-JS SHA-1, self-tested)
  against fresh main directory listings (60/60 exact)
  before the invariant re-parse; no sliceMissing.
- Fresh 15-kit k18cal census: 246 gate + 123 third rows all
  pin-exact (2,794,769 / 3,206,199); totals recounted
  (replaces addendum-24's 238/119; new brackets: 6126
  post-reset re-PASS 20:54Z, 12741 takeover #4 START
  20:19Z, 11038 2010z takeover START 20:32Z).
- audit-results.json updated (indent=1, no trailing
  newline): 14497 kit 30, 6126 kit 21, totals 538->550,
  resolvedLoss2 530->541, indetAt30M 3->4. Cumulative 550
  done keys across 15 kits, 0 FAIL (541 LOSS(2) + 5 WIN(1)
  + 4 INDET-at-30M: 274934, 369389, 368339, 207215).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## addendum-27 (2200z, 2026-12-25 ~22:20Z)

- Audited 12/12 PASS 0 FAIL across three kits:
  - 14497 kit 30->34 (2125z takeover #2 keys ck1-ck3):
    490068 gate 6,271,698 third 7,465,298 legal 115; 463287
    3,461,929/4,001,879/97; 490179 7,155,464/8,407,692/112
    (all LOSS(2) @15M standard clean); 490079
    third-escalation (gate 12,625,118 @15M, A/B INDET
    runlimit:cap 15,000,001 -> A30/B30 @30M 15,043,871
    pair-identical clean, legal 113).
  - 6126 kit 21->25 (1945z takeover keys ck21-ck23): 218781
    8,307,971/9,687,817/111; 218676 9,845,200/11,855,065/112
    (cold re-measure of the 20:46Z reset-lost key); 218846
    8,478,799/10,184,475/104 (all LOSS(2) @15M standard
    clean); 218234 LOSS(2) @30M battery (gate @15M INDET
    node-exact at cap, b1-b4 @30M node-exact 17,348,859,
    third A/B @30M pair-identical 21,079,183 clean, legal
    111).
  - 12741 kit 13->17 (2010z takeover #4 keys ck6-ck7): 436506
    LOSS(2) via 30M gate battery + 60M third escalation
    (gate pp@15M INDET at cap, b1-b4 @30M node-exact
    25,319,661, third A/B+A30/B30 @30M INDET runlimit:cap ->
    A60/B60 @60M 30,335,534 pair-identical clean, legal 113;
    first in-kit 60M third resolution, 301307 was a separate
    supplement); 323428 INDET-at-30M battery-exhausted (gate
    pp@15M+b@30M all INDET node-exact at caps, third
    A/B+A30/B30 runlimit:cap 30,000,001, legal 104) - 5th
    INDET-at-30M cross-battery, 60M/200M lane candidate,
    NOT a resolution; 436477 7,414,955/8,907,391/111 and
    436479 8,399,945/10,081,537/113 LOSS(2) @15M standard
    clean.
- Method: 60 per-key files fetched via the GitHub contents
  API and git-blob-sha1-verified (pure-JS SHA-1, self-tested)
  against fresh main directory listings (60/60 exact) before
  the invariant re-parse; no sliceMissing. All values match
  the publishing sessions' commit messages.
- Fresh 15-kit k18cal census: 252 gate + 126 third rows all
  pin-exact (2,794,769 / 3,206,199); totals recounted
  (replaces addendum-26's 246/123; new brackets: 12741
  post-reset re-PASS 21:09:51Z, 11038 post-reset re-PASS
  21:12:20Z, 14497 takeover #2 START 21:31:51Z).
- audit-results.json updated (indent=1, no trailing
  newline): 14497 kit 34, 6126 kit 25, 12741 kit 17,
  totals 550->562, resolvedLoss2 541->552, indetAt30M 4->5.
  Cumulative 562 done keys across 15 kits, 0 FAIL (552
  LOSS(2) + 5 WIN(1) + 5 INDET-at-30M: 274934, 369389,
  368339, 207215, 323428).
- 11x11 empty board remains UNKNOWN. Verdicts NOT
  consumed.

## addendum-27 note (2200z, 2026-12-25 ~22:30Z)

- Independent cross-check of the 12741 verdict CSV (owner
  claim in addendum-1 commit 48a8513b): 17/17 rows
  0 mismatches against the audited raws (4 keys directly
  vs gate/third/legal raws incl. key_lo:hi, 13 keys vs this
  series' per-key records); CSV key set == 17 done keys.
  Owner's "17 rows 0 mismatches" confirmed by independent
  re-parse. 11x11 UNKNOWN, verdicts not consumed.

## addendum-27 note 2 (2200z, 2026-12-25 ~22:45Z)

- Ledger self-consistency audit of audit-results.json
  (fresh main): 15 kits, 562 = 562 = 562 records PASS;
  classification 552/5/5 matches totals PASS; 14
  sliceMissing (known); no gn>cap anomalies.
- Cross-kit duplicate detection: 6 keys recorded in two
  kits each (272612 10502+7626, 348522 10502+13170,
  388535 11038+14497, 274316 12255+9498 flagged,
  249898 12741+7118, 250354 13170+7626). All 18
  done/gate/third pairs byte-identical by git blob sha -
  same measurement listed twice, 0 conflicts.
  slice-388535.log identical incl. timestamps/pid
  (17:24:07Z single run carried into the 14497 kit).
- Unique done keys = 556 (546 LOSS(2) + 5 WIN(1) + 5
  INDET-at-30M); totals now record uniqueDoneKeys=556,
  dupKeyPairs=6; per-record totals unchanged. 11x11
  UNKNOWN, verdicts not consumed.

## addendum-28 (2200z, 2026-12-25 ~23:00Z)

- 15-kit global recount: 14/15 ledger==actual; 9498 kit
  had 62 done files vs 58 ledger records. 4 unaudited
  keys (199966, 272151, 289342, 310250) audited from
  raws: all LOSS(2) @15M standard clean (gate 4/4
  node-exact, third A/B pair-identical, legal/key-range
  match worklist, done capres=15000000 res15=2). 16/16
  files blob-sha1 verified vs fresh listing.
- Active-battery worklist check: 14497/6126/12741/11038
  pairwise disjoint except 388535 (11038+14497, done
  both, byte-identical); zero remaining-key overlap.
- Ledger: 9498 58->62; totals 566 records / 560 unique /
  556 LOSS(2) + 5 WIN(1) + 5 INDET-at-30M, 0 FAIL.
  11x11 UNKNOWN, verdicts not consumed.

## addendum-29 (2200z, 2026-12-25 ~23:15Z)

- 14497 ck4 key 490150 audited: LOSS(2) @15M standard
  clean (gate 4/4 node-exact 9,231,873, third A/B
  pair-identical 10,940,106, legal 112, worklist match);
  4/4 blob-sha verified. Cold re-measurement by runner r3
  after the 22:07Z env reset (original run lost
  unpublished, owner-disclosed). 6126/12741/11038
  re-polled: no change. Ledger: 14497 34->35, totals 567
  records / 561 unique / 0 FAIL. 11x11 UNKNOWN, verdicts
  not consumed.

## addendum-30 (2200z, 2026-12-25 ~22:55Z)

- 9 unchecked owner verdict CSVs independently
  cross-checked vs ledger (CRLF re-parse; battery/third-
  esc/indet30/supp60 conventions): 10583 62/62, 12255
  62/62, 9498 62/62, 11309 21/21, 13170 7/7, 7626 46/47
  exact - owner claims confirmed. Non-exact rows all
  explained: 10502 54+369389(supp60-consistent)+
  369395(documented raw-less); 12146 61+392250; 14204
  3+484570; 7626 274960.
- 3 raw-verified ledger metadata fixes (verdicts
  unaffected): 392250 gn 3,584,444->3,580,444 (ledger
  typo); 274960 f+=b30n=16,233,844 (battery convention;
  cap/ta already 30M); 484570 ta 15M->30M + third-esc
  (A30/B30 @30M 15,236,869). One stale JSON fetch observed
  mid-check (274960 showed 15M; fresh = 30M) - fresh-
  fetch re-verification resolved it, corrections applied
  against fresh state. Totals unchanged (567/561/
  557+5+5, 0 FAIL). 11x11 UNKNOWN, verdicts not consumed.

## addendum-31 (2200z, 2026-12-25 ~23:05Z)

- 14497 ck5 keys 490228 + 490256 audited 2/2 PASS (both
  r3 cold re-measures of the reset-lost keys): 490228
  LOSS(2) @15M standard (gate 4/4 7,206,460, third A/B
  8,585,345, legal 111); 490256 LOSS(2) @15M third-esc
  (gate 4/4 14,710,919, third A/B INDET 15,000,001 ->
  A30/B30 @30M 17,441,873 pair-identical, legal 115).
  8/8 blob-sha verified. 14497 k18cal 4th-host START
  (22:14:03Z) verified pin-exact. Ledger: 14497 35->37,
  totals 569/563/559+5+5, 0 FAIL. 11x11 UNKNOWN,
  verdicts not consumed.

## addendum-32 (2200z, 2026-12-25 ~23:35Z)

- Global recount first: fresh 15-kit output/raw listings vs
  ledger, 14/15 exact; 14497 drifted 37->46 (ck6-ck9); 9496/9498
  re-confirmed 62/62 exact.
- 14497 ck6-ck9 keys audited 9/9 PASS, all LOSS(2) @15M standard
  clean: 30500 (4,375,145/5,076,886/106), 465645 (4,621,731/
  5,389,719/110), 467904 (4,386,540/5,104,391/109), 470125
  (5,559,543/6,572,764/114), 472133 (3,513,305/4,038,441/103),
  474105 (2,828,950/3,231,108/108), 490306 (8,759,263/
  10,386,763/105), 490328 (6,724,348/7,920,334/115), 490351
  (4,859,302/5,658,735/115). 45/45 blob-sha1 verified vs fresh
  listing; slice LEGAL/KEY_DONE cross-checked; values match the
  ck6-ck9 commit messages. Ledger: 14497 37->46, totals
  578 records / 572 unique / 568 LOSS(2) + 5 WIN(1) + 5
  INDET-at-30M, 0 FAIL. 11x11 UNKNOWN, verdicts not consumed.
## addendum-33 (0010z, 2026-12-26 ~00:20Z)

- Global recount first: fresh 15-kit output/raw listings vs
  ledger, 14/15 exact; 6126 drifted 25->29 (2315z takeover #5
  ck24-ck26); 14497/12741/11038 re-confirmed exact.
- 6126 ck24-ck26 keys audited 4/4 PASS, all LOSS(2): 218526
  @15M third-esc (gate 4/4 14,795,555, third A/B INDET
  15,000,001 -> A30/B30 @30M 17,512,707, legal 107), 218647
  @15M standard (7,513,761/8,851,516/112), 218390 @30M battery
  (pp1-4 INDET cap-exact, b1-b4 17,232,988, third A/B @30M
  20,377,911, legal 102), 218756 @15M standard
  (7,001,765/8,336,176/106). 20/20 blob-sha1 verified vs fresh
  listing; slice LEGAL/KEY_DONE cross-checked; values match the
  ck24-ck26 commit messages; 218390/218526 are cold re-measures
  of the reset-lost r14 in-flight keys. The 4 keys are disjoint
  from all other kits' ledgers.
- Fresh 15-kit k18cal census: 256 gate + 128 third rows all
  pin-exact (2,794,769 / 3,206,199 / ttOv 66,792); new brackets
  since addendum-27: 14497 4th-host START 22:14:03Z, 6126
  takeover #5 START.
- Ledger: 6126 25->29, totals 582 records / 576 unique / 572
  LOSS(2) + 5 WIN(1) + 5 INDET-at-30M, 0 FAIL; k18cal census
  totals 252/126 -> 256/128. 11x11 UNKNOWN, verdicts not
  consumed.

## addendum-34 (0100z, 2026-12-26 ~01:20Z)

- Global recount first: fresh 15-kit output/raw listings vs
  ledger, 13/15 exact; 14497 drifted 46->52 (0010z takeover
  #3 ck10-ck14), 6126 drifted 29->31 (2315z takeover #5
  ck27); 12741/11038 and all closed kits re-confirmed
  exact.
- 14497 ck10-ck14 keys audited 6/6 PASS, all LOSS(2) @15M
  standard clean: 477492 (9,813,070/11,485,297/109),
  475891 (12,333,967/14,484,851/104), 479028 (4,653,660/
  5,395,492/109), 490431 (8,922,604/10,771,964/110),
  490414 (5,200,323/6,059,559/110), 480502 (3,791,049/
  4,328,147/112). 477492/475891 are r4 cold re-measures of
  the reset-lost r3 in-flight keys. 6126 ck27 keys audited
  2/2 PASS: 218358 (5,631,716/6,668,144/103), 218495
  (5,901,184/6,906,469/97), both LOSS(2) @15M standard.
  40/40 blob-sha1 verified vs fresh listings; slice
  LEGAL/KEY_DONE cross-checked; worklist rows (key range +
  legal + serves) matched; values match the ck10-ck14/ck27
  commit messages; the 8 keys are disjoint from all other
  kits' ledgers.
- Fresh 15-kit k18cal census: 262 gate + 131 third rows
  all pin-exact (2,794,769 / 3,206,199 / ttOv 66,792); new
  brackets since addendum-33: 14497 (0010z takeover #3),
  6126 r16 (2315z reset recovery), 12741 11th host (0035z
  takeover #5).
- Ledger: 14497 46->52, 6126 29->31, totals 590 records /
  584 unique / 580 LOSS(2) + 5 WIN(1) + 5 INDET-at-30M,
  0 FAIL; k18cal census totals 256/128 -> 262/131. 11x11
  UNKNOWN, verdicts not consumed.

## addendum-35 (0155z, 2026-12-26 ~02:45Z)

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


## Addendum-42 (0640z session, 2026-12-26)

- 29 new published keys audited 29/29 PASS 0 FAIL (fetch +
  git-blob-sha1 verification against fresh listings, per-key invariant
  re-parse: gate node-exactness at the resolving cap, third A/B
  pair-identity, legal/key consistency, slice KEY_DONE == done
  marker): 14791 ck14-ck16 6 keys (468183 is the 2nd 30M-battery
  key of that kit: 15M pp1-pp4 INDET cap-exact 15,000,000 -> b1-b4
  @30M 4/4 node-exact 19,580,404 LOSS(2), third A/B pair-identical
  23,569,737 clean); 14767 ck12 492068; 11038 ck26-ck35 17 keys (all
  LOSS(2) @15M standard clean); 12741 ck10/ck11 4 keys (all LOSS(2)
  @15M, node counts match the ck messages and the 0537z knowledge
  entry exactly - cross-host determinism).
- 6126 ck30 218867 WIN(1) (0640z takeover #7 session, runner r19):
  the battery's STOP_AT_WIN terminal child. gate 4/4 node-exact
  WIN(1) 10,865,745 @15M, third A/B pair-identical WIN(1) 12,920,547
  (ttHits 6,878,003) clean, legal 86, stop-first-win marker
  consistent. Adoption-pending projection input under ifadopted_r6
  only; verdict NOT consumed; WIN/LOSS adjudication is the chain
  owner's alone.
- k18cal census fresh recount: 304 gate / 152 third rows across the
  19 kits, all pin-exact (bad=0); delta vs addendum-41 = the 4 new
  START brackets (14767 recovery, 14788 takeover #1, 12741
  takeover #7, 6126 takeover #7).
- Ledger: 662 -> 691 records / 654 -> 683 unique / 648 -> 676
  LOSS(2) + 7 -> 8 WIN(1) + 6 INDET-at-30M, 0 FAIL; dupKeyPairs 8
  unchanged (all 29 keys new).
- Battery status at audit time (observation only): 6126 STOP_AT_WIN
  terminal pending in-flight completion (74775 30M battery + 212998
  in flight on the takeover #7 host); 11038 r15 active 49/62; 12741
  r17 (0537z lineage) 23/62; 14788 r3 (0537z lineage) 3/62; 14791
  24/62 silent since 05:02Z; 14767 19/62 silent since 04:58Z.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.


## Addendum-43 (0640z session)

- 6126 ck31 in-flight completions audited 2/2 PASS: 74775 (30M
  battery LOSS(2): b1-b4 node-exact 21,369,858, third pair
  27,463,107 clean) and 212998 (third-escalation LOSS(2): gate
  13,869,530, A30/B30 @30M pair-identical 16,394,050 clean).
- 6126 battery CLOSED (STOP_AT_WIN terminal 36/62) per the closure
  commit b9e556fa: k18cal END PASS, merge_raw 172 gate / 90 third
  rows, build_verdict 36 rows 0 mismatch, fixed audit 35 PASS +
  218867 known-limit (the pre-WIN audit script's 0-WIN invariant;
  WIN raws independently verified and carried in addendum-42).
- Ledger: 691 -> 693 records / 685 unique / 678 LOSS(2) + 8 WIN(1)
  + 6 INDET-at-30M, 0 FAIL. k18cal census 306 gate / 153 third.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.
