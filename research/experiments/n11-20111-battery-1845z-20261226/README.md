# n11 class-20111 battery (1845z, 2026-12-26): u62-band queue item viable_rank 187

From-scratch cost-child battery for class 20111, staked by the 1845z
long-term-lane session immediately after the 12741 TERMINAL CLOSURE
62/62 (c3c4032f, same session; takeover #11 lineage). Same n11 lane
protocol as the 12741/14950/15052/15246/15666/15750/16562/17081/
17093/17113 lineage kits: per-key gate 4 fresh-cold passes @15M
(4/4 INDET -> 30M battery b1-b4), third A/B pair at the resolving
cap (third INDET at cap -> A30/B30 @30M), STOP_AT_WIN, per-key
5-file immediate publication, adoption-pending scratch.

## Keys extraction (53rd consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf
  45587347 verified on the bridged file after CRLF restore,
  663,972 bytes). Filter: serves_classes word match on class
  20111, published priority order (same filter as the 38th-52nd
  consecutive extractions).
- Filter verification (1845z): the same filter reproduces
  keys-12741.txt byte-exact (direct cmp against the published
  12741 kit file bridged this session) and keys-17113.txt with
  62 lines (the 52nd extraction, published by the 1445z session).
- keys-20111.txt: 62 keys, sha256
  981d12d613ec3073142331efcbe163afd62bd9b101c364fb48341349001b8684,
  legal mean 101.968 (min 80 max 113), 0 duplicates,
  0 is_1500z_winchild keys.

## Serves-closure and dual-service

- Serves-closure classes {20111, 20117, 16635, 17004, 17180,
  18134, 18958, 19659} (8 classes; 20117 is viable_rank 188).
- 7 dual-service keys: 665373 (20111+20117), 556378 (17004+20111),
  566234 (17180+20111), 605918 (18134+20111), 634910 (18958+20111),
  655218 (19659+20111), 556609 (16635+20111). A WIN on any of them
  would close a second class.

## Registry cross-check

- published-winchild-registry.csv (0900z-20261222 registry,
  86 rows): 0 hits on all 62 keys -> no registry conflict, not
  registry-citation-closable.
- Cross-kit sweep of the 7 partner classes {20117, 16635, 17004,
  17180, 18134, 18958, 19659}: no battery kits exist (commit
  search 0 hits each) -> 62 cold-starts, no prior-measurement
  disclosure, no WIN conflict.

## Kit

- sed 12741 -> 20111 from the published 12741 kit closure state
  (c3c4032f; scripts class-rename only; engines copied unchanged,
  pins 845856175d... / 08ea958ff59c...; 0 natural 20111 tokens in
  the 12741 originals; inverse roundtrip 6/6 byte-exact).
- k18cal START PASS 19:38:07Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).

## Epistemic state

- 0/62 done. 11x11 empty board **UNKNOWN** (unchanged); verdicts
  NOT consumed; all rows adoption-pending scratch.

## Next (resume plan)

- Done-marker check -> verify (gate 4/4 node-exact, third A/B
  pair-identical, 30M battery structure on INDET) -> per-key
  5-file immediate publication ("n11-20111 battery (1845z) ckN:
  keys M/62 complete raws - +KID ..."), pre-push tip re-fetch,
  first-claim precedent, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit -> closure docs.
- Env reset: rebuild kit from main (this stake + published per-key
  raws), k18cal START, fixed audit, runner resume.

## Closure (1845z session, 2026-12-26)

STOP_AT_WIN terminal 3/62 (P20111_SLICE_END 20:18:40Z, elapsed
1566, runner r2 after the ~19:45Z env-reset re-bridge):

- 556378 WIN(1) @15M two-impl (gate pp1-pp4 node-exact 5,612,674
  4/4 result=1, third A/B pair-identical 6,569,309 / ttHits
  3,563,200 / ttOv 2,381,894 clean, legal 98=98; dual-service
  {17004, 20111}) - STOP_FIRST_WIN 19:58:33Z, the battery's
  first WIN child, measured cold on the 2nd key.
- 566234 LOSS(2) @15M standard clean (gate 11,453,227 4/4
  node-exact, third A/B pair-identical 13,665,041 clean, legal
  102=102; dual-service {17180, 20111}), in-flight completion
  after the stop marker.
- 665373 LOSS(2) @30M battery (gate pp1-pp4 @15M INDET
  budget-exhausted 15,000,000, b1-b4 @30M node-exact 20,099,395
  4/4 result=2, third A/B @30M pair-identical 24,284,372 clean,
  legal 104=104; dual-service {20111, 20117}), in-flight
  completion - the kit's first 30M battery.
- merge_raw 16 gate / 6 third rows; build_verdict 3 rows 0
  mismatch (costchild-verdict-20111.csv CRLF, 342 bytes, md5
  88a5046ca7063ad9e5c5a78de8a112f3); fixed audit 2 PASS + 1
  known-limit FAIL (556378 WIN rows, manually verified and
  disclosed per the 145020/436506/529355 precedent); k18cal END
  PASS 20:23:58Z (gate node-exact 2,794,769, third
  3,206,199/1,825,665/66,792 clean).
- 59 keys unmeasured (STOP_AT_WIN precedes them): the battery is
  terminal as a partial sweep, not a full-LOSS closure.
- 11x11 empty board UNKNOWN (unchanged); verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.
