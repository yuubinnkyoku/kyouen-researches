# n11-15666 battery (1330z) - 62-key STOP_AT_WIN battery

Class 15666 battery, 1330z long-term-lane session (kit lineage
14788 -> 14846 -> 14950 -> 15052 -> 15246 -> 15666, same host;
14950, 15052 and 15246 all closed this session via STOP_AT_WIN,
closures db555d6f, 8374b9d7 and 5a7550ff).

## Status
- Rank 180 in the u62 band (per-class-summary-r6-u62.csv).
  62 unknown children, 0 winchild keys, 0 pre-measured under
  the current engines (62 cold-starts).
- Keys: 62 (sha256
  61880e4adae49356b468a39f7bfc80faedbc1ac45166214b0f08439d4d1d450e),
  legal mean 104.274 (min 90 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild.
- Serves-classes closure {15666, 17113, 30158, 34217, 34337,
  34513}; 5 dual-service keys (529355/17113, 529373/30158,
  529352/34217, 494148/34337, 527680/34513).
- 529352 cross-version note: the 34217 kit (0040z-20261220,
  older engine build) measured it LOSS(2) @15M (gate
  4,148,149 / third 4,805,306); this battery cold re-measures
  it under the current engines as a cross-version
  reproducibility check.
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Runner: parallel_slice_15666.sh, maxpar 2, budget 100000s,
  STOP_AT_WIN, done-marker skip, setsid detached.

## Layout
- claim.md - stake claim (queue position, keys extraction,
  registry cross-check, dual-class kit sweep, kit lineage,
  k18cal START PASS).
- keys-15666.txt - 62 keys, "s5_index key legal" format.
- scripts/ - battery scripts (sed 15246 -> 15666 from the
  published 15246 kit; inverse roundtrip 6/6 byte-exact;
  engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- input/, output/raw/ - battery inputs and raw outputs.
- MANIFEST-sha256 - file hashes at stake time.

## Chain of custody
- stake: claim.md.
- evidence: kit + session log (next commit).
- ckN: per-key 5-file sets (gate-$kid.txt / third-$kid.txt /
  legal-$kid.txt / done-$kid.txt / slice-$kid.log) + runner log,
  published as each key completes.
- closure: merge_raw -> build_verdict -> fixed audit (WIN rows
  are known-limit FAIL, manually verified and disclosed per
  the 145020/436506/500383/505766/514033 precedent) ->
  k18cal END PASS -> costchild-verdict-15666.csv + raws.

## Measurement policy
- 15666 measurement owned by this host (1330z lineage); a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch. WIN(1) rows are measurement
  records; class-closure adjudication is the chain owner's
  exclusive right.

## Closure (1330z, STOP_AT_WIN terminal 6/62, 2 WIN children)

- P15666_SLICE_END 15:20:55Z done=6/62 elapsed=1528; runner r1
  (maxpar 2, budget 100000s) stopped at STOP_FIRST_WIN 529373
  15:14:26Z; 529355 and 529364 already in flight ran to
  completion (529355 is itself a WIN; its measure appended a
  second STOP_FIRST_WIN line to stop-first-win.txt, both
  published); 56 keys unmeasured, moot per stop-first-win.
- Verdicts (adoption-pending scratch, NOT consumed): 4
  LOSS(2) @15M standard clean (494148: gate 4/4 node-exact
  9,613,963, third A/B pair-identical 11,361,674, legal 94;
  527680: 5,215,873 / 6,117,810, legal 90; 529352: 4,148,149 /
  4,805,306, legal 90; 529364: 6,677,310 / 7,943,386, legal
  106) + 2 WIN(1) @15M two-impl (529373: gate 4/4 node-exact
  6,809,172, third A/B pair-identical 8,081,877, legal 100;
  529355: gate 4/4 node-exact 10,487,122, third A/B
  pair-identical 12,379,707, legal 102). 0 INDET rows.
- CROSS-VERSION REPRODUCIBILITY RECORD: 529352's cold
  re-measurement under the current engines reproduces the
  34217 kit's published older-engine-build values exactly
  (gate nodes 4,148,149, third nodes 4,805,306, ttHits
  2,649,649, ttOv 770,007, legal 90, verdict 2) - the engine
  changes between 2026-12-20 and now did not alter search or
  node counts for this key.
- merge_raw: 24 gate rows / 12 third rows; build_verdict 6
  rows, 0 gate-vs-third mismatches, all third_pair identical.
- Fixed audit: 4 PASS + 2 known-limit FAILs (529373 and
  529355 WIN-gate-row; WIN-third-row - the audit's by-design
  0-WIN-row invariant, 145020/14788 + 436506/12741 + 500383/
  14950 + 505766/15052 + 514033/15246 precedent; manually
  verified: node-exact 4/4, pair-identical, legal match).
- k18cal START 14:54:05Z + END 15:22:43Z both PASS (gate
  node-exact 2,794,769, third 3,206,199/1,825,665/ttOv
  66,792).
- Dual-service records: 529373 serves {15666, 30158} and
  529355 serves {15666, 17113}; both WIN(1)s are recorded as
  raw facts, class-closure adjudication is the chain owner's
  alone. 11x11 empty board UNKNOWN.
